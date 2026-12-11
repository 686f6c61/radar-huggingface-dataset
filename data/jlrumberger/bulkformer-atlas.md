# JLrumberger/BulkFormer-Atlas

## Resumen

BulkFormer-Atlas es un codificador (encoder) de transcriptomas bulk de 242,37 millones de parámetros, desarrollado por Boming Kang, Qinghua Cui y colaboradores, y publicado originalmente junto al artículo "BulkFormer: A large-scale foundation model for bulk transcriptomes" en *Cell Systems* (2026). El modelo transforma perfiles de expresión génica de RNA-seq bulk en una representación vectorial densa de 1.024 dimensiones (token CLS), pensada para alimentar tareas posteriores de predicción a nivel de muestra y de paciente, como clasificación de tejidos, subtipificación tumoral o asociación con fenotipos clínicos.

La arquitectura es un transformer de 16 capas, anchura 1.024 y 16 cabezas de atención que opera sobre un vocabulario de 22.636 genes codificantes. La entrada es log2(TPM + 1) sobre un máximo de 4.096 genes codificantes observados por muestra, lo que permite manejar perfiles parciales o incompletos sin rellenado manual. El modelo se entrenó con un objetivo InfoNCE (aprendizaje contrastivo) según indica el identificador del checkpoint `atlas-infonce-epoch10-update320000`.

Este repositorio de Hugging Face es un espejo no oficial y no modificado del release original: los ficheros son idénticos byte a byte y sus hashes SHA-256 coinciden con el registro de descargas del repositorio GitHub de los autores. Es relevante ahora porque el acceso a los pesos originales se hacía vía Google Drive, y este espejo facilita la descarga reproducible y la verificación de integridad. No se trata de un modelo generativo ni conversacional: es un extractor de características biológicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (encoder) con objetivo contrastivo InfoNCE; 16 capas, anchura 1.024, 16 cabezas de atención |
| Parametros totales | 242,37 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 4.096 genes codificantes observados por muestra |
| Tipos de cuantizacion | no disponible (pesos en `model.pt` de precisión completa; sin versiones GGUF/ONNX publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; opera sobre vocabulario génico) |
| Licencia | MIT (Copyright 2025 Boming Kang) |
| Formato de pesos | PyTorch (`model.pt`, 969.530.454 bytes); vocabularios en CSV (`gene_vocab.csv`, `normalization_vocab.csv`) y configuración en JSON |
| Vocabulario génico | 22.636 genes codificantes |
| Dimensión de salida | 1.024 (representación CLS por muestra) |
| Entrada | log2(TPM + 1) |
| Checkpoint ID | `atlas-infonce-epoch10-update320000` |
| Tamaño del repositorio | 1,0 GB |

## Arquitectura y entrenamiento

BulkFormer-Atlas es un transformer encoder de 16 capas con dimensión oculta de 1.024 y 16 cabezas de atención, que proyecta cada gen observado a un embedding y agrega la información de la muestra en un token CLS de 1.024 dimensiones. El modelo trata los genes como tokens, con un vocabulario fijo de 22.636 genes codificantes definido en `gene_vocab.csv`; la normalización de identificadores se resuelve mediante `normalization_vocab.csv`, lo que sugiere un mapeo robusto entre nomenclaturas génicas (símbolos, alias, identificadores). La entrada es log2(TPM + 1) y el límite de 4.096 genes observados permite procesar muestras con cobertura parcial.

El entrenamiento siguió un esquema contrastivo InfoNCE, según refleja el identificador del checkpoint `atlas-infonce-epoch10-update320000` (época 10, actualización 320.000). La información disponible no detalla el número de tokens de entrenamiento, la composición exacta del corpus de transcriptomas ni si hubo fases adicionales de ajuste supervisado; esos datos deben consultarse en el artículo de *Cell Systems* y en la documentación del repositorio original. El bundle incluye `training_config.json` y `environment.yaml`, que contienen la configuración de entrenamiento y el entorno de ejecución reproducibles.

La innovación principal es el enfoque de "foundation model" aplicado a transcriptomas bulk: en lugar de entrenar un modelo por tarea, se aprende una representación general de muestra que puede reutilizarse en múltiples predicciones downstream con ajuste ligero. El espejo preserva la integridad del release original mediante hashes SHA-256 verificables.

## Capacidades

- Extracción de características (feature extraction): genera un vector CLS de 1.024 dimensiones por muestra de RNA-seq bulk, apto para clasificación, regresión o clustering posteriores.
- Predicción a nivel de muestra y de paciente: la representación está diseñada explícitamente para tareas de predicción agregada, no por gen individual.
- Manejo de perfiles incompletos: acepta hasta 4.096 genes codificantes observados, por lo que tolera muestras con cobertura parcial.
- Normalización de identificadores génicos: incluye vocabularios de normalización para mapear nomenclaturas de genes.
- Aprendizaje contrastivo: la representación está optimizada para separar muestras biológicamente distintas en el espacio latente.
- No soporta generación de texto, tool calling, agentes, visión, audio ni razonamiento multi-paso: no es un modelo de lenguaje.
- Capacidades multilingües: no aplica; el modelo no procesa lenguaje natural.

## Casos de uso

- Clasificación de tejidos y tipos de muestra: usar el embedding CLS de 1.024 dimensiones como entrada a un clasificador lineal o MLP para predecir el origen tisular de una muestra de RNA-seq, aprovechando que el encoder ya captura estructura transcriptómica global.
- Subtipificación molecular de tumores: extraer representaciones de cohortes tumorales y aplicar clustering o clasificadores supervisados para reproducir subtipos conocidos (por ejemplo, subtipos intrínsecos de cáncer de mama) sin reentrenar el encoder desde cero.
- Predicción de fenotipos clínicos y supervivencia: alimentar modelos de riesgo (Cox, Random Survival Forest) con los embeddings para estimar pronóstico a partir del perfil transcriptómico, reduciendo la dimensionalidad frente a los ~20.000 genes de entrada.
- Integración de cohortes heterogéneas: al normalizar identificadores génicos y aceptar perfiles parciales, el modelo permite proyectar muestras de distintos estudios y plataformas a un espacio común para análisis conjunto o corrección de lotes.
- Búsqueda de muestras similares y control de calidad: calcular similitud coseno entre embeddings para detectar duplicados, muestras mal etiquetadas o outliers en un biobanco transcriptómico.
- Preentrenamiento para tareas downstream con pocos datos: usar el encoder congelado y ajustar solo una cabeza ligera en escenarios con decenas de muestras etiquetadas, donde entrenar un modelo desde cero sería inviable.
- Reproducibilidad de investigación: al ser un espejo con hashes verificables, permite reconstruir experimentos publicados y auditar resultados sin depender de Google Drive.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del espejo no incluye métricas numéricas; los resultados de evaluación deben consultarse en el artículo de *Cell Systems* (DOI 10.1016/j.cels.2026.101657) y en la documentación del repositorio original.

## Requisitos de hardware

- VRAM estimada para inferencia: los 242,37 M de parámetros en FP32 ocupan aproximadamente 0,97 GB de pesos (coincide con el tamaño de `model.pt`); en FP16 serían ~0,49 GB. Con activaciones y batch pequeño, la inferencia cabe holgadamente en 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; una RTX 3060, RTX 4090, A100 o H100 funcionan sin problema. Para lotes grandes de muestras, una GPU de datacenter acelera el throughput.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 20xx en adelante, o incluso CPU para lotes pequeños).
- Opciones de despliegue: el paquete original `bulkformer` del repositorio GitHub (los ficheros deben colocarse en `model/atlas/`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser un encoder de 16 capas sobre un máximo de 4.096 tokens, se espera inferencia en decenas de milisegundos por muestra en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BulkFormer-Atlas | 242,37 M | 4.096 genes observados, salida 1.024-d | Embedding de transcriptoma bulk | MIT | Espejo en HF + release original en Google Drive |
| Modelos de scRNA-seq tipo scGPT / Geneformer | no disponible en esta ficha | no disponible | Embedding de células individuales | variable | Repositorios propios |
| Encoders transcriptómicos supervisados clásicos | variable | matriz completa de expresión | Predicción específica por tarea | variable | Pesos por tarea |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada. La diferencia conceptual principal frente a modelos de célula única (scGPT, Geneformer) es que BulkFormer-Atlas opera sobre transcriptomas bulk agregados y produce una única representación por muestra, no por célula.

## Limitaciones y advertencias

- Es un espejo no oficial: no lo mantienen los autores originales; para incidencias, código y releases actuales debe usarse el repositorio GitHub de KangBoming.
- No es un modelo generativo ni conversacional: no admite prompts en lenguaje natural, tool calling ni razonamiento; cualquier uso como "chatbot" es un error de categoría.
- Sesgos biológicos: el modelo se entrenó sobre transcriptomas humanos (22.636 genes codificantes); su aplicación a otras especies, tejidos poco representados o datos no humanos no está validada en la información disponible.
- Riesgo de extrapolación: al aceptar perfiles parciales (hasta 4.096 genes), la calidad del embedding puede degradarse con coberturas muy bajas; no hay métricas publicadas de robustez frente a missing data.
- Dependencia de preprocesado: la entrada debe ser log2(TPM + 1) con identificadores génicos normalizados según los vocabularios incluidos; desviarse de ese pipeline invalida las representaciones.
- Licencia MIT: permite uso comercial y modificación, pero exige conservar el aviso de copyright; los autores piden además citar el artículo y reportar nombre del modelo, checkpoint ID y protocolo de evaluación.
- Sin benchmarks publicados en el espejo: no hay garantías numéricas de rendimiento sin consultar el paper.
- Fecha del repositorio: la model card indica creación en diciembre de 2026, coherente con la publicación en *Cell Systems* (2026); verificar la vigencia del checkpoint antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face (espejo): https://huggingface.co/JLrumberger/BulkFormer-Atlas
- Repositorio original en GitHub: https://github.com/KangBoming/BulkFormer
- Pesos originales (Google Drive): https://drive.google.com/drive/folders/1OTLnUnnorCqL3nNVK0hfk0Om006WCsrJ
- Model card original: https://github.com/KangBoming/BulkFormer/blob/main/docs/models/atlas.md
- Tutorial de embeddings: https://github.com/KangBoming/BulkFormer/blob/main/notebooks/bulkformer-atlas_sample_embeddings.ipynb
- Commit espejo: https://github.com/KangBoming/BulkFormer/commit/cec8b90587691341f44e9ac6b46ce18c82c60bcd
- Registro de descargas: https://github.com/KangBoming/BulkFormer/blob/cec8b90587691341f44e9ac6b46ce18c82c60bcd/model/downloads/atlas.json
- Licencia MIT: https://github.com/KangBoming/BulkFormer/blob/main/LICENSE
- Artículo: Kang, B., Fan, R., Yi, M., Cui, C., & Cui, Q. BulkFormer: A large-scale foundation model for bulk transcriptomes. *Cell Systems*, 101657 (2026). https://doi.org/10.1016/j.cels.2026.101657
