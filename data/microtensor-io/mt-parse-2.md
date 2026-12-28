# microtensor-io/MT-Parse-2

## Resumen

MT-Parse-2 es un modelo de 4,66 mil millones de parametros desarrollado por Microtensor que convierte la imagen de una pagina en Markdown estructurado, anadiendo a cada bloque un recuadro delimitador (`<!-- box: x0,y0,x1,y1 -->`) que indica su posicion en la pagina en una escala de 0 a 1000. El modelo parte de MT-Parse-1, a su vez construido sobre Qwen3.5-4B, y se entreno mediante fine-tuning sobre el conjunto publico `microtensor-io/doc-parse-4b-general-v1` junto con paginas sinteticas generadas por el minero ganador de la arena `doc_parse-4b-general-v1` de la serie Microtensor Document Intelligence en Bittensor Subnet 129.

El modelo resuelve el problema del parseo de documentos con salida directamente utilizable en pipelines de extraccion: mantiene el orden de lectura, convierte tablas a HTML con celdas combinadas, formulas a LaTeX, casillas de verificacion a `[x]` y `[ ]`, y separa cabeceras, pies de pagina y numeros de pagina en comentarios HTML fuera del texto principal. Su relevancia actual radica en que incorpora grounding visual local (una caja por bloque) en un modelo de 4B ejecutable en una unica RTX 4090 de 24 GB, algo que los modelos OCR generalistas de la misma escala no ofrecen por defecto.

La licencia es "microtensor" (todos los derechos reservados) para el modelo ajustado, mientras que el modelo base Qwen3.5-4B se distribuye bajo Apache 2.0. Los pesos ocupan 9,3 GB en bfloat16 y el repo se ha publicado el 28 de diciembre de 2026, sin descargas ni valoraciones registradas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal tipo Qwen3.5 (image-text-to-text), no disponible el detalle de capas, dimensiones o atencion |
| Parametros totales | 4.659.865.088 (4,66B) |
| Parametros activos | No es un modelo MoE; no aplica |
| Longitud de contexto | 16.384 tokens (servido con `--max-model-len 16384`; la model card menciona un limite de salida de 8.192 tokens) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (se publican pesos bfloat16; el repo ocupa 9,32 GB) |
| Idiomas soportados | No disponible |
| Licencia | Licencia "microtensor" (todos los derechos reservados); el modelo base Qwen3.5-4B es Apache 2.0 |
| Formato de pesos | Safetensors (repo con libreria `transformers`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de indicar que se apoya en Qwen3.5-4B y que la pipeline es `image-text-to-text` (entrada de imagen de pagina y salida de texto Markdown). Tampoco se informa del numero de tokens de entrenamiento, de la composicion del dataset ni de si se aplicaron fases de RLHF o DPO. Lo documentado es el proceso de ajuste: fine-tuning de MT-Parse-1 sobre el conjunto publico `microtensor-io/doc-parse-4b-general-v1` mas paginas sinteticas del minero ganador (UID 56), con seleccion en una arena de 14 entradas de las que 10 se puntuaron. Un examen adicional con 195 paginas no publicadas dio 193 aciertos.

La innovacion tecnica principal es la salida acoplada de Markdown y cajas de localizacion: cada bloque textual va precedido de un comentario HTML con coordenadas normalizadas sobre la imagen de la pagina (0-1000), lo que permite reconstructir la disposicion y alinear el texto extraido con su posicion visual. La inferencia se especifica con vLLM 0.32.0 en bf16, páginas de 1.280 px en el lado mayor, temperatura 0 y `enable_thinking: False` en la plantilla de chat. No se documentan tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Conversion de una pagina de imagen a Markdown conservando el orden de lectura y marcando encabezados por nivel.
- Extraccion de tablas a HTML, incluidas celdas combinadas.
- Reconocimiento de formulas matematicas en LaTeX.
- Deteccion de formularios con casillas `[x]` y `[ ]`.
- Preservacion de formato en linea: `<del>` para tachado, `<u>` para subrayado.
- Extraccion del titulo y texto de graficos, con tabla de valores en algunos casos.
- Segregacion de cabeceras, pies de pagina y numeros de pagina en comentarios HTML fuera del cuerpo.
- Grounding visual local: una caja `<!-- box: x0,y0,x1,y1 -->` por bloque.
- Interfaz conversacional via `chat_template_kwargs` (etiquetas think desactivables con `enable_thinking`).
- Compatible con `vllm serve` y con el cliente OpenAI por endpoint compatible.
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes, audio ni vision general fuera del parseo de documentos.

## Casos de uso

- Digitalizacion de informes financieros y publicaciones estadisticas: la model card muestra como caso oficial una pagina de consumer prices del US Bureau of Labor Statistics, con multiples filas de cabecera, que el modelo devuelve como tabla HTML con orden de lectura y cajas por bloque para conservar la maqueta.
- Extraccion de articulos cientificos con formulas: en olmOCR-bench arXiv math obtiene 84,8 frente a 67,3 de Qwen3.5-4B, lo que lo hace adecuado para convertir PDFs de preprints a Markdown con LaTeX limpio.
- Procesamiento de formularios y encuestas: la salida con `[x]`/`[ ]` permite capturar respuestas marcadas sin post-procesado adicional en pipelines de back-office.
- Enriquecimiento de datos con grounding: al devolver cajas normalizadas (0-1000) por bloque, el resultado se puede superponer sobre la imagen original para tareas de revision humana, trazabilidad o entrenamiento de modelos de layout.
- Segmentacion de cabeceras y pies para indexacion de corpus: el modelo aisla cabeceras, pies y paginacion en comentarios HTML, lo que simplifica la limpieza previa en pipelines RAG sobre documentacion empresarial repetitiva.
- Desplegable en entornos con una seule GPU consumer: cabe en 24 GB (RTX 4090) a 1.280 px con vLLM, lo que permite ejecutar el parseo en local sin depender de servicios OCR externos.
- Procesado de graficos con tabla: en charts logra 18,4 en ParseBench-2 frente a 1,7 de Qwen3.5-4B, suficiente para recuperar el titulo y el texto del grafico en informes de negocio (aunque los valores numericos solo son fiables si el grafico imprime cifras).

## Benchmarks y rendimiento

| Test | Qwen3.5-4B | MT-Parse-1 | MT-Parse-2 |
|---|---|---|---|
| ParseBench-2, overall | 40,0 | 52,1 | **63,8** |
| ParseBench-2, visual grounding | 0 | 0 | **66,9** |
| ParseBench-2, text | 64,7 | 69,8 | **74,0** |
| ParseBench-2, formatting | 65,4 | 78,2 | **80,7** |
| ParseBench-2, forms | 69,0 | 78,8 | **80,3** |
| ParseBench-2, tables | 39,4 | **65,5** | 62,4 |
| ParseBench-2, charts | 1,7 | **20,1** | 18,4 |
| olmOCR-bench, overall | 62,5 | 57,2 | **70,3** |
| olmOCR-bench, arXiv math | 67,3 | 11,9 | **84,8** |
| Texto inventado en ParseBench-2 (menor es mejor) | 10,1 % | 4,9 % | **3,8 %** |

Condiciones declaradas por el autor: vLLM 0.32.0, bf16, paginas de 1.280 px, temperatura 0, como maximo 8.192 tokens de salida, sin post-procesado, y con el prompt de arena propio de cada modelo. No se informan resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generalistas.

## Requisitos de hardware

- VRAM estimada: los pesos en bf16 son 9,32 GB; el despliegue de referencia se ejecuto con vLLM en una unica RTX 4090 de 24 GB, con lo que deberia caber en cualquier GPU de 16-24 GB si la memoria de KV cache a 16.384 tokens es suficiente (no se publica el consumo exacto).
- GPU recomendadas: RTX 4090 (configuracion validada por el autor). No se documentan pruebas en A100, H100 ni otros aceleradores.
- Consumer GPU: si, verificado en RTX 4090; para GPUs de menos de 16 GB seria necesario cuantizar (no se publican pesos cuantizados en el repo).
- Opciones de despliegue: `vllm serve microtensor-io/MT-Parse-2 --dtype bfloat16 --max-model-len 16384`, con API compatible con el cliente OpenAI (`/v1`). No se documentan recetas para llama.cpp, Ollama, TGI ni ONNX.
- Latencia y throughput: no disponibles. Solo se especifica que se procesa una pagina por peticion con 1.280 px en el lado mayor y hasta 8.192 tokens de salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ParseBench-2 overall | olmOCR-bench overall | Grounding por bloque | Licencia |
|---|---|---|---|---|---|---|
| MT-Parse-2 | 4,66B | 16.384 | 63,8 | 70,3 | Si | Microtensor (todos los derechos reservados) |
| MT-Parse-1 | No disponible (mismo linaje 4B) | No disponible | 52,1 | 57,2 | No | Microtensor |
| Qwen3.5-4B | 4B | No disponible | 40,0 | 62,5 | No | Apache 2.0 |

La ventaja principal de MT-Parse-2 sobre su antecesor y sobre el base Qwen3.5-4B se concentra en el grounding visual (66,9 frente a 0), el texto (74,0 frente a 69,8/64,7) y el rendimiento en arXiv math (84,8). Retrocede ligeramente frente a MT-Parse-1 en tablas (62,4 frente a 65,5) y graficos (18,4 frente a 20,1). No se dispone de datos de otros parsers de documentos comparables en la informacion ofrecida.

## Limitaciones y advertencias

- La licencia es "todos los derechos reservados": cualquier uso comercial requiere contacto con el autor. Solo el modelo base Qwen3.5-4B es Apache 2.0.
- Riesgo de alucinacion medido: 3,8 % de texto inventado en ParseBench-2 (aunque es la tasa mas baja de la comparativa, no es cero).
- En graficos que no imprimen valores, la model card advierte explicitamente de no usar los numeros generados.
- El limite de salida de 8.192 tokens puede truncar tablas muy largas; recomienda dividir la pagina si el output se corta.
- La salida exige revisar valores criticos contra la pagina antes de confiar en ellos.
- No hay datos sobre idiomas soportados ni sobre sesgos; todo el material publico esta en ingles.
- El prompt del repositorio debe usarse tal cual: el autor indica "use it exactly", lo que sugiere sensibilidad al formato de entrada.
- Solo se documenta una arquitectura de despliegue (vLLM, bf16); no hay garantias sobre otras rutas de inferencia ni sobre cuantizacion a 4/8 bits.
- El repositorio tiene 0 descargas y 0 likes y una licencia no estandar; conviene evaluar estabilidad y soporte a largo plazo antes de integrarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/microtensor-io/MT-Parse-2
- Blog de presentacion: https://www.microtensor.cloud/blog/introducing-mt-parse-2
- Datos de evaluacion (mt-parse-2-eval): https://huggingface.co/datasets/microtensor-io/mt-parse-2-eval
- Datos de entrenamiento (doc-parse-4b-general-v1): https://huggingface.co/datasets/microtensor-io/doc-parse-4b-general-v1
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
