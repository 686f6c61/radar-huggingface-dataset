# btbtyler09/shrew-ocr-preview

## Resumen

shrew-ocr-preview es un modelo de vision-lenguaje especializado en inteligencia documental, desarrollado por el usuario independiente btbtyler09. Se trata de un fine-tune de Granite Vision 4.1 4B de IBM, con aproximadamente 4.000 millones de parametros, que transforma una imagen de pagina de documento en un objeto JSON estructurado que contiene metadatos, un resumen, fragmentos semanticos autocontenidos dimensionados para RAG, y figuras y tablas con cajas delimitadoras y representacion HTML. Dispone ademas de un modo texto que acepta HTML, Markdown o texto plano y devuelve el mismo esquema.

El modelo resuelve un problema concreto en pipelines de recuperacion aumentada: la conversion de documentos heterogeneos (PDF, escaneos, formularios, articulos con formulas y tablas) en unidades semantizadas listas para indexacion, evitando el troceado ciego por caracteres. La version v0.5 introduce dos etapas adicionales de ajuste supervisado sobre un corte de entrenamiento revisado y una edicion de pesos contra bucles de repeticion, con una mejora sustancial en la estructura de tablas.

Su relevancia actual radica en la combinacion de tamano contenido (4B, desplegable en una sola GPU) con una salida orientada a produccion, licencia Apache 2.0 y un contrato de servidor de referencia documentado. La ventana de contexto entrenada es de 30.000 tokens, que incluye prompt, imagen y salida conjuntamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (base Granite Vision 4.1 4B, familia granite4_vision) |
| Parametros totales | 3.997.206.464 (aproximadamente 4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 30.000 tokens de presupuesto entrenado (prompt + imagen + salida); servir con 32.768 |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en bf16) |
| Idiomas soportados | en (ingles declarado; el mix de entrenamiento incluye varias lenguas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16 fusionado, requiere custom_code) |

## Arquitectura y entrenamiento

El modelo parte de Granite Vision 4.1 4B, una arquitectura transformer multimodal con torre de vision y proyectores que conectan las representaciones visuales con el modelo de lenguaje. Sobre esa base se aplicaron dos etapas de ajuste supervisado con LoRA (rango 512 en el modelo de lenguaje, rango 64 en la torre de vision), posteriormente fusionadas a pesos completos. La etapa 1 consistio en 3.000 pasos a 64 filas por paso; la etapa 2 continuo desde el adaptador de la etapa 1 sobre un corte de entrenamiento revisado de 480.513 filas (una pagina por fila, secuencia maxima de 30.000 tokens, sin truncamiento), detenida en el paso 1.500, aproximadamente 0,2 epocas del corte.

El mix de entrenamiento incluye renders sinteticos de documentos, paginas reales, escritura manuscrita, formulas, tablas y varias lenguas. La funcion de perdida se calcula unicamente sobre los tokens del asistente, y las cajas de tablas y figuras etiquetadas por el modelo se enmascararon de la perdida. La torre de vision y los proyectores cambiaron en este fine-tune, por lo que no son identicos byte a byte a los de v0.4.x. Sobre los pesos fusionados se aplica una edicion adicional contra bucles de repeticion, cuyo efecto en paginas reservadas no es estadisticamente significativo segun el autor.

## Capacidades

- Extraccion estructurada de documentos: devuelve un unico objeto JSON por pagina con claves de metadatos, resumen, fragmentos semanticos y tablas.
- Metadatos: titulo, lista de autores, organizacion, ano y tipo de documento, con valor nulo cuando no se conoce.
- Segmentacion semantica para RAG: fragmentos autocontenidos con identificador, titulo, contenido, palabras clave y tipo de seccion dentro de una taxonomia fija entrenada.
- Reconocimiento optico de caracteres con correccion de orden de lectura.
- Conversion de tablas a HTML con estructura preservada y cajas delimitadoras en cuadrilateros de cuatro puntos sobre una rejilla 0-1000.
- Deteccion y descripcion de figuras, con caja delimitadora y leyenda.
- Procesamiento de formulas matematicas (metrica CDM).
- Manejo de escritura manuscrita.
- Modo texto: acepta HTML, Markdown o texto plano y produce el mismo esquema de salida.
- Capacidad conversacional e image-text-to-text segun el pipeline declarado.
- Soporte de tool calling y de agentes multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Indexacion de corpus normativo y contractual: el modelo convierte cada pagina de un PDF en fragmentos con titulo, palabras clave y tipo de seccion, de modo que el indice vectorial almacena unidades coherentes en lugar de cortes arbitrarios por caracteres, mejorando la precision del recuperador.
- Atencion al cliente sobre documentacion tecnica: al disponer de un resumen por pagina y de metadatos estructurados, un asistente puede citar la seccion exacta y la pagina de origen, reduciendo respuestas sin respaldo documental.
- Digitalizacion de facturas y formularios administrativos: la salida con cajas delimitadoras permite mapear cada campo extraido a su posicion en la imagen original, habilitando revision humana asistida sobre la region concreta.
- Migracion de tablas a formatos editables: la representacion HTML de tablas con TEDS de estructura de 80,24 en OmniDocBench v1.6 permite reconstruir tablas de informes financieros ocientificos en hojas de calculo o bases de datos sin transcripcion manual.
- Construccion de bases de conocimiento cientifico: el modelo procesa formulas y figuras ademas de texto, lo que resulta adecuado para articulos tecnicos donde la informacion critica esta fuera de los parrafos.
- Enriquecimiento de repositorios documentales ya digitalizados en HTML o Markdown: el modo texto aplica el mismo esquema sin necesidad de rasterizar, lo que permite reprocesar contenido web y wikis internas con el mismo pipeline.
- Verificacion de calidad documental en lote: la deteccion de figuras y tablas junto con las cajas permite auditar automaticamente si un documento contiene los elementos esperados (por ejemplo, si un informe incluye la tabla de resultados obligatoria).

## Benchmarks y rendimiento

Resultados sobre OmniDocBench v1.6, evaluador oficial, 1.651 paginas, CDM activado, pesos bf16. La columna final es el control sin la edicion contra bucles.

| Metrica | v0.4 | v0.4.1 | v0.5 (este repo) | v0.5 sin edicion de bucles |
|---|---|---|---|---|
| Distancia de edicion de texto (menor es mejor) | 0,1457 | 0,1367 | 0,1084 | 0,1070 |
| CDM de formulas | 84,18 | 84,24 | 85,94 | 85,01 |
| TEDS de tablas, media por pagina | 61,41 | 60,79 | 75,25 | 75,52 |
| TEDS de tablas, solo estructura, media por pagina | 65,32 | 64,61 | 80,24 | 80,50 |
| TEDS de tablas, media por tabla | 56,72 | 57,04 | 70,10 | 69,66 |
| TEDS de tablas, solo estructura, media por tabla | 60,40 | 60,64 | 75,36 | 74,29 |
| Distancia de edicion de orden de lectura (menor es mejor) | 0,2275 | 0,2185 | 0,2058 | 0,2089 |
| Global, TEDS media por pagina (formula oficial) | 77,01 | 77,12 | 83,45 | 83,28 |
| Global, TEDS media por tabla | 75,44 | 75,87 | 81,74 | 81,33 |

Nota del autor: las versiones v0.4.x se puntuaron en GPUs y build de servidor distintos a los de v0.5, por lo que la comparacion entre versiones no es estrictamente homogenea. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos publicados son bf16 con 3.997.206.464 parametros, lo que supone aproximadamente 8 GB solo en pesos; con cache KV y procesamiento de imagen para 32.768 tokens de contexto, el consumo real se situa por encima de esa cifra. No se proporcionan mediciones concretas de VRAM en la informacion disponible.
- GPU recomendadas: el ejemplo oficial de despliegue usa vLLM con `--max-model-len 32768`, lo que encaja en A100 40 GB, H100 y L40S. Una RTX 4090 de 24 GB es plausible en bf16 para una sola imagen por prompt, aunque no esta confirmado por el autor.
- Cabe en GPU de consumo: previsiblemente en RTX 4090 y RTX 3090 de 24 GB; en tarjetas de 16 GB requeriria cuantizacion, cuya disponibilidad no esta documentada.
- Opciones de despliegue: vLLM es la via de referencia, con `--trust-remote-code`, `--limit-mm-per-prompt '{"image":1}'` y `--no-enable-prefix-caching`. Sobre ella se ejecuta shrew-server (version 0.5.0 o superior), instalado desde clonacion del repositorio con `pip install .[server,figures]`, no desde PyPI. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shrew-ocr-preview v0.5 | aproximadamente 4B | 30.000 tokens entrenados | Extraccion JSON estructurada para RAG, salida con esquema fijo | Apache 2.0 | Hugging Face, requiere shrew-server |
| ibm-granite/granite-vision-4.1-4b | aproximadamente 4B | no disponible | Vision-lenguaje generalista | Apache 2.0 | Hugging Face |
| Modelos OCR dedicados de gran tamano | no disponible | no disponible | OCR y layout | variable | variable |

La comparacion cuantitativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada. La diferencia funcional frente a su modelo base es el contrato de salida: Granite Vision 4.1 4B es un modelo generalista, mientras que shrew-ocr-preview impone un esquema JSON concreto y un presupuesto de contexto planificado por el servidor.

## Limitaciones y advertencias

- Version preliminar: los pesos se actualizan en el mismo nombre de repositorio, por lo que es imprescindible fijar la etiqueta `v0.5` o una revision concreta mediante `revision=` para reproducir resultados.
- Dependencia de servidor: el contrato completo de entrada y salida solo lo implementa shrew-server 0.5.0 o superior; servir los pesos con otra pila no reproduce el comportamiento documentado.
- Regresion en figuras: la recall de figuras disminuye respecto a v0.4.x y aumentan los falsos positivos lejanos.
- Fragmentacion de tablas: el modelo divide tablas grandes, y ocasionalmente figuras, en franjas apiladas con mas frecuencia que en versiones anteriores.
- Efecto no significativo: el autor declara que el efecto de la edicion contra bucles en paginas reservadas no es estadisticamente significativo.
- Comparacion entre versiones no homogenea: v0.4.x se evaluo con GPUs y build de servidor distintos, lo que limita la lectura directa de las diferencias.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta documentado pese a que el mix de entrenamiento incluya varias lenguas.
- Riesgo de alucinacion: en campos de metadatos como autores, organizacion o ano el modelo puede generar valores plausibles; el esquema admite nulos, pero no garantiza su uso correcto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones heredadas del modelo base Granite Vision 4.1 4B de IBM.
- Taxonomia cerrada: `section_type` solo toma valores de un conjunto fijo entrenado; los consumidores deben aceptar el conjunto completo que documenta el servidor para no rechazar salidas validas.
- Formato de cajas cambiado: v0.5 devuelve cuadrilateros de cuatro puntos en rejilla 0-1000, frente a `[x0, y0, x1, y1]` de v0.4.x; el codigo cliente debe adaptarse.
- Contexto: servir por debajo de 30.000 tokens hace que el endpoint `/health` del servidor informe `degraded`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/btbtyler09/shrew-ocr-preview
- Modelo base Granite Vision 4.1 4B: https://huggingface.co/ibm-granite/granite-vision-4.1-4b
- Servidor de referencia shrew-server: https://github.com/btbtyler09/shrew-server
