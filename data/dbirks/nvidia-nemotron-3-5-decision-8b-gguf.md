# dbirks/NVIDIA-Nemotron-3.5-Decision-8B-GGUF

## Resumen

NVIDIA-Nemotron-3.5-Decision-8B-GGUF es una conversión comunitaria no oficial a formato GGUF del modelo nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16, publicada por el usuario dbirks para su uso con llama.cpp. No se trata de un modelo conversacional al uso: es un modelo de decisión (denominado system-one en la documentación) que recibe un estado y un conjunto de preguntas tipadas (elección entre opciones, preguntas sí/no o puntuaciones por niveles) y devuelve una probabilidad para cada opción, en lugar de generar texto libre.

El modelo base lo desarrolla NVIDIA bajo licencia OpenMDW 1.1 y deriva de Nemotron-Labs-Diffusion-8B, que a su vez procede de Ministral-3-8B-Instruct-2512 de Mistral AI. Cuenta con 8.489.553.920 parámetros y una atención bidireccional, lo que implica que el prompt completo debe caber en una única unidad de procesamiento (ubatch) del servidor de inferencia.

Su relevancia práctica reside en que permite integrar decisiones estructuradas y calibradas (clasificación de tickets, enrutado, puntuación de severidad) en pipelines locales mediante el endpoint POST /v1/systemone de llama.cpp, con cuantizaciones que van de 5,20 GB a 16,99 GB y una pérdida de precisión muy contenida en Q8_0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención bidireccional (derivada de Nemotron-Labs-Diffusion-8B; detalles internos no disponibles) |
| Parametros totales | 8.489.553.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de ejecución usa --ctx-size 16384 |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | en, multilingual |
| Licencia | openmdw-1.1 (OpenMDW License Agreement 1.1) |
| Formato de pesos | GGUF (generado con convert_hf_to_gguf.py y llama-quantize de llama.cpp) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base más allá de indicar que la atención es bidireccional y que el modelo deriva de Nemotron-Labs-Diffusion-8B, el cual traza su linaje hasta Ministral-3-8B-Instruct-2512 de Mistral AI. La atención bidireccional tiene una consecuencia operativa directa: todo el prompt debe procesarse en un solo ubatch, por lo que hay que ajustar --ubatch-size, --batch-size y --ctx-size conjuntamente para entradas largas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La conversión a GGUF se realizó con convert_hf_to_gguf.py --outtype bf16 desde la revisión 23d5cfcfa6df559b92b1d4be81c7d980055f829e del modelo base, y las cuantizaciones se generaron con llama-quantize usando los tipos de tensor por defecto y sin matriz de importancia (importance matrix). El endpoint de decisión (/v1/systemone) forma parte de llama.cpp.

## Capacidades

- Clasificación de texto mediante preguntas tipadas: elección entre opciones (choice), preguntas booleanas (noul, con probabilidad de "sí") y puntuaciones por niveles (score, con nivel esperado contado desde 0).
- Devuelve probabilidades calibradas por opción en lugar de texto generado, lo que permite aplicar umbrales de decisión.
- Procesamiento de un estado (state) y múltiples preguntas en una misma petición, con respuestas independientes por pregunta.
- Soporte multilingüe declarado (en, multilingual), aunque la evaluación publicada se realizó solo en inglés.
- Integración con llama.cpp mediante el endpoint POST /v1/systemone; no está pensado para chat completions.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Enrutado de tickets de soporte: el ejemplo de la model card muestra cómo clasificar un ticket entre equipos (billing, operations) con una pregunta de tipo choice, evaluar urgencia con una pregunta noul y estimar severidad con una pregunta score, todo en una sola llamada.
- Triage automatizado de incidencias: usar la probabilidad de urgencia como umbral para escalar a guardia humana, ajustando el umbral según la tasa de falsos positivos aceptable.
- Moderación de contenido con criterios múltiples: definir varias preguntas booleanas o de elección sobre el mismo texto y combinar las probabilidades resultantes.
- Puntuación de riesgo en pipelines de decisión: la pregunta de tipo score devuelve un nivel esperado, útil para priorizar colas de revisión o asignar recursos.
- Clasificación por lotes en local: al ejecutarse en llama.cpp sobre GPU de consumo o profesional, permite procesar decisiones sin depender de APIs externas.
- Evaluación de políticas de decisión: comparar el comportamiento de distintas cuantizaciones (Q8_0 frente a Q4_K_M) sobre el mismo conjunto de decisiones antes de fijar una versión en producción.
- Filtrado previo en sistemas RAG o de agentes: decidir si una consulta requiere recuperación, escalado o respuesta directa mediante preguntas tipadas.

## Benchmarks y rendimiento

La model card incluye una comparación de cuantizaciones frente a BF16 sobre el split test del dataset LocalLLaMA/typed-decisions (revisión fab1839a): 400 casos con cinco preguntas cada uno, 2.000 decisiones, zero-shot, ejecutado en llama.cpp b13326 (ROCm) sobre una Radeon AI PRO R9700 con una petición a la vez.

| Archivo | Precisión | Misma respuesta que BF16 | Respuestas cambiadas | Cambio medio de probabilidad | p99 | Máximo | Tiempo mediano por caso |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 | 68,10 % | referencia | – | – | – | – | 508 ms |
| Q8_0 | 68,10 % | 99,25 % | 15 | 0,006 | 0,033 | 0,096 | 511 ms |
| Q6_K | 67,90 % | 98,35 % | 33 | 0,012 | 0,070 | 0,135 | 964 ms |
| Q5_K_M | 68,00 % | 97,30 % | 54 | 0,020 | 0,118 | 0,181 | 628 ms |
| Q4_K_M | 67,35 % | 95,25 % | 95 | 0,037 | 0,190 | 0,646 | 622 ms |

| Archivo | KL frente a gold | Brier | ECE | KL frente a BF16 |
|---|---:|---:|---:|---:|
| BF16 | 0,672 | 0,203 | 0,127 | referencia |
| Q8_0 | 0,672 | 0,204 | 0,124 | 0,0003 |
| Q6_K | 0,671 | 0,203 | 0,127 | 0,0011 |
| Q5_K_M | 0,678 | 0,206 | 0,127 | 0,0033 |
| Q4_K_M | 0,667 | 0,202 | 0,129 | 0,0114 |

Observaciones del autor: la diferencia de precisión de cada cuantización frente a BF16 queda dentro del error de muestreo (intervalo bootstrap pareado al 95 % por caso; para Q4_K_M, de -1,65 a +0,15 puntos), por lo que las respuestas cambiadas y los desplazamientos de probabilidad reflejan mejor la pérdida de cuantización. Si se actúa sobre un umbral de probabilidad, se recomienda Q8_0. En ese hardware, Q8_0 igualó el tiempo de BF16 y Q6_K tardó casi el doble. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según el tamaño de archivo: BF16 16,99 GB; Q8_0 9,03 GB; Q6_K 6,97 GB; Q5_K_M 6,06 GB; Q4_K_M 5,20 GB, más el espacio de contexto y buffers de llama.cpp.
- GPU recomendadas: el autor probó con una Radeon AI PRO R9700 (ROCm). No se han publicado pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: Q4_K_M (5,20 GB) y Q5_K_M (6,06 GB) son compatibles con tarjetas de 8 GB o más; Q8_0 requiere al menos 10-12 GB de VRAM efectiva; BF16 requiere 24 GB o más.
- Opciones de despliegue: llama.cpp b13263 o posterior (primera build con soporte para este modelo), mediante llama-server y el endpoint /v1/systemone. No se documentan otras opciones de despliegue.
- Parámetros de ejecución de referencia: -ngl 999 --ctx-size 16384 --parallel 1 --batch-size 16384 --ubatch-size 16384; la atención bidireccional exige que el prompt completo quepa en un único ubatch.
- Latencia y throughput: 508 ms por caso en BF16 y 511 ms en Q8_0 (mediana, una petición a la vez, Radeon AI PRO R9700); Q6_K 964 ms, Q5_K_M 628 ms, Q4_K_M 622 ms. No se dispone de datos de throughput agregado.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. La comparativa se limita a las cuantizaciones del propio modelo y a su relación con el modelo base:

| Modelo | Parámetros | Contexto | Precisión (typed-decisions) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Decision-8B-BF16 (base) | 8.489.553.920 | no disponible | 68,10 % | openmdw-1.1 | Hugging Face (nvidia) |
| NVIDIA-Nemotron-3.5-Decision-8B-GGUF Q8_0 | 8.489.553.920 | no disponible | 68,10 % | openmdw-1.1 | Hugging Face (dbirks), GGUF |
| NVIDIA-Nemotron-3.5-Decision-8B-GGUF Q4_K_M | 8.489.553.920 | no disponible | 67,35 % | openmdw-1.1 | Hugging Face (dbirks), GGUF |

No se identifican en la información disponible modelos alternativos de decisión con los que comparar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Es un modelo de decisión, no un modelo de chat: debe usarse el endpoint POST /v1/systemone, no chat completions.
- La evaluación se realizó sobre un único dataset sintético en inglés con entradas cortas; el autor no lo envió al leaderboard del dataset y recomienda verificar la cuantización elegida con decisiones propias.
- La atención bidireccional obliga a que el prompt completo quepa en un único ubatch; entradas largas requieren aumentar --ubatch-size, --batch-size y --ctx-size a la vez.
- Las cuantizaciones pequeñas cambian más respuestas y desplazan más las probabilidades: en Q4_K_M una probabilidad se movió 0,646, relevante si se aplican umbrales.
- No se han publicado datos sobre sesgos, tasas de alucinación ni comportamiento fuera del inglés.
- La conversión es comunitaria y no está afiliada a NVIDIA; la licencia OpenMDW 1.1 y el archivo NOTICE provienen sin modificar del repositorio de origen, por lo que las condiciones de uso comercial deben consultarse en dichos archivos.
- No se ha publicado información sobre el contexto máximo soportado ni sobre el número de tokens de entrenamiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/dbirks/NVIDIA-Nemotron-3.5-Decision-8B-GGUF
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Modelo upstream Nemotron-Labs-Diffusion-8B: https://huggingface.co/nvidia/Nemotron-Labs-Diffusion-8B
- Modelo upstream Ministral-3-8B-Instruct-2512: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de evaluación: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Licencia OpenMDW 1.1: https://huggingface.co/dbirks/NVIDIA-Nemotron-3.5-Decision-8B-GGUF/blob/main/LICENSE
- Avisos upstream: https://huggingface.co/dbirks/NVIDIA-Nemotron-3.5-Decision-8B-GGUF/blob/main/NOTICE
