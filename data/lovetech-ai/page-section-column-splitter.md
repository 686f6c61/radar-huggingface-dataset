# lovetech-ai/page-section-column-splitter

## Resumen

`lovetech-ai/page-section-column-splitter` es un modelo de deteccion de objetos orientado a analisis de layout documental, desarrollado por LoveTech AI. Su tarea concreta es dividir una pagina escaneada (libros historicos, diccionarios, obras de referencia) en secciones horizontales y columnas verticales, devolviendo recortes en orden de lectura listos para pasar a un motor de OCR. Resuelve un problema previo al OCR: el orden de lectura en paginas multi-columna o de layout mixto.

El modelo se presenta como destilado de un ensemble anclado en `lovetech-ai/historical-print-encoder`, con pesos en `fp32` sin perdida y `bf16` compacto, y con un modo opcional de lineas dinamicas (`line_mode="adaptive"` o `"dynamic"`) para escaneos curvados, inclinados o con medianiles estrechos. El repositorio ocupa 1,2 GB y se distribuye en formato safetensors.

Es relevante ahora porque aborda el paso que suele romper los pipelines de digitalizacion masiva: enviar directamente una pagina mixta a OCR o a un modelo vision-lenguaje provoca mezcla de columnas y fusion de notas al pie con el cuerpo del texto. El modelo reporta un 98,44 % de exactitud en el recuento de columnas verticales y un 97,48 de F1 en separadores horizontales mixtos sobre un conjunto de test cerrado de 4.221 paginas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone de vision tipo ViT/ConvNeXt (DINOv3) con cabeza de deteccion de objetos; destilado de un ensemble anclado en `historical-print-encoder` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | `fp32` (sin perdida) y `bf16` (compacto) |
| Idiomas soportados | multilingue (aplicable a documentos en cualquier idioma; incluye soporte LTR y RTL via `rtl=True`) |
| Licencia | `apache-2.0-and-dinov3` (licencia "other", enlazada en NOTICE) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de backbones de vision DINOv3: `timm/vit_base_patch16_dinov3.lvd1689m` y `timm/convnext_base.dinov3_lvd1689m`, junto con el modelo base `lovetech-ai/historical-print-encoder`. Se describe como destilado de un ensemble anclado en ese encoder historico, lo que sugiere una combinacion de caracteristicas de ViT y ConvNeXt para capturar tanto estructura global de pagina como detalles finos de lineas y medianiles. La cabeza resuelve una tarea de deteccion de objetos cuyo objetivo son secciones horizontales y cortes verticales de columna por banda.

No se dispone de informacion sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset ni si hubo tecnicas de ajuste como RLHF o DPO (no aplicables directamente a un modelo de vision). Como innovaciones tecnicas destacables, la model card menciona: el ajuste de cortes a valles de espacio en blanco normalizados por fondo local (`FastSnap`), el modo de lineas dinamicas con programacion dinamica (`line_mode="dynamic"`) para seguir reglas impresas curvadas, y el recorte con mascara de poligono (`crop_columns(mask_outside=True)`) para evitar que la tinta de columnas vecinas se cuele en el recorte.

## Capacidades

- Deteccion de secciones horizontales: identifica cabeceras, prosa a ancho completo, bandas de cuerpo multi-columna y notas al pie que ocupan todo el ancho.
- Segmentacion vertical de columnas por banda: aisla columnas de 1, 2, 3 o 4+ en orden de lectura exacto.
- Soporte de layouts mixtos: una misma pagina puede cambiar entre ancho completo y multi-columna, y el modelo predice el numero de columnas por banda.
- Orden de lectura LTR y RTL mediante el parametro `rtl=True`.
- Recorte limpio del cuerpo: elimina bordes oscuros de escaner, bordes de pagina y cabeceras/pies repetidos.
- Lineas dinamicas opcionales (`line_mode="adaptive"` y `"dynamic"`) para paginas curvadas, inclinadas o con medianiles estrechos.
- Recorte con mascara de poligono (`crop_columns()`) para eliminar sangrado de tinta entre columnas.
- Salida orientada a OCR: recortes de columna en orden de lectura listos para alimentar un motor de OCR o un VLM.
- No es un modelo de lenguaje: no tiene capacidades de generacion de texto, tool calling ni razonamiento multi-paso.

## Casos de uso

- Digitalizacion masiva de libros historicos: el modelo divide cada pagina escaneada en secciones y columnas antes de pasar a OCR, evitando que el texto de columnas contiguas se mezcle y que las notas al pie se fusionen con el cuerpo. Es adecuado por su exactitud reportada del 98,44 % en recuento de columnas sobre escaneos historicos no vistos.
- Diccionarios y obras de referencia multi-columna: aislar columnas de 3 o 4+ en orden de lectura exacto, con soporte RTL para obras en arabe o hebreo. El modo `"dynamic"` resulta util en diccionarios con medianiles estrechos donde las palabras se inclinan sobre el corte.
- Pipelines de OCR con VLM: preparar recortes limpios y sin sangrado antes de enviar cada columna a un modelo vision-lenguaje, reduciendo errores de orden de lectura que degradan la extraccion.
- Limpieza de bordes de escaner: eliminar bordes oscuros de cristal plano, bordes de pagina y cabeceras/pies repetidos de forma automatica, sin preprocesado manual.
- Procesado de encuadernaciones curvadas: con `line_mode="adaptive"` o `"dynamic"`, seguir reglas impresas curvadas y medianiles inclinados en escaneos sin enderezar, evitando recortar letras al cambiar de columna.
- Archivado y preservacion digital: generar recortes estructurados y metadatos de layout (secciones y columnas) para catalogar fondos historicos y facilitar la busqueda posterior.
- Analisis de layout en lotes: procesar lotes de paginas ya enderezadas con `line_mode="straight"` para maximizar velocidad en pipelines de alto volumen.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el conjunto "Sealed Book-Disjoint Historical Real Test (4.221 paginas, 109 obras no vistas)":

| Metrica | Valor |
|---|---|
| Vertical Column-Count Exact (All Bands) | 98,44 % |
| Horizontal Mixed Separator F1 | 97,48 |
| Vertical All-Bands Exact | 92,42 % |
| Horizontal Overall Exact | 92,13 % |
| E2E Strict Overall Full-Page Exact | 86,40 % |
| E2E Strict Full-Page Macro Exact | 81,75 % |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos de layout documental (por ejemplo, de la familia LayoutLM o Detectron2) ni datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo pesa 1,2 GB y se ofrecen pesos `fp32` y `bf16`, por lo que el peso en `bf16` seria aproximadamente la mitad del de `fp32`. La VRAM real depende del tamano de imagen de entrada y del backbone, no especificados.
- GPU recomendadas: no disponible. Al tratarse de backbones ViT-Base y ConvNeXt-Base, es esperable que quepa en GPU consumer, pero no hay datos confirmados en la informacion proporcionada.
- Cabe en GPU consumer: no disponible (no confirmado).
- Opciones de despliegue: el modelo se distribuye como libreria Python (`page_section_column_splitter`) con pesos safetensors; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada para modelos de segmentacion de layout documental (por ejemplo, LayoutLMv3, Detectron2-based layout models o DocLayout-YOLO). Los unicos modelos relacionados citados son los backbones base del propio autor (`lovetech-ai/historical-print-encoder`, `timm/vit_base_patch16_dinov3.lvd1689m`, `timm/convnext_base.dinov3_lvd1689m`), que no son alternativas de la misma tarea sino componentes de entrenamiento.

| Modelo | Tarea | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `lovetech-ai/page-section-column-splitter` | Deteccion de secciones y columnas | no disponible | no aplica | apache-2.0-and-dinov3 | Hugging Face |
| Alternativas de layout documental | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; el entrenamiento se centra en documentos historicos impresos (siglos XVIII-XIX), por lo que el rendimiento en documentos modernos o de otro tipo (formularios, tablas, revistas) no esta garantizado.
- Riesgo de alucinacion: no aplica en el sentido generativo (es un modelo de deteccion), pero si existe riesgo de detecciones erroneas de secciones o columnas en layouts atipicos.
- Limitaciones de contexto o idioma: es un modelo de vision; no procesa texto ni tiene ventana de contexto. El soporte multilingue se refiere a la capacidad de segmentar documentos en cualquier idioma, no a comprension linguistica.
- Restricciones de licencia: la licencia es `apache-2.0-and-dinov3` (categoria "other"), con enlace a NOTICE. Conviene revisar las condiciones de la licencia DINOv3 antes de uso comercial, ya que puede imponer restricciones adicionales a la Apache 2.0.
- Caveats para produccion: los benchmarks son declarados por el autor y figuran como no verificados; el modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que la validacion comunitaria es inexistente. El modo `"dynamic"` puede ser mas lento que `"straight"` y no hay datos de latencia publicados. No se especifican requisitos de hardware ni tamanos de imagen de entrada.

## Enlaces

- Hugging Face: https://huggingface.co/lovetech-ai/page-section-column-splitter
- Modelo base (encoder historico): https://huggingface.co/lovetech-ai/historical-print-encoder
- Backbone ViT DINOv3: https://huggingface.co/timm/vit_base_patch16_dinov3.lvd1689m
- Backbone ConvNeXt DINOv3: https://huggingface.co/timm/convnext_base.dinov3_lvd1689m
- Licencia NOTICE: https://huggingface.co/lovetech-ai/page-section-column-splitter/blob/main/NOTICE
- Unico resultado de busqueda web relevante: Google Traduction (https://translate.google.fr/), sin relacion con el modelo.
