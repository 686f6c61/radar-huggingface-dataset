# antdigital-ai/LingDT-Decision-Extract-4B-INT4

## Resumen

LingDT-Decision-Extract-4B-INT4 es la version cuantizada a INT4 de LingDT-Decision-Extract-4B, un modelo compacto de 4B desarrollado por Ant Digital Technologies sobre el backbone Qwen3.5-4B. El modelo unifica en una sola red cuatro capacidades nativas: extraccion de informacion (Information Extract), seleccion de opcion unica (Choice), juicio booleano (Noul) y puntuacion de candidatos (Score).

La caracteristica diferencial es que no genera respuestas de forma autorregresiva: realiza la extraccion y la toma de decisiones estructuradas mediante prediccion directa (non-autoregressive), devolviendo nombres de campo, spans de texto y offsets de caracteres directamente desde el texto fuente. Esto lo orienta a tareas de enrutamiento de agentes, extraccion de informacion en documentos y clasificacion estructurada, donde la latencia y la determinacion del esquema importan mas que la generacion libre.

Esta variante INT4 reduce el peso del modelo base (2.451.024.896 parametros completos segun los metadatos del Hub) a un repositorio de 3,3 GB, lo que facilita su despliegue en GPU de consumo. La model card indica que los benchmarks y notas de despliegue describen el modelo original, no esta cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Densa no autorregresiva (non-autoregressive), cabecera de decision estructurada; backbone qwen3_5_text |
| Parametros totales | 2.451.024.896 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 (esta variante); el modelo base dispone de version no cuantizada |
| Idiomas soportados | Ingles y chino (etiquetas language: en, zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre el backbone Qwen3.5-4B y sustituye el esquema generativo por un proceso de prediccion estructurada directa. Segun la model card, incorpora un esquema de aprendizaje uniforme y multi-granularidad y un post-entrenamiento especifico para decision estructurada denominado SDPT (Structured Decision Post-Training). La model card remite al informe tecnico (arXiv:2612.26357) para los detalles de arquitectura y de entrenamiento.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Esta variante concreta es una cuantizacion INT4 del modelo base antdigital-ai/LingDT-Decision-Extract-4B; la model card advierte que los benchmarks descritos corresponden al modelo original.

## Capacidades

- Extraccion de informacion nativa a partir de definiciones de campo en lenguaje natural: devuelve nombres de campo, spans de texto y offsets de caracteres.
- Seleccion de opcion unica (Choice) sobre un conjunto de candidatos.
- Juicio booleano (Noul) sobre afirmaciones o condiciones.
- Puntuacion de candidatos (Score).
- Prediccion estructurada no autorregresiva, en lugar de generacion de respuestas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada; el tag agent-routing indica uso para enrutamiento de agentes.
- Capacidades multilingues: limitadas a ingles y chino segun las etiquetas del modelo.
- Capacidades especiales (modo de razonamiento, vision, audio): no disponible.

## Casos de uso

- Extraccion de campos de documentos financieros: usando definiciones de campo en lenguaje natural, el modelo identifica importes, fechas y contrapartes y devuelve spans y offsets, lo que facilita el mapeo directo a un esquema. En la model card se reporta un F1 de 85,50 en FinSlot.
- Procesamiento de dialogos de atencion al cliente: la extraccion de slots sobre conversaciones orientadas a tarea se beneficia de la prediccion directa. La model card reporta 84,60 de F1 en RiSAWOZ.
- Extraccion sobre texto con ruido de reconocimiento de voz: el modelo obtiene 81,23 de F1 en CATSLU-ASR, util para transcripciones ASR.
- Enrutamiento de agentes (agent-routing): la capacidad Choice permite seleccionar una herramienta o agente entre candidatos mediante seleccion de opcion unica, con un 80,94% de accuracy macro en 15 benchmarks reportados.
- Filtrado y validacion booleana: mediante Noul el modelo puede comprobar si una condicion se cumple en el texto (por ejemplo, si un documento contiene un requisito o una clausula), reduciendo el esquema a una respuesta si/no.
- Puntuacion de candidatos para re-ranking: mediante Score, el modelo puntua alternativas generadas por otro sistema, integrable en pipelines de seleccion.
- Despliegue en entornos con recursos limitados: la version INT4 (3,3 GB de repositorio) permite inferencia sobre GPU de consumo, adecuada para procesamiento por lotes de extraccion.

## Benchmarks y rendimiento

La model card presenta los siguientes resultados, correspondientes al modelo original (no a esta cuantizacion INT4):

| Capacidad | Evaluacion | Metrica | Puntuacion |
|---|---|---|---|
| Information Extract | 10 benchmarks | Macro F1 | 77,39% |
| Information Extract | 10 benchmarks | Micro F1 | 74,76% |
| Single-choice | 15 benchmarks | Macro accuracy | 80,94% |

Datos destacados de la model card:

| Benchmark | Metrica | Resultado |
|---|---|---|
| FinSlot | F1 | 85,50 |
| RiSAWOZ | F1 | 84,60 |
| CATSLU-ASR | F1 | 81,23 |

Segun la model card, el modelo base lidera en Macro F1 y Micro F1 frente a nueve modelos evaluados, con una mejora de 31,29 puntos de Macro F1 sobre Qwen-4B, 12,32 puntos sobre Qwen-27B y 30,68 puntos sobre ScaleDown Extract, todos como baselines generativos. La evaluacion cubre extraccion en ingles y chino, informacion financiera, argumentos de eventos, dialogos orientados a tarea y ruido ASR. No se dispone de resultados de benchmarks para la version INT4.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos INT4 y un repositorio de 3,3 GB, el modelo puede cargarse en GPUs con alrededor de 4-6 GB de VRAM, mas el margen para activaciones y KV cache (dependiente de la longitud de contexto, no disponible).
- GPU recomendadas: no disponible en la informacion proporcionada; la model card menciona soporte mediante plugin de vLLM/SGLang (ver USAGE.md).
- Encaje en GPU de consumo: por tamano de pesos, es compatible con GPUs de consumo de gama media y alta; no hay recomendaciones explicitas en la informacion disponible.
- Opciones de despliegue: Transformers (ejemplo en USAGE.md) y plugins de vLLM/SGLang segun la model card.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

La model card compara el modelo base con Qwen-4B, Qwen-27B y ScaleDown Extract como baselines generativos en extraccion de informacion, reportando ventajas de 31,29, 12,32 y 30,68 puntos de Macro F1 respectivamente. No se dispone de comparativas para la variante INT4.

| Modelo | Parametros | Contexto | IE Macro F1 (model card) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LingDT-Decision-Extract-4B | 2,451 M (denso) | No disponible | 77,39% | Apache-2.0 | Hugging Face |
| Qwen-4B (baseline generativo) | No disponible | No disponible | 77,39 - 31,29 = 46,10 (derivado) | No disponible | No disponible |
| Qwen-27B (baseline generativo) | No disponible | No disponible | 77,39 - 12,32 = 65,07 (derivado) | No disponible | No disponible |
| ScaleDown Extract | No disponible | No disponible | 77,39 - 30,68 = 46,71 (derivado) | No disponible | No disponible |

Los valores derivados se obtienen restando las diferencias citadas en la model card y no aparecen como cifras publicadas directamente.

## Limitaciones y advertencias

- Los benchmarks y notas de despliegue de la model card describen el modelo original; el rendimiento de esta version INT4 puede diferir.
- Idiomas: solo ingles y chino segun las etiquetas; no hay soporte declarado para castellano ni otros idiomas.
- Longitud de contexto: no disponible; no se puede garantizar el comportamiento en entradas largas.
- Riesgo de alucinacion en extraccion: no se reportan tasas; la predccion directa reduce generacion libre, pero no hay datos de error sobre spans u offsets.
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada.
- Licencia Apache-2.0: permite uso comercial con atribucion, pero conviene verificar restricciones de dependencias del backbone Qwen3.5-4B.
- Uso en produccion: el modelo esta orientado a tareas estructuradas; no debe esperarse generacion de texto libre ni razonamiento conversacional.
- Soporte de tool calling y agentes multi-paso: no confirmado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/antdigital-ai/LingDT-Decision-Extract-4B-INT4
- Modelo base: https://huggingface.co/antdigital-ai/LingDT-Decision-Extract-4B
- Backbone Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.26357
- USAGE.md (Transformers y plugins vLLM/SGLang): referenciado en la model card como https://huggingface.co/antdigital-ai/LingDT-Decision-Extract-4B-INT4/blob/main/USAGE.md
