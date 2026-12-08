# artao/tpn-koth-day-c-1207-v1-w2

## Resumen

`artao/tpn-koth-day-c-1207-v1-w2` es una cuantizacion GGUF del modelo `HuggingFaceTB/SmolLM2-135M-Instruct`, publicada por el usuario artao como participante (ganador, "King of the TPN") de una competicion de cuantizacion organizada por True Performance Network (TPN) con identificador `koth-day-c-1207`. No se trata de un modelo entrenado desde cero, sino de una version cuantizada en formato `Q4_K_M` del pequeno modelo instruct de SmolLM2, optimizada para minimizar la divergencia respecto al original en FP16.

El modelo base, SmolLM2-135M-Instruct, es un transformer decoder-only de 135 millones de parametros desarrollado por Hugging Face, disenado para generacion de texto conversacional en entornos con recursos muy limitados. Esta version cuantizada ocupa unos 0,1 GB en el repositorio y conserva el 95,7 % de las predicciones token a token del original segun la medicion de fidelidad de TPN (KL medio de 0,0435 nats).

Su relevancia es acotada y muy especifica: sirve como ejemplo de cuantizacion de alta fidelidad para modelos diminutos, y como artefacto reproducible dentro del ecosistema de evaluacion de TPN Workbench. No esta pensado como modelo de proposito general para produccion, sino como resultado de un experimento de compresion evaluado con metricas de fidelidad y un benchmark de conocimiento (Fluid Knowledge, puntuacion 1,9 en 0-shot).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-135M-Instruct) |
| Parametros totales | 134.515.008 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base SmolLM2-135M-Instruct soporta 8.192 tokens, dato no confirmado en esta ficha) |
| Tipos de cuantizacion | Q4_K_M (unico publicado en este repo) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (`SmolLM2-135M-Instruct-Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de SmolLM2-135M-Instruct: un transformer decoder-only con atencion causal, normalizacion RMSNorm, activaciones SwiGLU y embeddings ligados (tied embeddings), disenado para inferencia en CPU y GPUs de gama baja. El modelo original fue entrenado por Hugging Face sobre un corpus de billones de tokens (principalmente ingles, con algo de codigo y matematicas) y posteriormente ajustado con instrucciones y preferencias (SFT + DPO) para comportamiento conversacional.

Esta publicacion concreta no entrena nada: aplica cuantizacion `Q4_K_M` con una matriz de importancia (`imatrix`, segun los tags del repo) sobre el checkpoint `artao/c53-1` en el commit `2d467c2`, que a su vez deriva del SmolLM2-135M-Instruct en el commit `12fd25f`. La innovacion tecnica es la metodologia de evaluacion de TPN: comparacion token a token contra el modelo F16 de control sobre un corpus privado de la competicion, reportando KL medio (0,0435), porcentaje de retencion (95,7 %) e incremento de perplejidad (+3,6 %). El resultado de la competicion se mide con KL a P99 (0,2375 nats) y una puntuacion de competicion de 0,7886. El uso de `imatrix` es coherente con el tag del repo y con la practica habitual en cuantizacion de baja precision.

## Capacidades

- Generacion de texto conversacional en ingles (capacidad heredada del modelo base instruct).
- Respuestas a instrucciones de un solo turno y multi-turno corto.
- Generacion de codigo basico y continuacion de texto (limitada por el tamano del modelo).
- Razonamiento aritmetico simple (sin garantias de fiabilidad).
- Soporte de tool calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; improbable con 135 M de parametros.
- Capacidades multilingues: no disponibles; el modelo base esta centrado en ingles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.
- Inferencia compatible con endpoints (tag `endpoints_compatible`), es decir, desplegable en infraestructura compatible con la API de Hugging Face.

## Casos de uso

- Prototipado rapido de chatbots: el modelo cabe en cualquier GPU consumer (memoria medida de 550.912 KB, unos 538 MB) y permite iterar sobre prompts y flujos conversacionales sin coste de infraestructura.
- Pruebas de pipelines de inferencia GGUF: sirve como sujeto de pruebas para validar integraciones con llama.cpp, Ollama o servidores compatibles antes de desplegar modelos mayores.
- Educacion y docencia: ejemplo didactico de cuantizacion Q4_K_M con imatrix y de como medir la fidelidad de una cuantizacion frente al original en FP16.
- Evaluacion comparativa de tecnicas de cuantizacion: al publicar metricas de KL y perplejidad, permite reproducir y contrastar metodologias de compresion en modelos diminutos.
- Generacion de texto en dispositivos de borde: con 135 M de parametros y cuantizacion de 4 bits, puede ejecutarse en Raspberry Pi, moviles o navegadores mediante WebGPU/llama.cpp para tareas de autocompletado o clasificacion ligera.
- Benchmarking interno de infraestructura: util para medir throughput y latencia de un servidor de inferencia con una carga minima y determinista antes de escalar a modelos grandes.
- Filtrado y etiquetado de texto a gran escala: su bajo coste permite procesar grandes volumenes de documentos para tareas simples (clasificacion, extraccion de entidades) donde no se requiere alta precision.

## Benchmarks y rendimiento

| Benchmark | Puntuacion | ± stderr | Setting | Fecha |
|---|---:|---:|---|---|
| Fluid Knowledge (`Q4_K_M`) | 1,9 | – | 0-shot | 2026-12-02 |

| Metrica de fidelidad | Comparado con | Cuantizacion | KL medio | Retencion | Perplejidad | Fecha |
|---|---|---|---:|---:|---:|---|
| Comparison | SmolLM2-135M-Instruct @ `12fd25f` | Q4_K_M | 0,0435 | 95,7 % | +3,6 % | 2026-11-17 |

Resultado de competicion: KL de 0,2375 nats a P99 sobre el corpus privado de `koth-day-c-1207` (puntuacion de competicion 0,7886). No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 538 MB medidos por TPN (550.912 KB) para el archivo Q4_K_M.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona tambien en CPU.
- Cabe en GPU consumer: si, en practicamente todas (GTX 1050, RTX 3050, RTX 4090, integradas con suficiente memoria compartida).
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con la API de endpoints de Hugging Face, y cualquier runtime que soporte GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera decodificacion de cientos de tokens por segundo en GPU moderna y decenas en CPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| artao/tpn-koth-day-c-1207-v1-w2 | 134,5 M | no disponible | GGUF Q4_K_M | no disponible | Cuantizacion de SmolLM2-135M-Instruct con imatrix |
| HuggingFaceTB/SmolLM2-135M-Instruct | 134,5 M | 8.192 (segun model card del original, no verificada aqui) | safetensors | Apache 2.0 (segun el modelo original, no verificada aqui) | Modelo base instruct de referencia |
| Qwen2.5-0.5B-Instruct | 494 M | 32.768 | safetensors, GGUF | Apache 2.0 | Alternativa mayor con mejor calidad, requiere mas recursos |
| TinyLlama-1.1B-Chat | 1,1 B | 2.048 | safetensors, GGUF | Apache 2.0 | Mas capaz pero 8x mas grande |

La comparacion se basa en caracteristicas conocidas de los modelos alternativos; los datos de licencia y contexto de SmolLM2 no se han verificado en la informacion proporcionada para esta ficha.

## Limitaciones y advertencias

- Modelo de 135 M de parametros: capacidad de razonamiento, conocimiento factual y coherencia limitadas; propenso a alucinaciones y errores en tareas complejas.
- Solo se ha publicado la cuantizacion Q4_K_M; no hay variantes Q8_0, Q5_K_M ni FP16 en este repositorio.
- Idiomas soportados no declarados; el modelo base esta centrado en ingles, por lo que el rendimiento en castellano sera deficiente.
- Licencia no disponible en la informacion proporcionada: no se puede confirmar si el uso comercial esta permitido; verificar la licencia del modelo base (SmolLM2 se publica habitualmente bajo Apache 2.0, pero debe confirmarse en el repositorio original).
- La puntuacion de Fluid Knowledge (1,9) es muy baja en terminos absolutos; no debe interpretarse como un modelo de conocimiento general.
- El modelo se publica como artefacto de competicion, sin garantias de mantenimiento ni soporte.
- Riesgo de sesgos heredados del corpus de entrenamiento del modelo base (no documentados en esta ficha).
- Contexto maximo no confirmado en esta publicacion; no asumir 8.192 tokens sin verificar el modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/artao/tpn-koth-day-c-1207-v1-w2
- Modelo fuente de la cuantizacion: https://huggingface.co/artao/c53-1
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Repositorio del modelo base en el commit de referencia: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct/tree/12fd25f
- Plataforma de evaluacion TPN Workbench: https://bench.trueperformancenetwork.com
- Listado de modelos TPN Workbench: https://huggingface.co/models?other=tpn-workbench
