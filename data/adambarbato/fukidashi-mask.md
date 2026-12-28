# adambarbato/fukidashi-mask

## Resumen
Fukidashi Mask es un modelo de segmentación de imágenes especializado en bocadillos de diálogo (fukidashi) y sus colas en manga y cómic. Lo desarrolla adambarbato como componente del proyecto Yatta, una herramienta de traducción de manga, y se publica en Hugging Face bajo licencia MIT. No es un modelo de lenguaje: es un modelo visual de segmentación pixel a pixel.

Resuelve un problema concreto del pipeline de traducción de manga: separar de forma limpia el interior del bocadillo y la cola del texto respecto del resto de la página, incluyendo bocadillos adyacentes o solapados y contornos irregulares (nubes, trazos rotos, formas puntiagudas). Se usa en dos fases: primero un detector de bocadillos obtiene cajas delimitadoras (por ejemplo, `adambarbato/moji-detect-rfdetr` o `adambarbato/moji-detect-deimv2`) y después Fukidashi Mask genera la máscara binaria exacta a partir de cada caja.

El modelo se distribuye en ONNX (opset 17, 121,9 MB) y en checkpoint PyTorch. Su relevancia actual radica en que supera a SAM 3 en calidad de máscara oracle sobre un benchmark zero-shot de 87 páginas a color de Pepper & Carrot (570 polígonos SVG de Inkscape), siendo 27 veces más pequeño y 3,5 veces más rápido.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con encoder ConvNeXt-Tiny; entrada de 4 canales (RGB normalizado + canal de caja codificada) |
| Parametros totales | no disponible (peso ONNX de 121,9 MB; el repositorio ocupa 0,3 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); ventana de recorte con `crop_pad_frac` 0,35 y `crop_min_pad_px` 36 |
| Tipos de cuantizacion | no disponible (se distribuye en FP32/FP16 según el export ONNX, sin variantes cuantizadas publicadas) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx`, lote dinámico, opset 17) y PyTorch (`pytorch/checkpoint_best.pt`, `weights_only=True`) |

## Arquitectura y entrenamiento
El modelo sigue un esquema de segmentación prompteada por caja: a partir de la caja delimitadora detectada, recorta una ventana de contexto con relleno proporcional (35 % del ancho y alto, mínimo 36 píxeles), redimensiona a la resolución de entrada definida en `config.json`, normaliza con media y desviación estándar propias y concatena un cuarto canal binario que marca la caja objetivo. La U-Net con encoder ConvNeXt-Tiny devuelve un mapa de logits del que se obtiene la máscara binaria aplicando el umbral `logit_threshold` de la configuración. El export ONNX admite lotes dinámicos, de modo que varias cajas de una misma página se procesan en un único forward pass.

Los datos concretos de entrenamiento (número de imágenes, composición del dataset, función de pérdida, número de épocas y si hubo ajuste con datos sintéticos) no están disponibles en la información publicada. La evaluación se realizó 100 % zero-shot, con 0 solapamiento SHA-256 entre entrenamiento y test, sobre `mayocream/manga-layout` (partición `western/validation`: 87 páginas a color de Pepper & Carrot, 570 polígonos exactos de bocadillos de Inkscape, incluidas colas).

## Capacidades
- Segmentación binaria pixel a pixel del interior del bocadillo y de su cola a partir de una caja delimitadora.
- Separación limpia de bocadillos adyacentes o solapados mediante el canal de prompt de caja.
- Resolución de contornos irregulares: bocadillos en nube, con trazo roto, dentados o puntiagudos.
- Funciona en manga monocromo y en cómic a color.
- Inferencia por lotes dinámica: varias cajas por página en una sola pasada.
- Ejecución en CPU con ONNX Runtime estándar o en GPU vía `onnxruntime-gpu` (CUDA).
- No incluye detección de bocadillos: requiere un detector complementario para generar las cajas.
- No tiene capacidad de reconocimiento de texto, OCR, traducción ni generación de lenguaje.

## Casos de uso
- Pipeline de traducción automática de manga: encadenar un detector como `moji-detect-rfdetr` con Fukidashi Mask para aislar el globo, borrar el texto original con relleno blanco y superponer la traducción sin dañar las líneas del dibujo. La máscara exacta evita restos de tinta y borrados fuera del bocadillo.
- Limpieza y redibujado de páginas escaneadas: usar la máscara como selección de región para aplicar inpainting o sustitución de texto manteniendo las colas y los bordes originales.
- Extracción de bocadillos para bases de datos o corpus de investigación: recortar cada globo con su forma real (no rectangular) para construir un dataset de diálogos de cómic con máscaras precisas.
- Preservación de capas en edición profesional: exportar cada máscara como capa alfa en herramientas de diseño o de composición, por ejemplo para reconstruir páginas digitalizadas en capas separadas de globo, línea y color.
- OCR con recorte ajustado: en lugar de aplicar OCR sobre la página completa, pasar solo la región enmascarada; reduce falsos positivos en páginas con textura, tramas o líneas de velocidad.
- Detección de globos en apps de lectura asistida: etiquetar y ordenar bocadillos para lectura guiada o narración, usando la máscara para confirmar que la caja detectada corresponde a un globo real y no a un falso positivo.
- Control de calidad en flujos de escaneo: detectar globos mal escaneados, cortados o con texto desbordado comparando el área de la máscara con el área de la caja.

## Benchmarks y rendimiento

Evaluación zero-shot sobre `mayocream/manga-layout` (`western/validation`, 87 páginas a color, 570 polígonos SVG) en una NVIDIA RTX 5090:

| Metrica | Fukidashi Mask | SAM 3 | Diferencia |
|---|---|---|---|
| Overall Mask IoU | 91,40 % | 90,48 % | +0,92 |
| Boundary F1 sensible a la cola | 82,73 % | 77,96 % | +4,77 |
| Tamano | 121,9 MB | 3.290 MB | 27x menor |
| Tiempo por pagina | 28,2 ms | 97,3 ms | 3,5x mas rapido |

Comparativa end-to-end de segmentación de bocadillos (Mask AP@50:95):

| Pipeline | Mask AP@50:95 |
|---|---|
| Detector + Fukidashi Mask (`ogkalu` como detector) | 78,96 |
| Moji DEIMv2 + Fukidashi Mask | 74,35 |
| Moji RF-DETR + Fukidashi Mask | 70,20 |
| `kitsumed` | 45,58 |
| `koharu` (in-domain) | 39,63 |
| `huyvux` | 38,63 |
| `ShadowB` | 37,91 |

Los modelos autónomos de segmentación de bocadillos quedan 24,6 a 33,4 puntos de Mask AP@50:95 por debajo de los pipelines que usan Fukidashi Mask.

## Requisitos de hardware
- VRAM estimada para inferencia: reducida; el peso ONNX es de 121,9 MB, por debajo de 1 GB en FP32/FP16 incluyendo activaciones para recortes de tamaño estándar.
- GPU recomendadas: cualquier GPU con CUDA y al menos 2 GB de VRAM; la referencia publicada usa una RTX 5090, pero el modelo cabe sobradamente en GPUs de gama media como RTX 3060, 4060 o 4090.
- Cabe en GPU de consumo: sí, prácticamente en cualquier GPU dedicada y también en CPU; con `onnxruntime` en CPU la latencia aumenta, aunque el coste por recorte es bajo.
- Opciones de despliegue: ONNX Runtime (`onnxruntime-gpu` con `CUDAExecutionProvider` y respaldo `CPUExecutionProvider`), export ONNX consumible desde TensorRT o OpenVINO; también existe checkpoint PyTorch para cargar con `weights_only=True`.
- Latencia y throughput estimados: 28,2 ms por página (página completa con todas sus cajas) en RTX 5090, frente a 97,3 ms de SAM 3 en el mismo hardware.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Prompt | Mask IoU / calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Fukidashi Mask | U-Net + ConvNeXt-Tiny, segmentación por caja | 121,9 MB | Caja | 91,40 % IoU, 82,73 % BF1 | MIT | Hugging Face (ONNX + PyTorch) |
| SAM 3 | Segmentación de propósito general | 3.290 MB | Caja/punto | 90,48 % IoU, 77,96 % BF1 | no disponible en la informacion | Ampliamente disponible |
| `kitsumed` | Segmentador autónomo de bocadillos | no disponible | No requiere | 45,58 AP@50:95 | no disponible | No especificado en la informacion |
| `koharu` (in-domain) | Segmentador autónomo de bocadillos | no disponible | No requiere | 39,63 AP@50:95 | no disponible | No especificado en la informacion |

## Limitaciones y advertencias
- No detecta bocadillos por sí mismo: necesita un detector que aporte las cajas. La model card recomienda `moji-detect-rfdetr` (Apache-2.0) o `moji-detect-deimv2` (no comercial); elegir uno u otro condiciona el uso comercial del pipeline completo.
- Depende del umbral `logit_threshold` y de los parámetros de recorte de `config.json`; variar esos valores sin recalibrar altera el área de la máscara.
- Evaluado solo en manga y cómic, con foco en el estilo japonés y western (Pepper & Carrot); el rendimiento en otros estilos gráficos o en cómic europeo denso en tramas no está documentado.
- El benchmark es zero-shot sobre un conjunto de 87 páginas y 570 polígonos: los números pueden no trasladarse a corpus con convenciones de dibujo muy distintas.
- Sesgos y alucinación: no aplica generación de texto; el riesgo equivalente es un falso negativo en bocadillos con trazo muy fino, semitransparencias o globos superpuestos a fondos complejos, no cubierto por las métricas publicadas.
- Datos de entrenamiento no divulgados: no se conoce la composición del dataset ni si hubo licencias de terceros sobre las imágenes utilizadas.
- No procesa texto: las colas en puras líneas sin conexión clara al globo o los globos sin contorno definido pueden requerir revisión manual.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/adambarbato/fukidashi-mask
- Detector complementario (Apache-2.0): https://huggingface.co/adambarbato/moji-detect-rfdetr
- Detector complementario (no comercial): https://huggingface.co/adambarbato/moji-detect-deimv2
- Dataset de evaluación: https://huggingface.co/datasets/mayocream/manga-layout
- Informe completo de benchmarks: `BENCHMARKS.md` en el repositorio del modelo
- Ejemplos visuales: `assets/example_1.webp`, `assets/example_2.webp`, `assets/example_3.webp` en el repositorio
- Fuentes de las ilustraciones de ejemplo: https://www.pixiv.net/en/artworks/147414319, https://www.pixiv.net/en/artworks/145660964, https://www.pixiv.net/en/artworks/148058598
