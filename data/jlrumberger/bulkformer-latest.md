# JLrumberger/BulkFormer-Latest

## Resumen

BulkFormer-Latest es un modelo fundacional especializado en transcriptomas bulk (bulk RNA-seq), desarrollado por Boming Kang, Qinghua Cui y colaboradores. No es un modelo de lenguaje: es un codificador que transforma perfiles de expresion genica en representaciones vectoriales contextuales de 768 dimensiones por gen, ademas de reconstruir la expresion de entrada. Resuelve el problema de obtener embeddings biologicamente informativos a partir de datos de secuenciacion masiva de ARN sin necesidad de reentrenar desde cero para cada tarea downstream.

El modelo combina una red convolucional de grafos (GCN) sobre el grafo de interacciones genicas con un encoder tipo Performer de 12 capas y 12 cabezas, con anchura 768, sobre un vocabulario de 19.973 genes codificantes. Tiene 154,55 millones de parametros y se distribuye como un bundle PyTorch con pesos en `model.pt` (unos 619 MB). La licencia es MIT.

Este repositorio concreto es un espejo no oficial y sin modificaciones del release original, publicado por el usuario JLrumberger. No esta mantenido por los autores originales; el codigo, la documentacion y las issues deben consultarse en el repositorio GitHub oficial de BulkFormer. Es relevante por la escasez de modelos fundacionales abiertos para transcriptomica bulk y por su licencia permisiva, que facilita su adopcion en investigacion y en pipelines comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida GCN + encoder Performer (transformer con atencion lineal aproximada) |
| Parametros totales | 154,55 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (opera sobre el conjunto completo de genes codificantes disponibles, 19.973) |
| Tipos de cuantizacion | no disponible (pesos en precision original PyTorch) |
| Idiomas soportados | no aplica (modelo biologico, no linguistico) |
| Licencia | MIT (Copyright (c) 2025 Boming Kang) |
| Formato de pesos | `model.pt` (PyTorch), mas `edge_index.pt`, `edge_weight.pt`, `gene_vocab.csv`, `model_config.json`, `training_config.json`, `manifest.json` |

## Arquitectura y entrenamiento

La arquitectura es hibrida: una GCN procesa el grafo de relaciones entre genes (codificado en `edge_index.pt` y `edge_weight.pt`) para incorporar conocimiento previo de interacciones genicas, y un encoder Performer de 12 capas y 12 cabezas con dimension 768 modela dependencias de largo alcance sobre el vector de expresion del transcriptoma completo. La entrada es ln(TPM + 1) sobre los 19.973 genes codificantes del vocabulario (`gene_vocab.csv`). La salida son embeddings contextuales de 768 dimensiones por gen y una reconstruccion de la expresion de entrada, lo que configura un objetivo de autoencoder con recuperacion de expresion.

El checkpoint publicado corresponde al identificador `latest-20261106-epoch20-update148300`, es decir, epoca 20 del entrenamiento. Los detalles de composicion del dataset, numero de tokens o muestras, y si hubo etapas de ajuste fino supervisado no estan disponibles en la informacion proporcionada; el archivo `training_config.json` del bundle contiene presumiblemente esos hiperparametros, pero su contenido no se detalla. La innovacion principal es el uso combinado de estructura de grafo genico con atencion eficiente tipo Performer para escalar a transcriptomas completos sin truncar genes.

## Capacidades

- Extraccion de caracteristicas (feature extraction): genera embeddings contextuales de 768 dimensiones por gen a partir de perfiles bulk RNA-seq.
- Recuperacion de expresion: reconstruye el perfil de expresion de entrada, util para control de calidad y para tareas de imputacion.
- Representacion de transcriptoma completo: procesa los 19.973 genes codificantes del vocabulario en una sola pasada.
- Incorporacion de conocimiento biologico: la GCN integra relaciones gen-gen en la representacion.
- Uso como backbone para tareas downstream: los embeddings pueden alimentar clasificadores, modelos de supervivencia o clustering.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; no es un modelo generativo de texto.
- No tiene capacidades multilingues ni de vision o audio.

## Casos de uso

- Clasificacion de subtipos tumorales: extraer embeddings por gen y agregarlos en un vector de muestra para entrenar un clasificador ligero sobre cohortes TCGA o similares, aprovechando que el backbone ya captura contexto genico.
- Prediccion de pronostico clinico: usar los embeddings como entrada a modelos de supervivencia (Cox, Random Survival Forest) en estudios de expresion bulk, reduciendo la necesidad de ingenieria de caracteristicas manual.
- Descubrimiento de biomarcadores: analizar que genes reciben embeddings mas discriminativos entre condiciones y priorizar candidatos para validacion experimental.
- Integracion de cohortes: proyectar muestras de distintos estudios en el mismo espacio de 768 dimensiones para corregir batch effects y facilitar analisis conjuntos.
- Imputacion y control de calidad: emplear la reconstruccion de expresion para detectar muestras anomalas o genes con patrones inconsistentes.
- Preentrenamiento transferible: inicializar modelos especificos de tejido o enfermedad con los pesos de BulkFormer en lugar de entrenar desde cero, dado el bajo coste computacional de un modelo de 154 M de parametros.
- Analisis de expresion diferencial asistido: combinar embeddings con metodos estadisticos clasicos para enriquecer la interpretacion de cambios de expresion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de metricas ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa unos 619 MB en FP32; en FP32 se requieren aproximadamente 1,5-2 GB de VRAM incluyendo activaciones para lotes pequenos. En FP16 o BF16, alrededor de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; una RTX 3060, RTX 4090, A100 o H100 funcionan sin problema. El modelo es pequeno para los estandares actuales.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1660 en adelante) e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje. Se carga con el paquete `bulkformer` del repositorio oficial, colocando los archivos en `model/latest/`, y se ejecuta con PyTorch.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware y del tamano de lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BulkFormer-Latest | 154,55 M | 19.973 genes codificantes | Embeddings de transcriptoma bulk | MIT | Pesos abiertos (espejo no oficial) |
| Modelos fundacionales de expresion de celula unica (p. ej. scGPT, Geneformer) | no disponible en esta ficha | no disponible | Expresion single-cell | variable | pesos abiertos con condiciones |
| Encoders lineales/PCA sobre expresion bulk | no aplica | vector de genes | Reduccion de dimensionalidad | no aplica | estandar en bioinformatica |

La comparacion cuantitativa con alternativas no esta disponible en la informacion proporcionada. BulkFormer se distingue por estar disenado especificamente para bulk RNA-seq (no single-cell) y por su licencia MIT sin restricciones adicionales conocidas.

## Limitaciones y advertencias

- Es un espejo no oficial: no esta mantenido por los autores y puede quedar desactualizado respecto al release oficial.
- No es un modelo de lenguaje: no genera texto, no responde preguntas y no soporta agentes ni tool calling.
- Solo cubre genes codificantes del vocabulario incluido (19.973); genes no presentes se ignoran.
- Requiere respetar el preprocesamiento exacto (ln(TPM + 1)) y el vocabulario `gene_vocab.csv`; desviaciones degradan la calidad de los embeddings.
- Riesgo de sesgo biologico: el modelo aprende de las cohortes de entrenamiento, cuya composicion no se detalla; puede infrarepresentar tejidos o poblaciones poco presentes.
- La reconstruccion de expresion puede generar valores plausibles pero incorrectos en genes con baja cobertura; no debe usarse como sustituto de mediciones experimentales.
- La licencia MIT permite uso comercial, pero los autores solicitan citar el modelo, el checkpoint ID y el protocolo de evaluacion.
- El checkpoint corresponde a la epoca 20; no hay garantia de que sea el mejor punto de entrenamiento para toda tarea downstream.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JLrumberger/BulkFormer-Latest
- Repositorio oficial en GitHub: https://github.com/KangBoming/BulkFormer
- Model card original: https://github.com/KangBoming/BulkFormer/blob/main/docs/models/latest.md
- Tutorial de extraccion de caracteristicas: https://github.com/KangBoming/BulkFormer/blob/main/notebooks/bulkformer-latest_feature_extraction.ipynb
- Carpeta de pesos originales (Google Drive): https://drive.google.com/drive/folders/1wKXEgKk_oPkmaCITi4ASs-05FHl6qkvZ
- Commit espejado: https://github.com/KangBoming/BulkFormer/commit/cec8b90587691341f44e9ac6b46ce18c82c60bcd
- Registro de descargas: https://github.com/KangBoming/BulkFormer/blob/cec8b90587691341f44e9ac6b46ce18c82c60bcd/model/downloads/latest.json
- Articulo: Kang, B., Fan, R., Yi, M., Cui, C., & Cui, Q. BulkFormer: A large-scale foundation model for bulk transcriptomes. *Cell Systems*, 101657 (2026). https://doi.org/10.1016/j.cels.2026.101657
- Licencia: https://github.com/KangBoming/BulkFormer/blob/main/LICENSE
