# artao/tpn-koth-v4r-c-1205-v1-w1

## Resumen

tpn-koth-v4r-c-1205-v1-w1 es un modelo de generacion de texto derivado de HuggingFaceTB/SmolLM2-135M-Instruct, publicado por el usuario artao dentro de la plataforma True Performance Network (TPN). Se trata de una variante cuantizada en formato GGUF generada automaticamente por el pipeline de TPN Workbench, que evalua y compara modelos mediante metricas de fidelidad (KL) y benchmarks estandar. El modelo se presenta como "King of the TPN competition koth-v4r-c-1205 (version 1)", es decir, ganador de una competicion interna de esa plataforma en una categoria concreta.

El modelo hereda la arquitectura y capacidades del SmolLM2-135M-Instruct de Hugging Face, un transformer decoder-only de 134,5 millones de parametros disenado para generacion de texto conversacional en entornos con recursos muy limitados. Su interes practico no reside en capacidades nuevas, sino en ser un artefacto cuantizado y evaluado con metricas de fidelidad reproducibles (KL medio de 0,061 frente al original, con retencion del 94,1 % de las predicciones).

Es relevante ahora como ejemplo de pipeline de evaluacion automatizada de modelos pequenos y de cuantizacion con imatrix, y como opcion de inferencia ultraligera (540 MB de memoria GPU medida) para prototipado o despliegue en dispositivos de bajos recursos. No obstante, su rendimiento en conocimiento general es muy bajo (1,9 en Fluid Knowledge 0-shot), coherente con su tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-135M-Instruct) |
| Parametros totales | 134.515.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base SmolLM2-135M-Instruct soporta 8192 tokens, pero no se confirma para esta variante) |
| Tipos de cuantizacion | GGUF con imatrix (nivel de cuantizacion concreto no disponible) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (archivo `model.gguf`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de SmolLM2-135M-Instruct, un transformer decoder-only de 134,5 millones de parametros con atencion causal estandar. El modelo original fue entrenado por Hugging Face sobre un corpus multilingue de gran volumen (no detallado en la informacion disponible) y posteriormente ajustado con instrucciones y preferencias humanas. Esta variante concreta no anade cambios arquitectonicos conocidos: es una cuantizacion GGUF del checkpoint `artao/c43-d8be-b` (commit `99f8aad`), que a su vez deriva del SmolLM2-135M-Instruct (commit `12fd25f`).

El proceso de generacion combina cuantizacion con calibracion imatrix, una tecnica que usa estadisticas de activacion para preservar mejor las capas sensibles durante la compresion. La model card reporta que el resultado mantiene un KL medio de 0,061 nats frente al original (94,1 % de retencion de predicciones) y un incremento de perplejidad del 4,9 %. En el corpus privado de la competicion, el KL a P99 es de 0,3022 nats. No se dispone de informacion sobre datos de entrenamiento adicionales, RLHF o DPO especificos de esta variante.

## Capacidades

- Generacion de texto conversacional en ingles (idioma del modelo base; otros idiomas no confirmados).
- Razonamiento basico y respuesta a instrucciones, limitado por el tamano de 135M de parametros.
- Generacion de codigo simple y respuestas factuales de baja complejidad.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte explicito de agentes o razonamiento multi-paso.
- No se documenta modo thinking, vision ni audio.
- Compatible con endpoints (tag `endpoints_compatible`) para despliegue en infraestructura de inferencia gestionada.
- Capacidad multilingue no confirmada; el modelo base SmolLM2 esta orientado principalmente al ingles.

## Casos de uso

- Prototipado rapido de pipelines de generacion de texto: con 540 MB de memoria GPU medida, permite levantar un endpoint de prueba en minutos para validar integraciones antes de migrar a modelos mayores.
- Inferencia en dispositivos de bajos recursos: cabe en GPUs consumer antiguas, iGPU o incluso CPU con llama.cpp, lo que lo hace util para demos en portatiles o sistemas embebidos.
- Evaluacion comparativa de tecnicas de cuantizacion: al incluir metricas de fidelidad KL frente al original, sirve como caso de estudio para medir el impacto de imatrix en modelos pequenos.
- Generacion de texto auxiliar de bajo coste: resumenes cortos, clasificacion ligera o reescritura de frases en aplicaciones donde el coste por token es critico.
- Chatbot de demostracion: conversaciones multi-turno simples para entornos educativos o pruebas de UX, asumiendo limitaciones de conocimiento.
- Benchmarking de infraestructura: modelo de referencia para medir throughput y latencia de servidores de inferencia (vLLM, llama.cpp, TGI) sin consumir recursos significativos.
- Filtrado o preprocesado en cascada: primera etapa de un pipeline que descarte o etiquete entradas antes de pasarlas a un modelo mayor.

## Benchmarks y rendimiento

| Benchmark | Puntuacion | ± stderr | Setting | Fecha |
|---|---:|---|---|---|
| Fluid Knowledge | 1,9 | – | 0-shot | 2026-12-02 |

| Metrica de fidelidad | Comparado con | KL medio | Retencion | Perplejidad | Fecha |
|---|---|---:|---:|---:|---|
| Comparison | SmolLM2-135M-Instruct @ `12fd25f` | 0,061 | 94,1 % | +4,9 % | 2026-10-23 |

KL a P99 en el corpus privado de la competicion: 0,3022 nats (score KL 0,7392). Memoria GPU medida: 540.672 KB. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 540 MB segun la medicion de TPN (para la cuantizacion GGUF incluida); otras cuantizaciones no documentadas.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona en RTX 4090, A100 o H100 sin aprovechar su capacidad, por lo que no tiene sentido usarlas en exclusiva.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (GTX 1050 en adelante), iGPU recientes y CPU via llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (soporte GGUF), TGI con adaptadores, y endpoints compatibles segun el tag del repositorio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano, se espera latencia de milisegundos por token en GPU y decenas de tokens por segundo en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| tpn-koth-v4r-c-1205-v1-w1 | 134,5 M | no disponible | Fluid Knowledge 1,9; KL 0,061 vs base | no disponible | GGUF en HF |
| SmolLM2-135M-Instruct | 135 M | 8192 tokens | Base de referencia; sin datos de benchmark en esta ficha | Apache 2.0 (segun el modelo original) | safetensors y GGUF en HF |
| Qwen2.5-0.5B-Instruct | 494 M | 32 768 tokens | Superior en conocimiento general y codigo (segun benchmarks publicos del autor) | Apache 2.0 | safetensors y GGUF en HF |
| TinyLlama-1.1B-Chat | 1,1 B | 2048 tokens | Superior en conocimiento general, inferior en eficiencia | Apache 2.0 | safetensors y GGUF en HF |

La comparativa se basa en caracteristicas publicas de los modelos alternativos; no se dispone de ejecuciones directas en el mismo harness de TPN para todos ellos.

## Limitaciones y advertencias

- Rendimiento muy bajo en conocimiento general (Fluid Knowledge 1,9), lo que desaconseja su uso para tareas que requieran conocimiento factual.
- Alta probabilidad de alucinacion en preguntas abiertas, coherente con un modelo de 135M de parametros.
- Longitud de contexto no confirmada para esta variante; el modelo base soporta 8192 tokens, pero la cuantizacion podria afectar al comportamiento en contextos largos.
- Idiomas soportados no documentados; probablemente limitado al ingles, con calidad degradada en castellano.
- Licencia no disponible: no se puede asumir uso comercial sin verificar los terminos del modelo base y del repositorio.
- Modelo generado automaticamente por una competicion (TPN), sin documentacion detallada de entrenamiento ni garantias de mantenimiento.
- Sin soporte documentado de tool calling, agentes o modos de razonamiento extendido.
- Fecha de creacion futura (2026-12-04) en los metadatos de Hugging Face, lo que sugiere que los datos de la ficha deben tratarse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/artao/tpn-koth-v4r-c-1205-v1-w1
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Checkpoint de origen: https://huggingface.co/artao/c43-d8be-b
- Plataforma de evaluacion TPN Workbench: https://bench.trueperformancenetwork.com
- Modelos TPN Workbench en HF: https://huggingface.co/models?other=tpn-workbench
