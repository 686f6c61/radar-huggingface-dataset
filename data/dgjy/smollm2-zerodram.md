# dgjy/SmolLM2-ZeroDRAM

## Resumen

SmolLM2-ZeroDRAM es un repositorio de pesos cuantizados y recomprimidos derivados de SmolLM2-135M-Instruct y SmolLM2-360M-Instruct de Hugging Face, publicados por el usuario dgjy para su uso exclusivo con el runtime ZeroDRAM (version 1.0 o superior). El problema que aborda es la ejecucion de modelos de chat en entornos con memoria extremadamente limitada: los ficheros estan disenados para funcionar con entre 6,6 y 10 MB de RAM, o bien priorizar velocidad alcanzando cientos de tokens por segundo. Los modelos base son transformers densos de 135 y 360 millones de parametros, orientados a generacion de texto conversacional en ingles.

La relevancia practica es acotada pero concreta: permite probar el runtime ZeroDRAM en un minuto, desplegar un chatbot elemental en dispositivos muy pequenos (microcontroladores de gama alta, SBC sin DRAM suficiente, entornos embebidos) y disponer de un punto de partida reproducible. Es importante senalar que estos no son los pesos originales: han sido redondeados y reajustados por el compresor de ZeroDRAM, por lo que las respuestas difieren de las de los modelos oficiales y los ficheros no son compatibles con llama.cpp, Transformers ni otras herramientas. El autor advierte ademas de que el modelo habla un ingles sencillo y comete errores con frecuencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de SmolLM2-Instruct), con pesos recomprimidos en formato propietario ZeroDRAM |
| Parametros totales | 135M (`compact-135m`) y 360M (`compact-360m`) |
| Parametros activos | No aplica (modelos densos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Formato propietario ZeroDRAM (ficheros `.zdram`); dos variantes por tamano: `fast` (mayor memoria, mas velocidad) y minimo consumo de memoria; no se documenta una cuantizacion estandar tipo GPTQ/AWQ/Q4_K_M |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.zdram` (exclusivo del runtime ZeroDRAM 1.0+) |

Ficheros incluidos en el repositorio (tamano de repo: 0,6 GB):

| Fichero | Tamano | Memoria | Tokens/s | Uso previsto |
|---|---|---|---|---|
| `compact-360m-fast.zdram` | 235 MB | 10 MB + fichero en cache del sistema | 351 | Velocidad |
| `compact-360m.zdram` | 191 MB | 7,9 MB totales | 22 | Minimo consumo (`--memory 10`) |
| `compact-135m-fast.zdram` | 83 MB | 7 MB + fichero en cache del sistema | 770 | Velocidad |
| `compact-135m.zdram` | 67 MB | 6,6 MB totales | 54 | Minimo consumo (`--memory 10`) |

## Arquitectura y entrenamiento

Los modelos originales son de Hugging Face (SmolLM2-135M-Instruct y SmolLM2-360M-Instruct), transformers densos de muy pequeno tamano. No hay informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre las etapas de alineacion (RLHF/DPO/SFT) empleadas en los modelos base; dichos datos pertenecen a la documentacion oficial de Hugging Face y no se reproducen aqui.

La innovacion relevante de esta publicacion no es arquitectonica sino de compresion: los pesos originales fueron redondeados y ajustados de nuevo por el compresor de ZeroDRAM. Los dos ficheros de cada tamano contienen los mismos pesos en formas distintas, por lo que producen las mismas respuestas; el parametro `--memory` solo afecta a la velocidad. En inferencia se documentan tasas de 770 tokens/s para el 135M en modo `fast`, 351 tokens/s para el 360M en modo `fast`, y 54 y 22 tokens/s respectivamente en modo de memoria minima (medido en un MacBook Air M4, con respuestas completas a ocho preguntas). No se menciona decodificacion especulativa ni mecanismos adicionales de atencion.

## Capacidades

- Generacion de texto conversacional en ingles sencillo (chat de un solo turno o multi-turno basico).
- Razonamiento muy elemental y respuestas cortas; el autor indica explicitamente que las respuestas suelen ser incorrectas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidad multilingue limitada al ingles.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.
- Ejecucion con huella de memoria del orden de MB (7 a 10 MB) o con el fichero en la cache del sistema operativo para maximizar velocidad.

## Casos de uso

- Prueba rapida del runtime ZeroDRAM: el propio autor lo situa como modelo de arranque para evaluar el programa en menos de un minuto, tanto con la aplicacion de escritorio para Mac como por linea de comandos.
- Chat local en dispositivos muy pequenos: con 6,6 a 10 MB de memoria residente encaja en SBC y plataformas embebidas donde los modelos cuantizados habituales (de decenas o cientos de MB de RAM) no son viables.
- Interfaz OpenAI-style para integracion en herramientas: `serve smollm2-360m --open` expone una pagina de chat y una interfaz compatible con el estilo de la API de OpenAI para programas externos, util para prototipado de pipelines que luego migraran a un modelo mayor.
- Asistente de texto marginal en sistemas de almacenamiento reducido: generacion de respuestas de corta longitud en firmware o utilidades locales donde no se puede depender de memoria externa.
- Baseline de referencia en investigacion de compresion: la comparativa publicada en `docs/results.md` frente a ficheros para llama.cpp permite medir la fidelidad de la recompresion de los pesos.
- Educacion y demostraciones de despliegue de LLMs: el tamano de fichero (83-235 MB) y el consumo en inferencia lo hacen manejable para explicar el ciclo completo de descarga, arranque y consumo de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es el rendimiento de inferencia en un MacBook Air (M4), con respuestas completas a ocho preguntas:

| Modelo / fichero | Memoria | Tokens/s |
|---|---|---|
| `compact-360m-fast.zdram` | 10 MB (+ fichero en cache del sistema) | 351 |
| `compact-360m.zdram` | 7,9 MB | 22 |
| `compact-135m-fast.zdram` | 7 MB (+ fichero en cache del sistema) | 770 |
| `compact-135m.zdram` | 6,6 MB | 54 |

No hay datos de MMLU, HumanEval, GSM8K ni comparativas numericas con otros modelos.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 6,6 MB (135M modo minimo), 7,9 MB (360M modo minimo), 7 MB (135M `fast`) y 10 MB (360M `fast`), segun la model card; en modo `fast` el fichero queda en la cache del sistema operativo, por lo que el almacenamiento y la cache efectiva deben tenerse en cuenta.
- GPU recomendadas: no aplica; el runtime esta documentado para Mac (aplicacion nativa y terminal) y Linux, sin requisitos de GPU discreta.
- Cabe en GPUs consumer: si, y tambien en equipos sin GPU, al operar con 6,6-10 MB de memoria.
- Opciones de despliegue: exclusivamente ZeroDRAM 1.0 o superior (aplicacion de Mac o compilacion con `build.sh` en Mac/Linux, comandos `get`, `chat` y `serve`). No es compatible con llama.cpp, Transformers, vLLM, TGI, Ollama ni herramientas equivalentes.
- Latencia y throughput: 770 tokens/s con `compact-135m-fast` y 351 tokens/s con `compact-360m-fast`; 54 y 22 tokens/s en los modos de memoria minima. Mediciones tomadas en un MacBook Air M4 con respuestas completas a ocho preguntas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-ZeroDRAM 135M/360M (este) | 135M / 360M recomprimidos | No disponible | 22-770 tokens/s (M4) | Apache-2.0 | Repo HF propio; requiere ZeroDRAM |
| SmolLM2-135M-Instruct (original) | 135M | No disponible en esta ficha | No disponible | Apache-2.0 | Hugging FaceTB, compatible con Transformers/llama.cpp |
| SmolLM2-360M-Instruct (original) | 360M | No disponible en esta ficha | No disponible | Apache-2.0 | Hugging FaceTB, compatible con Transformers/llama.cpp |
| Otros modelos de <1B con cuantizacion GGUF | 135M-500M | No disponible | No disponible | Segun modelo | llama.cpp/Ollama |

La diferencia esencial frente a los originales y frente a alternativas GGUF es la huella de memoria (6,6-10 MB frente a decenas o cientos de MB) a cambio de perder compatibilidad con el ecosistema de inferencia y de alterar ligeramente los pesos y, por tanto, las respuestas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al derivar de los SmolLM2-Instruct, heredan los sesgos de sus datos de entrenamiento, no detallados aqui.
- Riesgo de alucinacion: alto segun el propio autor ("often wrong", hablan un ingles sencillo y parcial).
- Limitacion de contexto e idioma: solo ingles; la longitud de contexto no se documenta en la informacion proporcionada.
- Restriccion de compatibilidad: los ficheros funcionan solo con ZeroDRAM 1.0 o superior y no con llama.cpp, Transformers ni otros programas; no estan hechos ni revisados por Hugging Face.
- Alteracion de pesos: los pesos han sido redondeados y reajustados, por lo que las respuestas difieren de las de los originales, aunque las dos variantes (`fast` y minimo consumo) de un mismo tamano generan las mismas respuestas.
- Licencia: Apache-2.0, compatible con uso comercial siempre que se respeten los terminos de Apache-2.0 y la atribucion.
- En produccion, el modelo es adecuado solo para pruebas de concepto, prototipado del runtime o entornos embebidos triviales; no debe usarse como base de respuestas fiable ni como sustituto de modelos mayores.
- Fecha de creacion y actualizacion del repositorio: 2026-12-24; estado de mantenimiento no documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dgjy/SmolLM2-ZeroDRAM
- Modelo base 135M: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Modelo base 360M: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Repositorio ZeroDRAM: https://github.com/andreaaaaaaaaa11111/ZeroDRAM
- Documentacion de compresion: https://github.com/andreaaaaaaaaa11111/ZeroDRAM/blob/main/docs/compression.md
- Resultados frente a llama.cpp: https://github.com/andreaaaaaaaaa11111/ZeroDRAM/blob/main/docs/results.md
- Descarga de la aplicacion para Mac: https://github.com/andreaaaaaaaaa11111/ZeroDRAM/releases/latest/download/ZeroDRAM-mac.zip
