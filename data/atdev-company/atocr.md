# atdev-company/AtOCR

## Resumen

AtOCR es un modelo de vision-lenguaje especializado en OCR y parseo de documentos, desarrollado por atdev-company. Deriva mediante fine-tuning de OvisOCR3 (ATH-MaaS/OvisOCR3) y convierte una imagen de pagina en Markdown limpio, tablas HTML, formulas LaTeX y datos estructurados a partir de graficos. Su proposito es alimentar pipelines de RAG: un unico prompt procesa paginas, graficos, fotografias o combinaciones de ellos sin una etapa previa de deteccion de contenido.

El modelo tiene 853 millones de parametros en bf16 (1,7 GB en el repositorio) y una ventana de contexto de 32.768 tokens, segun la configuracion de servicio incluida en la model card. Frente a alternativas de OCR abiertas de mayor tamano, el autor reporta 78,6 puntos de media en diez benchmarks de OCR y RAG, a un punto del mejor modelo abierto evaluado, Chandra OCR 2 (5,3B, 79,4). Es relevante ahora por su relacion tamano-rendimiento y por estar disenado especificamente para integrarse en sistemas de recuperacion documental.

El soporte de idiomas se limita a coreano, ingles y chino. La licencia no esta declarada en la informacion disponible, lo que constituye un bloqueo para su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en qwen3_5 (pipeline image-text-to-text); detalles internos no disponibles |
| Parametros totales | 853 millones (852.985.920 en metadata del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun ejemplo de despliegue con `--max-model-len 32768`) |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16) |
| Idiomas soportados | Coreano (ko), ingles (en), chino (zh) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Modelo base | ATH-MaaS/OvisOCR3 |
| Libreria | transformers (>= 5.19) |
| Tamano del repositorio | 1,7 GB |

## Arquitectura y entrenamiento

AtOCR es un modelo de vision-lenguaje de tipo image-text-to-text construido sobre la arquitectura marcada como `qwen3_5` en el Hub y afinado desde OvisOCR3. La model card no detalla el backbone concreto (componente visual, encoder de lenguaje, tipo de atencion) ni el numero de tokens de entrenamiento, la composicion del dataset o si se emplearon tecnicas de alineamiento como RLHF o DPO: esos datos figuran como no disponibles. En el despliegue se utiliza `enable_thinking: False`, lo que indica que la arquitectura incorpora etiquetas think que se desactivan en inferencia.

La innovacion principal esta en el diseno de la interfaz: mientras OvisOCR3 usa prompts distintos para paginas, pies de figura y datos de graficos, AtOCR unifica todo en un unico prompt fijo (`prompt.txt`) que debe enviarse literalmente. A cambio, no realiza extraccion de campos, bounding boxes de palabras, traduccion ni tablas a traves de varias paginas. El autor reporta que un ajuste fino de menos de dos horas en una GPU mejoro las tablas en coreano en 9,9 puntos, lo que sugiere un proceso de entrenamiento ligero y replicable.

## Capacidades

- Transcripcion de texto, titulos y listas a Markdown respetando el orden de lectura, sin traduccion.
- Reconocimiento de tablas con celdas combinadas, emitidas como HTML con `rowspan` y `colspan`.
- Tablas anidadas (tablas dentro de tablas) con anidamiento de varios niveles; el autor reporta 99 casos resueltos frente a 56 del siguiente mejor modelo en una prueba propia mayoritariamente sintetica.
- Titulos y notas de tabla marcados como `<caption>` y `<footnote>`.
- Conversion de formulas a LaTeX en lineas `$...$` y `$$...$$`.
- Conversion de graficos a datos: bloque `<figure data-type="chart">` con la tabla de datos.
- Descripcion de diagramas de flujo (`<figure data-type="flow_chart">`) con todas las etiquetas, sin flechas.
- Identificacion y descripcion de fotografias, infografias, mapas, sellos, firmas, logos y codigos QR mediante `<figure data-type="...">`, incluyendo descripcion textual en `<picture_description>`.
- Deteccion de casillas marcadas y sin marcar: `<checkbox_selected>` y `<checkbox_unselected>`.
- Marcado de encabezado, pie y numero de pagina: `<page_header>`, `<page_footer>`, `<page_number>`.
- Capacidad de proceso con un unico prompt para cualquier tipo de imagen, sin paso previo de clasificacion.
- No soporta tool calling ni function calling, extraccion de campos estructurados, bounding boxes ni traduccion, segun la model card.

## Casos de uso

- Construccion de un corpus de RAG documental: el modelo convierte paginas escaneadas o PDF rasterizados en Markdown con tablas HTML y formulas LaTeX listas para indexar, lo que reduce la perdida de informacion en tablas complejas respecto a extractores lineales.
- Procesamiento de informes financieros con tablas anidadas: la capacidad de emitir `<table>` anidadas y `caption`/`footnote` permite conservar la estructura de estados financieros que los OCR planos aplanan o descartan.
- Digitalizacion de graficos en articulos cientificos: la salida `<figure data-type="chart">` con la tabla de datos asociada permite pasar directamente a analisis numerico o a series temporales sin transcripcion manual.
- Extraccion de formularios y documentos administrativos: las etiquetas de casillas seleccionadas y no seleccionadas, junto con el marcado de encabezado y pie, habilitan la reconstruccion de formularios y su indexacion por pagina.
- Tramite y clasificacion de correo entrante: sobre paginas con sellos, firmas, logos y codigos QR, el modelo devuelve texto y descripcion de estos elementos, lo que facilita el enrutamiento por tipo de documento.
- Alimentacion de motores de busqueda interna sobre manuales tecnicos: diagramas de flujo con sus etiquetas y formulas LaTeX se indexan como texto, lo que permite consultas semantico-estructurales sobre documentacion de producto.
- Servicio de OCR a gran volumen con coste controlado: con 0,85B de parametros, el autor reporta 18 paginas por segundo en su motor y aproximadamente 0,02 USD por cada 1.000 paginas, lo que hace viable el reprocesamiento masivo de archivos historicos.
- Ajuste fino sectorial: el autor documenta un fine-tuning en menos de dos horas sobre una sola GPU que mejoro tablas en coreano en 9,9 puntos, lo que permite adaptar el modelo a dominios o idiomas propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks detallados por tarea en la informacion disponible. La model card solo ofrece agregados propios y una comparacion con OHR-Bench:

| Metrica | AtOCR | Referencia |
|---|---|---|
| Media en 10 benchmarks de OCR y RAG (autor) | 78,6 | Chandra OCR 2: 79,4 (5,3B, ~6x mayor) |
| Ranking en dos tablas publicas de OHR-Bench | 1.o de 11 | No disponible el resto del ranking |
| Ranking medio en dos pruebas de RAG del autor | 1.o de 5 modelos abiertos | No disponible |
| Tablas anidadas (prueba propia, mayoritariamente sintetica) | 99 | Mejor alternativo: 56 |
| Rendimiento en su motor AtOCRServe (A100) | 18 paginas/sg; ~0,02 USD por 1.000 paginas | 3,6x la velocidad de vLLM en una A100 |

Advertencia: todos los numeros son ejecuciones propias del autor salvo la clasificacion en OHR-Bench; la prueba de tablas anidadas es propia y mayoritariamente sintetica.

## Requisitos de hardware

- VRAM para inferencia en bf16: aproximadamente 2 GB de pesos mas memoria para el estado de Key/Value y la cache visual; no disponible cifra exacta publicada.
- GPU recomendada en la documentacion: una A100 para el motor AtOCRServe; cualquier GPU con capacidad para bf16 y al menos 4-6 GB de VRAM deberia ser suficiente en la practica, pero no hay mediciones oficiales en consumer.
- Cabe en GPU de consumo: si, en modelos como RTX 3060 12 GB, RTX 4070, RTX 4090, con la salvedad de que no hay cifras oficiales de memoria medida.
- Opciones de despliegue: vLLM (ejemplo incluido con `--max-model-len 32768` y `--limit-mm-per-prompt '{"image": 1}'`), Transformers >= 5.19 con `AutoModelForImageTextToText`, y el motor propio AtOCRServe. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 18 paginas por segundo en AtOCRServe sobre una A100, 3,6 veces mas rapido que vLLM segun el autor; no disponible la latencia por pagina en vLLM ni en GPU de consumo.
- Preprocesado de imagen recomendado en los ejemplos: `min_pixels` 448x448 y `max_pixels` 2880x2880; `max_tokens` hasta 16384 con `temperature=0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AtOCR | 853M | 32.768 tokens | 78,6 media en 10 benchmarks; 1.o de 11 en OHR-Bench | No disponible | Hugging Face: atdev-company/AtOCR |
| Chandra OCR 2 | 5,3B | No disponible | 79,4 media en 10 benchmarks (autor) | No disponible | No disponible en la informacion |
| OvisOCR3 (base) | No disponible | No disponible | No disponible | No disponible | Hugging Face: ATH-MaaS/OvisOCR3 |
| Otros modelos abiertos del test (3 adicionales) | No disponible | No disponible | Inferior a AtOCR en la media de RAG | No disponible | No disponible |

La comparativa se limita a lo reportado por el autor; no hay datos independientes de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: sin licencia explicita no hay permiso claro para uso comercial ni redistribucion; es el principal bloqueo para produccion.
- Prompt fijo: el modelo fue entrenado con exactamente el texto de `prompt.txt`, incluido el salto de linea inicial; otros prompts o instrucciones no estan soportados.
- Idiomas limitados a coreano, ingles y chino; no hay evaluacion publicada en castellano ni en otros idiomas.
- Sin extraccion de campos, bounding boxes, traduccion ni tablas a traves de varias paginas: si el pipeline necesita estas funciones, hace falta otro modelo o componente.
- Riesgo de repeticion degenerativa: la model card advierte que un `finish_reason` igual a `length` suele indicar que el modelo se ha repetido; esas paginas deben revisarse manualmente.
- Descripciones generadas: el texto dentro de `<picture_description>` lo escribe el modelo, por lo que puede contener imprecisiones; el resto de la salida es transcripcion.
- Riesgo de alucinacion no cuantificado: no hay datos publicados sobre tasas de error por tipo de documento.
- Pruebas de rendimiento no independientes: la mayoria de cifras proviene de ejecuciones del propio autor y la prueba de tablas anidadas es sintetica.
- Sin datos de sesgos: no disponible.
- Observabilidad baja en el Hub: 0 descargas y 0 likes en el momento de la consulta; el modelo se publico y actualizo el 30 de diciembre de 2026, por lo que aun no tiene validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/atdev-company/AtOCR
- Modelo base: https://huggingface.co/ATH-MaaS/OvisOCR3
- Repositorio de codigo: https://github.com/atdev-company/AtOCR
- Motor de servicio: https://github.com/atdev-company/AtOCRServe
- Informe tecnico: https://github.com/atdev-company/AtOCR/blob/main/docs/TECHNICAL_REPORT.md
