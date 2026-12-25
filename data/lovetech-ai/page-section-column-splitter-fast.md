# lovetech-ai/page-section-column-splitter-fast

## Resumen

`lovetech-ai/page-section-column-splitter-fast` es un modelo de detección de objetos orientado a análisis de maquetación de documentos históricos, desarrollado por LoveTech AI. Su tarea es dividir una página escaneada en secciones horizontales y, dentro de cada banda, predecir las columnas verticales en una única pasada de inferencia compartida, sin recortes secundarios por banda. Está pensado como paso previo al OCR o a modelos visión-lenguaje, donde el orden de lectura entre columnas y notas al pie suele romperse.

El modelo tiene 55,1 millones de parámetros, pesa unos 0,3 GB en el repositorio del Hub y se distribuye en `fp32` (220 MB) y `bf16` (110 MB). Se destila de un super-ensemble `6H + 5V` anclado en `lovetech-ai/historical-print-encoder` y se apoya en un backbone `timm/convnext_small.dinov3_lvd1689m`. Su relevancia actual radica en que resuelve con un solo modelo compacto y una sola pasada lo que habitualmente requiere pipelines de detección en cascada, con un consumo de VRAM muy bajo (259 MB en `bs=1`) y throughput alto en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos basado en backbone ConvNeXt-Small (DINOv3) con cabeza de prediccion de secciones horizontales y columnas verticales por banda |
| Parametros totales | 55.102.216 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | Pesos en fp32 (220 MB) y bf16 (110 MB); no se documentan cuantizaciones GGUF/INT8 |
| Idiomas soportados | Multilingue (etiqueta del Hub); el modelo opera sobre imagen de pagina, no sobre texto |
| Licencia | `apache-2.0-and-dinov3` (licencia compuesta; ver NOTICE) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un detector de objetos de una sola pasada construido sobre un backbone `timm/convnext_small.dinov3_lvd1689m`, con una cabeza que predice simultáneamente las secciones horizontales de la página y los cortes verticales de columnas dentro de cada banda. La inferencia produce cortes alineados a valles de espacio en blanco mediante el mecanismo denominado `FastSnap`, con normalización local del fondo para evitar cortes sobre tinta. Opcionalmente admite `line_mode="adaptive"` y `line_mode="dynamic"`, que ajustan líneas curvas o inclinadas mediante programación dinámica consciente de reglas impresas, útil en encuadernaciones curvadas, escaneos torcidos o corredores estrechos entre columnas.

El entrenamiento parte de una destilación extremo a extremo desde el super-ensemble `6H + 5V` de LoveTech AI anclado en `lovetech-ai/historical-print-encoder`. No se detallan en la información disponible el número de tokens, la composición exacta del dataset de entrenamiento ni si hubo etapas de RLHF o DPO (no aplicables en un detector de visión). Sí se documenta que la evaluación se realizó sobre un conjunto de test sellado y disjunto por libro: 4.221 páginas de 109 obras no vistas.

## Capacidades

- Predicción en una sola pasada de secciones horizontales y de los cortes verticales de columnas por banda, sin recortes secundarios.
- Segmentación de columnas de 1, 2, 3 o 4+ columnas en orden de lectura, con soporte de LTR y RTL mediante `rtl=True`.
- Manejo de maquetaciones mixtas: titulares a ancho completo, cuerpo a varias columnas y notas al pie que abarcan varias columnas.
- Recorte limpio del cuerpo de página: elimina bordes oscuros de escáner, bordes de página y encabezados o pies corridos.
- Líneas dinámicas opcionales (`line_mode="adaptive"` y `"dynamic"`) para páginas curvadas, inclinadas o con corredores estrechos.
- Recorte de columnas con máscara de polígono (`crop_columns(mask_outside=True)`) para evitar sangrado de tinta de columnas vecinas.
- Salida compatible con pipeline `object-detection` de Hugging Face.
- Capacidad multilingüe a nivel de imagen de página (documentos históricos en varios idiomas, incluido Fraktur).

## Casos de uso

- Digitalización de libros históricos multicolumna: el modelo aísla cada columna en orden de lectura antes de pasar la imagen a OCR, evitando que el motor mezcle líneas de columnas contiguas.
- Diccionarios y obras de referencia en 3 o 4 columnas: detecta el número exacto de columnas por banda (98,41 % de acierto en conteo vertical) y entrega recortes limpios listos para OCR.
- Páginas de maquetación mixta: separa titulares a ancho completo, cuerpo multicolumna y notas al pie que abarcan varias columnas, cortando cada sección horizontal de forma independiente.
- Preprocesado para modelos visión-lenguaje: al eliminar bordes de escáner y encabezados corridos y al ordenar columnas, reduce el ruido y los errores de orden de lectura en pipelines VLM.
- Escaneos torcidos o con encuadernación curvada: con `line_mode="adaptive"` o `"dynamic"` sigue reglas impresas curvadas y corredores estrechos para no cortar letras inclinadas.
- Procesamiento por lotes a gran escala: con 64,3 páginas/s en RTX 5090 y 34,3 páginas/s en RTX 3090, es adecuado para digitalizar corpus de miles de páginas en GPU de consumo.
- Extracción de tablas y glosarios: la segmentación por bandas y columnas facilita aislar entradas de glosario o columnas de tabla antes de un OCR estructurado.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| Vertical Column-Count Exact (All Bands) | 98,41 |
| Horizontal Overall Exact | 91,57 |
| Vertical All-Bands Exact | 90,17 |
| E2E Strict Overall Full-Page Exact | 84,25 |
| E2E Strict Full-Page Macro Exact | 77,72 |

Conjunto de evaluación: Sealed Book-Disjoint Historical Real Test (4.221 páginas, 109 obras no vistas). Tarea: object-detection, Single-Pass Full-Page Horizontal Section and Vertical Column Splitting.

Rendimiento declarado por el autor: 64,3 páginas/s en RTX 5090 y 34,3 páginas/s en RTX 3090, con 259 MB de VRAM pico en `bs=1` y aproximadamente 50 ms por página en RTX 3090 en `bf16` sin TTA.

## Requisitos de hardware

- VRAM estimada para inferencia: 259 MB en pico con `bs=1` (dato del autor); el peso en `bf16` ocupa 110 MB y en `fp32` 220 MB.
- GPU recomendadas: RTX 5090 (64,3 páginas/s) y RTX 3090 (34,3 páginas/s) según el autor; cualquier GPU con al menos 1 GB de VRAM libre es suficiente por tamaño.
- Cabe en GPU de consumo: sí, con amplio margen; el modelo es de 55,1 M de parámetros.
- Opciones de despliegue: pipeline `object-detection` de Hugging Face Transformers; el código de ejemplo usa `PageSectionColumnSplitter.from_pretrained(...)`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector de visión).
- Latencia y throughput: aproximadamente 50 ms por página en RTX 3090 en `bf16` sin TTA; 64,3 páginas/s en RTX 5090 y 34,3 páginas/s en RTX 3090.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia estructural, el propio autor cita el super-ensemble `6H + 5V` anclado en `lovetech-ai/historical-print-encoder` como origen de la destilación, pero no se ofrecen métricas de ese conjunto ni de alternativas de segmentación de maquetación para comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y figuran como no verificados (`verified: false`); deben tomarse como orientativos hasta validación independiente.
- El modelo está especializado en documentos históricos impresos; su comportamiento en documentos modernos, formularios, tablas complejas o capturas de pantalla no está documentado.
- La licencia es compuesta (`apache-2.0-and-dinov3`) y remite a un NOTICE; es necesario revisar las condiciones del componente DINOv3 antes de uso comercial.
- No se documentan sesgos específicos, pero al ser un modelo entrenado sobre corpus históricos puede heredar sesgos de esos materiales en la detección de maquetaciones atípicas.
- Riesgo de error en maquetaciones muy irregulares: el acierto E2E estricto por página completa es del 84,25 % (77,72 % en macro), lo que implica que una fracción no trivial de páginas requiere revisión o corrección.
- El modo `line_mode="straight"` por defecto puede cortar letras en escaneos torcidos o encuadernaciones curvadas; en esos casos es necesario activar `adaptive` o `dynamic`.
- No se documentan cuantizaciones más allá de `fp32` y `bf16`, ni soporte para despliegue en entornos sin GPU mediante formatos como GGUF.

## Enlaces

- Hugging Face: https://huggingface.co/lovetech-ai/page-section-column-splitter-fast
- Modelo base (backbone): https://huggingface.co/timm/convnext_small.dinov3_lvd1689m
- Modelo base (encoder histórico): https://huggingface.co/lovetech-ai/historical-print-encoder
- Licencia y NOTICE: https://huggingface.co/lovetech-ai/page-section-column-splitter-fast/blob/main/NOTICE
