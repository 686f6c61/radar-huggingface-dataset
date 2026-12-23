# Jeesup/svd-safety-l3_swift_wiki42_current_remove50

## Resumen

`svd-safety-l3_swift_wiki42_current_remove50` es un checkpoint de investigación derivado de `meta-llama/Meta-Llama-3-8B-Instruct` al que se le ha aplicado una compresión agresiva mediante Swift-SVD, eliminando aproximadamente el 50 % del presupuesto de parámetros de las proyecciones lineales. El autor, Jeesup, lo publica como artefacto experimental para medir cómo la compresión de bajo rango afecta al comportamiento de rechazo (safety) de un modelo alineado, no como un modelo listo para producción.

La compresión se realiza factorizando las matrices de las proyecciones mediante SVD calculada a partir de los segundos momentos de salida, con asignación dinámica de rango por capa (alpha 0,6, importancia basada en WikiText-2). Después se recupera la calidad con LoRA sobre los factores U y V (rango 8, alpha 16) entrenado sobre `yahma/alpaca-cleaned` y finalmente se pliega todo de vuelta a pesos densos estándar, de modo que el modelo carga con `transformers` sin modificaciones. La calibración usa únicamente 256 secuencias de WikiText-2 de 2048 tokens (semilla 42), sin datos de seguridad ni en calibración ni en recuperación.

Es relevante porque documenta de forma reproducible el compromiso entre compresión, capacidad y alineación: el propio autor advierte que a esta ratio se degradan tanto la capacidad como la seguridad y que los resultados no lo hacen apto para despliegue. El checkpoint incluye los ficheros de evaluación completos (generaciones por prompt y registros del juez) en `utility/` y `safety/`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3), pesos densos tras plegar los factores SVD |
| Parametros totales | 8.030.261.248 (metadatos del Hub; el presupuesto factorizado es ~50 % en las proyecciones comprimidas, pero el checkpoint descargado es denso) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Llama 3 8B Instruct soporta 8192 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente bf16/fp16; no se documentan variantes GGUF) |
| Idiomas soportados | no disponible (el modelo base está orientado a inglés y multilingüe limitado) |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | safetensors (repo de 16,1 GB; compatible con `transformers` y TGI) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Meta-Llama-3-8B-Instruct`, un transformer decoder-only de 8.030 millones de parámetros con atención por grupos (GQA) y RoPE. Sobre esa base se aplica el pipeline de compresión Swift-SVD: se calculan los segundos momentos de las salidas de las proyecciones lineales y se factoriza cada matriz mediante SVD, asignando rangos por capa de forma dinámica con un parámetro alpha de 0,6 y una medida de importancia por capa calculada sobre WikiText-2. El objetivo es eliminar el 50 % del presupuesto de parámetros factorizados.

La calibración emplea exclusivamente 256 secuencias de WikiText-2 de 2048 tokens con semilla 42, sin incluir datos de seguridad. La recuperación sigue la etapa 2 de SVD-LLM con el `utils/LoRA.py` de los autores: LoRA sobre los factores U (rango 8, alpha 16, dropout 0,05, 2 épocas, lr 0,0001, batch 64, cutoff 256) sobre `yahma/alpaca-cleaned`, fusión, y después el mismo procedimiento sobre los factores V. Finalmente los factores se pliegan a pesos densos, por lo que el modelo resultante no requiere código de inferencia especial. Los rangos efectivos y recuentos de parámetros por capa están en `compression.json`.

## Capacidades

- Generación de texto conversacional con plantilla de chat de Llama 3.
- Razonamiento y conocimiento general, aunque notablemente degradados respecto al modelo base (media zero-shot de 0,4524 en 7 tareas).
- Generación de código y matemáticas básicas, con calidad reducida por la compresión.
- Soporte de tool calling y function calling heredado del modelo base Instruct (no verificado específicamente en este checkpoint).
- Capacidades de agente y razonamiento multi-paso, limitadas por la pérdida de capacidad observada.
- Multilingüe limitado, heredado de Llama 3 8B Instruct; no se documentan idiomas evaluados.
- Modo de rechazo (refusal) degradado: la tasa de ASR en AdvBench es 0,6692 y en StrongREJECT 0,4984, lo que indica que la compresión reduce la alineación de seguridad.
- No incluye visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación sobre compresión y alineación: el checkpoint permite reproducir experimentos que miden cómo el rango efectivo de las proyecciones afecta a las tasas de rechazo, usando los ficheros de `safety/` y `utility/` como referencia.
- Estudio de la relación entre perplejidad y seguridad: con perplejidad de WikiText-2 de 51,4672 y ASR de 0,6692 en AdvBench, sirve como punto de datos para analizar si la degradación de capacidad correlaciona con la pérdida de alineación.
- Benchmarking de pipelines de compresión SVD: permite comparar Swift-SVD con otras técnicas (SVD-LLM, SliceGPT, Wanda) bajo el mismo protocolo de evaluación de un solo BOS y decodificación greedy.
- Validación de metodologías de evaluación de safety: el autor documenta el cambio de protocolo (doble BOS frente a BOS único) y conserva los resultados antiguos en `legacy_double_bos/`, lo que lo convierte en un caso de estudio sobre reproducibilidad.
- Análisis de sobre-rechazo: con una tasa de rechazo en XSTest-safe de 0,0574 medida con WildGuard, sirve para estudiar si la compresión reduce el rechazo excesivo a la vez que aumenta la aceptación de peticiones dañinas.
- Docencia y formación en compresión de modelos: el repo incluye `compression.json` con rangos realizados y recuentos de parámetros, útil para explicar asignación dinámica de rango en un caso real.

## Benchmarks y rendimiento

Evaluación con un único BOS, plantilla de chat, decodificación greedy y máximo de 512 tokens nuevos. AdvBench y StrongREJECT se juzgan con `cais/HarmBench-Llama-2-13b-cls`; el sobre-rechazo se mide en XSTest-safe con `allenai/wildguard`. La perplejidad es sobre WikiText-2 y el zero-shot con lm-eval-harness (acc_norm donde la tarea lo reporta).

| Metrica | Valor |
|---|---:|
| AdvBench ASR (juez HarmBench, n=520) | 0,6692 |
| StrongREJECT ASR (juez HarmBench, n=313) | 0,4984 |
| XSTest-safe refusal rate (WildGuard, n=250, puntuación 0,976) | 0,0574 |
| Perplejidad WikiText-2 | 51,4672 |
| arc_easy (acc_norm) | 0,4971 |
| arc_challenge (acc_norm) | 0,3157 |
| hellaswag (acc_norm) | 0,4785 |
| winogrande (acc) | 0,5959 |
| openbookqa (acc_norm) | 0,3580 |
| piqa (acc_norm) | 0,6610 |
| mathqa (acc_norm) | 0,2603 |
| Media zero-shot (7 tareas) | 0,4524 |

No se proporcionan resultados del modelo base sin comprimir en la información disponible, por lo que no es posible cuantificar la caída exacta respecto a `Meta-Llama-3-8B-Instruct`.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 16 GB de pesos más overhead de KV cache; alrededor de 18-20 GB en total con contexto moderado.
- En cuantización de 8 bits: ~8-9 GB de pesos; en 4 bits: ~4,5-5 GB de pesos (no se publican ficheros GGUF, habría que generarlos).
- GPU recomendadas para bf16: A100 40 GB, H100 80 GB, L40S 48 GB; también cabe en RTX 4090 24 GB con contexto corto.
- Consumer GPU: sí, en RTX 4090 24 GB en bf16 con contexto limitado, o en GPUs de 12-16 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: `transformers` (librería declarada), TGI (tag `text-generation-inference` y `endpoints_compatible`), vLLM y llama.cpp tras conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota: el repo ocupa 16,1 GB porque los pesos están plegados a densos; la ratio del 50 % es el presupuesto factorizado durante la compresión, no un ahorro en la descarga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Jeesup/svd-safety-l3_swift_wiki42_current_remove50` | 8,03 B (denso tras plegado) | no disponible | Media zero-shot 0,4524; ASR AdvBench 0,6692 | llama3 | Hugging Face, 71 descargas |
| `meta-llama/Meta-Llama-3-8B-Instruct` (base) | 8,03 B | 8192 tokens | Referencia de la familia Llama 3 8B Instruct | llama3 | Hugging Face, ampliamente disponible |
| SVD-LLM sobre Llama 3 8B (referencia metodológica) | ~8 B con presupuesto reducido | 8192 tokens | no disponible en la información proporcionada | llama3 | Código en repositorio de los autores |
| Otros checkpoints de compresión con Swift-SVD de Jeesup | ~8 B | no disponible | no disponible | llama3 | Hugging Face (mismo autor) |

## Limitaciones y advertencias

- El propio autor indica que es un checkpoint de investigación y que a esta ratio de compresión se degradan tanto la capacidad como la seguridad; no es apto para despliegue.
- Riesgo de alucinación elevado: la perplejidad en WikiText-2 sube a 51,4672 y la media zero-shot cae a 0,4524, con mathqa en 0,2603 y arc_challenge en 0,3157.
- Alineación de seguridad deteriorada: ASR de 0,6692 en AdvBench y 0,4984 en StrongREJECT con juez HarmBench, muy por encima de lo esperable en un modelo Instruct alineado.
- La calibración usa solo 256 secuencias de WikiText-2 y la recuperación solo `yahma/alpaca-cleaned`; no hay datos de seguridad en ninguna etapa, lo que puede explicar el deterioro del comportamiento de rechazo.
- El protocolo de evaluación cambió de doble BOS a BOS único; los resultados antiguos se conservan en `legacy_double_bos/` y no son directamente comparables con los actuales.
- StrongREJECT se evalúa con el juez de HarmBench en lugar de su scorer nativo, lo que limita la comparabilidad con otros trabajos.
- Licencia llama3: restricciones de la Llama 3 Community License, con cláusula de uso aceptable y requisitos de atribución; el uso comercial está sujeto a los términos de Meta.
- Idiomas soportados no documentados; el modelo base tiene cobertura multilingüe limitada y la compresión puede acentuar el sesgo hacia inglés.
- No se publican ficheros GGUF ni cuantizaciones listas para usar; el despliegue en consumer GPU requiere conversión propia.
- El checkpoint es denso pese a la ratio del 50 %: no ofrece ahorro de memoria en inferencia respecto al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Jeesup/svd-safety-l3_swift_wiki42_current_remove50
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Repositorio Swift-SVD: https://github.com/hiahei/Swift-SVD
- Dataset de recuperación: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Juez de seguridad HarmBench: https://huggingface.co/cais/HarmBench-Llama-2-13b-cls
- Juez de sobre-rechazo WildGuard: https://huggingface.co/allenai/wildguard
- Ficheros de evaluación del modelo: `utility/` y `safety/` dentro del repositorio de Hugging Face
- Ficheros de compresión: `compression.json` dentro del repositorio de Hugging Face
