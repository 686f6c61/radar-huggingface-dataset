# frameleaf/ViT-SO400M-16-SigLIP2-512__webli

## Resumen

ViT-SO400M-16-SigLIP2-512\_\_webli es un repositorio de pesos en formato ONNX publicado por el usuario frameleaf, que empaqueta una exportación del modelo SigLIP 2 SO400M/16-512 entrenado sobre el dataset WebLI por Google. La model card es mínima: se limita a indicar que son los ficheros usados por la aplicación Frameleaf, la licencia Apache-2.0 y la atribución a SigLIP 2 SO400M/16-512 (WebLI) de Google, obtenido vía OpenCLIP y exportado a ONNX por el proyecto Immich.

Se trata, por tanto, de un codificador de visión-lenguaje de tipo ViT con parcheo de 16 y resolución de entrada de 512 píxeles, no de un modelo generativo de texto. Su problema de uso típico es la búsqueda y clasificación de imágenes mediante similitud de embeddings, como el indexado de bibliotecas fotográficas personales que realiza la aplicación mencionada. Es relevante para desarrolladores que quieran reutilizar el encodificador de imagen de SigLIP 2 en un pipeline ONNX sin depender del formato original de PyTorch.

El repositorio ocupa 14,4 GB y acumula 0 descargas y 0 likes en el momento de la consulta, lo que indica un artefacto recién creado y sin validación comunitaria. No consta tamaño de parámetros, longitud de contexto ni idiomas en los metadatos proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (Vision Transformer) SO400M con parcheo de 16, familia SigLIP 2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de codificacion; no aplica ventana de contexto generativa) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (la familia SigLIP 2 es multilingue, pero no esta declarado en el repo) |
| Licencia | Apache-2.0 (segun la model card) |
| Formato de pesos | ONNX |
| Resolucion de entrada | 512 px (indicado en el nombre del modelo) |
| Tamano del repositorio | 14,4 GB |
| Pipeline declarado | no disponible |

## Arquitectura y entrenamiento

El nombre del modelo identifica la arquitectura como ViT-SO400M/16-512 de SigLIP 2: un Vision Transformer de la familia "shape-optimized" 400M con parches de 16x16 y entrada de 512 píxeles. Según la model card, los pesos proceden del checkpoint SigLIP 2 SO400M/16-512 entrenado por Google sobre el conjunto WebLI, accesible a través de OpenCLIP, y fueron exportados a ONNX por el proyecto Immich.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO (no aplicable a un codificador) ni innovaciones técnicas específicas más allá de las atribuidas a la familia SigLIP 2. Tampoco se documenta el procedimiento exacto de exportación ONNX ni si se incluye únicamente el encodificador de imagen o también el de texto.

## Capacidades

- Codificación de imágenes a embeddings vectoriales en formato ONNX.
- Comparación imagen-texto y búsqueda semántica mediante similitud de embeddings, asumiendo la disponibilidad del encodificador de texto correspondiente de SigLIP 2.
- Indexación y búsqueda visual en bibliotecas de imágenes (caso declarado: la aplicación Frameleaf).
- Extracción de características visuales para clasificación lineal o zero-shot.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles en el repositorio, aunque la familia SigLIP 2 es multilingüe.
- Capacidades especiales (modo thinking, audio, visión generativa): no disponibles.

## Casos de uso

- Búsqueda de fotos personales por similitud visual: indexar un archivo de imágenes generando embeddings con este modelo ONNX y consultar vecinos más cercanos para recuperar instantáneas similares; encaja con el caso para el que el propio autor lo distribuye (Frameleaf).
- Etiquetado zero-shot de catálogos de producto: calcular embeddings de las imágenes y de una lista de etiquetas de texto, y asignar categorías por similitud coseno sin entrenamiento adicional.
- Moderación y filtrado de contenido en un backend con ONNX Runtime: el formato ONNX permite ejecutar el encodificador en entornos sin PyTorch y con dependencias reducidas.
- Deduplicación de imágenes: comparar embeddings para detectar duplicados, recortes o ráfagas de fotos en bibliotecas grandes.
- Búsqueda visual en herramientas de gestión documental: recuperar documentos escaneados por imagen consultada o por contenido visual cuando el OCR no es suficiente.
- Sistemas de recomendación de imagen: usar los embeddings como entrada de un ranqueador o de un índice aproximado (FAISS, hnswlib) para sugerir imágenes afines.
- Integración en aplicaciones de escritorio y móviles con Runtime de ONNX: al estar exportado a ONNX, es viable en despliegues donde PyTorch native no se quiere distribuir; el rendimiento real dependerá del proveedor de ejecución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio pesa 14,4 GB, valor que orienta sobre el tamaño en disco de la exportación, pero la model card no especifica el tamaño del tensor principal ni la cuantización.
- GPU recomendadas: no disponible. Por tamaño del repo, la inferencia en FP32 o FP16 previsiblemente no cabe en GPU de consumo de gama media, pero no hay confirmación en los datos.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: ONNX Runtime; otras opciones (vLLM, TGI) no están documentadas y no se ajustan a un encodificador de visión.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Formato | Licencia | Parametros | Contexto | Disponibilidad |
|---|---|---|---|---|---|
| ViT-SO400M-16-SigLIP2-512\_\_webli (este repo) | ONNX | Apache-2.0 | no disponible | no aplica | Repo HF con 0 descargas |
| SigLIP 2 SO400M/16-512 original (Google / OpenCLIP) | safetensors (PyTorch) | Apache-2.0 | no disponible en esta ficha | no aplica | Disponible vía OpenCLIP y Hugging Face |
| Exportaciones ONNX del proyecto Immich | ONNX | Apache-2.0 (origen) | no disponible | no aplica | Disponible en el proyecto Immich |

Como referencia de categoría (encodificadores visión-lenguaje multilingües de escala comparable), la familia SigLIP 2 es la alternativa directa al propio modelo; no se dispone de datos cuantitativos del repositorio para comparar rendimiento.

## Limitaciones y advertencias

- La model card es mínima: no documenta tamaño de tensor, licencia de la exportación más allá de la atribución Apache-2.0, ni idiomas.
- No hay aviso explícito sobre si el paquete contiene solo el encodificador de imagen o también el de texto, lo que condiciona cualquier uso de búsqueda imagen-texto.
- Repositorio sin descargas ni likes: no existe validación comunitaria sobre la integridad de los pesos ONNX.
- 14,4 GB de repositorio pueden incluir el modelo en precisión completa; no consta si hay variantes cuantizadas.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; como encoder visual, los sesgos dependerán del dataset WebLI original.
- Licencia Apache-2.0 según la model card; conviene verificar el cumplimiento de las condiciones de atribución exigidas por el modelo de origen.
- Restricciones de idioma y contexto: no documentadas; la alineación multilingüe, si existe, proviene de la familia SigLIP 2, no de una garantía de este repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/frameleaf/ViT-SO400M-16-SigLIP2-512__webli
- Aplicación referida por el autor: https://frameleaf.app
- Modelo de origen (SigLIP 2 SO400M/16-512, WebLI) vía OpenCLIP: no disponible como enlace en la información proporcionada
- Proyecto Immich (exportación a ONNX): no disponible como enlace en la información proporcionada
- Paper de SigLIP 2, blog oficial y demos: no disponibles en la información proporcionada
