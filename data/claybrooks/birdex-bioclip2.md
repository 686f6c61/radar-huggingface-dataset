# claybrooks/birdex-bioclip2

## Resumen

`claybrooks/birdex-bioclip2` es una exportación a ONNX con cuantización int8 del codificador visual de BioCLIP 2, un modelo de visión-lenguaje especializado en biología desarrollado originalmente por el Imageomics Institute (Universidad Estatal de Ohio). El modelo base, `imageomics/bioclip-2`, emplea una arquitectura ViT-L/14 basada en CLIP para extraer representaciones de imágenes de organismos vivos y alinearlas con descripciones textuales de taxones.

El repositorio no entrena un modelo nuevo: es una copia sin cambios de `onnx/vision_model_quantized.onnx` procedente de `TomHarteveld/bioclip-2-vision-onnx`, convertida previamente a ONNX e int8. Su pipeline declarado es `image-feature-extraction` y produce vectores de 768 dimensiones a partir de imágenes RGB de 224x224 píxeles.

Su relevancia práctica radica en que permite ejecutar el codificador visual de BioCLIP 2 en entornos con recursos limitados, sin necesidad de PyTorch ni de una GPU dedicada, manteniendo un tamaño de fichero de aproximadamente 308 MB. Es un artefacto pensado para infraestructura de clasificación biológica, búsqueda de imágenes o anotación taxonómica de bajo coste.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ViT-L/14 (Vision Transformer, parche de 14x14) basado en CLIP, codificador visual de BioCLIP 2 |
| Parámetros totales | no disponible (el modelo base ViT-L/14 ronda los 300M en el codificador visual; no se especifica) |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada fija de 224x224 píxeles) |
| Tipos de cuantización | int8 (ONNX quantizado) |
| Idiomas soportados | no disponible (modelo de visión-lenguaje; el uso textual depende del modelo base en inglés) |
| Licencia | MIT |
| Formato de pesos | ONNX (`bioclip2-image-int8.onnx`) |

## Arquitectura y entrenamiento

El artefacto es el codificador visual de BioCLIP 2, un Vision Transformer ViT-L/14 que acepta imágenes RGB de 224x224 píxeles normalizadas con la media y la desviación estándar de OpenAI CLIP, y devuelve un embedding de imagen de 768 dimensiones. BioCLIP 2 parte del trabajo de CLIP y lo especializa en dominios biológicos mediante entrenamiento sobre datos de organismos y taxones.

Esta ficha no contiene información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas específicas del entrenamiento del modelo base. El repositorio solo documenta la conversión a ONNX int8, realizada por terceros (TomHarteveld), y el resultado es una exportación sin modificación (mismo SHA-256 que el fichero de origen).

Los detalles de arquitectura completos se documentan en el repositorio del modelo base `imageomics/bioclip-2` y en el código de referencia de Imageomics.

## Capacidades

- Extracción de características de imagen: genera embeddings de 768 dimensiones para cualquier imagen RGB de 224x224, utilizables en búsqueda por similitud, clustering o clasificación.
- Clasificación de imágenes biológicas: al emplearse junto con el codificador de texto y los prompts de taxones del modelo base, permite clasificar organismos en categorías taxonómicas.
- Prompts de texto para reconocimiento de especies: el modelo base está diseñado para tareas de clasificación de organismos mediante texto libre o consultas estructuradas.
- Integración en pipelines ONNX: ejecutable con ONNX Runtime, sin dependencia de PyTorch, útil en producción sobre CPU o GPU.
- Procesamiento por lotes: la entrada `pixel_values` acepta dimensión de batch `[n, 3, 224, 224]`.
- No incluye, por sí solo, capacidades de generación de texto, razonamiento, tool calling, visión generativa ni agentes.

## Casos de uso

- Clasificación taxonómica automática en plataformas de ciencia ciudadana: se procesan lotes de imágenes con `pixel_values` y se comparan los embeddings con vectores de texto de taxones para obtener etiquetas de especies.
- Búsqueda visual de organismos en catálogos de museos o herbarios: se indexan imágenes mediante embeddings de 768 dimensiones y se recuperan los ejemplares más similares por distancia coseno.
- Anotación de datasets de biodiversidad a bajo coste: al ser un modelo int8 de 308 MB ejecutable en CPU, permite etiquetar grandes volúmenes de imágenes en entornos sin GPU dedicada.
- Filtrado previo de imágenes en pipelines de monitoreo de fauna: el embedding sirve para agrupar o descartar capturas irrelevantes antes de un clasificador más costoso.
- Extracción de features para modelos downstream: los embeddings pueden alimentar clasificadores lineales o modelos de detección específicos del dominio biológico.
- Integración en aplicaciones de identificación asistida: combinando la extracción de features con un índice de vectores de taxones, se construye un servicio de sugerencia de especies en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de precisión, F1, latencia ni comparativas con otros modelos.

## Requisitos de hardware

- Tamaño del fichero de pesos: 308.165.132 bytes (aproximadamente 0,3 GB) en int8.
- VRAM estimada para inferencia: muy reducida; el modelo cabe en CPU y en GPU de gama baja. Se recomienda al menos 1 GB de memoria libre para procesar lotes pequeños.
- GPU recomendadas: cualquier GPU consumer (RTX 3050, RTX 4060, RTX 4090) es más que suficiente; también funciona en A100 o H100 sin aprovechamiento de las capacidades de memoria de dichas GPU.
- Cabe en GPU consumer y en CPU: sí, con ONNX Runtime. El tamaño int8 está pensado precisamente para despliegues ligeros.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), servicios basados en ONNX, integración en aplicaciones que carguen el grafo ONNX directamente. No es compatible con formatos GGUF ni con Ollama en su forma actual.
- Latencia y throughput estimados: no disponibles; dependen del hardware y del tamaño de lote.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `claybrooks/birdex-bioclip2` | no disponible (ViT-L/14 en modelo base) | Imagen 224x224, salida 768 | MIT | ONNX int8 | Hugging Face |
| `imageomics/bioclip-2` (modelo base) | ViT-L/14 | Imagen 224x224, salida 768 | MIT | PyTorch / safetensors (no especificado) | Hugging Face |
| `TomHarteveld/bioclip-2-vision-onnx` | ViT-L/14 | Imagen 224x224, salida 768 | MIT | ONNX (fp e int8) | Hugging Face |
| `openai/clip-vit-large-patch14` | alrededor de 300M en codificador visual | Imagen 224x224, salida 768 | MIT | PyTorch / ONNX | Hugging Face |

## Limitaciones y advertencias

- No es un modelo generativo: solo produce embeddings de imagen. No responde preguntas ni genera texto por sí mismo.
- Depende del codificador de texto del modelo base para tareas de clasificación; esta copia no lo incluye.
- La cuantización int8 puede introducir pérdida de precisión respecto al modelo en fp32; no se documenta la degradación concreta.
- El repositorio tiene 0 descargas y 0 likes, sin verificación comunitaria ni pruebas publicadas; conviene validar el rendimiento en el dominio de uso.
- No se declaran sesgos ni evaluación de robustez en la información disponible.
- El modelo está orientado a organismos vivos; la precisión fuera de ese dominio biológico no está garantizada.
- La licencia MIT se hereda del repositorio original; verificar los términos del modelo base y del codificador de texto asociado antes de uso comercial.
- El repositorio duplica el fichero de `TomHarteveld/bioclip-2-vision-onnx`; para producción conviene recurrir a la fuente original o al modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/claybrooks/birdex-bioclip2
- Modelo base: https://huggingface.co/imageomics/bioclip-2
- Origen de la conversión ONNX: https://huggingface.co/TomHarteveld/bioclip-2-vision-onnx
- Repositorio de código de BioCLIP 2: https://github.com/Imageomics/bioclip-2
