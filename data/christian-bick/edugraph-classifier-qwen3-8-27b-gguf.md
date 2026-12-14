# christian-bick/EduGraph-Classifier-Qwen3.8-27B-GGUF

## Resumen

EduGraph Classifier Qwen3.8-27B GGUF es un modelo especializado en clasificación multi-etiqueta de imágenes de ejercicios y soluciones de matemáticas del currículo estadounidense CCSS (Common Core State Standards) para los grados K-12. Lo desarrolla christian-bick sobre el modelo base Qwen/Qwen3.8-27B, y aplica la ontología EduGraph 0.40.0 para describir el contenido matemático de una imagen mediante tres listas: áreas (qué matemáticas aparecen), ámbitos (restricciones y representaciones) y habilidades (qué se pide al estudiante).

No es un modelo conversacional de propósito general, sino un clasificador con una cabeza de predicción entrenada en FP32 que se aplica sobre el último token del prompt. La distribución en GGUF Q4_K_M incluye los pesos del modelo de lenguaje fusionados y un proyector de visión separado en BF16, y requiere el predictor específico del repositorio de GitHub para funcionar; cargar únicamente los ficheros GGUF en un cliente de chat omite la cabeza clasificadora.

La relevancia actual reside en su enfoque: adapta un modelo de lenguaje grande con capacidades de visión a una tarea educativa muy concreta, con métricas de validación elevadas (micro-F1 del 98,72 % en el split oficial) y una licencia Apache 2.0 permisiva. El repositorio ocupa 51,8 GB y acumula 772 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo de lenguaje Qwen3.8-27B con proyector de visión y cabeza de clasificación multi-etiqueta) |
| Parametros totales | no disponible (el recuento del Hub no está verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (pesos del modelo de lenguaje); proyector de visión en BF16; cabeza clasificadora en FP32 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (model-Q4_K_M.gguf, mmproj-BF16.gguf) y safetensors en el repositorio base |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer de lenguaje con módulo de visión, al que se le añade un adaptador y una cabeza de clasificación multi-etiqueta. La inferencia se realiza con llama.cpp: se procesa la imagen y el prompt, y la cabeza entrenada en FP32 se aplica sobre el último token del prompt para producir las etiquetas. El proyector de visión se distribuye en BF16 para preservar la calidad de la representación visual.

El entrenamiento se realizó sobre 6.002 imágenes del release CCSS K-12 v0.40.0-01 del dataset christian-bick/edugraph-exercises. La validación se hizo sobre 1.362 imágenes oficiales del mismo split, que también se usó para la selección del modelo; no se reservó un conjunto de test independiente. En el entrenamiento aparecieron 722 etiquetas positivas distintas y en validación 510. No se documentan detalles sobre número de tokens, composición exacta del dataset ni uso de RLHF o DPO.

## Capacidades

- Clasificación multi-etiqueta de imágenes de ejercicios matemáticos y soluciones trabajadas según la ontología EduGraph 0.40.0.
- Predicción de tres listas de etiquetas: áreas (contenido matemático), ámbitos (restricciones y representaciones) y habilidades (qué se pide al estudiante).
- Procesamiento de imágenes mediante proyector de visión integrado en llama.cpp.
- Umbral de decisión fijo: devuelve todas las etiquetas con puntuación igual o superior a 0,5 sobre 1.340 salidas posibles.
- Soporte de múltiples imágenes sin recargar el modelo (predictor persistente con servidor loopback propio).
- Capacidades conversacionales heredadas del modelo base no evaluadas para esta tarea.
- No soporta tool calling, agentes ni razonamiento multi-paso como funcionalidad documentada.

## Casos de uso

- Catalogación automática de bancos de ejercicios: clasificar cada imagen de un repositorio educativo con las etiquetas de la ontología EduGraph para habilitar búsqueda y filtrado por área, ámbito y habilidad.
- Etiquetado de contenido para plataformas de aprendizaje adaptativo: asignar metadatos curriculares a ejercicios nuevos y alinearlos con el currículo CCSS K-12.
- Auditoría de cobertura curricular: analizar un conjunto de materiales y detectar qué áreas y habilidades están sobrerrepresentadas o ausentes.
- Enriquecimiento de datasets de investigación educativa: generar anotaciones automáticas preliminares que luego se revisan manualmente, dado que el modelo no accede a las anotaciones de referencia.
- Indexación semántica de soluciones trabajadas: clasificar soluciones paso a paso para vincularlas con los ejercicios correspondientes en un sistema de recomendación.
- Preprocesado en pipelines de generación de contenido: usar las etiquetas como entrada para sistemas posteriores que generen ejercicios o feedback, aprovechando el formato JSON estructurado de salida.
- Control de calidad de material editorial: detectar ejercicios mal etiquetados o fuera de la cobertura declarada antes de su publicación.

## Benchmarks y rendimiento

Resultados sobre las 1.362 imágenes de validación oficial (el mismo split usado para selección de modelo; no hay test independiente):

| Formato | Conjuntos exactos evaluados | Micro precision | Micro recall | Micro-F1 |
|---|---:|---:|---:|---:|
| NF4 nativo con adaptador | 1.153 (84,65 %) | 99,22 % | 98,42 % | 98,82 % |
| GGUF BF16 | 1.145 (84,07 %) | 99,22 % | 98,37 % | 98,79 % |
| GGUF Q4_K_M (esta release) | 1.139 (83,63 %) | 99,17 % | 98,28 % | 98,72 % |

La cuantización Q4_K_M pierde aproximadamente un punto porcentual de conjuntos exactos frente a NF4 nativo, con una caída mínima en micro-F1 (0,10 puntos). Todas las imágenes recibieron al menos una predicción en familias no evaluadas, y la comparación de todas las predicciones con las anotaciones parciales da cero conjuntos exactos; las etiquetas extra pueden ser irrelevantes o incorrectas y deben revisarse.

## Requisitos de hardware

- Memoria GPU: 18,12 GiB de pico medidos en una H100 con una petición simultánea.
- Descarga del modelo: aproximadamente 18 GB, más espacio para dependencias y compilación.
- GPU recomendadas: H100 (medida); se requiere una GPU con al menos ~18-20 GB de VRAM para el modo CUDA.
- GPU de consumo: no se documenta compatibilidad con RTX 4090 u otras GPU de consumo; por capacidad de VRAM, una RTX 4090 (24 GB) podría alojarlo, pero no está verificado.
- Despliegue: llama.cpp compilado con CUDA (o `-DGGML_CUDA=OFF` para CPU), servidor `llama-server` y el predictor `edugraph_classify.multilabel_gguf` del repositorio GitHub.
- Requisitos de software: Python 3.12, uv, CMake, compilador C++, commit fijado b11384 de llama.cpp (HEAD 0faee5004297c3bcfa40b7bf11750127b8c1fd7d).
- Throughput y latencia: no disponibles más allá de la medición de memoria a una petición simultánea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EduGraph Classifier Qwen3.8-27B GGUF | no disponible | no disponible | Clasificación multi-etiqueta de ejercicios matemáticos K-12 | apache-2.0 | Hugging Face (GGUF) |
| EduGraph Classifier Qwen3.8-27B (adaptador y cabeza) | no disponible | no disponible | Igual, formato NF4 nativo | apache-2.0 | Hugging Face |
| Modelo K-6 anterior (revisión 140480b1) | no disponible | no disponible | Clasificación K-6 con salida JSON | apache-2.0 | Hugging Face (GGUF) |

No se dispone de datos de benchmarks de modelos alternativos de terceros en la información proporcionada, por lo que no es posible una comparación cuantitativa con clasificadores genéricos.

## Limitaciones y advertencias

- La evaluación cubre únicamente ejercicios de matemáticas sintéticos y en inglés; el rendimiento en escritura a mano, fotografías de aula, hojas de trabajo completas u otros currículos es desconocido.
- El split de validación se usó también para selección de modelo y no hay test independiente reservado; las métricas pueden estar optimistas.
- El modelo describe contenido y no ha sido evaluado para calificar estudiantes ni inferir dominio.
- Cada imagen recibe al menos una predicción en familias no evaluadas; las etiquetas extra pueden ser irrelevantes o incorrectas y deben revisarse antes de usarlas en producción.
- Solo 722 etiquetas positivas distintas aparecieron en entrenamiento y 510 en validación; la cobertura de la ontología es limitada.
- Se detectaron tres expresiones aritméticas compartidas entre splits en vistas distintas de pregunta y solución; puede existir más solapamiento semántico.
- Cargar los GGUF en un cliente de chat omite la cabeza clasificadora y produce resultados incorrectos; es obligatorio usar el predictor del repositorio.
- La versión K-12 requiere la nueva ruta de predicción y vocabulario; las aplicaciones que generan JSON con el modelo K-6 deben usar la revisión 140480b1.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones del modelo base Qwen3.8-27B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/christian-bick/EduGraph-Classifier-Qwen3.8-27B-GGUF
- Repositorio del predictor: https://github.com/christian-bick/edugraph-classify
- Dataset de ejercicios: https://huggingface.co/datasets/christian-bick/edugraph-exercises
- Reglas de evaluación: https://github.com/christian-bick/edugraph-classify/blob/95943f2e75b42a06c342cde154fb9d3559a4a042/docs/evaluation.md
- Cobertura curricular: https://coverage.edugraph.io
- Ontología EduGraph: https://www.edugraph.io
- Revisión K-6 anterior: https://huggingface.co/christian-bick/EduGraph-Classifier-Qwen3.8-27B-GGUF/tree/140480b1d3893f0fb678a6f2d0f92103a60a936b
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
