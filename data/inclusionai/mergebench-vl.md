# inclusionAI/MergeBench-VL

## Resumen

MergeBench-VL es un benchmark y una colección de checkpoints publicada por inclusionAI para evaluar el merging de modelos multimodales entre distintas capacidades. El repositorio libera 12 expertos específicos de tarea, obtenidos mediante ajuste supervisado (SFT) a partir de dos modelos fundacionales multimodales: Qwen3.5-9B y Gemma-4-12B-IT.

Los expertos cubren seis dominios: Grounding, Chart, VQA, OCR, GUI y Embodied. Cada experto es un modelo independiente que puede descargarse y cargarse por separado, y el repositorio incluye además datos de calibración (subconjuntos de 1k y 3k muestras por dominio, respuestas de expertos Qwen y un archivo de imágenes compartido) pensados para experimentos de model merging.

Su relevancia actual radica en que proporciona una base reproducible y comparativa para investigar la fusión de pesos entre especialistas multimodales, con resultados medidos sobre 25 benchmarks (18 de dominio y 7 generales) y con incrementos documentados frente a los modelos base. El tamaño total del repositorio es de 282,6 GB, y cada experto Qwen3.5-9B ocupa aproximadamente 18,84 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoints multimodales derivados de Qwen3.5-9B y Gemma-4-12B-IT; el ajuste actualiza pesos del modelo de lenguaje y congela el codificador visual y el proyector visión-lenguaje) |
| Parametros totales | no disponible (nombres de familia: Qwen3.5-9B y Gemma-4-12B-IT; el tamaño exacto no se detalla) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

MergeBench-VL no es un único modelo, sino un conjunto de 12 checkpoints expertos (2 familias × 6 dominios) obtenidos por SFT sobre modelos multimodales fundacionales. Durante el ajuste se actualizan únicamente los pesos del modelo de lenguaje, manteniendo congelados el codificador visual y el proyector visión-lenguaje. No se documenta en la información disponible el número de tokens de entrenamiento ni el uso de RLHF o DPO.

Los datos de entrenamiento varían por dominio: Grounding (RefCOCO, RefCOCO+, RefCOCOg, GRefCOCO, Visual Genome, Flickr30k), Chart (NVIDIA ChartQA-CoT v3, DVQA, OpenCQA, split de validación QA de ChartX), VQA (GQA, VQA v2, OK-VQA, VizWiz y ejemplos de un turno de CogVLM y LLaVA-Instruct), OCR (DocVQA, InfographicVQA, OCRVQA, TextVQA, TextCaps, ST-VQA, SynthDog-en, LLaVAR, DeepForm, Kleister Charity, TabFact), GUI (GUI-SD y 10.000 ejemplos de DeskForge con un clic por episodio) y Embodied (imágenes estáticas de VSI-590K, QA multivista de MindCube y QA de 20 fotogramas de LLaVA-3D). Los hiperparámetros de SFT incluyen, para los expertos de Grounding, una tasa de aprendizaje de 1e-6, 1 época y 10.000 tokens máximos en ambas familias; el resto de dominios aparece parcialmente truncado en la información disponible.

Además de los checkpoints, el repositorio incluye `validation_dataset` con subconjuntos de calibración (1k muestras por dominio falladas por la base Qwen y resueltas correctamente por el experto Qwen; 3k muestras aleatorias de entrenamiento por dominio; respuestas de expertos Qwen a 256 prompts de cada conjunto 1k) y un `image.zip` compartido de aproximadamente 6,92 GB.

## Capacidades

- Evaluación de model merging multimodal entre especialistas de seis dominios: Grounding, Chart, VQA, OCR, GUI y Embodied.
- Grounding visual: localización de objetos referidos mediante expresiones en lenguaje natural.
- Comprensión de gráficos y charts: preguntas y razonamiento sobre visualizaciones de datos.
- VQA general: respuesta a preguntas visuales sobre imágenes naturales y de conocimiento abierto.
- OCR y documentos: lectura de documentos, infografías, tablas y texto en escena.
- GUI: comprensión de capturas de interfaz con acciones de clic.
- Embodied: QA sobre imágenes de robótica y navegación, incluida QA multivista y de múltiples fotogramas.
- Capacidades de multimodalidad básica (visión y lenguaje) heredadas de los modelos base, aunque no se detallan en la ficha.
- No se documenta soporte de tool calling, function calling ni agentes.

## Casos de uso

- Investigación en model merging: usar los 12 expertos y los datos de calibración para reproducir y comparar métodos de fusión de pesos (por ejemplo, con subconjuntos de 1k o 3k muestras por dominio) y medir la pérdida de capacidades entre dominios.
- Localización visual de objetos: desplegar el experto Grounding para tareas de referencias visuales en aplicaciones de anotación automática, moderación de imágenes o conducción asistida, aprovechando su mejora de +12,49 puntos (Qwen3.5-9B) y +18,84 puntos (Gemma-4-12B-IT) sobre la base.
- Digitalización de documentos: el experto OCR es adecuado para pipelines de extracción de texto en documentos, facturas o infografías, con una mejora de +16,46 (Qwen) y +23,65 (Gemma) puntos sobre las bases.
- Análisis de gráficos y datos: el experto Chart permite responder preguntas sobre gráficas e informes visuales; su mejora es moderada (+4,16 puntos en Qwen y +0,25 en Gemma), por lo que conviene validar antes de usarlo en producción.
- Automatización de interfaces GUI: el experto GUI puede asistir en agentes de automatización de escritorio basados en capturas; no obstante, las puntuaciones absolutas son bajas (55,85 en Qwen y 10,65 en Gemma), por lo que no se recomienda como solución autónoma sin supervisión.
- Robótica y robot embodied: el experto Embodied logra las mejoras más altas (+25,46 puntos en Qwen y +14,48 en Gemma), por lo que resulta útil en prototipos de QA visual para robótica y navegación.
- Evaluación comparativa de familias: usar los resultados por benchmark (18 de dominio y 7 generales) y los CSV publicados para seleccionar qué familia base conviene como punto de partida en proyectos multimodales.

## Benchmarks y rendimiento

Rendimiento en el dominio correspondiente (Base → Expert, en puntos porcentuales):

| Dominio | Qwen3.5-9B | Gemma-4-12B-IT |
|---|---:|---:|
| Grounding | 78,59 → 91,08 (+12,49) | 71,49 → 90,33 (+18,84) |
| Chart | 74,68 → 78,84 (+4,16) | 71,15 → 71,40 (+0,25) |
| VQA | 72,86 → 79,82 (+6,96) | 68,33 → 71,82 (+3,49) |
| OCR | 75,14 → 91,60 (+16,46) | 52,47 → 76,12 (+23,65) |
| GUI | 51,69 → 55,85 (+4,16) | 4,96 → 10,65 (+5,69) |
| Embodied | 42,28 → 67,74 (+25,46) | 43,10 → 57,58 (+14,48) |
| Media (18 benchmarks) | 69,22 → 81,48 (+12,26) | 55,10 → 68,70 (+13,60) |

La última fila promedia 18 benchmarks por igual, usando el experto de dominio correspondiente para cada uno. Los resultados por benchmark individual y los resultados cross-domain están publicados en `results/README.md` y los archivos CSV del repositorio.

## Requisitos de hardware

- VRAM estimada: el experto Qwen3.5-9B descargado ocupa aproximadamente 18,84 GB en safetensors; el experto Gemma-4-12B-IT será algo mayor. La inferencia en precisión nativa requerirá al menos ese orden de memoria más overhead de KV cache y del codificador visual (no cuantificado en la información disponible).
- GPU recomendadas: no se indica oficialmente; por tamaño, GPU de 24 GB (RTX 4090) pueden quedar justas en precisión nativa para la familia de 9B y no son suficientes para 12B; GPU de centro de datos (A100 de 40/80 GB, H100) son seguras para ambas familias y para evaluaciones con lotes.
- Cabe en consumer GPU: no se confirma en la información disponible; en precisión nativa lo más probable es que requiera GPU de más de 24 GB o cuantización adicional no documentada.
- Opciones de despliegue: no se detallan frameworks compatibles (vLLM, llama.cpp, Ollama, TGI) para estos checkpoints; al estar en safetensors, requieren un cargador que soporte la arquitectura de Qwen3.5 o Gemma-4 y el procesador multimodal correspondiente.
- Latencia y throughput: no disponible.
- Almacenamiento: descargar un único experto está soportado (ejemplo: grounding de Qwen3.5-9B con ~18,84 GB); descargar el repositorio completo implica 282,6 GB.

## Comparativa con modelos similares

| Criterio | MergeBench-VL (Qwen3.5-9B experts) | MergeBench-VL (Gemma-4-12B-IT experts) | Alternativas de la misma tarea |
|---|---|---|---|
| Naturaleza | 6 expertos de dominio sobre base multimodal | 6 expertos de dominio sobre base multimodal | no disponible en la información |
| Parámetros | 9B (Qwen3.5-9B) | 12B (Gemma-4-12B-IT) | no disponible |
| Contexto | no disponible | no disponible | no disponible |
| Rendimiento medio (18 benchmarks) | 81,48 | 68,70 | no disponible |
| Licencia | Apache 2.0 | Apache 2.0 | no disponible |
| Disponibilidad | Repositorio Hugging Face, descargable por experto | Repositorio Hugging Face, descargable por experto | no disponible |
| Formato | safetensors | safetensors | no disponible |

Comparación entre las dos familias del propio repositorio:

| Dominio | Qwen3.5-9B (Expert) | Gemma-4-12B-IT (Expert) | Diferencia |
|---|---:|---:|---:|
| Grounding | 91,08 | 90,33 | +0,75 para Qwen |
| Chart | 78,84 | 71,40 | +7,44 para Qwen |
| VQA | 79,82 | 71,82 | +8,00 para Qwen |
| OCR | 91,60 | 76,12 | +15,48 para Qwen |
| GUI | 55,85 | 10,65 | +45,20 para Qwen |
| Embodied | 67,74 | 57,58 | +10,16 para Qwen |
| Media (18) | 81,48 | 68,70 | +12,78 para Qwen |

En todos los dominios documentados, los expertos Qwen3.5-9B superan a los de Gemma-4-12B-IT, con diferencias especialmente pronunciadas en GUI y OCR.

## Limitaciones y advertencias

- No es un modelo generalista: cada experto está especializado por dominio y puede degradarse fuera de él; los resultados cross-domain están documentados en el repositorio y deben consultarse antes de reutilizar un experto fuera de su tarea.
- El experto Gemma-4-12B-IT en GUI obtiene una puntuación muy baja (10,65), lo que sugiere inestabilidad o capacidad limitada en esa combinación; no es adecuado para producción en GUI.
- Las mejoras en Chart (+0,25 en Gemma) y GUI (+5,69 en Gemma, +4,16 en Qwen) son pequeñas en relación con el coste de mantener un experto separado.
- Riesgo de alucinación: no se documenta evaluación de tasas de alucinación ni de calibración de confianza; al ser modelos multimodales de propósito general ajustados por SFT, el riesgo persiste.
- Idiomas: no se documenta la cobertura lingüística de los expertos; los datasets de entrenamiento son mayoritariamente en inglés, lo que limita el rendimiento multilingüe esperado.
- Contexto: no se indica la longitud máxima de contexto de los modelos, lo que impide planificar tareas de documentos extensos o conversación multi-turno larga.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los modelos base (Qwen3.5-9B y Gemma-4-12B-IT) y de los datasets utilizados, ya que pueden imponer condiciones adicionales.
- Requisitos de memoria: un experto de 12B en precisión nativa supera los 24 GB habituales de GPU de consumo; hay que prever hardware adecuado o cuantización adicional no documentada.
- Repositorio grande: 282,6 GB completos y ~6,92 GB solo de datos de calibración; planificar el almacenamiento y usar descargas selectivas con `--include`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inclusionAI/MergeBench-VL
- Checkpoints de expertos: https://huggingface.co/inclusionAI/MergeBench-VL/tree/main/experts
- Resultados comparativos: https://huggingface.co/inclusionAI/MergeBench-VL/blob/main/results/README.md
- Datos de calibración y setup: https://huggingface.co/inclusionAI/MergeBench-VL/blob/main/validation_dataset/README.md
- Índice del repositorio: https://huggingface.co/inclusionAI/MergeBench-VL/blob/main/meta.yaml
- Guía de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Paper, blog, repositorio de código o demos: no disponible en la información proporcionada.
