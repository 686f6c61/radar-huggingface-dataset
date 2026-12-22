# inviolus/voxOCR

## Resumen

VoxHOD (identificado en el repositorio de Hugging Face como `inviolus/voxOCR`) es un detector de personas muy ligero para imágenes aéreas, diseñado para caber en microcontroladores de la clase ESP32-S3. Desarrollado por el autor inviolus, emplea una arquitectura de tipo CenterNet sin anclas (anchor-free) con backbone depthwise-separable y una pequeña FPN, y se distribuye en formato TensorFlow Lite cuantizado a int8. La variante principal tiene 136 547 parámetros y ocupa 197 KB en int8, mientras que la variante nano tiene 37 363 parámetros y 75 KB.

El modelo procesa teselas RGB de 160×160 píxeles procedentes de una cámara cenital y devuelve un mapa de calor de 40×40 (stride 4) que marca las posiciones de las personas, además de las dimensiones de la caja en las variantes completas. Su caso de uso principal es la búsqueda y rescate con drones, donde permite señalar zonas que merecen una inspección más cercana sin necesidad de transmitir vídeo a un servidor. Se entrenó desde cero sobre el conjunto de datos HERIDAL (fotografías aéreas de terreno croata) y se evaluó en el test set de HERIDAL, en un clip de WiSARD y en 4 000 teselas vacías de NOMAD. No se ha probado todavía en vuelo real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CenterNet anchor-free, backbone depthwise-separable hasta stride 16 y FPN hasta stride 4 |
| Parámetros totales | 136 547 (variante principal); 37 363 (variante nano) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de 160×160 RGB) |
| Tipos de cuantización | int8 completo (TFLite), entrenamiento con QAT |
| Idiomas soportados | no disponible (modelo de visión, sin componente de texto) |
| Licencia | CC BY 4.0 |
| Formato de pesos | TensorFlow Lite (.tflite), Keras (.keras, .h5) |

## Arquitectura y entrenamiento

La arquitectura es de tipo CenterNet sin anclas, similar a PP-PicoDet. El backbone depthwise-separable reduce la resolución hasta stride 16 y una FPN ligera vuelve a subir hasta stride 4. La salida es una rejilla de 40×40×3: el canal 0 contiene el mapa de calor de centros de persona con activación sigmoide, y los canales 1 y 2 contienen `log(width)` y `log(height)` de la caja en celdas de la rejilla. Solo se emplean operaciones Conv2D, DepthwiseConv2D, batch norm, ReLU, Add y upsampling por vecino más cercano, todas ellas cuantizables a int8 y disponibles en TFLite Micro. Las detecciones se obtienen como máximos locales del mapa de calor (max-pool 3×3) por encima de un umbral. Existen variantes "heat-only" con salida 40×40×1 que eliminan los canales de tamaño.

El entrenamiento se realizó íntegramente desde cero sobre HERIDAL (CC BY 3.0), con su partición oficial de 1391/155/101 imágenes. Las teselas se cortaron a 320, 480 y 640 px y se redimensionaron a 160 para simular distintas alturas de vuelo; se usaron teselas centradas en personas, teselas aleatorias mayoritariamente vacías y teselas CopyPaste con personas pegadas sobre otros fondos. La validación y el test cubren cada foto con una rejilla regular de recortes de 640 px: 5 425 teselas de validación (317 personas) y 3 507 de test (372 personas), con personas de entre 10 y 28 px de altura en la tesela. La función de pérdida combina focal loss sobre el mapa de calor y 0,1 × L1 sobre el logaritmo del tamaño en los centros. El aumento de datos incluye volteos, giros de 90°, cambios de color, contraste, niebla, desenfoque y ruido de sensor. El calendario de entrenamiento consiste en una fase en coma flotante con decaimiento coseno del learning rate seguida de QAT. Se han explorado además variantes heat-only con pérdida balanceada de negativos, autodestilación con un ensamble de tres modelos (HSD) y Model Soup (HSOUP).

## Capacidades

- Detección de personas en imágenes aéreas cenitales a partir de teselas de 160×160 RGB.
- Localización mediante mapa de calor de centros (40×40) y, en las variantes completas, estimación del tamaño de la caja.
- Inferencia en microcontroladores de la clase ESP32-S3 (variante principal de 197 KB int8) y ESP32-P4, con latencias medidas de 155,1 ms por tesela (FN_HSD, arena de 211,9 KB) y 335,7 ms por tesela (FV_HSD, arena de 323,4 KB).
- Ejecución local en navegador mediante WASM (demo en Hugging Face Spaces).
- No incluye capacidades de texto, OCR, visión general, tool calling ni razonamiento multi-paso; el texto se delega en un modelo hermano separado (InviolusOCR).

## Casos de uso

- Búsqueda y rescate con drones: el modelo procesa teselas de la cámara cenital a bordo y marca las zonas con posibles personas para que el operador o el sistema de vuelo priorice una inspección más cercana, sin necesidad de enviar vídeo a un servidor.
- Vigilancia de zonas de montaña o terreno abierto: al funcionar en un microcontrolador de bajo consumo, puede integrarse en un dron autónomo con enlace limitado y emitir solo coordenadas de detecciones.
- Inspección de infraestructuras aéreas: detección de operarios en cubiertas, líneas eléctricas o parques industriales desde dron, usando las teselas de 160×160 como unidad de procesamiento.
- Monitorización de aforo en recintos exteriores: con la cámara cenital fija o en dron estacionario, contar personas en zonas acotadas mediante el mapa de calor de 40×40.
- Sistemas de alerta en embarcaciones o plataformas: el modelo hermano VoxHOD-Offshore sugiere aplicaciones en entorno marino, y la variante Subsea (alfa) apunta a detección subacuática.
- Investigación en TinyML: el modelo sirve como referencia reproducible de pipeline completo (preparación de HERIDAL, QAT, exportación TFLite, barrido de umbrales, poda y Model Soup) para experimentos de detección en microcontroladores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona evaluación en el test set de HERIDAL, en un clip de WiSARD y en 4 000 teselas vacías de NOMAD, así como latencias medidas en ESP32-P4 (155,1 ms/tésela para FN_HSD con 211,9 KB de arena; 335,7 ms/tésela para FV_HSD con 323,4 KB de arena), pero no se incluyen cifras de precisión (AP, mAP, recall) en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso objetivo (microcontrolador); en GPU, el modelo es minúsculo (197 KB en int8) y cabe en cualquier tarjeta, incluida una GPU integrada.
- GPU recomendadas: cualquiera; para entrenamiento, una GPU consumer moderna (RTX 3060 o superior) es más que suficiente dado el tamaño del modelo y del dataset.
- Cabe en GPU consumer: sí, en cualquier GPU consumer y también en CPU y en microcontroladores ESP32-S3 y ESP32-P4.
- Opciones de despliegue: TensorFlow Lite / TFLite Micro (objetivo principal), Keras para entrenamiento y evaluación, ejecución en navegador vía WASM (demo en Hugging Face Spaces).
- Latencia y throughput estimados: 155,1 ms por tesela en ESP32-P4 para FN_HSD y 335,7 ms por tesela para FV_HSD; no se han publicado cifras para GPU ni CPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de VoxHOD en la información proporcionada, por lo que no es posible una comparativa cuantitativa fiable. Como alternativas de la misma categoría (detección de personas en imágenes aéreas) cabe citar:

| Modelo | Parámetros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| VoxHOD (inviolus/voxOCR) | 136 547 (principal); 37 363 (nano) | Tesela 160×160 RGB | CC BY 4.0 | Hugging Face, TFLite int8 |
| VoxScout | no disponible | no disponible | no disponible | Repositorio GitHub del autor (EfficientNet-B0) |
| InviolusOCR | no disponible | no disponible | no disponible | Repositorio GitHub del autor (OCR de líneas en turco) |

Los dos modelos hermanos no son comparables en tarea (VoxScout es un detector más grande basado en EfficientNet-B0 e InviolusOCR es un modelo de OCR), por lo que la comparativa de rendimiento queda pendiente de datos públicos.

## Limitaciones y advertencias

- No se ha probado en vuelo real; las métricas disponibles provienen de HERIDAL, un clip de WiSARD y teselas vacías de NOMAD.
- El entrenamiento se hizo únicamente con HERIDAL (terreno croata), por lo que la generalización a otros entornos, altitudes o condiciones de iluminación no está validada más allá de las comprobaciones externas citadas.
- La resolución de entrada es fija (160×160) y las personas ocupan entre 10 y 28 px de altura en la tesela; a mayores altitudes o con personas más pequeñas la detección puede degradarse.
- Las variantes heat-only no devuelven tamaño de caja, solo el mapa de calor.
- El modelo no lee texto ni realiza otras tareas de visión; para OCR se remite a InviolusOCR.
- Licencia CC BY 4.0: permite uso comercial con atribución; conviene revisar los términos de HERIDAL (CC BY 3.0) si se redistribuyen datos derivados.
- Riesgo de falsos positivos en terrenos con objetos que se parezcan a personas; la model card menciona el uso de 4 000 teselas vacías de NOMAD como control, pero no se aportan cifras de tasa de falsos positivos en el material disponible.
- No se han publicado resultados de benchmarks de precisión (AP/mAP) en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/inviolus/voxOCR
- Demo en navegador (Hugging Face Space): https://huggingface.co/spaces/inviolus/voxhod-demo
- VoxHOD (modelo principal): https://huggingface.co/inviolus/VoxHOD
- VoxHOD-Offshore: https://huggingface.co/inviolus/VoxHOD-Offshore
- VoxHOD-Subsea (alfa): https://huggingface.co/inviolus/VoxHOD-Subsea
- InviolusOCR (repositorio): https://github.com/ErdemWilkinson/InviolusOCR
- VoxScout (repositorio): https://github.com/ErdemWilkinson/VoxScout
- Dataset HERIDAL: https://zenodo.org/records/5662351
