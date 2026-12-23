# inclusionAI/MergeBench-VL

## Resumen

MergeBench-VL es un conjunto de benchmarks y checkpoints expertos publicado por inclusionAI para evaluar el merging (fusión) de modelos multimodales en distintas capacidades. El repositorio no contiene un único modelo final, sino 12 checkpoints especializados obtenidos mediante SFT (supervised fine-tuning) a partir de dos modelos fundacionales multimodales: Qwen3.5-9B y Gemma-4-12B-IT. Los expertos cubren seis dominios: Grounding, Chart, VQA, OCR, GUI y Embodied.

Cada checkpoint es un modelo independiente y utilizable que ha sido ajustado únicamente en los pesos del language model, manteniendo congelados el vision encoder y el vision-language projector. El objetivo es servir de base para experimentos de model merging: se parte de estos expertos por dominio y se estudia cómo combinarlos en un único modelo que retenga capacidades de todos los dominios.

El repositorio ocupa 122,9 GB y se distribuye bajo licencia Apache 2.0. Es relevante ahora porque ofrece una referencia reproducible y pública para investigar técnicas de fusión de modelos multimodales, un área con poca estandarización de benchmarks comparables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal (vision encoder + vision-language projector + language model); detalles concretos no disponibles |
| Parametros totales | Modelos base de 9B (Qwen3.5-9B) y 12B (Gemma-4-12B-IT); parametros totales exactos de los checkpoints no disponibles |
| Parametros activos | No disponible (no se indica que sean MoE) |
| Longitud de contexto | No disponible (la longitud maxima de entrenamiento varia entre 10.000 y 39.552 tokens segun experto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Los checkpoints son modelos multimodales basados en dos familias fundacionales: Qwen3.5-9B y Gemma-4-12B-IT. En todos los casos se aplicó SFT supervisado sobre datasets específicos de dominio, actualizando únicamente los pesos del language model mientras el vision encoder y el vision-language projector permanecían congelados. No se indica el número total de tokens de entrenamiento ni si hubo etapas de RLHF o DPO.

Los datasets de entrenamiento por dominio son: Grounding con RefCOCO, RefCOCO+, RefCOCOg, GRefCOCO, Visual Genome y Flickr30k; Chart con NVIDIA ChartQA-CoT v3, DVQA, OpenCQA y el split de validación de ChartX QA; VQA con GQA, VQA v2, OK-VQA, VizWiz y ejemplos de un turno de CogVLM y LLaVA-Instruct; OCR con DocVQA, InfographicVQA, OCRVQA, TextVQA, TextCaps, ST-VQA, SynthDog-en, LLaVAR, DeepForm, Kleister Charity y TabFact; GUI con GUI-SD y 10.000 ejemplos de DeskForge; y Embodied con imágenes estáticas de VSI-590K, QA multivista de MindCube y QA de 20 fotogramas de LLaVA-3D.

Los hiperparámetros varían por experto y familia: learning rates entre 1e-6 y 1e-5, una o dos épocas, y longitudes máximas de secuencia entre 10.000 y 39.552 tokens. En los expertos Gemma se usó AdamW con batch global de 64; el experto GUI empleó learning rate constante y los otros cinco un schedule coseno.

## Capacidades

- Evaluación y ejecución de tareas multimodales de grounding (localización de objetos referidos en imagen).
- Comprensión de gráficos y charts, incluyendo preguntas de razonamiento sobre tablas y visualizaciones.
- Visual question answering (VQA) sobre imágenes generales y dominios específicos.
- OCR y comprensión de documentos, infografías y texto en imagen.
- Comprensión e interacción con interfaces gráficas (GUI), incluyendo predicción de clics.
- Razonamiento embodied con imágenes estáticas y QA multivista.
- Cada checkpoint está especializado en un único dominio; no se documentan capacidades de tool calling, agentes, thinking mode ni audio.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en model merging: usar los 12 expertos como punto de partida para probar algoritmos de fusión (task arithmetic, TIES, DARE, etc.) y medir la retención de capacidades por dominio con los 18 benchmarks del repo.
- Localización de objetos en imágenes (grounding): el experto Qwen3.5-9B/grounding alcanza 91,08 frente a 78,59 del base, útil en pipelines de anotación automática o robótica visual.
- Digitalización de documentos: el experto OCR de Qwen3.5-9B sube de 75,14 a 91,60, adecuado para extracción de texto de facturas, formularios e infografías.
- Automatización de interfaces: el experto GUI permite predecir clics sobre capturas de pantalla, base para agentes de automatización de escritorio o web.
- Análisis de gráficos y reportes: el experto Chart responde preguntas sobre visualizaciones de datos, aplicable a informes financieros o dashboards.
- Evaluación comparativa de modelos multimodales: el conjunto de 18 benchmarks de dominio y 7 generales sirve como referencia para medir degradación o mejora al fusionar modelos.

## Benchmarks y rendimiento

Resultados in-domain publicados (Base → Expert, con variación en puntos porcentuales):

| Dominio | Qwen3.5-9B | Gemma-4-12B-IT |
|:--|--:|--:|
| Grounding | 78,59 → 91,08 (+12,49) | 71,49 → 90,33 (+18,84) |
| Chart | 74,68 → 78,84 (+4,16) | 71,15 → 71,40 (+0,25) |
| VQA | 72,86 → 79,82 (+6,96) | 68,33 → 71,82 (+3,49) |
| OCR | 75,14 → 91,60 (+16,46) | 52,47 → 76,12 (+23,65) |
| GUI | 53,26 → 56,38 (+3,12) | 4,96 → 10,65 (+5,69) |
| Embodied | 37,73 → 61,57 (+23,84) | 43,10 → 57,58 (+14,48) |
| Media (18 benchmarks) | 68,89 → 80,85 (+11,96) | 55,10 → 68,70 (+13,60) |

Los resultados cross-domain y los CSV por benchmark están enlazados en el repositorio (results/README.md), con los seis expertos y el modelo base de cada familia evaluados sobre 18 benchmarks de dominio y 7 generales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia, los modelos base son de 9B y 12B parámetros, por lo que en precisión completa requieren del orden de 18-24 GB y en cuantización de 4 bits del orden de 6-8 GB, aunque el repositorio no publica cifras oficiales.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: no disponible (no se documentan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MergeBench-VL (Qwen3.5-9B expertos) | 9B base | No disponible | Media 80,85 (18 benchmarks) | Apache 2.0 | Hugging Face |
| MergeBench-VL (Gemma-4-12B-IT expertos) | 12B base | No disponible | Media 68,70 (18 benchmarks) | Apache 2.0 | Hugging Face |
| Qwen3.5-9B base | 9B | No disponible | Media 68,89 (18 benchmarks) | No disponible en esta ficha | No disponible |
| Gemma-4-12B-IT base | 12B | No disponible | Media 55,10 (18 benchmarks) | No disponible en esta ficha | No disponible |

No se dispone de datos de otros benchmarks de merging multimodal comparables en la información proporcionada.

## Limitaciones y advertencias

- Cada checkpoint está especializado en un único dominio; no se ha publicado un modelo fusionado que integre todas las capacidades.
- El rendimiento en dominios distintos al de entrenamiento (cross-domain) puede degradarse; los datos están en results/README.md pero no se detallan aquí.
- El experto GUI de Gemma-4-12B-IT parte de una base muy baja (4,96) y llega solo a 10,65, lo que limita su uso práctico.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Idiomas soportados: no disponibles; la evaluación se centra en benchmarks en inglés.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los modelos base (Qwen3.5-9B y Gemma-4-12B-IT) y de los datasets de entrenamiento, no detalladas aquí.
- El repositorio ocupa 122,9 GB; descargar todos los expertos requiere espacio considerable.
- No se documentan requisitos de hardware, cuantizaciones ni formatos de despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/inclusionAI/MergeBench-VL
- Resultados cross-domain y CSV por benchmark: https://huggingface.co/inclusionAI/MergeBench-VL/blob/main/results/README.md
- Checkpoints expertos: https://huggingface.co/inclusionAI/MergeBench-VL/tree/main/experts
