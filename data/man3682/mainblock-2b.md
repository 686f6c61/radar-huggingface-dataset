# Man3682/mainblock-2b

## Resumen

mainblock-2b es un modelo de lenguaje de 1.881.825.088 parametros, ajustado a partir de Qwen/Qwen3.5-2B, especializado en extraccion de contenido principal de paginas HTML y su conversion a Markdown limpio. Lo desarrolla el usuario Man3682 y se distribuye bajo licencia Apache-2.0 a traves de Hugging Face. Su tarea concreta es eliminar menus, pies de pagina, banners de cookies, anuncios y listas de "articulos relacionados", conservando el articulo, la descripcion de producto, el hilo de foro o la documentacion.

El modelo no reescribe el texto: trabaja sobre una representacion de la pagina dividida en bloques numerados y responde unicamente con numeros de bloque (por ejemplo, `12-13, 15-40`). El paquete `mainblock` convierte despues esos bloques en Markdown. Esta restriccion reduce el riesgo de invencion de texto y hace que la inferencia sea rapida, con aproximadamente 1 segundo por pagina tipica en una RTX 4070 de 8 GB.

Es relevante ahora porque aborda una tarea de preprocesado muy comun en pipelines de RAG y scraping web con un modelo de solo 2B parametros, capacidades multilingues y metricas publicadas sobre WebMainBench (ROUGE-5 F1 de 0.918 en 1.000 paginas reservadas) y WCXB (word F1 de 0.943 con el modo de reglas). La version 0.3 del paquete anade un esquema de tres lectores que combina este modelo, un segundo LoRA (v7) y un lector auxiliar de 311M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5 (tipo `qwen3_5_text`, segun metadatos del Hub); detalles internos no disponibles |
| Parametros totales | 1.881.825.088 (aproximadamente 2B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible; la model card indica que las paginas de mas de 16.000 tokens se presentan al modelo en forma reducida |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | multilingue (etiqueta `multilingual`; no se detalla la lista de idiomas) |
| Licencia | Apache-2.0 (pesos y codigo) |
| Formato de pesos | safetensors (libreria `transformers`) |

Otros datos del Hub: tamano del repositorio 4,2 GB, pipeline `text-generation`, 198 descargas y 0 likes en el momento de la consulta, creado el 22 de diciembre de 2026 y actualizado el 26 de diciembre de 2026. Los tags incluyen `html`, `markdown`, `web-extraction`, `main-content-extraction`, `boilerplate-removal`, `conversational`, `multilingual`, `endpoints_compatible` y dos referencias arXiv: `2605.21097` y `2511.23119`.

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y se ha ajustado (finetune) para una tarea estructurada de seleccion de bloques. El pipeline descrito por el autor es secuencial: primero se limpia el HTML (se eliminan scripts, estilos y elementos ocultos), despues la pagina se divide en bloques numerados (parrafos, encabezados, elementos de lista o tablas completas) y el modelo recibe una linea por bloque con la ruta de etiquetas y el inicio del texto. La respuesta es una lista de numeros de bloque, que el convertidor del paquete `mainblock` transforma en Markdown.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La model card si menciona que el paquete 0.3 incorpora un segundo LoRA de ajuste sobre la misma base (v7), almacenado como diferencia (`team/v7_difference.safetensors`), y un lector auxiliar de 311M parametros (`team/small_reader.pt`, Apache-2.0) entrenado con las mismas reglas. Para el modo `rules="wcxb"` se usa una cabeza de reglas (400 arboles de decision en CPU) y un addon que lee los estados internos del modelo en la capa 16 (`team/wcxb_addon.safetensors`, `team/wcxb_addon_head.npz`).

## Capacidades

- Extraccion de contenido principal de paginas HTML y salida en Markdown limpio.
- Eliminacion de ruido de pagina: menus, pies, banners de cookies, anuncios y listas de articulos relacionados.
- Seleccion por bloques: el modelo solo devuelve numeros de bloque, sin reescribir texto, lo que permite conservar fidelidad literal al contenido de la pagina.
- Salida en HTML y Markdown (tags del Hub: `html`, `markdown`).
- Modo conversacional y multilingue (segun tags; no se detalla el alcance de idiomas).
- Soporte de dos conjuntos de reglas: reglas propias del modelo y `rules="wcxb"`.
- Opcion `links=True` en el paquete para conservar enlaces e imagenes en la salida.
- Integracion con `transformers` y endpoints compatibles (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, vision ni audio.
- No se describe un modo de razonamiento explicito ni etiquetas think en la model card.

## Casos de uso

- Pipelines de RAG sobre documentacion tecnica: el modelo reduce cada pagina HTML a su texto de articulo, eliminando navegacion y barras laterales antes de trocear y embeder en el indice vectorial. El tiempo de aproximadamente 1 segundo por pagina en una RTX 4070 lo hace viable para ingesta masiva.
- Scraping de articulos de prensa o blogs: al responder solo con numeros de bloque, el texto final proviene literalmente de la pagina, lo que reduce el riesgo de contaminacion por texto generado en un corpus de analisis o archivado.
- Extraccion de descripciones de producto en comercio electronico: con `rules="wcxb"` las rejillas y listas de productos se consideran contenido, lo que permite conservar especificaciones y listados que las reglas por defecto del modelo tienden a descartar.
- Limpieza de hilos de foro y comentarios: las reglas propias del modelo conservan comentarios bajo el articulo, utiles para estudios de opinion o moderacion de comunidades, mientras que `rules="wcxb"` los excluye cuando se busca solo el texto del articulo.
- Archivado y preservacion web: conversion de paginas guardadas en HTML a Markdown legible y sin ruido, manteniendo opcionalmente enlaces e imagenes con `links=True`.
- Evaluacion comparativa de extractores: el modelo expone metricas sobre WebMainBench y WCXB y puede ejecutarse en modo `Reader(team=False)` para obtener una linea base reproducible frente a Trafilatura o rs-trafilatura.
- Preprocesado para analisis linguistico o traduccion: se puede obtener el bloque de texto principal multilingue antes de aplicar traduccion automatica o clasificacion de documentos.

## Benchmarks y rendimiento

Resultados publicados por el autor. La metrica de WebMainBench es ROUGE-5 F1 frente al contenido principal marcado manualmente, solo texto, sobre paginas reservadas:

| Paginas | Conteo | Paquete 0.3 (equipo) | v1 solo | v7 solo | Diferencia equipo - v1 (rango 95%) |
|---|---|---|---|---|---|
| Todas las paginas reservadas | 1.000 | 0.918 | 0.908 | 0.909 | +0.010 (+0.005 a +0.016) |
| Sitio web no presente en entrenamiento | 678 | 0.907 | 0.898 | 0.897 | +0.009 (+0.003 a +0.015) |
| Sitio web presente en entrenamiento | 322 | 0.941 | 0.927 | 0.932 | +0.014 (+0.004 a +0.025) |

Rango bootstrap del 95% para la puntuacion del equipo en todas las paginas: 0.907 a 0.928. Con el paquete 0.2 y el modelo solo, los valores fueron 0.908 en todas las paginas y 0.899 en las 678 de sitios no vistos.

En WCXB:

| Configuracion | Paginas | Word F1 |
|---|---|---|
| Modelo solo | no disponible | 0.872 |
| `rules="wcxb"`, paquete 0.3, todas las paginas de test | 511 | 0.943 |
| `rules="wcxb"`, paquete 0.3, paginas sin pagina de desarrollo repetida | 372 | 0.938 |
| `rules="wcxb"`, paquete 0.2, todas las paginas de test | 511 | 0.942 |
| `rules="wcxb"`, paquete 0.2, paginas sin pagina de desarrollo repetida | 372 | 0.936 |

No se publican resultados de benchmarks generales de lenguaje (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- El autor indica que con el esquema de tres lectores de la version 0.3 basta una unica carga del modelo de 2B y 8 GB de memoria de GPU, ya que v7 se aplica como diferencia sobre v1.
- Velocidad: aproximadamente 1 segundo por pagina tipica (mediana) en una RTX 4070 de 8 GB; las paginas largas tardan varios segundos. La version 0.3 ejecuta el modelo de 2B dos veces, por lo que tarda aproximadamente el doble que la 0.2.
- La cabeza de reglas de `rules="wcxb"` se ejecuta en CPU y tarda unos 0,1 segundos por pagina tipica, ademas del tiempo de rs-trafilatura y Trafilatura.
- Tamano del repositorio: 4,2 GB, lo que orienta sobre el peso en disco de los pesos en precision completa.
- No se detallan estimaciones de VRAM para cuantizaciones (no disponibles) ni GPUs recomendadas distintas de la RTX 4070 citada.
- Opciones de despliegue documentadas: paquete Python `mainblock` (`pip install mainblock`), que descarga `Man3682/mainblock-2b` y usa GPU si esta disponible; tambien es utilizable via `transformers` y en endpoints compatibles (tag `endpoints_compatible`). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Para `rules="wcxb"` se requiere `pip install "mainblock[rules]"`; una de las dependencias, rs-trafilatura 0.1.1, solo tiene binario precompilado para Python 3.12 en Linux x86-64; en otras plataformas pip compila y necesita compilador de Rust.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento aducido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mainblock-2b | 1.881.825.088 | no disponible (truncado a 16.000 tokens en el paquete) | ROUGE-5 F1 0.918 en WebMainBench; word F1 0.943 en WCXB con reglas | Apache-2.0 | Hugging Face, paquete `mainblock` |
| Qwen/Qwen3.5-2B (modelo base) | ~2B | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Lector auxiliar de htmlsift (`team/small_reader.pt`) | 311M | no disponible | no disponible de forma aislada | Apache-2.0 | incluido en el paquete `mainblock` 0.3 |
| Trafilatura y rs-trafilatura | no aplica (extractor basado en reglas) | no disponible | se compara en el modo `rules="wcxb"`, sin cifras individuales en la informacion | no disponible | dependencia de `mainblock[rules]` |

No consta comparativa cuantitativa con otros modelos de extraccion de contenido principal en la informacion disponible.

## Limitaciones y advertencias

- El modelo no genera ni reescribe texto: solo selecciona bloques. Si la division en bloques del pipeline es incorrecta, la salida hereda ese error.
- Las paginas de mas de 16.000 tokens se presentan en forma reducida, lo que puede implicar perdida de contenido en paginas muy largas.
- El rendimiento depende del sitio web: ROUGE-5 F1 baja de 0.941 a 0.907 en paginas de sitios no vistos durante el entrenamiento, lo que indica cierto grado de sobreajuste al dominio.
- No se documentan sesgos conocidos ni el impacto de la calidad de la plantilla HTML de cada sitio.
- La tarea de extraccion esta sujeta a dos definiciones distintas de "contenido principal": las reglas del modelo conservan comentarios y a menudo excluyen rejillas de tienda; `rules="wcxb"` hace lo contrario. Hay que elegir explicitamente el modo.
- `rules="wcxb"` arrastra dependencias con instalacion fragil: rs-trafilatura 0.1.1 solo tiene build precompilado para Python 3.12 en Linux x86-64 y requiere Rust en otras plataformas.
- La licencia Apache-2.0 permite uso comercial tanto de pesos como de codigo, pero no se da informacion sobre las obligaciones derivadas del modelo base Qwen/Qwen3.5-2B en la documentacion consultada.
- El modelo tiene un numero bajo de descargas (198) y ningun like en el momento de la consulta; conviene validar su comportamiento en el dominio propio antes de llevarlo a produccion.
- No se han publicado datos de cuantizacion ni de despliegue en motores de inferencia habituales, por lo que el soporte en vLLM, llama.cpp o TGI no esta confirmado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Man3682/mainblock-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de evaluacion WebMainBench: https://huggingface.co/datasets/opendatalab/WebMainBench
- Referencia arXiv 2605.21097: https://arxiv.org/abs/2605.21097
- Referencia arXiv 2511.23119: https://arxiv.org/abs/2511.23119
