# Aratako/Drama-3-Japanese-v2

## Resumen

Drama-3-Japanese v2 es un ajuste fino en japones del modelo de sintesis de voz Fish Audio Drama 3, publicado por el desarrollador Aratako. Convierte texto japones en voz de un solo hablante y admite condicionamiento opcional mediante audio de referencia, una caption de voz ("Voice caption"), una caption de estilo ("Style caption") y etiquetas insertadas directamente en el texto. La arquitectura es del tipo Fish Omni, con el tag de Hub "bsgemm-moe", que sugiere componentes de mezcla de expertos con kernels GEMM bfloat16, aunque no se detalla su configuracion interna.

El modelo pesa unos 35.900 millones de parametros segun los metadatos del Hub y el repositorio ocupa 41,5 GB. Su relevancia actual radica en que combina dos modos de control poco habituales en TTS: diseno de voz sin audio de referencia (describiendo al hablante en japones o ingles) y clonacion a partir de hasta tres clips de la misma persona, ademas de control por etiquetas libres y siete etiquetas con ambito heredadas de Drama 3.

La version v2 cambia la base al revision de `fishaudio/drama-3` del 29 de octubre de 2026, reutiliza los datos y anotaciones japonesas de `Aratako/Irodori-TTS-v5-Small`, separa la caption unica de v1 en Voice y Style, y sustituye las etiquetas japonesas de v1 por etiquetas en ingles compatibles con Drama 3. Se distribuye bajo licencia Fish Audio Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fish Omni, transformer con componentes MoE (tag de Hub: `bsgemm-moe`); detalle interno no disponible |
| Parametros totales | 35.899.643.008 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (ja) para el texto; las captions de voz y estilo aceptan japones e ingles |
| Licencia | Fish Audio Community License (`fish-audio-community-license`) |
| Formato de pesos | safetensors |
| Pipeline | text-to-speech |
| Tarea | Generacion de voz en japones, clonacion de voz, diseno de voz, voz emocional |
| Modelo base | fishaudio/drama-3 (revision de 2026-10-29) |
| Tamano del repositorio | 41,5 GB |

## Arquitectura y entrenamiento

El modelo se construye sobre Fish Audio Drama 3, una arquitectura Fish Omni orientada a generacion de habla. Los metadatos del Hub indican el tag `bsgemm-moe`, lo que apunta a bloques de mezcla de expertos ejecutados con GEMM en bfloat16; no se ha publicado el numero de expertos, los parametros activos ni el mecanismo concreto de atencion. La interfaz de inferencia es la misma que la de Drama 3: basta con sustituir la ruta del checkpoint, lo que simplifica la migracion desde el modelo base.

El ajuste fino se realizo sobre la revision de `fishaudio/drama-3` del 29 de octubre de 2026 y emplea el mismo conjunto de datos de habla japonesa y anotaciones que `Aratako/Irodori-TTS-v5-Small`. No se especifican el numero de horas de audio, la composicion del dataset, ni si hubo etapas de RLHF o DPO. Entre los cambios de diseno de la v2 destaca la separacion de la caption unica de la v1 en dos campos: Voice caption (quien habla) y Style caption (como habla), lo que permite combinar voz disenada o clonada con estilos independientes. Tambien se adopta el formato de etiquetas de Drama 3: etiquetas libres entre corchetes y etiquetas con ambito delimitadas por `<tag>...</tag>` (etiquetas de estilo como `whisper`, `emphasis`, `slow` o `soft`).

## Capacidades

- Sintesis de voz en japones a partir de texto, con un solo hablante por generacion.
- Diseno de voz sin referencia: descripcion del hablante mediante una Voice caption en japones o en ingles.
- Caption de estilo: control global de emocion, ritmo y modo de locucion, combinable con voz disenada o clonada.
- Clonacion de voz con hasta tres clips de referencia del mismo hablante.
- Control por etiquetas libres en ingles dentro del texto, por ejemplo `[calm, matter-of-fact]`, `[hesitant, shy]`, `[soft breathy giggle]` o `[pause]`.
- Etiquetas con ambito para modular segmentos: `whisper`, `emphasis`, `slow` y `soft` entre las mostradas, heredadas del formato de Drama 3.
- Generacion de locuciones largas con marcas de pausa, respiraciones y cambios de estilo a lo largo del texto.
- Control combinado: etiquetas en texto + audio de referencia + Style caption en una misma peticion.
- Compatibilidad directa con el codigo de inferencia de Drama 3.

## Casos de uso

- Audiolibros y narracion: el modelo genera locuciones largas con etiquetas de pausa, respiracion y cambio de estilo, como muestra el ejemplo de narrativa extensa de la model card, lo que permite producir capitulos completos con un solo pase y control fino del ritmo.
- Doblage y voz de personaje: el diseno de voz mediante Voice caption y Style caption permite crear voces distintas sin grabaciones, util para personajes de videojuegos, animacion o ficcion sonora donde cada personaje debe sonar consistente entre lineas.
- Asistentes de voz en japones: la sintesis de texto a voz con control de estilo (`[calm, matter-of-fact]`, `[warm, reassuring]`) y la clonacion de la voz corporativa permiten integrar respuestas habladas con la voz de marca en agentes conversacionales.
- Contenido de accesibilidad: conversion de articulos, documentacion o correos japoneses a audio con una voz clonada del propio usuario o con una voz disenada, para lectura en movilidad o para personas con discapacidad visual.
- Prototipado rapido de lineas de voz: la compatibilidad con el codigo de Drama 3 y con el formato de etiquetas en ingles permite reutilizar pipelines ya construidos sobre el modelo base y sustituir solo el checkpoint.
- Formacion y e-learning: explicaciones locutadas con estilos controlados (pausas, enfasis con `emphasis`, ritmo lento con `slow`) para materiales didacticos de japones o contenidos corporativos.
- Referencia para investigacion en TTS japones: el modelo sirve como checkpoint base para experimentos de control de emocion, diseno de voz y clonacion en japones, con demos y muestras publicadas para comparar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye muestras de audio comparativas (diseno de voz, etiquetas, clonacion, generaciones largas y control combinado), pero no metricas cuantitativas como MOS, similitud de hablante o tasas de error de reconocimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia orientativa, 35.900 millones de parametros en bfloat16 exigen del orden de 70 a 80 GB de VRAM solo para pesos, sin contar el codificador de voz ni buffers de generacion; en cuantizacion de 8 bits el peso rondaria los 36 GB y en 4 bits los 18 GB, aunque no se confirman tipos de cuantizacion compatibles.
- GPU recomendadas: para pesos sin cuantizar del orden de 80 GB (A100 80GB, H100 80GB o repartidas entre varias GPU); para cuantizacion de 8 bits podrian ser suficientes 40-48 GB (A6000, L40S, A100 40GB).
- Cabe en consumer GPU: no con el checkpoint sin cuantizar; podria caber en tarjetas de 24 GB (RTX 3090, RTX 4090) solo con cuantizacion agresiva, no verificada en la documentacion.
- Opciones de despliegue: inferencia con el codigo oficial de Drama 3 sustituyendo la ruta del modelo; soporte de vLLM, llama.cpp, Ollama o TGI no disponible. Existe un demo en Hugging Face Space.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Drama-3-Japanese v2 (Aratako) | 35,9 mil millones | no disponible | TTS japones, clonacion y diseno de voz | Fish Audio Community License | Hugging Face (repo 41,5 GB) |
| fishaudio/drama-3 | no disponible | no disponible | TTS multilingue, diseno de voz, etiquetas | no disponible en el repo | Hugging Face |
| Aratako/Irodori-TTS-v5-Small | no disponible | no disponible | TTS japones | no disponible en la informacion | Hugging Face |

No hay datos publicados de benchmarks que permitan comparar rendimiento entre los tres modelos. Drama 3 es el modelo base y comparte codigo de inferencia y formato de etiquetas; Irodori-TTS-v5-Small aparte del conjunto de datos compartido, no se conocen detalles.

## Limitaciones y advertencias

- Genera voz de un solo hablante: no admite dialogos entre varias voces en un mismo audio.
- Solo texto en japones: los idiomas distintos del japones no estan soportados para la entrada de texto, aunque las captions pueden escribirse en ingles.
- Las etiquetas de la v1 (`[笑いながら]` y similares) ya no son validas; los usuarios que migren deben usar el formato de Drama 3 con etiquetas libres en ingles y etiquetas con ambito.
- Licencia Fish Audio Community License: no es una licencia libre estandar y puede imponer condiciones al uso comercial; hay que revisar el archivo `LICENSE` antes de desplegar en produccion.
- Riesgo de alucinacion o artefactos en la voz no documentado; como en cualquier TTS, la fidelidad de la clonacion depende de la calidad y cantidad de los clips de referencia (hasta tres).
- La longitud de contexto y los limites de duracion no estan documentados; las locuciones largas pueden requerir troceado del texto.
- Requisitos de VRAM muy altos para el checkpoint sin cuantizar (41,5 GB en repositorio).
- Modelo con 0 descargas y 4 likes en el momento de la consulta: ecosistema de soporte minimo.
- No se han publicado resultados de benchmarks ni evaluaciones objetivas de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aratako/Drama-3-Japanese-v2
- Demo en Hugging Face Space: https://huggingface.co/spaces/Aratako/Drama-3-Japanese-v2-Demo
- Modelo base Drama 3: https://huggingface.co/fishaudio/drama-3
- Modelo relacionado Irodori-TTS-v5-Small: https://huggingface.co/Aratako/Irodori-TTS-v5-Small
- Licencia (archivo en el repositorio): https://huggingface.co/Aratako/Drama-3-Japanese-v2/blob/main/LICENSE
