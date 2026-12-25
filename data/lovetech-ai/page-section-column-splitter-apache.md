# lovetech-ai/page-section-column-splitter-apache

## Resumen

`lovetech-ai/page-section-column-splitter-apache` es un modelo de deteccion de objetos orientado a analisis de layout documental, desarrollado por LoveTech AI. Su tarea principal es segmentar paginas escaneadas de libros historicos en secciones horizontales y columnas verticales de lectura, de modo que el texto pueda enviarse a un motor OCR o a un modelo de vision-lenguaje sin que se mezcle el orden de lectura entre columnas ni se fusionen notas al pie con el cuerpo del texto.

El modelo se construye sobre el backbone `timm/caformer_m36.sail_in22k` (CAFormer-M36, un transformer jerarquico con atencion por etapas) afinado para deteccion de layout. Se distribuye con pesos en `safetensors`, en precision `fp32` y `bf16`, bajo licencia Apache-2.0 pura, sin pesos ni profesores con restricciones no comerciales en su linaje de entrenamiento, lo que lo hace apto para despliegue comercial.

Su relevancia actual radica en que la segmentacion previa de columnas es un cuello de botella habitual en proyectos de digitalizacion masiva de fondos historicos (diccionarios, glosarios, prensa, libros impresos de los siglos XVIII y XIX), donde los OCR comerciales fallan al reconstruir el orden de lectura en paginas con multiples bandas y columnas mixtas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CAFormer-M36 (backbone `timm/caformer_m36.sail_in22k`) afinado para deteccion de objetos / segmentacion de layout |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | pesos `fp32` y `bf16` incluidos en el repositorio; no se documentan cuantizaciones GGUF ni INT8 |
| Idiomas soportados | multilingue (etiqueta `multilingual`; el modelo opera sobre imagen, no sobre texto) |
| Licencia | Apache-2.0 (con atribucion obligatoria a LoveTech AI via `NOTICE`, seccion 4(d)) |
| Formato de pesos | `safetensors` (`fp32` y `bf16`) |
| Tamano del repositorio | 0,7 GB |
| Pipeline | `object-detection` |
| Modelo base | `timm/caformer_m36.sail_in22k` |

## Arquitectura y entrenamiento

El modelo parte del backbone CAFormer-M36 preentrenado en ImageNet-22k (`sail_in22k`), una arquitectura de vision jerarquica que combina bloques de atencion y convolucion en distintas etapas para extraer representaciones multiescala. Sobre ese backbone se ha realizado un ajuste fino supervisado para la tarea de deteccion de objetos aplicada a layout de pagina: prediccion de separadores horizontales entre bandas de contenido y de separadores verticales entre columnas, con salida en forma de cajas delimitadoras.

La model card indica que el entrenamiento se realizo sobre documentos historicos escaneados y que el linaje de entrenamiento no incluye pesos ni profesores con licencia no comercial (se menciona explicitamente la ausencia de DINOv3 de Meta y de pesos CC-BY-NC). No se documentan en la informacion disponible el numero de tokens o imagenes de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de ajuste como RLHF o DPO (no aplicables a un modelo de vision de este tipo).

Como innovaciones tecnicas destacables, el paquete incluye un modo de lineas dinamicas (`line_mode="adaptive"` y `"dynamic"`) que ajusta los cortes a reglas impresas curvadas o a pasillos de espacio en blanco mediante programacion dinamica, junto con recortes de columna enmascarados por poligono (`crop_columns(mask_outside=True)`) para evitar el sangrado de tinta entre columnas vecinas. Tambien incorpora un mecanismo de ajuste de cortes a valles de espacio en blanco denominado `FastSnap`.

## Capacidades

- Segmentacion de paginas escaneadas en secciones horizontales y columnas verticales de lectura.
- Deteccion de paginas con 1, 2, 3 o 4+ columnas, manteniendo el orden de lectura, con soporte para direccion izquierda-a-derecha y derecha-a-izquierda (`rtl=True`).
- Manejo de layouts mixtos: deteccion automatica de cambios entre encabezados a ancho completo, entradas a multiples columnas y notas al pie que ocupan todo el ancho, prediciendo el numero de columnas por banda.
- Recorte limpio del cuerpo de la pagina: eliminacion de bordes oscuros de escaner, bordes de pagina y encabezados o pies de pagina.
- Modos de linea `straight`, `adaptive` y `dynamic` para escaneos inclinados, curvados por la encuadernacion o con medianiles estrechos.
- Recortes de columna con mascara poligonal para evitar el sangrado de tinta de columnas adyacentes.
- Salida compatible con pipelines de OCR y con modelos de vision-lenguaje como paso previo a la lectura de texto.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling ni agentes: es un modelo puramente de vision y deteccion.

## Casos de uso

- Digitalizacion masiva de diccionarios y glosarios historicos: el modelo aisla cada columna en orden de lectura correcto antes de pasar la imagen a un motor OCR, evitando que las entradas de columnas contiguas se mezclen en una sola linea de texto. Es adecuado porque su precision de conteo de columnas es del 98,48 % en el conjunto de prueba declarado.
- Procesamiento de libros con layouts mixtos (titulos a ancho completo, cuerpo a dos columnas y notas al pie): el modelo corta cada banda horizontal por separado y predice el numero de columnas de cada una, lo que permite reconstruir el orden de lectura completo sin intervencion manual.
- Limpieza previa de escaneos de camara plana: el recorte del cuerpo elimina bordes oscuros, cabeceras y pies de pagina, reduciendo el ruido que degrada la precision del OCR posterior.
- Digitalizacion de fondos con encuadernacion curvada o medianiles estrechos: con `line_mode="adaptive"` o `"dynamic"` el modelo sigue reglas impresas curvadas y pasillos de espacio en blanco, evitando cortar palabras al cruzar la linea de columna.
- Preprocesado para pipelines de vision-lenguaje en archivos historicos: al entregar recortes de columna limpios y enmascarados, se reduce el riesgo de que un VLM mezcle contenido de columnas distintas al describir o transcribir la pagina.
- Procesamiento de prensa y publicaciones periodicas multicolumna: la deteccion por bandas permite separar titulares, cuerpos a varias columnas y recuadros, facilitando la extraccion estructurada de articulos.
- Integracion en cadenas de digitalizacion comercial: al estar bajo Apache-2.0 pura y sin pesos no comerciales en su linaje, puede desplegarse en productos comerciales con la atribucion exigida en el fichero `NOTICE`.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card, evaluados sobre el conjunto "Sealed Book-Disjoint Historical Real Test" (4.221 paginas, 109 obras no vistas). Ninguno de los valores esta verificado de forma independiente (`verified: false`).

| Metrica | Valor |
|---|---|
| Vertical Column-Count Exact (All Bands) | 98,48 % |
| Horizontal Mixed Separator F1 | 94,30 % |
| Vertical All-Bands Exact | 91,57 % |
| Horizontal Overall Exact | 91,28 % |
| E2E Strict Overall Full-Page Exact | 85,29 % |
| E2E Strict Full-Page Macro Exact | 78,42 % |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos de segmentacion de layout.

## Requisitos de hardware

- El repositorio ocupa 0,7 GB e incluye pesos `fp32` y `bf16`; el backbone CAFormer-M36 es de tamano medio, por lo que la inferencia cabe con holgura en GPU de consumo.
- VRAM estimada: no disponible de forma explicita en la informacion proporcionada; por el tamano del repositorio (0,7 GB) y el uso de `bf16`, el modelo es desplegable en GPU consumer con 8 GB o mas de VRAM.
- GPU recomendadas: no se especifican en la model card; por tamano, cabe en RTX 3060/4060/4090 y en aceleradores de datacenter como A100 o H100 para procesamiento por lotes a gran escala.
- Opciones de despliegue: el paquete se usa mediante la clase `PageSectionColumnSplitter.from_pretrained(...)` del modulo `page_section_column_splitter`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision de este tipo).
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card menciona procesamiento por lotes rapido con `line_mode="straight"` sobre escaneos ya enderezados, sin cifras concretas.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables de segmentacion de columnas y secciones de pagina bajo licencia Apache-2.0 pura. La model card menciona de forma indirecta que el modelo evita dependencias de DINOv3 de Meta y de pesos CC-BY-NC, pero no ofrece cifras ni nombres de alternativas con las que comparar parametros, contexto, rendimiento o disponibilidad.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `lovetech-ai/page-section-column-splitter-apache` | no disponible | no aplica (vision) | 98,48 % column-count exact; 85,29 % E2E strict | Apache-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false` en el `model-index`).
- El modelo esta especializado en documentos historicos escaneados; su comportamiento en documentos modernos, capturas de pantalla o layouts no impresos no esta documentado.
- La precision E2E estricta por pagina completa cae al 85,29 % (y al 78,42 % en la metrica macro), lo que implica que una parte no trivial de paginas requerira revision o correccion manual en produccion.
- La licencia Apache-2.0 exige atribucion obligatoria a LoveTech AI mediante el fichero `NOTICE` (seccion 4(d)); es un requisito adicional a considerar en el despliegue comercial.
- No se documentan sesgos conocidos ni tasas de alucinacion (no es un modelo generativo de texto), pero al ser un modelo de vision su rendimiento puede degradarse con escaneos de baja resolucion, ruido severo o layouts atipicos.
- El soporte multilingue se refiere a la etiqueta del modelo; al operar sobre imagen, la calidad depende de la legibilidad del texto impreso y no de un idioma concreto.
- No se documentan requisitos de version de Python, dependencias ni entorno de ejecucion en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/lovetech-ai/page-section-column-splitter-apache
- Modelo base: https://huggingface.co/timm/caformer_m36.sail_in22k
- Fichero `NOTICE` de atribucion: https://huggingface.co/lovetech-ai/page-section-column-splitter-apache/blob/main/NOTICE
- Ejemplos visuales: https://huggingface.co/lovetech-ai/page-section-column-splitter-apache/blob/main/assets/real_world_examples.png
- Demostracion de lineas dinamicas: https://huggingface.co/lovetech-ai/page-section-column-splitter-apache/blob/main/assets/dynamic_lines_demo.png
