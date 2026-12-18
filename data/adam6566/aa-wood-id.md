# adam6566/aa-wood-id

## Resumen

aa-wood-id es un modelo de clasificación de imágenes zero-shot derivado de BioCLIP (Imageomics), exportado a formato ONNX para su ejecución en dispositivo. Lo publica el usuario adam6566 como componente de visión del proyecto "A&A Woodworking Studio", orientado a la identificación de especies arbóreas a partir de fotografías de hojas, corteza y frutos. El modelo base, BioCLIP, es un vision foundation model entrenado sobre el árbol de la vida (taxonomía biológica) y publicado en CVPR 2024.

La relevancia de esta variante es práctica: el export a ONNX con cuantización mixta (int8 por canal, con la segunda capa MLP de cada bloque transformer en float16) reduce el peso a unos 116 MB, lo que permite inferencia offline en equipos modestos sin depender de servicios en la nube. El modelo mantiene una precisión cercana al original en float32: 64 % top-1 y 85 % top-3 frente a 64,5 % y 86,8 % del modelo completo, sobre 228 imágenes de validación de iNaturalist 2021 con 57 especies de madera de Norteamérica e importadas.

Es un modelo pequeño y especializado, no un LLM: genera embeddings de imagen de 512 dimensiones que se comparan contra embeddings de texto de las etiquetas de especies para clasificación zero-shot. Su interés radica en ser un ejemplo de destilación de un foundation model biológico a un artefacto ligero y desplegable.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16) de CLIP, exportado a ONNX |
| Parámetros totales | no disponible (el archivo ONNX pesa 115.940.819 bytes en cuantización mixta) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 224x224) |
| Tipos de cuantización | int8 por canal, con la segunda capa MLP de cada bloque en float16 |
| Idiomas soportados | no disponible (modelo de visión; las etiquetas de texto dependen del tokenizador de CLIP) |
| Licencia | MIT |
| Formato de pesos | ONNX (`wood-id-bioclip-b16-mixed-v1.onnx`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de BioCLIP, que a su vez se basa en CLIP ViT-B/16: un codificador de imagen transformer con parches de 16x16 y un codificador de texto acoplado mediante aprendizaje contrastivo. La entrada es `pixel_values` con forma [1, 3, 224, 224] y normalización OpenAI CLIP; la salida es `image_embeds` con forma [1, 512]. La clasificación zero-shot se realiza comparando el embedding de imagen con los embeddings de texto de los nombres de especie candidatos.

El entrenamiento original de BioCLIP (Stevens et al., CVPR 2024) se realizó sobre el dataset TreeOfLife-10M, con datos taxonómicos de iNaturalist y otras fuentes biológicas. Esta variante no ha sido reentrenada: es una conversión a ONNX con cuantización mixta. El autor indica que la cuantización apenas degrada la precisión respecto al modelo float32 (64 % vs 64,5 % top-1; 85 % vs 86,8 % top-3). No se dispone de más detalles sobre el proceso de conversión ni sobre hiperparámetros de cuantización.

## Capacidades

- Clasificación zero-shot de imágenes de árboles a partir de fotos de hojas, corteza y frutos.
- Generación de embeddings de imagen de 512 dimensiones compatibles con el espacio compartido de CLIP.
- Identificación de especies mediante comparación con embeddings de texto de etiquetas de especie (sin necesidad de reentrenamiento por especie nueva).
- Inferencia offline en dispositivo gracias al formato ONNX y al tamaño reducido del archivo.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un codificador de imagen, no un modelo generativo.
- Capacidades multilingües: no disponibles; dependen del tokenizador de texto de CLIP utilizado externamente.

## Casos de uso

- Identificación de especies en campo sin conexión: una aplicación móvil o de escritorio carga el ONNX y clasifica fotos de hojas o corteza contra una lista de especies candidatas, útil en zonas sin cobertura.
- Inventario forestal y auditoría de madera: comparar fotos de muestras contra un catálogo de especies para verificar la especie declarada en un lote de madera.
- Herramientas educativas de botánica: mostrar al usuario las tres especies más probables a partir de una foto, con la precisión top-3 del 85 % como base razonable para sugerencias.
- Filtrado previo en pipelines de visión: usar el embedding de 512 dimensiones como característica para un clasificador posterior o para búsqueda por similitud en una base de imágenes de árboles.
- Control de calidad en aserraderos o talleres: integración en una estación con cámara que capture una imagen y devuelva la especie candidata en tiempo real.
- Investigación y prototipado biológico: punto de partida ligero para experimentos de clasificación zero-shot de taxones, sin necesidad de GPU dedicada.
- Aplicaciones de jardinería y paisajismo: sugerir especies a partir de fotos de hojas en una app de escritorio con recursos limitados.

## Benchmarks y rendimiento

Datos proporcionados por el autor sobre 228 imágenes de validación de iNaturalist 2021 (57 especies de madera de Norteamérica e importadas):

| Métrica | Modelo cuantizado (ONNX) | Modelo float32 original |
|---|---|---|
| Top-1 accuracy | 64 % | 64,5 % |
| Top-3 accuracy | 85 % | 86,8 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; no aplican a un modelo de clasificación de imágenes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo ONNX pesa unos 116 MB, por lo que la huella en memoria es del orden de cientos de MB incluyendo activaciones.
- GPU recomendadas: no se especifican; al ser un ViT-B/16 con entrada 224x224, cualquier GPU con unos pocos GB de VRAM es suficiente.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores; también es viable en CPU.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), con soporte de ejecución en dispositivo; no se mencionan vLLM, llama.cpp ni Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aa-wood-id (este) | no disponible (ONNX de 116 MB) | Imagen 224x224, embedding 512 | 64 % top-1 / 85 % top-3 (57 especies) | MIT | Hugging Face, ONNX |
| imageomics/bioclip (base) | no disponible en la ficha | Imagen 224x224, embedding 512 | 64,5 % top-1 / 86,8 % top-3 (mismo conjunto) | MIT | Hugging Face |
| CLIP ViT-B/16 (OpenAI) | no disponible en la ficha | Imagen 224x224, embedding 512 | no disponible | MIT (según uso) | Hugging Face |

La comparativa se limita al modelo base y a CLIP ViT-B/16, que comparten arquitectura; no se dispone de datos de otros modelos especializados en identificación de especies arbóreas en la información proporcionada.

## Limitaciones y advertencias

- El modelo es una conversión ONNX de BioCLIP, no un modelo nuevo: su conocimiento taxonómico está limitado al entrenamiento original de BioCLIP.
- La precisión es moderada (64 % top-1): no es adecuada para identificación forense o certificación de especies sin verificación humana.
- Riesgo de confusión entre especies visualmente similares; el top-3 (85 %) es más fiable que el top-1.
- Solo se han evaluado 57 especies de madera de Norteamérica e importadas; el rendimiento en otras regiones o taxones no está documentado.
- No se especifican sesgos conocidos ni composición del dataset de evaluación más allá de iNaturalist 2021.
- Licencia MIT: permite uso comercial, pero el modelo base BioCLIP también es MIT y se debe mantener la atribución a Imageomics y a Stevens et al.
- No es un modelo generativo ni conversacional; no debe usarse para tareas de texto, razonamiento o agentes.
- El hash SHA-256 del archivo se proporciona en la model card; conviene verificarlo antes de desplegar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adam6566/aa-wood-id
- Modelo base BioCLIP: https://huggingface.co/imageomics/bioclip
- Paper BioCLIP (CVPR 2024): Stevens et al., "BioCLIP: A Vision Foundation Model for the Tree of Life" (referenciado en la model card; no se proporciona URL directa)
- No se han encontrado otros enlaces (repositorios, demos o blogs) en la información disponible.
