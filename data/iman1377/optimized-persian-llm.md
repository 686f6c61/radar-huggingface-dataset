# iman1377/Optimized-Persian-LLM

## Resumen

Optimized-Persian-LLM es un ajuste fino (finetune) del modelo base Iman-Pars-Turbo-2B, publicado por el usuario iman1377 en Hugging Face. Se distribuye como un modelo de generación de texto conversacional orientado a los idiomas persa (fa) e inglés (en), empaquetado con la librería transformers bajo la arquitectura gemma2 y con código personalizado (custom_code), lo que implica que requiere confiar en implementaciones no estándar para su carga.

El modelo se presenta bajo la etiqueta "42-Technique SOTA Engine", una denominación del propio autor que hace referencia a un conjunto de optimizaciones de inferencia (decodificación especulativa con radix, procesamiento por lotes y presumiblemente otras técnicas de aceleración). La model card destaca cifras de rendimiento medidas por el autor: 24,89 tok/s en modo single-stream en frío, 32,07 tok/s con decodificación especulativa, y throughputs por lotes que alcanzan 860,97 tok/s con 32 prompts, 2.050,06 tok/s con 128 prompts en una sola T4 y 3.853,05 tok/s con 256 prompts en dos T4.

El modelo es relevante para quienes necesitan inferencia en persa sobre hardware modesto (GPUs T4) y con licencia permisiva Apache 2.0. No obstante, la información pública es muy limitada: no se detallan el número exacto de parámetros, la composición del dataset de entrenamiento ni resultados de benchmarks de calidad (MMLU, HumanEval, etc.), por lo que la evaluación debe basarse en pruebas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma2 (transformer decoder-only, según tag de Hugging Face) |
| Parametros totales | no disponible (el nombre del modelo base sugiere ~2B, sin confirmación oficial) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | persa (fa), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 5,0 GB; presumiblemente safetensors, sin confirmación) |

## Arquitectura y entrenamiento

El modelo se etiqueta como `gemma2` en Hugging Face y declara `custom_code`, lo que indica que la implementación de la arquitectura requiere código propio del autor y no puede cargarse únicamente con las clases estándar de transformers. El modelo base declarado es `iman1377/Iman-Pars-Turbo-2B`, un modelo del mismo autor cuyo nombre sugiere un tamaño en torno a 2.000 millones de parámetros, dato no confirmado en la información disponible. El repositorio ocupa 5,0 GB, coherente con un modelo de ese orden de magnitud en precisión de 16 bits, aunque no se especifica el formato exacto de los pesos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones de arquitectura más allá de las optimizaciones de inferencia declaradas. La model card menciona un "Fused Radix Speculative Burst" (decodificación especulativa con árbol radix fusionado) como técnica de aceleración, pero no detalla su implementación, el modelo borrador utilizado ni la tasa de aceptación de tokens.

## Capacidades

- Generación de texto conversacional en persa e inglés.
- Decodificación especulativa acelerada ("Fused Radix Speculative Burst"), con un incremento declarado de 24,89 a 32,07 tok/s en single-stream.
- Procesamiento por lotes de alto throughput: hasta 3.853,05 tok/s con 256 prompts en dos T4.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a persa e inglés según los tags del modelo.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Atención al cliente en persa: el modelo puede gestionar conversaciones multi-turno en persa como base para un chatbot de soporte; su licencia Apache 2.0 permite integrarlo en productos comerciales sin restricciones de uso.
- Despliegue en hardware económico: con throughput declarado de 2.050,06 tok/s por lotes de 128 prompts en una sola T4, es adecuado para servicios de generación de texto en infraestructura de bajo coste en cloud (instancias T4).
- Procesamiento por lotes offline: la cifra de 3.853,05 tok/s con 256 prompts en dos T4 lo hace apto para tareas de generación masiva (resúmenes, clasificación generativa, aumentación de datos en persa) donde la latencia por petición no es crítica.
- Prototipado de asistentes bilingües persa-inglés: útil para experimentar con interfaces conversacionales que alternen ambos idiomas, dado el soporte declarado de los dos idiomas.
- Investigación sobre optimización de inferencia: el modelo sirve como banco de pruebas para reproducir y comparar las técnicas de decodificación especulativa y batching declaradas por el autor.
- Generación de contenido en persa para medios o marketing: con la cautela de revisión humana por el riesgo de alucinación inherente a modelos de este tamaño.

## Benchmarks y rendimiento

La model card solo publica métricas de velocidad de inferencia, no de calidad. Se recogen a continuación tal como las declara el autor:

| Metrica | Valor declarado |
|---|---|
| Single-stream en frío | 24,89 tok/s |
| Single-stream con decodificación especulativa (Fused Radix) | 32,07 tok/s |
| Throughput con lote de 32 prompts | 860,97 tok/s |
| Throughput con lote de 128 prompts (1x T4) | 2.050,06 tok/s |
| Throughput con lote de 128 prompts (2x T4) | 2.871,99 tok/s |
| Throughput con lote de 256 prompts (2x T4) | 3.853,05 tok/s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el repo de 5,0 GB sugiere que en fp16 requeriría del orden de 5-6 GB solo para pesos, más memoria para KV cache y activaciones.
- GPU validadas por el autor: NVIDIA T4 (una y dos unidades) para las cifras de throughput por lotes.
- Cabe en GPU de consumo: probablemente sí en tarjetas con 8-16 GB (RTX 3060, 4060 Ti, 4070, 4080) si el tamaño real es ~2B y se usa fp16 o cuantización, aunque no hay confirmación oficial.
- Opciones de despliegue: transformers (librería declarada); el uso de `custom_code` puede complicar la integración con vLLM, TGI o llama.cpp, que no están confirmados como soportados.
- Latencia y throughput: ver tabla de benchmarks; 24,89 tok/s single-stream en T4 y hasta 3.853,05 tok/s por lotes en 2x T4 según el autor.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad del modelo que permitan una comparación rigurosa. Como referencia estructural, se indican alternativas de tamaño y propósito similares, con la advertencia de que la comparación de rendimiento no puede establecerse con la información disponible:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Optimized-Persian-LLM (este) | ~2B (no confirmado) | no disponible | fa, en | Apache 2.0 | Optimizado para velocidad en T4; sin benchmarks de calidad publicados |
| Gemma 2 2B (Google) | 2B | 8K | multilingüe | Gemma Terms | Arquitectura de referencia; requiere aceptar términos de uso |
| Qwen2.5 1.5B / 3B (Alibaba) | 1,5B / 3B | 32K | multilingüe | Apache 2.0 | Buen soporte multilingüe y de código; benchmarks públicos |
| Llama 3.2 1B / 3B (Meta) | 1B / 3B | 128K | multilingüe | Llama Community License | Contexto largo; licencia con restricciones para grandes empresas |

## Limitaciones y advertencias

- No se han publicado benchmarks de calidad (razonamiento, código, matemáticas); las cifras de la model card son exclusivamente de velocidad.
- El uso de `custom_code` implica ejecutar código del autor al cargar el modelo; conviene auditar el repositorio antes de usarlo en producción.
- Riesgo de alucinación inherente a un modelo de ~2B parámetros, especialmente en tareas de conocimiento factual.
- Idiomas limitados a persa e inglés; el rendimiento en otros idiomas no está documentado.
- Longitud de contexto no documentada; no se recomienda asumir ventanas largas sin verificación empírica.
- Las cifras de throughput son declaraciones del autor sin metodología detallada (tamaño de prompts, longitud de salida, versión de hardware); deben tratarse como orientativas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y posibles dependencias de código personalizado deben revisarse por separado.
- Fecha de creación del repositorio (2026-11-28) y del modelo base no verificables de forma independiente; la trazabilidad del entrenamiento es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/iman1377/Optimized-Persian-LLM
- Modelo base: https://huggingface.co/iman1377/Iman-Pars-Turbo-2B
- Paper, blog, repositorio o demo adicionales: no disponible en la información proporcionada.
