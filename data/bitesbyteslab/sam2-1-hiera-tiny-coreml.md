# BitesBytesLab/SAM2.1-Hiera-Tiny-CoreML

## Resumen

SAM2.1-Hiera-Tiny-CoreML es una exportación a Core ML del modelo de segmentación de imagen `facebook/sam2.1-hiera-tiny` de Meta FAIR, publicada por el usuario BitesBytesLab. El modelo original es un segmentador de imagen promptable (SAM 2.1) con backbone jerárquico Hiera, diseñado para generar máscaras de segmentación a partir de puntos, cajas delimitadoras o máscaras previas, y esta exportación lo adapta para su ejecución nativa en Apple Silicon (iOS 18+ / macOS 15+).

La contribución principal de esta ficha no es un modelo nuevo, sino una reingeniería del grafo para Core ML: una arquitectura estática de dos modelos (encoder de imagen y decoder de prompt+máscara fusionado) que elimina las formas dinámicas, evita las excepciones de E5RT, soporta refinamiento iterativo de máscara a 256×256 y devuelve las 4 máscaras de salida junto con las puntuaciones IoU y los logits de objeto. El resultado es un paquete de unos 0,1 GB con precisión FP16 pura, pensado para inferencia interactiva en el dispositivo.

El modelo base tiene 38,96 M de parámetros totales (31,44 M correspondientes a la segmentación de imagen), lo que lo sitúa en la gama "tiny" de la familia SAM 2.1. Es relevante ahora porque permite segmentación interactiva de alta calidad en dispositivos Apple sin conexión a la nube, con un coste de memoria reducido y compatibilidad con el Neural Engine y la GPU Metal de iOS 18.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer jerárquico Hiera (backbone) + PromptEncoder + MaskDecoder, exportado a Core ML como 2 modelos estáticos |
| Parametros totales | 38,96 M (31,44 M de segmentación de imagen) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); entrada de imagen 1024×1024 RGB; 16 slots de prompt estáticos |
| Tipos de cuantizacion | FP16 (única precisión del export) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | Core ML (`.mlmodelc` precompilado y `.mlpackage`) |

## Arquitectura y entrenamiento

El modelo base `facebook/sam2.1-hiera-tiny` emplea un backbone Hiera (jerárquico, con atención por ventanas) que produce mapas de características multiescala, seguido de un PromptEncoder que codifica puntos y cajas, y un MaskDecoder que fusiona las características de imagen con las del prompt para generar máscaras. Esta exportación divide esa arquitectura en dos modelos: un encoder de imagen (27,22 M de parámetros, 67,25 MB) que se ejecuta una vez por imagen a 1024×1024 y cachea tres mapas de características FP16 (`image_embedding` 1×256×64×64, `feats_s0` 1×32×256×256 y `feats_s1` 1×64×128×128, 8,39 MB en total), y un decoder fusionado (4,22 M de parámetros, 12,72 MB) que combina el PromptEncoder de 6K parámetros y el MaskDecoder de 4,21 M en un único paso interactivo estático.

Las innovaciones técnicas del export son notables: se sustituyen las formas dinámicas (`RangeDim`/`EnumeratedShapes`) por 16 slots de prompt fijos con una máscara `token_key_mask` de 44 bytes que usa `-10000.0` como valor de padding (equivalente a `exp(-10000) == 0` en FP16); se precalcula el `pos_embed` bicúbico en FP32 como buffer constante (error cero frente a la aproximación bilineal); se aplica normalización ImageNet exacta por canal dentro del grafo; se eliminan todas las capas `GELU` (sustituidas por un compuesto exacto `ane_gelu`), las `ConvTranspose2d` (reemplazadas por `1×1 Conv2d + pixel_shuffle`, con diferencia máxima de 5,96e-7 frente a PyTorch) y el matmul de hiperred de 65.536 longitudes (sustituido por un matmul 4D por filas con eje máximo 256); y se emite `ios18.scaled_dot_product_attention` fusionada. No se dispone de información sobre el dataset de entrenamiento del modelo base en la información proporcionada.

## Capacidades

- Segmentación de imagen interactiva a partir de puntos (foreground/background) y cajas delimitadoras.
- Refinamiento iterativo de máscara a 256×256 mediante `mask_input` opcional.
- Generación de las 4 máscaras de salida junto con las puntuaciones IoU y los logits de objeto por máscara.
- Ejecución en el dispositivo en Apple Silicon (iOS 18+ / macOS 15+), con soporte de Neural Engine y GPU Metal.
- Caché de características de imagen para reutilización entre múltiples clics o arrastres sobre la misma imagen.
- Soporte de hasta 16 prompts simultáneos por paso (puntos y cajas combinados).
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, audio ni tool calling.

## Casos de uso

- Edición de fotos en iOS: integración en apps de retoque para seleccionar objetos con un toque o un trazo y aplicar recortes o reemplazos de fondo, aprovechando la caché del encoder para responder de forma interactiva tras la primera inferencia.
- Anotación de datasets de visión por computador: uso del modelo en una app macOS para pregenerar máscaras a partir de clics y cajas, acelerando el etiquetado semántico o de instancias antes de la revisión humana.
- Segmentación en tiempo real en el dispositivo sin conexión: aplicaciones de campo (inspección, agricultura, documentación) que necesitan aislar regiones de una imagen sin enviar datos a la nube, gracias al paquete FP16 de 0,1 GB.
- Herramientas de accesibilidad: selección de regiones de la pantalla o de documentos escaneados mediante gestos, usando el decoder estático para procesar cada interacción con latencia baja en el Neural Engine.
- Procesamiento por lotes en macOS: pipelines que ejecutan el encoder una vez por imagen y aplican múltiples prompts con el decoder para generar máscaras candidatas de forma masiva.
- Investigación en segmentación promptable: banco de pruebas para comparar el comportamiento de SAM 2.1 tiny en hardware Apple frente a implementaciones PyTorch, con un contrato de E/S documentado (puntos, etiquetas, `token_key_mask`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el encoder ocupa 67,25 MB y el decoder 12,72 MB en FP16; las características cacheadas suman 8,39 MB por imagen.
- GPU recomendadas: Apple Silicon con GPU Metal (familias M1 en adelante) y Neural Engine de iOS 18+ / macOS 15+; no está pensado para GPU NVIDIA.
- Cabe en dispositivos consumer Apple: iPhone y iPad compatibles con iOS 18, y Macs con macOS 15 o superior.
- Opciones de despliegue: Core ML (`MLModel`) en apps iOS/macOS; los `.mlmodelc` están precompilados para iOS 18+ y los `.mlpackage` permiten recompilación.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAM2.1-Hiera-Tiny-CoreML (este) | 38,96 M | Imagen 1024×1024, 16 prompts | Core ML FP16 | apache-2.0 | Hugging Face |
| facebook/sam2.1-hiera-tiny | 38,96 M | Imagen 1024×1024 | safetensors (PyTorch) | apache-2.0 | Hugging Face |
| apple/coreml-sam2.1-tiny | no disponible | Imagen 1024×1024, formas dinámicas | Core ML (3 modelos) | no disponible | Hugging Face |

La diferencia frente a `apple/coreml-sam2.1-tiny` es arquitectónica: aquel usa tres modelos con formas dinámicas, mientras que este export usa dos modelos estáticos que evitan los fallos de propagación de formas de E5RT y reducen a la mitad la memoria intermedia entre modelos.

## Limitaciones y advertencias

- Modelo de visión: no procesa lenguaje ni genera texto; cualquier uso conversacional requiere un modelo adicional.
- Solo precisión FP16: no se ofrecen variantes cuantizadas a INT8/INT4, lo que limita el ahorro de memoria adicional.
- Dependencia de iOS 18+ / macOS 15+: no funciona en versiones anteriores ni en hardware no Apple.
- El refinamiento iterativo de máscara está limitado a 256×256 y a 16 prompts por paso; prompts adicionales requieren pasos sucesivos.
- No se han publicado evaluaciones de sesgo, robustez o tasas de alucinación de máscara para este export concreto.
- Aunque la licencia es apache-2.0, conviene verificar las condiciones del modelo base y de los datos de entrenamiento originales antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un export reciente sin validación comunitaria extensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BitesBytesLab/SAM2.1-Hiera-Tiny-CoreML
- Modelo base: https://huggingface.co/facebook/sam2.1-hiera-tiny
- Export previo de Apple: https://huggingface.co/apple/coreml-sam2.1-tiny
- Paper de SAM 2 (arXiv:2408.00714): https://arxiv.org/abs/2408.00714
