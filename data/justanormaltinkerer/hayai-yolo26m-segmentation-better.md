# JustANormalTinkerer/hayai-yolo26m-segmentation-better

## Resumen

Hayai YOLO26m Segmentation (Better) es un modelo de segmentación de instancias exportado a ONNX, derivado del modelo base Ultralytics/YOLO26 (variante yolo26m-seg) y ajustado por el usuario JustANormalTinkerer para el análisis de maquetación de páginas de manga y cómic. Detecta simultáneamente cajas delimitadoras y máscaras de píxel para cuatro clases: `text`, `onomatopoeia`, `bubble` y `panel`, lo que lo convierte en una herramienta de preprocesado para pipelines de OCR, traducción automática y reflow de cómics.

El modelo se distribuye como un único archivo `model.onnx` (repositorio de 0,1 GB) y se ejecuta mediante `onnxruntime`, con soporte opcional de la librería `ultralytics` para el pre y postprocesado. Se entrenó durante 36 épocas sobre un conjunto híbrido real y sintético de aproximadamente 24.400 imágenes, con resultados reportados de mAP50(M) de 89,9 % y mAP50-95(M) de 70,1 % en máscaras.

Su relevancia actual radica en que aborda un problema específico y mal cubierto por los detectores genéricos (la maquetación de manga, con onomatopeyas estilizadas y bocadillos), con un coste de entrenamiento bajo (4 h 59 min en una A100 PCIe, 8,93 USD) y un formato desplegable directamente en producción sin dependencias de PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26m-seg (detector de instancias con rama de máscaras, exportado a ONNX); arquitectura interna detallada no disponible |
| Parametros totales | no disponible (el repositorio solo contiene `model.onnx`, 0,1 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye un único `model.onnx`; el tag `base_model:quantized:Ultralytics/YOLO26` sugiere cuantización previa, sin detalle) |
| Idiomas soportados | ja, en, zh (idiomas de los datos de entrenamiento y de las páginas objetivo) |
| Licencia | other (heredada de Ultralytics/YOLO26; condiciones concretas no disponibles) |
| Formato de pesos | ONNX (`model.onnx`) |
| Tarea | Segmentación de instancias (`image-segmentation`) |
| Clases | 4: `text` (0), `onomatopoeia` (1), `bubble` (2), `panel` (3) |
| Librería | onnxruntime |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo parte de `yolo26m-seg` de Ultralytics, un detector de instancias de la familia YOLO con cabeza de segmentación que produce, por cada instancia, caja, puntuación de clase, coeficientes de máscara y máscara de píxel. El artefacto distribuido es la exportación ONNX del modelo ajustado; no se publican detalles de capas, número de parámetros ni resolución de entrada fija (el ejemplo de uso indica ajustar `h` y `w` al `shape` del input, por ejemplo 640 o 1024).

El ajuste se realizó sobre un pipeline híbrido real + sintético (`manga-seg-synth-more2`) de unas 24.400 imágenes: 22,0k de entrenamiento, 1,5k de validación y 995 de test. Las fuentes reales son `mayocream/manga-layout` (cómics en color de Danbooru, Manga109 v5.4.0 y cómics occidentales, con máscaras COCO RLE, regiones `iscrowd` de ignorar y páginas de ilustración como negativos duros), `mayocream/manga109-segmentation` y `hal-utokyo/Manga109-s` (con relaciones `contained_by_bubble` y `contained_by_panel`). Los modos sintéticos (`real`, `replace`, `synth_page`, `anthology`) renderizan ROIs ajustadas con máscaras exactas de píxel de tinta usando fuentes japonesas curadas, e incluyen simulación de páginas de antología (portada, índice, anuncios, colofón, códigos de barras, códigos QR, líneas de puntos) como distractores sin etiquetar para reducir falsos positivos.

El entrenamiento duró 36 épocas (4 h 59 min en una NVIDIA A100 PCIe, 8,93 USD) con Ultralytics 8.4.238 sobre Python 3.11.10. Las curvas de pérdida reportadas muestran convergencia estable: `box_loss` de ~0,58 a ~0,295 en entrenamiento, `seg_loss` de ~1,27 a ~0,635 y `cls_loss` de ~1,23 a ~0,230, con meseta entre las épocas 31 y 36. No se menciona RLHF, DPO ni técnicas de decodificación especulativa (no aplican a un modelo de visión).

## Capacidades

- Segmentación de instancias con cajas y máscaras de píxel para cuatro clases: texto, onomatopeya, bocadillo y panel.
- Detección de regiones de texto de diálogo, narración y rótulos (`text`).
- Detección de efectos de sonido y rotulación dibujada estilizada (`onomatopoeia`).
- Detección de contenedores de diálogo, pensamiento y narración (`bubble`).
- Detección de marcos y viñetas de página (`panel`).
- Análisis de maquetación de página completa o de recortes localizados (ROI).
- Preprocesado para OCR: localización de regiones de texto antes de un motor de reconocimiento.
- Robustez frente a distractores de páginas no narrativas (códigos de barras, QR, líneas de puntos, cupones) gracias a los negativos duros del entrenamiento.
- Soporte multilingüe de facto en páginas en japonés, inglés y chino.
- Ejecución con `onnxruntime` en CPU o GPU (proveedores CUDA y CPU).
- No dispone de tool calling, agentes, razonamiento multi-paso, modo thinking, visión general ni audio: es exclusivamente un modelo de visión por computador.

## Casos de uso

- Preprocesado de OCR en manga: el modelo localiza las regiones `text` y devuelve máscaras ajustadas que permiten recortar cada bloque de texto antes de pasarlo a un OCR japonés, inglés o chino, reduciendo el ruido de fondos dibujados y tramas.
- Traducción automática de cómics: al detectar `bubble` y `text` por separado, el pipeline puede sustituir el texto dentro de los bocadillos respetando su geometría, y usar `panel` para mantener el orden de lectura por viñetas.
- Reflow y lectura digital accesible: las máscaras de `panel` permiten segmentar la página en viñetas y reordenarlas en un visor móvil o en un lector con zoom por panel.
- Catalogación y búsqueda de archivos de manga: indexar páginas por densidad de texto, número de bocadillos o presencia de onomatopeyas para clasificar tomos y detectar páginas de extras, índices o anuncios.
- Control de calidad editorial: detectar automáticamente páginas con bocadillos sin texto, texto fuera de bocadillo o paneles mal cerrados antes de la publicación.
- Limpieza y restauración de escaneos: usar las máscaras de `onomatopoeia` y `text` para separar capas de rotulación del dibujo y facilitar el retoque o la reimpresión.
- Análisis de corpus para investigación: extraer estadísticas de maquetación (número de viñetas por página, proporción de onomatopeyas) en estudios de estilística o de evolución del cómic.
- Filtrado de páginas no narrativas: descartar portadas, índices, anuncios y colofones en pipelines de digitalización masiva aprovechando los negativos duros del entrenamiento.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| mAP50 (máscaras) | 89,9 % (0,899) |
| mAP50-95 (máscaras) | 70,1 % (0,701) |
| Precision (máscaras) | 89,4 % (0,894) |
| Recall (máscaras) | 89,4 % (0,894) |
| mAP50-95 (cajas) | 83,2 % (época 36) |
| Precision (cajas) | 89,3 % |
| Recall (cajas) | 89,6 % |

Pérdidas de convergencia aproximadas:

| Loss | Train (inicio → fin) | Val (inicio → fin) |
|---|---|---|
| `box_loss` | ~0,58 → ~0,295 | ~0,56 → ~0,445 |
| `seg_loss` | ~1,27 → ~0,635 | ~1,00 → ~0,885 (mín. ~0,855) |
| `cls_loss` | ~1,23 → ~0,230 | ~0,73 → ~0,590 (mín. ~0,560) |

No se han publicado resultados de benchmarks comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 0,1 GB (un único `model.onnx`), por lo que el peso en memoria es reducido; la VRAM real depende de la resolución de entrada (640 o 1024) y del tamaño de lote.
- GPU recomendadas: no se especifican. El entrenamiento se realizó en una NVIDIA A100 PCIe; para inferencia, cualquier GPU con soporte CUDA es suficiente en principio.
- Compatibilidad con GPU de consumo: previsiblemente sí, dado el tamaño del artefacto (0,1 GB); no se detalla qué modelos concretos (RTX 4090, etc.) se han probado.
- Opciones de despliegue: `onnxruntime` (proveedores `CUDAExecutionProvider` y `CPUExecutionProvider`), o la librería `ultralytics` con `YOLO(model_path, task="segment")` para pre y postprocesado automático. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión ONNX).
- Latencia y throughput: no disponibles.
- Coste de entrenamiento reportado: 8,93 USD a 1,79 USD/h en A100 PCIe durante 4 h 59 min.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. Como referencia estructural, el propio modelo declara como base `Ultralytics/YOLO26` (variante `yolo26m-seg`), del que hereda arquitectura y licencia; no se dispone de datos de rendimiento de ese modelo base ni de otros detectores de maquetación de manga para comparar parámetros, contexto o métricas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero el entrenamiento mezcla cómics japoneses (Manga109), cómics en color de Danbooru y cómics occidentales, lo que puede sesgar el rendimiento hacia esos estilos y hacia páginas en japonés, inglés y chino.
- Riesgo de falsos positivos y negativos: el autor incluye negativos duros y páginas de antología con distractores para mitigarlo, pero no se reportan tasas de error por clase ni por tipo de página.
- Limitaciones de idioma: solo se declaran ja, en y zh; el comportamiento en otros idiomas (coreano, árabe, etc.) no está documentado.
- Restricciones de licencia: la licencia es `other`, heredada de Ultralytics/YOLO26. No se detallan las condiciones concretas en la información disponible; antes de un uso comercial hay que consultar la licencia del modelo base de Ultralytics, que suele imponer restricciones a productos derivados.
- Caveats para producción: el modelo es un detector de maquetación, no un OCR ni un traductor; requiere un pipeline posterior. No se especifica la resolución de entrada esperada ni el preprocesado exacto (normalización a [0,1], formato NCHW) más allá del ejemplo de código. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación de la comunidad.
- El artefacto es un único `model.onnx`; no se ofrecen pesos en safetensors ni GGUF, lo que limita su uso fuera de `onnxruntime` y `ultralytics`.
- No se documenta el comportamiento con imágenes de muy alta resolución ni con páginas a color frente a blanco y negro.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JustANormalTinkerer/hayai-yolo26m-segmentation-better
- Modelo base: https://huggingface.co/Ultralytics/YOLO26
- Dataset `mayocream/manga109-segmentation`: https://huggingface.co/datasets/mayocream/manga109-segmentation
- Dataset `hal-utokyo/Manga109-s`: https://huggingface.co/datasets/hal-utokyo/Manga109-s
- Dataset `mayocream/manga-layout`: https://huggingface.co/datasets/mayocream/manga-layout
- Librería Ultralytics: https://github.com/ultralytics/ultralytics
- Librería onnxruntime: https://onnxruntime.ai/
