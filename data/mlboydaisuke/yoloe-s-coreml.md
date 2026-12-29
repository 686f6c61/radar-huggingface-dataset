# mlboydaisuke/YOLOE-S-CoreML

## Resumen

YOLOE-S-CoreML es una conversión a Core ML del detector de objetos de vocabulario abierto YOLOE-S, desarrollado originalmente por el grupo THU-MIG (Universidad de Tsinghua) en 2025. El modelo combina detección de objetos zero-shot con segmentación de instancias: permite introducir cualquier texto como consulta ("persona", "carretilla elevadora", "taza de café") y obtener cajas delimitadoras y máscaras sin una lista fija de clases.

La conversión la firma mlboydaisuke (Daisuke Majima, john-rocky) y está orientada a inferencia en dispositivo en iPhone, iPad y Mac mediante Core ML. Una característica técnica destacable es que el detector emite un embedding de región por ancla y la similitud región-texto se calcula en el cliente, de modo que cambiar la consulta de texto no obliga a volver a ejecutar la rama de imagen: solo requiere una multiplicación de matrices contra los embeddings de texto en caché.

El paquete está dividido en tres modelos Core ML (detector, codificador de texto MobileCLIP-BLT y cabecera de representación) que se ejecutan en secuencia desde Swift. El tamaño total de descarga es de 133 MB y requiere como mínimo iOS 17.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLOE-S (detector YOLO de vocabulario abierto con cabecera de embeddings de región) + MobileCLIP-BLT para texto, convertido a Core ML |
| Parámetros totales | no disponible (la variante "S" de YOLOE es la pequeña; el repo ocupa 0,1 GB en pesos Core ML) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | no disponible de forma explícita; los paquetes Core ML se verificaron con precisión FP16 (se menciona overflow en FP16 en atención) |
| Idiomas soportados | no disponible (las consultas de texto se procesan con MobileCLIP; el idioma de las etiquetas no está documentado) |
| Licencia | AGPL-3.0 (heredada del proyecto upstream) |
| Formato de pesos | Core ML (.mlpackage, empaquetado en .zip); 3 paquetes: `yoloe_detector_s`, `mobileclip_blt_text`, `reprta_s` |

## Arquitectura y entrenamiento

El modelo upstream es YOLOE-S, un detector YOLO de vocabulario abierto con segmentación de instancias. En lugar de una cabecera de clasificación con clases fijas, el detector produce un embedding de región por ancla; la correspondencia con la consulta de texto se resuelve comparando ese embedding con el embedding de texto generado por MobileCLIP-BLT. La rama de imagen es independiente del texto, lo que permite cambiar la etiqueta consultada sin repetir la inferencia visual completa.

La conversión a Core ML se realizó con `coremltools` y se verificó con `compute_units = .all`. Los tres paquetes son sin estado: toda la secuenciación y el buffering deben gestionarse en el código Swift del cliente. Durante la conversión se documentaron problemas de overflow en FP16 (especialmente en atención), límites de buffer de la Neural Engine (ANE) y manejo de stride. No se dispone de datos sobre el conjunto de entrenamiento, número de tokens ni procesos de RLHF/DPO en la información proporcionada.

## Capacidades

- Detección de objetos de vocabulario abierto (zero-shot) a partir de consultas de texto arbitrarias.
- Segmentación de instancias: devuelve máscaras además de cajas delimitadoras.
- Codificación de texto mediante MobileCLIP-BLT para generar embeddings de consulta.
- Inferencia en dispositivo en Apple Silicon (iPhone, iPad, Mac) sin conexión a red.
- Cambio de consulta sin re-ejecutar el detector de imagen (similitud calculada en cliente).
- Ejecución secuencial de tres modelos Core ML desde Swift.
- No incluye capacidades de lenguaje generativo, tool calling ni razonamiento multi-paso (es un modelo de visión).

## Casos de uso

- Detección en aplicaciones iOS sin red: una app de cámara puede detectar objetos definidos por el usuario (por ejemplo "extintor" o "señal de salida") localmente, útil en entornos sin conectividad o con requisitos de privacidad.
- Segmentación de instancias en tiempo de ejecución: permite aislar objetos concretos en la imagen capturada para recortes, edición o medición, con máscaras por instancia y sin entrenamiento adicional.
- Automatización de inventario o inspección en Mac: procesar lotes de imágenes para localizar productos o defectos definidos por texto, aprovechando que cambiar la consulta no exige reprocesar la imagen.
- Clasificación y localización de contenido en galerías fotográficas: filtrar fotos por etiqueta de texto generada dinámicamente, sin un catálogo cerrado de clases.
- Prototipado de funcionalidades de visión en Xcode: integrar el .mlpackage en un target y probar consultas de texto sobre la cámara en cuestión de minutos.
- Asistencia en accesibilidad: describir la presencia y ubicación de objetos nombrados por el usuario (por ejemplo "taza", "mochila") en una escena, con salida de cajas y máscaras para guía.
- Detección de objetos específicos en aplicaciones de campo (obras, agricultura, logística): el operador escribe el nombre del objeto y el modelo lo localiza en la imagen capturada en el dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- GPU/ANE: el modelo se verificó con `compute_units = .all` (CPU + GPU + ANE). Cambiar la configuración puede alterar la precisión numérica o causar fallos en GPU.
- Plataforma mínima: iOS 17.0 en iPhone/iPad; también ejecutable en Mac con Apple Silicon mediante Core ML.
- VRAM/memoria: no disponible de forma explícita; la documentación advierte de que mantener dos modelos Core ML grandes residentes a la vez provocará OOM en un iPhone, por lo que hay que cargar los tres paquetes de uno en uno y liberar cada uno tras copiar las salidas.
- Tamaño de descarga: 133 MB totales (detector 18 MB, text encoder 112 MB, reprta_s 4 MB).
- Opciones de despliegue: Core ML nativo en Swift; el modelo también está disponible en la app Models Zoo de la App Store sin compilación propia.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Formato/plataforma | Comentario |
|---|---|---|---|---|
| YOLOE-S-CoreML | Detección + segmentación zero-shot | AGPL-3.0 | Core ML (Apple) | Conversión on-device, 133 MB, iOS 17+ |
| THU-MIG/yoloe (upstream) | Detección + segmentación zero-shot | AGPL-3.0 | PyTorch | Original; requiere Python y GPU/CPU |
| YOLO-World | Detección zero-shot | AGPL-3.0 (según repositorio) | PyTorch | Solo detección, sin segmentación de instancias |
| Grounding DINO | Detección guiada por texto | Apache-2.0 / otras según variante | PyTorch | Pensado para servidor, no on-device |

No se dispone de datos comparativos de rendimiento publicados en la información proporcionada.

## Limitaciones y advertencias

- Licencia AGPL-3.0: uso comercial posible pero con obligaciones de copyleft fuerte; es imprescindible revisar implicaciones antes de distribuir una app.
- Dependencia de Core ML y Apple Silicon: no es portable a Android, Linux ni Windows sin reconversión.
- Gestión manual de memoria: cargar los tres modelos simultáneamente provoca OOM en iPhone; la secuenciación y el buffering son responsabilidad del desarrollador.
- Precisión ligada a `compute_units`: cambiar la configuración de conversión puede provocar overflow en FP16 o fallos en GPU.
- Riesgo de alucinación en etiquetas: al ser zero-shot, la consulta de texto mal formulada o poco representada en el vocabulario de MobileCLIP puede producir detecciones incorrectas o ausentes.
- Segmentación de instancias en modelo pequeño ("S"): la calidad de las máscaras puede degradarse en escenas con muchas instancias solapadas.
- Idioma de las consultas de texto no documentado; el vocabulario de MobileCLIP está mayoritariamente en inglés.
- No es un modelo de lenguaje: no genera texto, no hace razonamiento multi-paso ni soporta tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/YOLOE-S-CoreML
- Upstream (THU-MIG/yoloe): https://github.com/THU-MIG/yoloe
- Repositorio CoreML-Models: https://github.com/john-rocky/CoreML-Models
- Notas de conversión Core ML: https://github.com/john-rocky/CoreML-Models/blob/master/docs/coreml_conversion_notes.md
- App de ejemplo YOLOEDemo: https://github.com/john-rocky/CoreML-Models/tree/master/sample_apps/YOLOEDemo
- App Models Zoo en App Store: https://apps.apple.com/app/id6762083207
- Colección Core ML Model Zoo: https://huggingface.co/collections/mlboydaisuke/core-ml-model-zoo-6a7078dc888e7b13efd35631
- Solicitudes de conversión on-device: https://github.com/john-rocky/on-device-requests
- Paper referenciado (arXiv 2503.07465): https://arxiv.org/abs/2503.07465
