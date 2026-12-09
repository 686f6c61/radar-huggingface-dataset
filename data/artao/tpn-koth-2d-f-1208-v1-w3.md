# artao/tpn-koth-2d-f-1208-v1-w3

## Resumen

tpn-koth-2d-f-1208-v1-w3 es un modelo de generacion de texto en formato GGUF publicado por el usuario artao dentro de la plataforma True Performance Network (TPN). No se trata de un modelo entrenado desde cero, sino de una cuantizacion derivada del modelo base HuggingFaceTB/SmolLM2-135M-Instruct, un transformer decoder-only de 134,5 millones de parametros desarrollado originalmente por Hugging Face. El modelo se presenta como ganador ("King of the TPN") de la competicion interna koth-2d-f-1208, version 1.

La relevancia de esta ficha es acotada: el modelo hereda las capacidades del SmolLM2-135M-Instruct, un modelo pequeno orientado a generacion conversacional y despliegue en entornos con recursos muy limitados. El aporte propio de esta publicacion es la cuantizacion con imatrix y su evaluacion de fidelidad frente al original, con una divergencia KL media de 0,061 nats (reteniendo un 94,1 % de las predicciones del modelo base) y un consumo de memoria GPU medido de 540.672 KB.

No se dispone de informacion sobre la licencia, los idiomas soportados ni la composicion del dataset de entrenamiento original en la informacion proporcionada. El modelo tiene cero descargas y cero likes en el momento de la consulta, lo que sugiere una publicacion reciente y de nicho dentro del ecosistema TPN.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-135M-Instruct) |
| Parametros totales | 134.515.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix (el repo contiene `model.gguf`); nivel de cuantizacion exacto no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a SmolLM2-135M-Instruct, un transformer decoder-only de 135 millones de parametros. El modelo publicado es una cuantizacion GGUF generada con imatrix a partir del checkpoint `artao/c43-d8be-b` (commit `99f8aadb73388a14df0d819b14c7a503cc2ef97e`), que a su vez deriva del SmolLM2-135M-Instruct original en el commit `12fd25f`. No se documentan en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base.

La innovacion tecnica destacable es el proceso de cuantizacion con imatrix (importance matrix), que busca preservar las activaciones mas relevantes durante la compresion. La evaluacion de fidelidad reporta una KL media de 0,061 nats frente al modelo original, un valor de perplexity un 4,9 % superior y una retencion del 94,1 % de las predicciones next-token del original. Ademas, se reporta un KL de 0,3022 nats en el percentil 99 sobre el corpus privado de la competicion, con una puntuacion KL de 0,7392 en dicha competicion.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de SmolLM2-135M-Instruct.
- Razonamiento basico y respuesta a instrucciones a escala reducida (135M de parametros).
- Generacion de codigo y matematicas simples, limitada por el tamano del modelo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el tamano del modelo hace poco probable un rendimiento solido en este ambito.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Prototipado rapido de pipelines de generacion de texto: al ocupar aproximadamente 540 MB de memoria GPU, permite validar integraciones de inferencia en maquinas de desarrollo sin GPU dedicada de gama alta.
- Despliegue en dispositivos de borde (edge computing): su tamano reducido y formato GGUF facilitan la ejecucion en Raspberry Pi, moviles o sistemas embebidos con llama.cpp.
- Filtrado y clasificacion de texto a gran escala: puede emplearse como modelo ligero para tareas de etiquetado o moderacion donde el coste por inferencia es critico.
- Generacion de respuestas cortas en asistentes conversacionales de bajo coste: adecuado para chatbots simples con presupuesto computacional minimo.
- Pruebas de regresion y benchmarking de infraestructura: util como modelo de referencia para validar despliegues de vLLM, llama.cpp u Ollama antes de escalar a modelos mayores.
- Educacion e investigacion: sirve como caso de estudio de cuantizacion con imatrix y evaluacion de fidelidad KL frente a un modelo base conocido.
- Generacion de texto en entornos offline o air-gapped: el formato GGUF y su tamano permiten distribuirlo en un unico fichero sin dependencias de red.

## Benchmarks y rendimiento

| Benchmark | Puntuacion | ± stderr | Setting | Fecha |
|---|---:|---:|---|---|
| Fluid Knowledge | 1,9 | – | 0-shot | 2026-12-02 |

| Check de fidelidad | Comparado con | KL media | Retencion | Perplexity | Fecha |
|---|---|---:|---:|---:|---|
| Comparison | SmolLM2-135M-Instruct @ `12fd25f` | 0,061 | 94,1 % | +4,9 % | 2026-10-23 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 540.672 KB (unos 528 MB) segun la medicion reportada por el autor.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; tambien ejecutable en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1050, RTX 3060, RTX 4090) e incluso en iGPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo Hugging Face Inference Endpoints.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| tpn-koth-2d-f-1208-v1-w3 | 134,5 M | no disponible | no disponible | GGUF | Cuantizacion de SmolLM2-135M-Instruct con imatrix |
| SmolLM2-135M-Instruct | 135 M | no disponible | no disponible | safetensors | Modelo base original de Hugging Face |
| SmolLM2-360M-Instruct | 360 M | no disponible | no disponible | safetensors | Version mayor de la misma familia |
| Qwen2.5-0.5B-Instruct | 500 M | no disponible | no disponible | safetensors, GGUF | Alternativa de tamano superior con soporte multilingue |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo hereda los sesgos del corpus de entrenamiento de SmolLM2-135M-Instruct; no se documentan sesgos especificos.
- Riesgo elevado de alucinacion por su reducido tamano (135M de parametros); no es adecuado para tareas que requieran precision factual alta.
- La licencia no esta disponible, lo que impide confirmar si se permite uso comercial; se recomienda verificar la licencia del modelo base antes de cualquier despliegue en produccion.
- La longitud de contexto no esta documentada en esta ficha; conviene consultar la model card del SmolLM2-135M-Instruct original.
- La cuantizacion introduce una degradacion medible: perplexity un 4,9 % superior y una retencion del 94,1 % de las predicciones del original.
- El modelo se publica en el contexto de una competicion interna de TPN; su evaluacion se limita practicamente al benchmark Fluid Knowledge y a las metricas de fidelidad.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/artao/tpn-koth-2d-f-1208-v1-w3
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Checkpoint de origen de la cuantizacion: https://huggingface.co/artao/c43-d8be-b
- Plataforma True Performance Network: https://bench.trueperformancenetwork.com
- Modelos TPN Workbench en Hugging Face: https://huggingface.co/models?other=tpn-workbench
