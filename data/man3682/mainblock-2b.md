# Man3682/mainblock-2b

## Resumen

mainblock-2b es un modelo de lenguaje de 1.881.825.088 parametros (aproximadamente 2B) desarrollado por el usuario Man3682 y publicado en Hugging Face. Se trata de un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.5-2B, orientado a una tarea muy concreta: localizar el contenido principal de una pagina web y devolverlo como Markdown limpio, eliminando menus, pies de pagina, avisos de cookies, anuncios y listas de "articulos relacionados".

La relevancia del modelo radica en su enfoque "seleccionar y convertir": no reescribe el texto de la pagina, sino que elige que bloques numerados conservar (respondiendo solo con numeros de bloque, por ejemplo `12-13, 15-40`) y un conversor propio del paquete `mainblock` transforma esos bloques en Markdown. Esto reduce el riesgo de alucinacion de contenido y permite un rendimiento notable en benchmarks de extraccion de contenido web (ROUGE-5 F1 de 0,908 en 1.000 paginas reservadas de WebMainBench). Se distribuye bajo licencia Apache-2.0 y esta pensado para ejecutarse en GPU de consumo (unos 8 GB de VRAM).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (tipo Qwen3.5 text, segun el tag `qwen3_5_text` del Hub) |
| Parametros totales | 1.881.825.088 (aproximadamente 2B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Multilingue (etiqueta `multilingual`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen/Qwen3.5-2B, con salida en `text-generation` y peso completo en safetensors. La model card no detalla la arquitectura interna mas alla del tag `qwen3_5_text` y el modelo base, ni ofrece informacion sobre el numero de tokens de entrenamiento, la composicion del dataset o si se emplearon tecnicas de RLHF o DPO.

El flujo de trabajo descrito en la model card es diferenciador: el HTML se limpia (scripts, estilos y elementos ocultos), se divide en bloques numerados con su ruta de etiquetas y el inicio del texto, y el modelo devuelve unicamente numeros de bloque a conservar; un conversor propio del paquete `mainblock` genera el Markdown final. Ademas, la opcion `rules="wcxb"` incorpora una "cabeza de reglas" con 400 arboles de decision pequenos que se ejecutan en CPU tras el modelo, para acercarse a los criterios de contenido principal de WCXB.

## Capacidades

- Generacion de texto orientada a la tarea de extraccion de contenido principal web.
- Seleccion de bloques HTML y produccion de numeros de bloque como respuesta.
- Conversion del contenido seleccionado a Markdown limpio mediante el paquete `mainblock`.
- Eliminacion de ruido: menus, pies de pagina, banners de cookies, anuncios y listas de articulos relacionados.
- Capacidad multilingue (etiqueta `multilingual`).
- Soporte de dos criterios de "contenido principal": el propio del modelo y el modo WCXB (`rules="wcxb"`).
- No se documentan capacidades de tool calling, agentes, vision ni modo de razonamiento (thinking mode).

## Casos de uso

- Extraccion de articulos para agregadores de noticias: el modelo recibe el HTML de una pagina y devuelve el cuerpo del articulo en Markdown, listo para almacenar o buscar sin ruido de navegacion.
- Limpieza de documentacion tecnica: convierte paginas de documentacion en Markdown util para bases de conocimiento o RAG, conservando el texto original sin reescritura.
- Preprocesamiento para pipelines de IA: alimentar modelos de lenguaje o sistemas de busqueda con contenido web limpio y sin boilerplate, reduciendo tokens y ruido.
- Extraccion de descripciones de producto en tiendas online: obtener el texto descriptivo de productos eliminando menus, filtros y banners, util en tareas de catalogo o comparacion.
- Foros y hilos de conversacion: aislar el hilo relevante y descartar cabeceras, pies y recomendaciones, util para analisis de opiniones o moderacion.
- Construccion de datasets web: generar corpus Markdown de alta calidad a partir de paginas HTML, con la ventaja de que el texto proviene siempre de la propia pagina.
- Integracion en servicios de raspado de bajo coste: con un portatil con RTX 4070 (8 GB) y un tiempo mediano de aproximadamente 1 segundo por pagina tipica.

## Benchmarks y rendimiento

Resultados en WebMainBench (ROUGE-5 F1, solo texto, contra contenido principal marcado por humanos):

| Paginas | Recuento | ROUGE-5 F1 | Rango 95 % |
|---|---|---|---|
| Paginas reservadas totales | 1.000 | 0,908 | ±0,011 |
| Sitio web no presente en entrenamiento | 678 | 0,899 | ±0,015 |
| Sitio web presente en entrenamiento (otras paginas) | 322 | 0,927 | ±0,016 |

Comparativa cara a cara en las mismas 1.000 paginas (ejecutada por el autor):

| Sistema | Ejecucion | 1.000 paginas | 678 paginas de sitios nuevos |
|---|---|---|---|
| mainblock-2b | GPU | 0,908 | 0,899 |
| htmlsift mini 0.4 | CPU | 0,844 | 0,835 |
| Trafilatura 2.x | CPU | 0,794 | 0,785 |
| readability-lxml | CPU | 0,713 | 0,712 |

Resultados en WCXB:

| Modo | Metrica | Resultado |
|---|---|---|
| Modelo solo | Word F1 | 0,872 |
| Con `rules="wcxb"` (todas las 511 paginas de test) | — | 0,942 |
| Con `rules="wcxb"` (372 paginas no repetidas) | — | 0,936 |

## Requisitos de hardware

- VRAM estimada: no se publica cifra exacta; se indica el uso en una GPU de 8 GB (RTX 4070) para el modelo de aproximadamente 2B parametros.
- GPU recomendadas: RTX 4070 (8 GB) como ejemplo citado; GPUs de mayor memoria tambien son compatibles, aunque no se detallan.
- Cabe en GPU de consumo: si, segun el ejemplo de RTX 4070 con 8 GB.
- Opciones de despliegue: paquete `mainblock` con `Reader()` (descarga el modelo y usa GPU si esta disponible); tambien es compatible con `transformers` y endpoints. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: aproximadamente 1 segundo mediano por pagina tipica; las paginas largas tardan varios segundos. La cabeza de reglas de WCXB anade unos 0,1 segundos por pagina tipica en CPU, mas el tiempo de las otras dos herramientas.
- Paginas de mas de 16.000 tokens se muestran al modelo en forma reducida; el paquete lo hace por defecto.

## Comparativa con modelos similares

| Modelo | Enfoque | Ejecucion | ROUGE-5 F1 (1.000 paginas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mainblock-2b | LLM 2B fine-tune de Qwen3.5-2B | GPU | 0,908 | Apache-2.0 | Hugging Face |
| htmlsift mini 0.4 | Extraccion basada en reglas | CPU | 0,844 | No disponible | No disponible en el texto |
| Trafilatura 2.x | Extraccion basada en reglas | CPU | 0,794 | No disponible | No disponible en el texto |
| readability-lxml | Extraccion basada en reglas | CPU | 0,713 | No disponible | No disponible en el texto |

La comparativa con DeepSeek-V3.2 (sin modo thinking) aparece mencionada en la model card, pero el texto se corta antes de mostrar los resultados, por lo que no se dispone de las cifras completas. Advertencia del autor: los numeros de su configuracion no coinciden siempre con los publicados oficialmente (Trafilatura 2.x obtiene 0,794 aqui frente a 0,723 publicado; readability 0,713 frente a 0,654), por lo que conviene comparar solo dentro de la misma tabla.

## Limitaciones y advertencias

- El modelo no reescribe texto: solo selecciona bloques; por tanto no puede generar contenido que no este en la pagina, pero tampoco resume ni sintetiza.
- El rendimiento baja en sitios web no vistos durante el entrenamiento (0,899 frente a 0,927 en sitios conocidos).
- Paginas de mas de 16.000 tokens se truncan a una forma reducida, lo que puede afectar a documentos muy largos.
- La opcion `rules="wcxb"` requiere dependencias extra; `rs-trafilatura 0.1.1` solo tiene binario precompilado para Python 3.12 en Linux x86-64; en otras plataformas pip compila y necesita un compilador de Rust.
- Las herramientas basadas en reglas (htmlsift, Trafilatura, readability) son mucho mas rapidas en CPU, por lo que son preferibles cuando la velocidad importa mas que la calidad.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de contexto o idioma especificas.
- La licencia Apache-2.0 permite uso comercial tanto para los pesos como para el codigo.
- No se indican datos de cuantizacion ni de soporte de inferencia en CPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Man3682/mainblock-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset WebMainBench: https://huggingface.co/datasets/opendatalab/WebMainBench
- Papeis referenciados en los tags: arxiv:2605.21097 y arxiv:2511.23119
- No se incluyen otros enlaces (repositorio del paquete `mainblock`, demos o blogs) en la informacion disponible.
