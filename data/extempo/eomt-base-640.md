# Extempo/eomt-base-640

## Resumen

EoMT Base 640 es una conversión a Core ML del modelo EoMT Base (COCO panoptic) desarrollado por el Mobile Perception Systems Lab de la Universidad Tecnológica de Eindhoven (TU Eindhoven). Se trata de un modelo de segmentación de imágenes basado en Vision Transformer (ViT) que unifica la segmentación semántica y de instancias en una sola arquitectura, según el artículo "Your ViT is Secretly an Image Segmentation Model" (CVPR 2025). El modelo original opera con entradas de 640 × 640 píxeles y una escala de 2x en el backbone.

Esta versión concreta, publicada por Extempo, ha sido convertida con coremltools a precisión media (half precision) para su uso en la aplicación Extempo en macOS, donde identifica objetos y regiones en imágenes (pared, suelo, persona, taza, etc.) para archivos analizados de antemano. El modelo produce una única salida `scores` de forma [1, 133, h, w] que representa la probabilidad de cada una de las 133 clases del dataset COCO panoptic por píxel. La conversión no implica reentrenamiento y mantiene la licencia MIT del modelo original.

Su relevancia radica en que permite ejecutar segmentación panóptica de alta calidad directamente en dispositivos Apple mediante Core ML, sin necesidad de infraestructura de servidor, lo que facilita su integración en aplicaciones de escritorio con procesamiento local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) para segmentación panóptica (EoMT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 640 × 640) |
| Tipos de cuantizacion | half precision (FP16) en la conversión Core ML |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | MIT |
| Formato de pesos | Core ML (.mlpackage, weight.bin) |
| Entrada | Imagen de 640 × 640 píxeles |
| Salida | Tensor `scores` [1, 133, h, w] (133 clases COCO panoptic) |
| Tamano del repo | 0,2 GB |
| Libreria | coreml |

## Arquitectura y entrenamiento

EoMT (Encoder-only Mask Transformer) es una arquitectura basada en Vision Transformer que reformula la segmentación de imágenes como una tarea de predicción de máscaras directamente desde el encoder, sin necesidad de un decoder separado ni de mecanismos de consulta (queries) complejos. El modelo original fue entrenado sobre el dataset COCO panoptic, que cubre 133 clases (cosas y stuff) con anotaciones panópticas. La variante aquí presentada corresponde a la configuración "base" con resolución de entrada de 640 × 640 y un factor de escala 2x en el backbone.

La conversión a Core ML se realizó con coremltools en precisión media (FP16), sin reentrenamiento. El resultado es un paquete `.mlpackage` con un único tensor de salida `scores` que contiene, para cada píxel, la distribución de probabilidad sobre las 133 clases. Los nombres de las clases se almacenan como JSON en los metadatos del modelo bajo la clave `extempo.labels`. No se dispone de información detallada sobre el número exacto de tokens de entrenamiento, la composición completa del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables en un modelo de segmentación).

## Capacidades

- Segmentación panóptica de imágenes: asigna a cada píxel una clase entre 133 categorías COCO (objetos "thing" e "stuff").
- Segmentación semántica y de instancias de forma unificada en una sola pasada.
- Procesamiento local en dispositivos Apple mediante Core ML, sin conexión a servidor.
- Entrada de imagen de 640 × 640 píxeles con salida de mapa de puntuaciones por clase.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente visual).
- No dispone de modo de razonamiento (thinking) ni capacidades de audio o vídeo.

## Casos de uso

- Organización automática de fotos en macOS: la aplicación Extempo analiza archivos de imagen de antemano y etiqueta regiones (pared, suelo, persona, taza) para facilitar búsqueda y clasificación local sin subir datos a la nube.
- Edición de imágenes asistida: el mapa de segmentación por píxel permite seleccionar objetos o regiones concretas (por ejemplo, aislar una persona o un mueble) para aplicar retoques o fondos transparentes.
- Accesibilidad visual: descripción de escenas mediante la identificación de las clases presentes y su localización espacial, útil en aplicaciones de lectura de escenas para personas con discapacidad visual.
- Análisis de contenido en aplicaciones de escritorio: detección de objetos y superficies en capturas o documentos escaneados para indexación y archivado inteligente.
- Preprocesado para pipelines de visión: generar máscaras panópticas que alimenten etapas posteriores (reconocimiento, medición de áreas, conteo de objetos) en flujos locales.
- Prototipado de aplicaciones de visión en Apple Silicon: al estar en formato Core ML, permite integrar segmentación panóptica en apps Swift/SwiftUI con latencia baja y sin dependencias de servidor.
- Análisis de interiores: identificación de superficies (pared, suelo, techo) y objetos (muebles, electrodomésticos) para aplicaciones de diseño de interiores o inventario doméstico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el paquete de pesos ocupa aproximadamente 187 MB (weight.bin de 187.341.760 bytes) en FP16, por lo que la inferencia requiere menos de 1 GB de memoria en el dispositivo.
- GPU recomendadas: cualquier Mac con Apple Silicon (M1 o superior) o dispositivos Apple compatibles con Core ML; no se especifican requisitos de GPU dedicada NVIDIA.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada; no está pensado para GPUs NVIDIA.
- Opciones de despliegue: Core ML (coremltools), integración nativa en macOS/iOS mediante el framework Core ML; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión en Core ML).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EoMT Base 640 (Core ML, Extempo) | no disponible | Imagen 640 × 640 | Segmentación panóptica (133 clases COCO) | MIT | Hugging Face (Core ML) |
| tue-mps/coco_panoptic_eomt_base_640_2x | no disponible | Imagen 640 × 640 | Segmentación panóptica (133 clases COCO) | MIT | Hugging Face (original) |
| Mask2Former (referencia) | no disponible | Variable | Segmentación panóptica/semántica/instancias | no disponible | Repositorios académicos |
| SegFormer (referencia) | no disponible | Variable | Segmentación semántica | no disponible | Hugging Face |

La comparativa se limita al modelo original del que deriva esta conversión, ya que no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo específico de visión: no genera texto, no razona ni soporta instrucciones en lenguaje natural.
- Entrada fija de 640 × 640 píxeles: imágenes de otra resolución deben redimensionarse, lo que puede afectar a la precisión en objetos pequeños.
- Limitado al conjunto de 133 clases de COCO panoptic; no reconoce categorías fuera de ese vocabulario.
- Conversión a FP16: puede introducir pequeñas pérdidas de precisión respecto al modelo original en FP32.
- Dependencia de Core ML y del ecosistema Apple: no es portable a entornos Linux/Windows sin reconversión.
- Sesgos heredados del dataset COCO (posible infrarrepresentación de ciertas categorías y contextos).
- Riesgo de errores de segmentación en escenas complejas, oclusiones o condiciones de iluminación adversas.
- Licencia MIT: permite uso comercial, pero se recomienda conservar el aviso de copyright incluido en el archivo LICENSE.
- El modelo se distribuye "tal cual", sin garantía; la model card indica que la aplicación Extempo lo descarga bajo petición desde Ajustes ▸ Modelos.

## Enlaces

- Hugging Face (esta conversión): https://huggingface.co/Extempo/eomt-base-640
- Modelo original: https://huggingface.co/tue-mps/coco_panoptic_eomt_base_640_2x
- Repositorio de código EoMT: https://github.com/tue-mps/eomt
- Artículo: "Your ViT is Secretly an Image Segmentation Model" (CVPR 2025)
