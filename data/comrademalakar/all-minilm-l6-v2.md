# comrademalakar/all-MiniLM-L6-v2

## Resumen

`comrademalakar/all-MiniLM-L6-v2` es una copia espejo (mirror) del conocido modelo de embeddings `sentence-transformers/all-MiniLM-L6-v2`, publicada por el usuario comrademalakar con el propósito de fijar una única instantánea (snapshot) para experimentos locales de búsqueda semántica. El modelo transforma frases y párrafos cortos en vectores densos de 384 dimensiones destinados a calcular similitud coseno, agrupamiento (clustering) y búsqueda semántica ligera.

Se trata de un modelo basado en arquitectura BERT (familia MiniLM, con destilación de un transformer de 6 capas) con 22.713.728 parámetros, una longitud máxima de secuencia de 256 tokens y licencia Apache 2.0. Su relevancia práctica radica en que es un encoder pequeño, rápido y ampliamente utilizado como referencia en pipelines de recuperación y RAG, y este repositorio lo empaqueta con el layout completo (PyTorch, safetensors, ONNX, OpenVINO y la configuración de pooling `1_Pooling/`).

El repositorio no aporta entrenamiento propio ni ajustes: los pesos y los detalles de entrenamiento originales pertenecen a los autores de Sentence Transformers. Se publica con 0 descargas y 0 likes en el momento de la consulta, y el tamaño total del repositorio es de 0,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT / MiniLM (encoder transformer de 6 capas) |
| Parametros totales | 22.713.728 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (entradas mas largas se truncan) |
| Tipos de cuantizacion | no disponible (el repositorio incluye exportaciones ONNX y OpenVINO sin cuantizar de forma explicita) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch, safetensors, ONNX, TensorFlow, Rust, OpenVINO |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo BERT perteneciente a la familia MiniLM, con 6 capas y 22.713.728 parámetros, que produce embeddings de 384 dimensiones mediante una capa de pooling configurada en el subdirectorio `1_Pooling/`. La ventana de entrada está limitada a 256 tokens, por lo que cualquier texto más largo se trunca antes de la codificación.

No se dispone de información sobre el conjunto de datos de entrenamiento, el número de tokens, la composición del corpus ni sobre si se aplicaron técnicas de RLHF o DPO en la versión original. La model card indica explícitamente que los pesos y los detalles de entrenamiento pertenecen a los autores de Sentence Transformers y que las exportaciones a ONNX y OpenVINO se dejan sin modificar en sus subcarpetas para inferencia en CPU. Este repositorio es, por tanto, una réplica de distribución y no introduce innovaciones técnicas propias.

## Capacidades

- Generación de embeddings de frases y párrafos cortos en un espacio vectorial de 384 dimensiones.
- Similitud semántica (similitud coseno) entre pares de textos.
- Agrupamiento (clustering) de documentos o consultas por proximidad vectorial.
- Búsqueda semántica ligera sobre colecciones de texto.
- Extracción de características con soporte para PyTorch, TensorFlow, ONNX, OpenVINO y Rust.
- Compatibilidad con `text-embeddings-inference` y con endpoints compatibles según las etiquetas del Hub.
- Soporte de truncado automático a 256 tokens.
- No dispone de generación de texto, razonamiento generativo, tool calling, capacidades de agente, visión ni audio.

## Casos de uso

- Búsqueda semántica en documentación técnica: indexar fragmentos de documentación de hasta 256 tokens, generar sus embeddings y recuperar los pasajes más cercanos a una consulta mediante similitud coseno. El tamaño reducido del encoder permite reindexar colecciones medianas en CPU.
- Recuperación para pipelines RAG: usar el modelo como primer recuperador (retriever) de pasajes antes de pasar el contexto a un modelo generativo, aprovechando las exportaciones ONNX y OpenVINO para reducir la latencia en servidores sin GPU.
- Deduplicación de contenidos: calcular embeddings de titulares, descripciones de producto o tickets de soporte y agrupar por umbral de similitud coseno para detectar duplicados o casi duplicados.
- Clasificación zero-shot ligera: generar embeddings de etiquetas y de textos, y asignar cada texto a la etiqueta más cercana sin entrenar un clasificador supervisado.
- Motor de recomendación basado en contenido: representar ítems y preferencias del usuario en el mismo espacio de 384 dimensiones y ordenar candidatos por proximidad vectorial.
- Filtrado previo en moderación de contenido: agrupar mensajes por similitud para priorizar revisiones manuales o detectar repeticiones de plantillas de spam.
- Evaluación de similitud entre respuestas: comparar respuestas candidatas de un sistema con una respuesta de referencia en tareas de evaluación automática.
- Despliegue en entornos con recursos limitados: gracias a las exportaciones ONNX y OpenVINO y a sus 22,7 millones de parámetros, puede ejecutarse en CPU en servicios contenedorizados sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 22,7 millones de parámetros (unos 91 MB en FP32 y unos 45 MB en FP16), por lo que la huella de memoria es muy reducida; no se dispone de cifras medidas de VRAM para lotes grandes.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4060 o RTX 4090) es sobrada para inferencia en FP16, y también funciona en CPU.
- Cabe en GPU consumer: sí, con amplio margen, dado el reducido número de parámetros.
- Opciones de despliegue: `sentence-transformers`, PyTorch, TensorFlow, ONNX Runtime, OpenVINO, Rust, `text-embeddings-inference` y endpoints compatibles con el Hub. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible (son herramientas orientadas a modelos generativos, no a este encoder).
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Limitación de hardware derivada del contexto: la ventana de 256 tokens reduce el coste computacional por secuencia, pero obliga a trocear documentos largos antes de la codificación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension del embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| comrademalakar/all-MiniLM-L6-v2 | 22.713.728 | 256 tokens | 384 | Apache 2.0 | Hugging Face (mirror, 0 descargas) |
| sentence-transformers/all-MiniLM-L6-v2 | no disponible en la informacion | 256 tokens (segun la model card del mirror) | 384 | Apache 2.0 | Hugging Face (modelo base original) |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La única alternativa documentada en la información disponible es el modelo base original `sentence-transformers/all-MiniLM-L6-v2`, del que este repositorio es una copia. No se han proporcionado datos de benchmarks ni de otros modelos de la misma categoría para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Es una copia espejo sin mantenimiento declarado: los pesos y el entrenamiento pertenecen a los autores originales de Sentence Transformers, y el repositorio no indica revisión ni soporte activo (0 descargas y 0 likes en la consulta).
- Ventana de contexto de 256 tokens: los textos más largos se truncan, lo que puede degradar la calidad del embedding en documentos extensos.
- Riesgo de alucinación: no aplica en el sentido generativo, pero los embeddings no verifican hechos; la similitud semántica puede recuperar pasajes irrelevantes si el corpus es ruidoso.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un modelo derivado de BERT entrenado con datos web, pueden persistir sesgos del corpus original.
- Idiomas soportados: no disponibles en los metadatos; la model card no detalla cobertura lingüística.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de licencia; conviene conservar el aviso de copyright original al redistribuir.
- Advertencia de producción: al ser un mirror de un tercero, se recomienda fijar la revisión exacta del snapshot o, alternativamente, apuntar al repositorio original para garantizar trazabilidad y actualizaciones.
- Las exportaciones ONNX y OpenVINO se incluyen sin modificar y sin cuantización declarada; no se especifican niveles de precisión ni métricas de rendimiento de esas variantes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/comrademalakar/all-MiniLM-L6-v2
- Modelo base original: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
