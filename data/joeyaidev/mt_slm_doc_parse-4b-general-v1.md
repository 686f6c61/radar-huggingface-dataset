# joeyAIDev/mt_slm_doc_parse-4b-general-v1

## Resumen

mt_slm_doc_parse-4b-general-v1 es un modelo de vision-lenguaje de 4.000 millones de parametros derivado de Qwen/Qwen3.5-4B, desarrollado por joeyAIDev para la arena "doc_parse-4b-general-v1" de la plataforma Microtensor. Su tarea principal es convertir la imagen de una pagina en Markdown estructurado: cada bloque va precedido de su caja delimitadora en la pagina, las tablas se emiten como HTML, las ecuaciones como LaTeX, los graficos como titulo mas tabla de datos HTML, y las cabeceras y pies de pagina impresos como comentarios HTML.

El modelo se entrena mediante cinco etapas de ajuste supervisado con LoRA de rango 64 sobre las capas lineales del modelo de lenguaje, manteniendo congelado el torre de vision y fusionando los adaptadores en los pesos bf16. Ademas de la tarea principal de parseo, las etapas intermedias cubren otras tres llamadas del arnes de referencia: dividir un fichero en documentos y nombrar sus tipos, rellenar el JSON Schema de un tipo a partir del Markdown de las paginas con una cita por campo, y dibujar cajas sobre el texto citado en la imagen.

Es relevante ahora porque demuestra un caso de especializacion estrecha sobre un modelo base abierto de 4B con resultados medidos de forma reproducible: 0,958 de puntuacion media en 878 paginas retenidas frente a 0,442 del Qwen/Qwen3.5-4B original, con 20.895 MiB de pico de memoria GPU en una RTX 4090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer multimodal (vision-lenguaje), derivada de Qwen/Qwen3.5-4B |
| Parametros totales | 4B (segun el nombre del modelo y el modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens en la configuracion P1 del motor de la arena |
| Tipos de cuantizacion | no disponible (el repo distribuye pesos bf16 fusionados) |
| Idiomas soportados | no disponibles (la model card menciona paginas en chino del generador propio; el modelo base es multilingue) |
| Licencia | microtensor-submission (licencia "other"; enlace a https://www.microtensor.cloud/terms). El modelo base Qwen/Qwen3.5-4B es Apache-2.0 y su licencia se conserva en `training/base_license/LICENSE` |
| Formato de pesos | safetensors bf16 fusionados, unos 9,3 GB; `model-extra.safetensors` con los tensores `mtp.*` del base |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B (revision `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`), un transformer multimodal con torre de vision. El ajuste se realiza en cinco etapas de SFT, cada una con un LoRA de rango 64 sobre las capas lineales del modelo de lenguaje y con la torre de vision congelada, fusionado despues en los pesos bf16. El resultado conserva nombres y formas de tensor identicos a los del base, y se carga con `AutoModelForImageTextToText`; `config.json`, tokenizer y processor son los del base sin cambios.

Las etapas son: r1 (prompt exacto del especialista sobre filas de paginas del conjunto de estudio publico de la arena, con pensamiento desactivado); r3 (formularios empresariales sinteticos del generador propio mezclados con replay de r1); r6b (llamadas de split, extract y ground del arnes de referencia sobre ficheros sinteticos, con recibos escritos como tablas HTML y fechas de extractos bancarios en formato YYYY-MM-DD); v1 (prompt exacto de la arena sobre paginas, recortes de tablas y graficos, y formularios del generador, con objetivos en formato bloque-y-caja); y v2 (mas filas de graficos, tablas y DocLayNet, copias tipo escaneo, paginas en chino del generador, tablas de datos de graficos recortadas a 32 filas y exclusion de las paginas de patentes chinas del conjunto de estudio para evitar salidas que agotan el limite de tokens).

Los datos de entrenamiento combinan paginas sinteticas de formularios y ficheros multi-documento generados por scripts propios (con etiquetas del generador, sin salidas de modelos), filas del dataset microtensor-io/doc-parse-4b-general-v1 (EUR-Lex, Eurostat, proyectos de ley del estado de Washington, indicadores del Banco Mundial) y filas de microtensor-io/doc-parse-4b-general (SEC EDGAR, Federal Register, PubMed Central, arXiv, CORD v2, DocLayNet, ChartNet, PubTables-1M y SynthChartNet).

## Capacidades

- Conversion de imagen de pagina a Markdown estructurado con cajas delimitadoras por bloque.
- Tablas en HTML y ecuaciones en LaTeX.
- Graficos representados como titulo mas tabla de datos HTML (recortada a 32 filas en la etapa v2).
- Cabeceras y pies de pagina impresos como comentarios HTML.
- Division de ficheros en documentos y clasificacion de su tipo.
- Extraccion de campos a JSON Schema con una cita por campo.
- Localizacion ("grounding") de texto citado mediante cajas sobre la imagen.
- Procesamiento de paginas escaneadas (copias tipo escaneo incluidas en v2).
- Soporte de paginas en chino (generadas por el autor) y multilingue heredado del base.
- Modo de pensamiento desactivado en el prompt del especialista ("thinking off").

## Casos de uso

- Digitalizacion de facturas y recibos: el modelo convierte cada recibo en Markdown con sus lineas de articulo y totales como tablas HTML, lo que permite alimentar un ERP o un pipeline contable sin OCR adicional.
- Extraccion estructurada de extractos bancarios: las etapas r6b y v2 escriben la fecha de cada transaccion como YYYY-MM-DD y cada linea como parrafo o tabla, facilitando la carga en bases de datos financieras.
- Procesado de articulos cientificos en abierto: con material de PubMed Central y arXiv en el entrenamiento, puede emitir ecuaciones en LaTeX y tablas HTML de articulos para un repositorio de conocimiento.
- Analisis de graficos en informes: convierte un grafico en su titulo mas una tabla de datos HTML (hasta 32 filas), util para extraer series de informes anuales o estadisticas.
- Clasificacion y particion de paquetes documentales: la etapa r6b permite dividir un PDF multipagina en documentos individuales y nombrar su tipo antes de procesarlos por separado.
- Relleno de formularios con trazabilidad: genera el JSON de un tipo documental con una cita por campo y puede dibujar la caja del texto citado en la pagina, lo que da soporte a revision humana y auditoria.
- Archivado de documentacion legal y regulatoria: con EUR-Lex, Federal Register y proyectos de ley en los datos, puede convertir boletines y normativa a Markdown con estructura de bloques y cajas.

## Benchmarks y rendimiento

Mediciones del autor (no oficiales), en una RTX 4090 con la imagen de motor fijada de la arena y los argumentos P1 (contexto 40.960 tokens), una peticion cada vez:

| Metrica | Valor |
|---|---|
| Paginas retenidas completadas | 150 de 150 (0 en el limite de tokens) |
| Tokens de salida medios | 1.056 por pagina |
| Tiempo medio por pagina | 10,8 s |
| Tiempo hasta el primer token | 0,18-0,35 s |
| Tiempo por token | 9,9 ms |
| Memoria GPU pico | 20.895 MiB |
| Puntuacion media (scorer de la arena, 878 paginas retenidas) | 0,958 |
| Mismo scorer con Qwen/Qwen3.5-4B stock | 0,442 |
| Paginas con 0,85 o mas | 807 de 878 |
| Bloques con caja | todos |
| Caracteres inventados | 0,0098 |
| Bucles | 0,0000 |
| Salidas invalidas | 0,0011 |

En 2.200 filas adicionales del conjunto de estudio no entrenadas, 41 salidas (1,9%) alcanzaron el limite de tokens o se alejaron mucho de la referencia; 35 de ellas eran imagenes de grafico sueltas (35 de 600).

## Requisitos de hardware

- VRAM estimada: 20.895 MiB de pico medidos en bf16 con contexto de 40.960 tokens en la configuracion P1; el repo pesa 9,3 GB en bf16.
- GPU recomendada por el autor: RTX 4090 (perfil P1).
- En consumer GPU: cabe en RTX 4090 en bf16 con el contexto indicado; no hay datos para GPUs de menor VRAM. No se han publicado cuantizaciones GGUF ni int8/int4.
- Opciones de despliegue: el autor usa la imagen de motor fijada de la arena (no identificada en la informacion disponible) con los argumentos P1; el modelo se carga con `AutoModelForImageTextToText` de la libreria transformers.
- Latencia y throughput: 10,8 s por pagina, 0,18-0,35 s hasta el primer token y 9,9 ms por token, con una peticion simultanea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Puntuacion del scorer de la arena (878 paginas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_doc_parse-4b-general-v1 | 4B | 40.960 tokens (config P1) | 0,958 | microtensor-submission | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | 0,442 | Apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de parseo documental en la informacion proporcionada.

## Limitaciones y advertencias

- En 2.200 filas no entrenadas, un 1,9% de las salidas agoto el limite de tokens o se alejo mucho de la referencia; 35 de 600 imagenes de grafico sueltas presentaron este problema.
- No determinismo en las cajas: 10 arranques del motor en una RTX 4090 dieron 7 salidas distintas para las mismas paginas, con diferencias casi solo en los numeros de caja (casi siempre de 1).
- La licencia "microtensor-submission" remite a los terminos de Microtensor; las condiciones para uso comercial no se detallan en la informacion disponible.
- El modelo esta especializado en el formato de la arena doc_parse-4b-general-v1: el prompt exacto del especialista y el formato bloque-y-caja son parte del contrato de uso.
- Las paginas de patentes chinas del conjunto de estudio se excluyeron en v2, por lo que ese dominio puede estar peor cubierto.
- El recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.
- Los datos de entrenamiento incluyen material de terceros con licencias variadas (CDLA-Permissive-1.0, CDLA-Permissive-2.0, CC BY 4.0); las atribuciones estan en `training/data/dataset_LICENSES.md`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joeyAIDev/mt_slm_doc_parse-4b-general-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Terminos de licencia: https://www.microtensor.cloud/terms
- Dataset microtensor-io/doc-parse-4b-general-v1: https://huggingface.co/datasets/microtensor-io/doc-parse-4b-general-v1
- Dataset microtensor-io/doc-parse-4b-general: https://huggingface.co/datasets/microtensor-io/doc-parse-4b-general
