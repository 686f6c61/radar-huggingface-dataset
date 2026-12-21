# 10vro/yugioh-attribute-classifier

## Resumen

El modelo `10vro/yugioh-attribute-classifier` es un clasificador de imágenes basado en YOLO11n-cls, desarrollado por el usuario 10vro, que identifica el icono de atributo situado en la esquina superior derecha de una carta de Yu-Gi-Oh!. Forma parte de un pipeline mayor de visión por computador (junto con un detector de campos y un Space de Hugging Face llamado Yu-Gi-Oh! Card Lens) orientado a extraer automáticamente metadatos de cartas a partir de fotografías.

El modelo distingue nueve clases: DARK, DIVINE, EARTH, FIRE, LIGHT, SPELL, TRAP, WATER y WIND. Se entrenó con iconos recortados de aproximadamente 3.000 fotografías de cartas publicadas en Reddit, lo que le da robustez frente a condiciones reales de captura (iluminación irregular, ángulos, compresión). Con 0 descargas y 0 likes en el momento de la consulta, es un modelo de nicho, útil como componente especializado dentro de una aplicación de reconocimiento de cartas.

Su relevancia radica en que demuestra un caso práctico de clasificación de imágenes muy acotada (iconos de ~96 px) con un modelo ultraligero YOLO11n, fácil de desplegar en CPU o GPU modesta, y publicado bajo licencia AGPL-3.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLO11n-cls (Ultralytics, clasificación de imágenes) |
| Parámetros totales | no disponible (variante nano de YOLO11) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | no disponible (pesos `.pt`; compatible con exportación a ONNX/TensorRT/OpenVINO vía Ultralytics) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch `.pt` (archivo `attr_cls.pt`) |

## Arquitectura y entrenamiento

El modelo es una red convolucional YOLO11n en su variante de clasificación (`-cls`), de la familia Ultralytics. Recibe como entrada un recorte del icono de atributo (la caja del atributo más 6 píxeles de margen), en formato BGR y con `imgsz=96`. La salida es una distribución de probabilidad sobre las 9 clases mencionadas.

El entrenamiento se realizó con iconos de atributo extraídos de aproximadamente 3.000 fotografías de cartas de Yu-Gi-Oh! publicadas en Reddit. No se detalla en la model card el número de épocas, la composición exacta del dataset, ni si hubo aumentos de datos o ajuste fino posterior. Los resultados de validación reportados durante el entrenamiento son top-1 accuracy de 0,944 y top-5 de 0,998.

## Capacidades

- Clasificación de imágenes de iconos de atributo de cartas de Yu-Gi-Oh! en 9 clases (DARK, DIVINE, EARTH, FIRE, LIGHT, SPELL, TRAP, WATER, WIND).
- Diseñado para operar sobre recortes ya localizados por un detector de campos (`10vro/yugioh-card-fields`), no sobre la carta completa.
- Entrada de baja resolución (`imgsz=96`), lo que permite inferencia muy rápida en CPU.
- Integración directa con la librería `ultralytics` y con `huggingface_hub` para descarga del peso.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de imagen puro.

## Casos de uso

- Digitalización de colecciones de cartas: dado un recorte del icono de atributo, el modelo devuelve la clase y la confianza, permitiendo etiquetar automáticamente cartas fotografiadas para catálogos personales o bases de datos.
- Pipeline de reconocimiento completo en el Space Yu-Gi-Oh! Card Lens: el detector de campos localiza el recorte del atributo y este clasificador determina el atributo, encadenándose con otros clasificadores (tipo de carta, nivel, etc.).
- Verificación de listados en marketplaces: comprobar que el atributo declarado en una ficha de venta coincide con el icono visible en la foto de la carta.
- Control de calidad en procesos de escaneo masivo: detectar recortes mal alineados o iconos ilegibles a partir de la confianza top-1 devuelta.
- Clasificación previa para filtrado: separar cartas de Monstruo (atributos DARK/DIVINE/EARTH/FIRE/LIGHT/WATER/WIND) de cartas de Hechizo/Trampa (SPELL/TRAP) antes de aplicar reglas de negocio específicas.
- Aplicaciones educativas o de inventario en tiendas: etiquetado rápido de lotes de cartas para inventario interno con hardware modesto (CPU o GPU de gama baja).
- Módulo de un bot de chat o app móvil: al recibir una foto de carta, el backend ejecuta el detector de campos y este clasificador para devolver el atributo al usuario.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen de la validación durante el entrenamiento:

| Métrica | Valor |
|---|---|
| Top-1 accuracy | 0,944 |
| Top-5 accuracy | 0,998 |

No se han publicado resultados de benchmarks adicionales ni comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; un modelo YOLO11n con entrada de 96×96 cabe holgadamente en menos de 1 GB de VRAM (estimación basada en el tamaño nano de la arquitectura; no se proporciona cifra oficial).
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1650, RTX 3050, RTX 4090) es sobrada; el modelo está pensado para ejecutarse incluso en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con soporte CUDA; también en CPU con latencias de milisegundos por imagen.
- Opciones de despliegue: `ultralytics` (PyTorch), exportación a ONNX, TensorRT, OpenVINO o TFLite mediante la API de Ultralytics; descarga del peso con `huggingface_hub`.
- Latencia y throughput estimados: no disponibles de forma oficial; por el tamaño de entrada (96×96) y la arquitectura nano, se espera inferencia en el orden de pocos milisegundos por imagen en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

No se han encontrado modelos comparables publicados en la información disponible. Como referencia estructural, cualquier otro clasificador YOLO11n-cls de Ultralytics tendría parámetros y requisitos de hardware equivalentes, pero no se dispone de datos de rendimiento de alternativas específicas para esta tarea.

| Modelo | Tarea | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 10vro/yugioh-attribute-classifier | Clasificación de iconos de atributo (9 clases) | no disponible (YOLO11n) | no aplica | AGPL-3.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las clases SPELL y TRAP representan el icono de Hechizo/Trampa, no un atributo de monstruo; el consumidor debe interpretar esas dos clases de forma distinta al resto.
- Alrededor de 1 de cada 18 iconos se clasifica incorrectamente (top-1 0,944); en producción conviene aplicar un umbral de confianza y un mecanismo de revisión manual o de reintento.
- El modelo asume que la entrada es un recorte del icono de atributo (caja más 6 px); si se le pasa la carta completa o un recorte mal alineado, el rendimiento caerá.
- Entrenado con fotografías de Reddit, por lo que puede presentar sesgos hacia condiciones de captura típicas de ese dominio (resolución, iluminación, compresión JPEG); no se documenta robustez frente a escaneos de alta calidad, cartas en otros idiomas o ediciones especiales.
- Licencia AGPL-3.0: el uso en servicios en red obliga a liberar el código fuente derivado bajo la misma licencia; revisar implicaciones antes de integrarlo en productos comerciales cerrados.
- No se documenta el número de parámetros ni el detalle del dataset; la reproducibilidad del entrenamiento es limitada.
- El repositorio figura con tamaño 0.0 GB y 0 descargas en el momento de la consulta, lo que sugiere un proyecto recién publicado o de uso interno; verificar la integridad del archivo `attr_cls.pt` antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/10vro/yugioh-attribute-classifier
- Detector de campos asociado: https://huggingface.co/10vro/yugioh-card-fields
- Space Yu-Gi-Oh! Card Lens: https://huggingface.co/spaces/10vro/yugioh-card-lens
- Librería Ultralytics (YOLO11): no se proporciona enlace en la información disponible.
