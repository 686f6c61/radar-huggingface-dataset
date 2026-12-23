# mfurkanakinci/ARIF-Decision-1

## Resumen

ARIF Decision 1 es un modelo de clasificación de texto y respuesta a preguntas de opción múltiple en turco, desarrollado por mfurkanakinci y construido sobre el encoder bidireccional BILGEM-AI/Bilge-embedding-1B (1.269 millones de parámetros). Su particularidad es que responde varias preguntas sobre un mismo pasaje en una única pasada hacia delante: puntúa las opciones disponibles para cada pregunta y selecciona la de mayor puntuación. Soporta tres tipos de pregunta: opción múltiple (`choice`), binaria sí/no (`noul`) y ordinal (`score`, de 2 a 16 niveles).

La versión 1.0.1 añade confianza experimental (`confidence`) para los tres tipos de pregunta sin modificar los pesos, mediante temperaturas calibradas por tipo de pregunta y runtime. El modelo está orientado a tareas de decisión estructurada sobre texto turco (reseñas, textos legales, preguntas de comprensión) y no es un modelo generativo: solo puede elegir entre las opciones que recibe.

Su relevancia actual radica en su rendimiento en benchmarks turcos: supera a alternativas de tamaño similar en TurkReason (60,94 %), ARC-TR (41,50 %) y HakemBench (52,56 %), con especial ventaja en los subconjuntos legales (78,17 % y 69,16 % respectivamente).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder bidireccional de texto de 16 capas basado en Bilge-embedding-1B, con código personalizado (`arif_decision`) |
| Parametros totales | 1.269.201.045 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (OpenVINO) y FP32 (PyTorch); el resto de precisiones no están soportadas para la salida calibrada |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (licencia comunitaria Bilge) |
| Formato de pesos | safetensors (repo de 6,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de BILGEM-AI/Bilge-embedding-1B, un encoder bidireccional de 16 capas y 1.269 millones de parámetros, y añade una cabeza y lógica de decisión personalizada (`arif_decision`) que puntúa opciones por pregunta dentro de una misma pasada. Cada pregunta puede incluir instrucciones, opciones con descripciones cortas y un tipo (`choice`, `noul` o `score`); las preguntas binarias usan un orden fijo (`Hayır` seguido de `Evet`) y las ordinales aceptan de 2 a 16 niveles ordenados.

La calibración de probabilidades aplica softmax sobre las puntuaciones divididas por una temperatura positiva ajustada por separado para cada tipo de pregunta y runtime. Para el ajuste se usaron datos de preferencia Max19K en ambos runtimes; en el caso de opción múltiple en INT8 se combinaron 478 preguntas Max19K y 150 preguntas de gramática turca con el mismo peso por fuente. La selección de respuesta se realiza antes de la calibración, de modo que las mismas puntuaciones producen siempre la misma elección. No se dispone de información sobre el número de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Respuesta a preguntas de opción múltiple sobre un pasaje en turco, seleccionando la opción de mayor puntuación.
- Preguntas binarias sí/no con orden fijo de opciones (`Hayır`, `Evet`).
- Preguntas ordinales con escala de 2 a 16 niveles ordenados.
- Combinación de varios tipos de pregunta en una única petición y una única pasada hacia delante.
- Salida estructurada por pregunta: `answer`, `index`, `probabilities` y `confidence` (experimental).
- Calibración de confianza por tipo de pregunta y runtime, con indicador `calibrated` y estado `confidence_status`.
- Soporte de descripciones breves por opción.
- Capacidad de incluir opciones como "no indicado en el pasaje" para preguntas cuya respuesta no está en el texto.
- No es un modelo generativo: solo puede elegir entre las opciones recibidas.

## Casos de uso

- Análisis de reseñas de productos: dado un texto de reseña, el modelo identifica en una sola pasada la característica comentada (opción múltiple), si el reseñador reporta un problema (binaria) y su nivel de satisfacción en una escala predefinida (ordinal), como ilustra el ejemplo de la model card.
- Clasificación de documentos legales turcos: los subconjuntos legales de TurkReason (78,17 %) y HakemBench (69,16 %) muestran un rendimiento sólido para tareas de decisión sobre textos jurídicos, donde el modelo elige entre opciones predefinidas.
- Evaluación de comprensión lectora en educación: puntuación automática de preguntas de opción múltiple y verdadero/falso sobre un texto turco, con probabilidades calibradas para estimar la confianza de cada respuesta.
- Enrutamiento y triaje de tickets de soporte: preguntas binarias y ordinales sobre el texto del ticket para determinar categoría, urgencia y presencia de incidencias, con salida estructurada integrable en un pipeline.
- Moderación y etiquetado de contenido: clasificación de textos turcos en categorías predefinidas mediante preguntas `choice`, útil en pipelines de anotación a gran escala.
- Extracción de atributos estructurados: convertir texto libre en campos discretos (tipo de producto, presencia de defecto, valoración) en una sola llamada, reduciendo el coste frente a modelos generativos.
- Sistemas de decisión con umbral de confianza: el campo `confidence` experimental permite derivar a revisión humana las respuestas con baja confianza, siempre que se valide la calibración en la tarea concreta.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre tres tests turcos (los dos últimos subconjuntos legales también cuentan en las puntuaciones globales):

| Modelo | TurkReason | ARC-TR | HakemBench | TurkReason law | HakemBench law |
|---|---:|---:|---:|---:|---:|
| **ARIF Decision 1** | **60,94 %** | **41,50 %** | **52,56 %** | **78,17 %** | **69,16 %** |
| BTX24 Bilge 1B | 44,63 % | 30,32 % | 46,01 % | 71,07 % | 63,64 % |
| Karpo Decision 0,8B | 62,01 % | 41,67 % | 60,70 % | 67,77 % | 54,87 % |
| Kev 0,8B | 47,46 % | 41,93 % | 50,88 % | 54,82 % | 54,87 % |
| Laya-TR-Karar v2 | 26,57 % | 24,59 % | 45,89 % | 39,09 % | 44,16 % |

Notas de la comparativa publicadas por el autor: Kev se evaluó en turco sin traducción; Laya limita cada opción a 48 tokens; para BTX24 las respuestas binarias y ordinales se presentaron como opciones etiquetadas.

Datos de calibración: en la ejecución INT8 en CPU, la confianza media fue del 53,22 % en 1.171 preguntas de ARC-TR con una precisión del 41,76 %, y del 66,44 % en las 394 preguntas legales de TurkReason con una precisión del 78,43 %.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1.269 millones de parámetros, en FP32 los pesos ocupan aproximadamente 5,1 GB y en INT8 aproximadamente 1,3 GB, más el overhead de activaciones y del runtime.
- GPU recomendadas: no disponible; el autor documenta explícitamente dos runtimes: Rust con OpenVINO INT8 y PyTorch FP32 en modo evaluación con autocast desactivado.
- Cabe en GPU de consumo: no disponible de forma explícita, aunque el tamaño de pesos en INT8 es compatible con GPUs de consumo actuales.
- Opciones de despliegue: Rust con OpenVINO INT8 (repositorio arif-decision-engine), PyTorch FP32 con Transformers 4.57.1 y `trust_remote_code=True`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Fuera de las precisiones soportadas, `decide` devuelve la selección con `probabilities` y `confidence` a `null`, `calibrated=false` y `confidence_status="unavailable"`.

## Comparativa con modelos similares

| Modelo | Parámetros | TurkReason | ARC-TR | HakemBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ARIF Decision 1 | 1,269 B | 60,94 % | 41,50 % | 52,56 % | bilge-community-1.0 | Hugging Face |
| BTX24 Bilge 1B | no disponible | 44,63 % | 30,32 % | 46,01 % | no disponible | Hugging Face |
| Karpo Decision 0,8B | 0,8 B | 62,01 % | 41,67 % | 60,70 % | no disponible | Hugging Face |
| Kev 0,8B | 0,8 B | 47,46 % | 41,93 % | 50,88 % | no disponible | Hugging Face |
| Laya-TR-Karar v2 | no disponible | 26,57 % | 24,59 % | 45,89 % | no disponible | Hugging Face |

ARIF Decision 1 lidera en los subconjuntos legales (78,17 % en TurkReason law y 69,16 % en HakemBench law) y en ARC-TR, mientras que Karpo Decision 0,8B obtiene mejores puntuaciones globales en TurkReason y HakemBench. La longitud de contexto de los modelos comparados no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo puede seleccionar una opción que reciba; no genera texto libre ni responde preguntas abiertas. Si la respuesta no está entre las opciones, no puede producirla (el autor sugiere incluir una opción como "no indicado en el pasaje").
- La confianza es experimental: puede sobreestimar o subestimar según la tarea (en ARC-TR la confianza media fue 53,22 % con precisión 41,76 %; en TurkReason law, 66,44 % con precisión 78,43 %).
- La calibración solo está disponible en los runtimes y precisiones soportados (OpenVINO INT8 en Rust y PyTorch FP32 en modo evaluación sin autocast); en otras configuraciones las probabilidades y la confianza se devuelven como `null`.
- El modelo está entrenado y orientado exclusivamente al turco; no hay soporte multilingüe declarado.
- La licencia bilge-community-1.0 es una licencia comunitaria con condiciones propias (enlace en la model card); deben revisarse sus restricciones antes de un uso comercial.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí existe riesgo de selección incorrecta cuando ninguna opción es correcta o cuando el pasaje no contiene la información necesaria.
- No se dispone de información sobre sesgos, longitud de contexto máxima ni datos de entrenamiento.
- El modelo requiere `trust_remote_code=True` por el uso de código personalizado (`arif_decision`), lo que implica ejecutar código del repositorio.
- La versión 1.0.0 sigue disponible; la 1.0.1 no modifica los pesos, solo añade la confianza experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mfurkanakinci/ARIF-Decision-1
- Versión anterior (v1.0.0): https://huggingface.co/mfurkanakinci/ARIF-Decision-1/tree/v1.0.0
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Repositorio del motor de decisión (Rust + OpenVINO INT8): https://github.com/mfurkanakinci/arif-decision-engine
- Ejemplo de línea de comandos v1.0.1: https://github.com/mfurkanakinci/arif-decision-engine/tree/v1.0.1#command-line
- Licencia Bilge: https://bilge.gov.tr/license
- Dataset de gramática turca: https://huggingface.co/datasets/turkish-db/turkish-grammar-mmlu
- BTX24 Bilge 1B: https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-Decision-MLP-INT4-G32
- Karpo Decision 0.8B: https://huggingface.co/MachinePulseAI/karpo-decision-0.8B
- Kev 0.8B: https://huggingface.co/jaredpalmer/kev-0.8b
- Laya-TR-Karar v2: https://huggingface.co/hayriyigit/laya-tr-karar
