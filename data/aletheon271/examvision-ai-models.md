# aletheon271/examvision-ai-models

## Resumen

ExamVision AI Models es un paquete de artefactos de machine learning y deep learning publicado por el usuario aletheon271 bajo licencia MIT, disenado para alimentar la plataforma ExamVision AI de escaneo y correccion automatica de examenes (construida con Next.js, FastAPI y Neon PostgreSQL). No es un modelo generativo de lenguaje, sino un conjunto de componentes especializados: un sentence transformer afinado para emparejamiento semantico de rubricas, dos calibradores de puntuacion (un random forest y un MLP en PyTorch), un clasificador de burbujas OMR entrenado con caracteristicas de OpenCV y un tokenizador BPE.

El paquete resuelve dos tareas concretas de evaluacion educativa: la correccion automatica de respuestas cortas mediante comparacion semantica contra rubricas y la lectura de hojas de respuesta tipo test fotografiadas. Su relevancia radica en que se entrenó exclusivamente con datos reales (2.530 respuestas universitarias calificadas por humanos y 143 hojas OMR fotografiadas con 4.290 burbujas), sin filas sinteticas, y aplica una separacion estratificada 70/15/15 agrupada por `student_id` para evitar fugas de datos entre entrenamiento y test.

El repositorio ocupa 0,2 GB e incluye todos los pesos y metricas necesarios para su carga automatica mediante `huggingface_hub.snapshot_download` en un servidor FastAPI desplegado en Render.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de modelos: sentence transformer (all-MiniLM-L6-v2 afinado), random forest regressor, MLP en PyTorch, random forest clasificador OMR y tokenizador BPE |
| Parametros totales | No disponible (depende de cada artefacto; el sentence transformer base all-MiniLM-L6-v2 tiene aproximadamente 22,7 M) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (limitada por la ventana del sentence transformer base, 256 tokens en all-MiniLM-L6-v2) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, joblib y state dict de PyTorch; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (el corpus de entrenamiento es en ingles, segun los datasets citados) |
| Licencia | MIT |
| Formato de pesos | safetensors (sentence transformer), joblib (random forest), PyTorch state dict (`.pt`), JSON (tokenizador BPE) |

## Arquitectura y entrenamiento

El componente principal es un `sentence-transformers/all-MiniLM-L6-v2` afinado con `CosineSimilarityLoss` durante 4 epocas sobre GPU Tesla T4 en Kaggle, que produce embeddings densos de 384 dimensiones para el emparejamiento semantico de rubricas. Sobre esas representaciones y 11 caracteristicas NLP adicionales se entrenan dos calibradores de puntuacion: un `random_forest_regressor` (artefacto `rubric_calibrator.joblib`) y un `RubricCalibrationMLP` en PyTorch (artefacto `pytorch_rubric_mlp.pt`), ambos orientados a predecir una nota en escala de 0 a 5.

El clasificador OMR (`mcq_classifier.joblib`) es un random forest entrenado con 14 caracteristicas de burbujas extraidas mediante OpenCV sobre 143 hojas fotografiadas con 30 preguntas cada una (4.290 burbujas en total). El tokenizador BPE (`bpe_tokenizer.json`, `vocab_size=2500`) se emplea para calcular solapamiento Jaccard a nivel de subpalabras. El corpus de respuestas cortas consta de 2.530 respuestas reales calificadas por humanos (2.442 de `nkazi/MohlerASAG` y 89 de `MarkingSheetDataset_PG_Obike_OU_Obot_2024.xlsx`), con separacion estratificada 70/15/15 agrupada por `student_id` y validacion cruzada 5-Fold `StratifiedGroupKFold`.

## Capacidades

- Correccion automatica de respuestas cortas mediante comparacion semantica con rubricas usando embeddings de 384 dimensiones.
- Calibracion de puntuaciones en escala 0-5 con dos modelos alternativos (random forest y MLP).
- Deteccion y clasificacion de burbujas OMR en hojas de examen fotografiadas (30 preguntas por hoja).
- Extraccion de caracteristicas NLP y solapamiento subword mediante tokenizador BPE propio.
- Procesamiento OCR con metricas documentadas (CER 0,02047, WER 0,09911, ROUGE-L 0,90696).
- Carga automatica desde Hugging Face Hub en despliegues FastAPI/Render.
- No dispone de generacion de texto, razonamiento, tool calling ni capacidades de agentes.

## Casos de uso

- Correccion automatica de examenes universitarios de respuesta corta: el sentence transformer afinado compara la respuesta del alumno con la rubrica del profesor y los calibradores convierten la similitud en una nota de 0 a 5, reduciendo el tiempo de correccion manual en asignaturas con cientos de alumnos.
- Lectura de hojas de respuesta tipo test fotografiadas: el clasificador OMR procesa imagenes capturadas con movil o escaner y determina que burbuja esta marcada en cada una de las 30 preguntas, integrándose en un pipeline FastAPI que devuelve la puntuacion al instante.
- Plataformas educativas de evaluacion formativa: el paquete puede desplegarse en Render con carga automatica desde el Hub y servir como backend de correccion para un LMS o una aplicacion web de examenes.
- Investigacion en evaluacion automatica de respuestas cortas: los artefactos y metricas publicados permiten reproducir y comparar enfoques de calibracion de rubricas sobre el corpus MohlerASAG.
- Auditoria de calidad de correccion: al exponer metricas de MAE, RMSE y R2 junto con la matriz de confusion, el equipo docente puede evaluar el margen de error antes de adoptar la correccion automatica en produccion.
- Deteccion de anomalias en hojas OMR: las 14 caracteristicas de OpenCV permiten identificar burbujas mal marcadas o dobles marcas, utiles para generar avisos de revision manual.

## Benchmarks y rendimiento

| Artefacto | Metrica | Valor |
|---|---|---|
| `rubric_calibrator.joblib` (random forest) | MAE / RMSE / R2 | 0,51774 / 0,76349 / 0,44022 |
| `pytorch_rubric_mlp.pt` (MLP) | MAE / RMSE / R2 | 0,52841 / 0,79316 / 0,39586 |
| `mcq_classifier.joblib` (OMR) | ROC-AUC / F1-macro | 0,82021 / 0,57711 |
| OCR del pipeline | CER / WER / ROUGE-L | 0,02047 / 0,09911 / 0,90696 |

No se han publicado resultados de benchmarks comparativos con modelos externos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el sentence transformer base all-MiniLM-L6-v2 ocupa aproximadamente 90 MB en fp32; los calibradores y el clasificador OMR son modelos tabulares de pocos MB. El paquete completo cabe holgadamente en CPU.
- GPU recomendadas: no requiere GPU para inferencia; el entrenamiento documentado uso una Tesla T4 en Kaggle.
- Cabe en cualquier GPU consumer (incluso integradas) y en CPU; no hay restricciones practicas de memoria.
- Opciones de despliegue: `huggingface_hub.snapshot_download` en FastAPI; los artefactos joblib y PyTorch se cargan con `joblib.load` y `torch.load`; el sentence transformer con la libreria `sentence-transformers`.
- Latencia y throughput: no disponible; al tratarse de modelos pequenos y tabulares, la latencia dependera principalmente del OCR y de la carga de imagenes.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ExamVision AI Models | Paquete de grading (sentence transformer + RF + MLP + OMR) | ~22,7 M en el transformer base | No disponible | MAE 0,518 / ROC-AUC 0,820 | MIT | Hugging Face |
| all-MiniLM-L6-v2 | Sentence transformer | ~22,7 M | 256 tokens | No aplica (embedding generico) | Apache-2.0 | Hugging Face |
| Modelos de grading de respuestas cortas tipo ASAG | Especificos por tarea | No disponible | No disponible | No disponible | Variable | Variable |

La comparativa con alternativas especificas de grading automatico no esta disponible en la informacion proporcionada. Frente al sentence transformer base, ExamVision anade calibradores supervisados, un clasificador OMR y un tokenizador propio, pero hereda su ventana de contexto de 256 tokens.

## Limitaciones y advertencias

- El corpus de entrenamiento es pequeno (2.530 respuestas y 143 hojas OMR), lo que limita la generalizacion a dominios, idiomas o formatos de examen no representados.
- Los datos de entrenamiento son en ingles (MohlerASAG y Mendeley Essay Marking); el rendimiento en castellano no esta documentado.
- El R2 de los calibradores (0,44 y 0,40) indica que una parte sustancial de la varianza de las notas no se explica por el modelo; el MAE de ~0,52 sobre una escala de 5 es aceptable para asistencia, pero no para calificacion definitiva sin revision humana.
- El F1-macro del clasificador OMR (0,577) es bajo, lo que sugiere errores frecuentes en clases minoritarias de burbujas; conviene validar con hojas del propio centro antes de usarlo en produccion.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de falsos positivos en el emparejamiento semantico con rubricas.
- La licencia MIT permite uso comercial sin restricciones, pero no se documentan garantias de exactitud ni soporte.
- El repositorio no tiene descargas ni likes y fue creado recientemente; no hay comunidad ni mantenimiento verificado.

## Enlaces

- Hugging Face: https://huggingface.co/aletheon271/examvision-ai-models
- Dataset `nkazi/MohlerASAG`: citado en la model card, sin URL directa en la informacion proporcionada.
- Dataset Mendeley Essay Marking (`MarkingSheetDataset_PG_Obike_OU_Obot_2024.xlsx`): citado en la model card, sin URL directa en la informacion proporcionada.
