# inviolus/voxOCR

## Resumen

VoxHOD (publicado en Hugging Face como `inviolus/voxOCR`) es un detector de personas de muy pequeño tamaño diseñado específicamente para imágenes aéreas captadas por drones. Lo desarrolla el autor independiente inviolus y está pensado para ejecutarse en microcontroladores de la clase ESP32-S3, con un tamaño de fichero TFLite int8 de 197 KB y 136.547 parámetros en su variante principal, o 75 KB y 37.363 parámetros en la variante nano. El modelo resuelve el problema de la detección de personas en escenarios de búsqueda y rescate desde el aire, donde el cómputo y la energía disponibles a bordo son extremadamente limitados.

Arquitectónicamente sigue el enfoque CenterNet, anchor-free, con una backbone depthwise-separable que baja hasta stride 16 y una pequeña FPN que vuelve a subir hasta stride 4. La entrada es un tile RGB de 160×160 píxeles normalizado a `[-1, 1]` y la salida es una rejilla de 40×40×3 (heatmap de centros más `log(width)` y `log(height)`). Está entrenado desde cero sobre el conjunto HERIDAL de fotografías aéreas de terreno croata.

Su relevancia actual radica en que demuestra que la detección de personas en imágenes aéreas es viable en el extremo de la TinyML: el modelo cabe en un microcontrolador y se ha medido en una placa ESP32-P4 real, con latencias de 155,1 ms por tile (variantes heat-only) y 335,7 ms por tile (variantes con tamaño). No se ha probado aún en vuelo, según indica el propio autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CenterNet anchor-free con backbone depthwise-separable y FPN ligera (estilo PP-PicoDet) |
| Parámetros totales | 136.547 (variante principal v3); 37.363 (nano) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, entrada 160×160 RGB) |
| Tipos de cuantización | Float y full-int8 (QAT); ficheros TFLite int8 |
| Idiomas soportados | No aplica (modelo de visión) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Keras (.keras, .h5) y TensorFlow Lite (.tflite, int8) |

## Arquitectura y entrenamiento

La arquitectura es un detector CenterNet anchor-free. La backbone usa convoluciones depthwise-separables y reduce la resolución hasta stride 16; después una FPN pequeña vuelve a subir hasta stride 4. Solo emplea operaciones que cuantizan limpiamente y existen en TFLite Micro: Conv2D, DepthwiseConv2D, batch norm, ReLU, Add y upsampling por vecino más cercano. La salida es una rejilla de 40×40×3 donde el canal 0 es el heatmap de centros de persona (sigmoid) y los canales 1 y 2 son `log(width)` y `log(height)` de la caja en celdas de la rejilla. Las detecciones se obtienen como máximos locales del heatmap (max-pool 3×3) por encima de un umbral. Existen variantes "heat-only" con salida 40×40×1 que prescinden de los canales de tamaño.

El entrenamiento se realizó desde cero sobre HERIDAL (CC BY 3.0), con 1.391 fotos de entrenamiento, 155 de validación y 101 de test. Los tiles se cortan a 320, 480 y 640 px y se redimensionan a 160 para imitar distintas alturas de vuelo; se usan tiles centrados en personas, tiles aleatorios (mayoritariamente terreno vacío) y tiles CopyPaste con personas pegadas sobre otros fondos. La validación y el test cubren cada foto con una rejilla regular de recortes de 640 px: 5.425 tiles de validación (317 personas) y 3.507 de test (372 personas), con personas de unos 10 a 28 px de altura en el tile. La función de pérdida combina focal loss sobre el heatmap y 0,1 × L1 sobre el logaritmo del tamaño en los centros. La aumentación incluye volteos, giros de 90°, cambios de color, contraste, neblina, desenfoque y ruido de sensor. El entrenamiento es en float con decaimiento coseno del learning rate, seguido de entrenamiento consciente de cuantización (QAT). El autor documenta también recetas de poda (70% de ancho), self-distillation con ensemble de tres modelos (HSD) y Model Soup.

## Capacidades

- Detección de personas en imágenes aéreas cenitales (cámara mirando hacia abajo) sobre tiles de 160×160 RGB.
- Localización de centros de persona mediante heatmap y estimación del tamaño de la caja en las variantes con canales de tamaño.
- Ejecución en microcontroladores de la clase ESP32-S3 y ESP32-P4 gracias a su tamaño (75–197 KB en int8).
- Inferencia en navegador mediante WebAssembly (demo en Hugging Face Spaces).
- Diseño orientado a búsqueda y rescate (search and rescue) desde dron.
- No lee texto: el OCR se mantiene en un modelo hermano separado (InviolusOCR).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; es un modelo puramente visual de detección de objetos.

## Casos de uso

- Búsqueda y rescate con dron: el modelo procesa tiles de 160×160 de una cámara cenital y marca los puntos donde hay personas, de modo que el dron pueda señalizar zonas que merecen una inspección más cercana. Es el uso para el que se ha entrenado y medido.
- Vigilancia de áreas remotas con cómputo a bordo: al caber en un ESP32-S3/P4, permite detectar personas sin enviar vídeo a la nube, reduciendo consumo de energía y ancho de banda.
- Triaje previo en pipelines de imágenes aéreas: actuar como primer filtro barato que descarta tiles vacíos antes de pasar los candidatos a un modelo mayor como VoxScout (EfficientNet-B0).
- Monitorización de zonas costeras y offshore: existe una variante específica (VoxHOD-Offshore) para este dominio.
- Aplicaciones subacuáticas en fase alfa: la variante VoxHOD-Subsea amplía el enfoque a entornos submarinos.
- Demostraciones educativas de TinyML: el modelo y su toolchain (preparación de datos, entrenamiento, QAT, exportación y barrido de umbrales) sirven como ejemplo completo de despliegue de detección de objetos en microcontrolador.
- Procesamiento en navegador sin servidor: la demo en WASM permite probar la detección localmente en el cliente, útil para validación rápida o herramientas de campo.

## Benchmarks y rendimiento

El autor reporta evaluación en el conjunto de test de HERIDAL, así como comprobaciones externas en un clip de WiSARD y en 4.000 tiles vacíos de NOMAD de otra cámara. También reporta medidas de velocidad y memoria en una placa ESP32-P4 (rev v1.3):

| Métrica | Valor |
|---|---|
| Latencia por tile (FN_HSD, heat-only) | 155,1 ms |
| Arena de memoria (FN_HSD) | 211,9 KB |
| Latencia por tile (FV_HSD) | 335,7 ms |
| Arena de memoria (FV_HSD) | 323,4 KB |
| Tamaño del fichero int8 (v3) | 197 KB |
| Tamaño del fichero int8 (nano) | 75 KB |

No se han publicado en la información disponible cifras de precisión (mAP, recall, precisión) sobre HERIDAL ni comparaciones numéricas con otros detectores.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el modelo está pensado para ejecutarse en microcontrolador. En GPU, el consumo de memoria es mínimo (fichero de 75–197 KB más buffers de activación).
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU, en navegador vía WASM y en microcontroladores ESP32-S3/ESP32-P4.
- Cabe en consumer GPU y en cualquier CPU moderna; el objetivo declarado es caber en un microcontrolador de la clase ESP32-S3.
- Opciones de despliegue: TensorFlow Lite / TFLite Micro, Keras, WebAssembly (demo en Hugging Face Spaces). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 155,1 ms por tile (FN_HSD) y 335,7 ms por tile (FV_HSD) medidos en ESP32-P4 rev v1.3, con arenas de 211,9 KB y 323,4 KB respectivamente.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Licencia | Despliegue objetivo |
|---|---|---|---|---|
| VoxHOD (v3) | 136.547 | 160×160 RGB | CC BY 4.0 | ESP32-S3/P4, TFLite int8 |
| VoxHOD nano | 37.363 | 160×160 RGB | CC BY 4.0 | ESP32-S3/P4, TFLite int8 |
| VoxScout | No disponible | No disponible | No disponible | EficienteNet-B0, mayor capacidad |
| InviolusOCR | No disponible | No disponible | No disponible | OCR de líneas en turco |

No se dispone en la información proporcionada de datos de parámetros, contexto ni rendimiento de VoxScout e InviolusOCR más allá de su existencia y su enfoque; se citan como proyectos hermanos del mismo autor. No hay comparación numérica con otros detectores aéreos de la literatura.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente sobre HERIDAL (terreno croata); su generalización a otros terrenos, altitudes o cámaras no está cuantificada en la información disponible, aunque el autor reporta comprobaciones externas en WiSARD y NOMAD.
- No se ha probado en vuelo: todas las medidas son en banco con una placa ESP32-P4.
- El tamaño de persona esperado en el tile es de unos 10 a 28 px; personas mucho más grandes o más pequeñas pueden quedar fuera del régimen de entrenamiento.
- No detecta texto ni realiza OCR; para texto hay que usar el modelo hermano InviolusOCR.
- No tiene capacidades de lenguaje, razonamiento, tool calling ni agentes.
- Riesgo de falsos positivos en terrenos con formas que recuerden a personas; el autor incluye validación con miles de tiles vacíos de NOMAD, pero no se ofrecen cifras de tasa de falsos positivos en la información disponible.
- Licencia CC BY 4.0: permite uso comercial con atribución; conviene revisar los términos exactos antes de integrarlo en producción.
- Las variantes Subsea están marcadas como alfa.
- El repositorio en Hugging Face figura con tamaño 0.0 GB y muy pocas descargas (1.579) y likes (1), lo que sugiere un proyecto joven y con poca validación externa por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inviolus/voxOCR
- Demo en navegador (Hugging Face Space): https://huggingface.co/spaces/inviolus/voxhod-demo
- Variante Terra: https://huggingface.co/inviolus/VoxHOD
- Variante Offshore: https://huggingface.co/inviolus/VoxHOD-Offshore
- Variante Subsea (alfa): https://huggingface.co/inviolus/VoxHOD-Subsea
- Repositorio InviolusOCR: https://github.com/ErdemWilkinson/InviolusOCR
- Proyecto VoxScout: https://github.com/ErdemWilkinson/VoxScout
- Conjunto de datos HERIDAL: https://zenodo.org/records/5662351
