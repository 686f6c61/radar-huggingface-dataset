# latentdivergence/realvis6-inpaint-int8-onnx

## Resumen

realvis6-inpaint-int8-onnx es una exportación a ONNX con cuantización dinámica int8 del checkpoint de inpainting de Realistic Vision V6.0 B1, desarrollado originalmente por SG161222 y convertido por el usuario latentdivergence. El modelo resuelve la tarea de relleno fotorrealista de regiones enmascaradas (inpainting) y su propósito principal es ejecutarse íntegramente en dispositivo (CPU) en teléfonos Android, sin depender de servidores remotos.

La arquitectura subyacente es un UNet de Stable Diffusion 1.5 con 9 canales de entrada (latente, máscara y latente de la imagen enmascarada), lo que lo distingue del UNet de text-to-image del repositorio original. La conversión aplica cuantización dinámica (`quantize_dynamic`, pesos QInt8) únicamente al UNet; el text encoder y el VAE permanecen en fp32. El repositorio ocupa aproximadamente 1,69 GB, con un UNet int8 de 0,86 GB, un text encoder de 0,49 GB y los dos componentes del VAE sumando 0,34 GB.

Es relevante para quienes necesitan inpainting fotorrealista en entornos con recursos limitados, especialmente móviles, donde el formato ONNX y la cuantización int8 reducen el peso y permiten inferencia en CPU. No incluye VAE integrado en el pipeline de forma nativa, ya que el checkpoint base se publicó como `noVAE`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Stable Diffusion 1.5 (UNet de 9 canales para inpainting) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantización | int8 dinámica (QInt8) en UNet; fp32 en text encoder y VAE |
| Idiomas soportados | no disponible (prompts en inglés por herencia del modelo base) |
| Licencia | CreativeML OpenRAIL-M |
| Formato de pesos | ONNX (`model.onnx` + `model_int8.onnx.data`) |

## Arquitectura y entrenamiento

El modelo es una exportación derivada, no un entrenamiento nuevo. El UNet de 9 canales procede del checkpoint `Realistic_Vision_V6.0_NV_B1_inpainting.safetensors` del repositorio SG161222/Realistic_Vision_V6.0_B1_noVAE. La conversión se realizó en dos pasos: exportación de PyTorch a ONNX mediante `optimum` y cuantización dinámica a int8 con `quantize_dynamic` aplicada solo al UNet. No hubo reentrenamiento ni fusión de pesos.

La arquitectura es la de Stable Diffusion 1.5, un modelo de difusión latente con UNet, text encoder (CLIP) y VAE. Los 9 canales de entrada del UNet corresponden al latente de la imagen, la máscara y el latente de la imagen enmascarada, configuración propia de los pipelines de inpainting. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni si hubo fases de RLHF o DPO, ya que estos datos pertenecen al modelo base y no se detallan en la información proporcionada.

## Capacidades

- Inpainting fotorrealista: rellena regiones enmascaradas de una imagen de forma coherente con el contexto circundante.
- Generación de imágenes fotorrealistas: hereda la estética realista de Realistic Vision V6.0.
- Image-to-image: el pipeline declarado es image-to-image, con soporte para edición guiada por máscara.
- Ejecución en dispositivo: formato ONNX optimizado para CPU en Android, sin necesidad de GPU.
- Prompts en inglés: el text encoder CLIP funciona con instrucciones textuales en inglés.
- No soporta tool calling, agentes, razonamiento multi-paso ni otras capacidades de modelos de lenguaje.

## Casos de uso

- Edición de fotos en aplicaciones móviles: eliminar objetos no deseados o rellenar huecos en una imagen usando la máscara correspondiente, ejecutándose en CPU del teléfono gracias al UNet int8 de 0,86 GB.
- Restauración de fotografías antiguas: rellenar zonas dañadas o perdidas de una imagen escaneada proporcionando una máscara de las áreas a reconstruir.
- Retoque de producto en comercio electrónico: sustituir fondos o eliminar elementos distractores en imágenes de catálogo manteniendo coherencia fotorrealista.
- Aplicaciones de realidad aumentada sin conexión: generar contenido de relleno en tiempo real en dispositivos Android sin enviar imágenes a un servidor, útil por privacidad.
- Prototipado rápido de pipelines de inpainting: servir como referencia ONNX para validar flujos de edición de imagen antes de escalar a modelos mayores.
- Herramientas de accesibilidad: permitir a usuarios con conectividad limitada editar imágenes localmente, ya que el modelo no requiere red una vez descargado.
- Investigación sobre cuantización: comparar la calidad de un UNet int8 frente a su versión fp32 en tareas de inpainting sobre hardware de gama baja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el repositorio pesa 1,69 GB en disco; en ejecución en CPU se recomienda al menos 2-3 GB de RAM libre para cargar los cuatro grafos ONNX.
- GPU recomendadas: no es necesario GPU; el objetivo declarado es ejecución en CPU de Android. En escritorio puede ejecutarse en CPU sin problema.
- Cabe en GPU consumer: sí, cualquier GPU con más de 2 GB de VRAM puede alojar los grafos, aunque no es el caso de uso previsto.
- Opciones de despliegue: ONNX Runtime (CPU o con aceleración), integración en aplicaciones Android mediante ONNX Runtime Mobile. No se mencionan vLLM, llama.cpp ni Ollama, que no aplican a modelos de difusión.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Formato | Cuantización | Licencia | Enfoque |
|---|---|---|---|---|---|
| realvis6-inpaint-int8-onnx | SD 1.5 inpainting (9 canales) | ONNX | int8 (UNet) | CreativeML OpenRAIL-M | Móvil / CPU |
| SG161222/Realistic_Vision_V6.0_B1_noVAE | SD 1.5 | safetensors | fp16/fp32 | CreativeML OpenRAIL-M | Servidor / GPU |
| Stable Diffusion 1.5 inpainting (runwayml) | SD 1.5 inpainting | safetensors | fp16 | CreativeML OpenRAIL-M | Servidor / GPU |

La diferencia principal frente a los checkpoints originales es el formato ONNX int8 y la orientación a CPU móvil; la calidad fotorrealista depende del modelo base, no de esta conversión.

## Limitaciones y advertencias

- Es un trabajo derivado: no se registró el archivo fuente exacto ni la revisión usada en la conversión, lo que dificulta la trazabilidad.
- La cuantización int8 puede introducir degradación de calidad frente a la versión fp32, especialmente en detalles finos.
- El text encoder y el VAE están en fp32, por lo que el ahorro de tamaño se limita al UNet.
- El modelo base se publicó sin VAE; el pipeline requiere aportar un VAE compatible por separado.
- Licencia CreativeML OpenRAIL-M: las restricciones de uso de la Attachment A se heredan y no pueden eliminarse en redistribuciones posteriores. Es obligatorio revisarlas antes de uso comercial.
- Riesgo de sesgos y alucinaciones visuales heredado del modelo base: puede generar contenido inexacto o estereotipado en función del prompt.
- Prompts en inglés; no se garantiza buen rendimiento con otros idiomas.
- Sin métricas publicadas de rendimiento ni de calidad, por lo que la evaluación en producción debe hacerse empíricamente.
- El repositorio tiene 0 descargas y 0 likes, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/latentdivergence/realvis6-inpaint-int8-onnx
- Modelo base: https://huggingface.co/SG161222/Realistic_Vision_V6.0_B1_noVAE
- Repositorio de auditoría citado en la model card: revisión `9a857a696b9aabbf509073e0aa55ec8200b6ef7d`
