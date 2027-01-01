# inclusionAI/MergeBench-VL

## Resumen

MergeBench-VL es un banco de pruebas (benchmark) y, a la vez, un repositorio de artefactos para evaluar técnicas de *model merging* multimodal. Lo publica inclusionAI y libera 12 checkpoints expertos especializados por dominio, obtenidos mediante ajuste supervisado (SFT) a partir de dos modelos fundacionales multimodales: Qwen3.5-9B y Gemma-4-12B-IT. Los dominios cubiertos son seis: Grounding, Chart, VQA, OCR, GUI y Embodied.

El objetivo es medir cuánto se degrada o se preserva la capacidad especializada cuando se fusionan varios expertos en un único modelo multimodal. Para ello se publican los checkpoints expertos, los datos de calibración específicos de cada familia (1.024 muestras base-falla/experto-acierta por dominio, 3.000 muestras aleatorias de entrenamiento y 256 continuaciones greedy) y los resultados de evaluación sobre 25 benchmarks (18 de dominio y 7 generales).

Es relevante ahora porque el *model merging* de modelos multimodales está menos estudiado que el de modelos de lenguaje puro, y este paquete ofrece la infraestructura experimental completa: pesos, datos de calibración y métricas reproducibles, bajo licencia Apache 2.0 y con un repositorio de 321 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (checkpoints multimodales derivados de Qwen3.5-9B y Gemma-4-12B-IT; incluyen codificador de visión, proyector visión-lenguaje y modelo de lenguaje) |
| Parametros totales | No disponible (tamaños nominales de las familias base: 9B y 12B) |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

MergeBench-VL no es un modelo único, sino un conjunto de 12 checkpoints expertos: uno por cada combinación de familia base (Qwen3.5-9B, Gemma-4-12B-IT) y dominio (grounding, chart, vqa, ocr, gui, embodied). Todos los expertos se entrenaron mediante SFT específico de dominio actualizando únicamente los pesos del modelo de lenguaje y manteniendo congelados el codificador de visión y el proyector visión-lenguaje. Cada experto es un modelo independiente y se puede descargar y cargar por separado (el experto Grounding de Qwen3.5-9B ocupa unos 18,84 GB).

Los datos de entrenamiento son por dominio: RefCOCO/RefCOCO+/RefCOCOg/GRefCOCO/Visual Genome/Flickr30k para grounding; ChartQA-CoT v3, DVQA, OpenCQA y ChartX QA para chart; GQA, VQA v2, OK-VQA, VizWiz y ejemplos de un turno de CogVLM y LLaVA-Instruct para VQA; DocVQA, InfographicVQA, OCRVQA, TextVQA, TextCaps, ST-VQA, SynthDog-en, LLaVAR, DeepForm, Kleister Charity y TabFact para OCR; GUI-SD y 10.000 ejemplos de DeskForge para GUI; e imágenes estáticas de VSI-590K, QA multivista de MindCube y QA de 20 fotogramas de LLaVA-3D para embodied.

Como innovación técnica, el experto Chart de Gemma-4-12B-IT recibió además un post-entrenamiento de refuerzo con GRPO anclado en KL (hasta 8.192 tokens de finalización, actualizando solo los pesos del modelo de lenguaje), tras filtrar las respuestas de SFT a menos de 2.000 tokens para eliminar trazas de razonamiento repetitivas y mitigar bucles de razonamiento y truncamientos. Para el *merging* se proporcionan datos de calibración por familia: 1.024 muestras (base incorrecta, experto correcta), 3.000 muestras aleatorias de entrenamiento y 256 continuaciones greedy, más un archivo de imágenes con 34.269 imágenes únicas.

## Capacidades

- Evaluación de técnicas de *model merging* multimodal mediante checkpoints expertos y datos de calibración reproducibles.
- Especialización por dominio en seis tareas: grounding (localización de objetos referida por texto), chart (comprensión de gráficos), VQA (pregunta-respuesta visual), OCR (lectura de texto en imagen y documentos), GUI (comprensión de interfaces) y embodied (razonamiento sobre entornos y vistas múltiples).
- Evaluación en 25 benchmarks: 18 de dominio y 7 generales, con CSV por familia base.
- Los checkpoints expertos son modelos multimodales independientes, heredando las capacidades generales de sus respectivas familias base; los detalles concretos de tool calling, agentes o modo de pensar no están documentados en la información disponible.
- Multilingüismo: no disponible (la model card no lista idiomas).

## Casos de uso

- Reproducción de experimentos de *merging*: usar los 12 checkpoints expertos y los datos de calibración por dominio para probar métodos como task arithmetic, TIES, DARE o fusiones basadas en regresión y medir la retención de capacidad.
- Selección de expertos para un pipeline multimodal: descargar solo el experto del dominio relevante (por ejemplo, OCR o chart) y usar los CSV de resultados para decidir qué familia base y qué experto dan mejor rendimiento.
- Investigación en olvido catastrófico multimodal: comparar el rendimiento en los 18 benchmarks de dominio antes y después de fusionar expertos y cuantificar el compromiso entre especialización y capacidad general.
- Desarrollo de benchmarks derivados: reutilizar los JSONL de calibración (1k, 3k y 256 continuaciones) y el archivo de 34.269 imágenes como conjunto de referencia para nuevas métricas de fusión.
- Análisis de dominios difíciles: el dominio GUI muestra puntuaciones muy bajas (por ejemplo, 4,96→10,65 en Gemma-4-12B-IT), y sirve como caso de estudio de baja señal para calibrar metodologías de fusión.
- Reentrenamiento y ablaciones: partir de los pesos expertos para estudiar qué ocurre al ajustar de nuevo o congelar capas frente a la fusión sin entrenamiento adicional.

## Benchmarks y rendimiento

Rendimiento en dominio por cada experto (Base → Experto y variación en puntos porcentuales):

| Dominio | Qwen3.5-9B | Gemma-4-12B-IT |
|---|---:|---:|
| Grounding | 78,59 → 91,08 (+12,49) | 71,49 → 90,33 (+18,84) |
| Chart | 74,68 → 78,84 (+4,16) | 71,15 → 72,37 (+1,22) |
| VQA | 72,86 → 79,82 (+6,96) | 68,33 → 71,82 (+3,49) |
| OCR | 75,14 → 91,60 (+16,46) | 52,47 → 76,12 (+23,65) |
| GUI | 51,69 → 55,85 (+4,16) | 4,96 → 10,65 (+5,69) |
| Embodied | 42,28 → 67,74 (+25,46) | 43,10 → 57,58 (+14,48) |
| Media (18 benchmarks) | 69,22 → 81,48 (+12,26) | 55,10 → 68,81 (+13,71) |

Los resultados cruzados entre dominios y los CSV por benchmark están en el repositorio (`results/README.md`, `results/Qwen3.5-9B.csv`, `results/Gemma-4-12B-IT.csv`). No se han publicado resultados de benchmarks en la información disponible para fusiones de expertos concretas ni para capacidades generales desglosadas por métrica más allá de los agregados anteriores.

## Requisitos de hardware

- Tamaño del repositorio completo: 321 GB; cada experto se descarga por separado (por ejemplo, el experto Grounding de Qwen3.5-9B ocupa ~18,84 GB). Los datos de calibración más el archivo de imágenes suman ~7,30 GB.
- VRAM estimada para inferencia de un experto: no disponible en la model card; por tamaño de pesos, un experto de la familia 9B ronda los 18-19 GB en precisión de 16 bits y unos 5-6 GB en cuantización de 4 bits (estimación orientativa, no publicada).
- GPU recomendadas: no disponible. Por tamaño, un H100 o A100 de 40/80 GB permite cargar un experto en 16 bits con holgura; en consumer, una RTX 4090 de 24 GB puede alojar en 16 bits un experto de ~9B y con más holgura en cuantización de 4 bits.
- Opciones de despliegue: no se documentan en la model card; los pesos están en safetensors, formato cargable por frameworks habituales. Las herramientas de descarga indicadas son la CLI de Hugging Face (`hf download`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MergeBench-VL (este) | 9B y 12B (dos familias, 12 expertos) | No disponible | Benchmark y checkpoints para *model merging* multimodal | Apache 2.0 | Hugging Face, 321 GB totales |
| Qwen3.5-9B | 9B | No disponible | Modelo fundacional multimodal | No disponible en la información | No disponible en la información |
| Gemma-4-12B-IT | 12B | No disponible | Modelo fundacional multimodal instruido | No disponible en la información | No disponible en la información |

No se dispone en la información proporcionada de otros benchmarks de *merging* multimodal comparables.

## Limitaciones y advertencias

- La model card no documenta sesgos; al haber SFT específico por dominio sobre conjuntos como RefCOCO, DocVQA o GUI-SD, es esperable sesgo hacia las distribuciones y anotaciones de esos conjuntos.
- Riesgo de alucinación: los expertos están ajustados con SFT supervisado, sin RLHF documentado salvo el GRPO del experto Chart de Gemma-4-12B-IT; no hay datos de tasas de alucinación.
- El dominio GUI presenta puntuaciones bajas, especialmente en Gemma-4-12B-IT (4,96 en base y 10,65 en experto), por lo que su uso productivo en ese dominio no está respaldado por los resultados.
- La información sobre contexto, cuantización y soporte multilingüe no está publicada; no debe asumirse ninguno de esos parámetros.
- Los checkpoints expertos se entrenaron con el codificador de visión y el proyector congelados; cualquier cambio en esas partes respecto al modelo base no está cubierto por los experimentos del benchmark.
- Las licencias de los modelos base (Qwen3.5-9B y Gemma-4-12B-IT) no están indicadas en la información disponible; conviene verificarlas antes de uso comercial, aunque el repositorio se publica como Apache 2.0.
- El repositorio completo es muy grande (321 GB); descargar solo el experto necesario mediante patrones `--include`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/inclusionAI/MergeBench-VL
- Checkpoints expertos: https://huggingface.co/inclusionAI/MergeBench-VL/tree/main/experts
- Comparativa de resultados: https://huggingface.co/inclusionAI/MergeBench-VL/blob/main/results/README.md
- Datos de calibración e instrucciones: https://huggingface.co/inclusionAI/MergeBench-VL/blob/main/validation_dataset/README.md
- Índice del repositorio (`meta.yaml`): https://huggingface.co/inclusionAI/MergeBench-VL/blob/main/meta.yaml
- CSV Qwen3.5-9B: https://huggingface.co/inclusionAI/MergeBench-VL/blob/main/results/Qwen3.5-9B.csv
- CSV Gemma-4-12B-IT: https://huggingface.co/inclusionAI/MergeBench-VL/blob/main/results/Gemma-4-12B-IT.csv
- CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
