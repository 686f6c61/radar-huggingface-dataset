# episod/minimax-music3-fiona-crapple-blackhole

## Resumen

`episod/minimax-music3-fiona-crapple-blackhole` es un paquete comunitario de inferencia para generación de música a partir de letras y una descripción textual, construido sobre el modelo MiniMax Music 3 de MiniMax. No es un modelo entrenado desde cero: es un bundle "thin" para el servidor `tt-model` que combina los pesos de MiniMax Music 3 con un adaptador LoRA de lenguaje (`terminusresearch/minimax-music3-lm-lora-fiona-crapple`, checkpoint `regularised/checkpoint-750`) fusionado a fuerza 1.0, y lo sirve sobre un único chip Tenstorrent Blackhole p150.

El pipeline completo de MiniMax Music 3 consta de un modelo de lenguaje de 8B basado en Qwen3, un decodificador de profundidad de 0.6B para los codebooks residuales RVQ, un DiT de flow-matching de 2.4B y un vocoder. En este paquete, el LM, el decodificador de profundidad y el DiT se ejecutan en el chip (bfp8, bfp8 y bf16 respectivamente), mientras que el codificador de condición y el vocoder corren en la CPU del host. El resultado es audio estéreo a 32 kHz.

Su relevancia es acotada pero específica: demuestra el despliegue de un modelo de generación musical de varios miles de millones de parámetros sobre aceleradores Tenstorrent, con una API HTTP propia, cola de trabajos asíncrona y una interfaz Gradio. El adaptador fue entrenado con nueve pistas (unos 52 minutos) en un único estilo, activado por la frase `fiona crapple`, descrito por su autor como sonido de cantautor de café íntimo con piano jazzy, contrabajo, batería con escobillas y voz femenina cruda. El repositorio en Hugging Face pesa 0.0 GB porque los pesos no están alojados ahí.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline multimodal de generación musical: LM de 8B (base Qwen3) + decodificador de profundidad de 0.6B (RVQ residual) + DiT de flow-matching de 2.4B + vocoder |
| Parametros totales | No disponible de forma agregada; componentes: 8B (LM) + 0.6B (depth decoder) + 2.4B (DiT); vocoder y codificador de condición no especificados |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; el servidor configura `MUSIC3_MAX_SEQ_LEN` con valor por defecto 16384 y `MUSIC3_MAX_FRAMES` con 9000 |
| Tipos de cuantizacion | LM en bfp8, decodificador de profundidad en bfp8, DiT en bf16 (precisión de ejecución en chip, no cuantización de publicación) |
| Idiomas soportados | No disponible |
| Licencia | `minimax-music3-community-license` (etiqueta `license: other`) |
| Formato de pesos | No disponible (pesos alojados en el repositorio `episod/minimax-music3-fiona-crapple`, revisión `53fc7557ea3101d3efbe5e50598bd0bea7f44344`; descarga aproximada de 27 GB) |

## Arquitectura y entrenamiento

El modelo base MiniMax Music 3 convierte letras y una descripción textual de la música en una canción mediante cuatro etapas: un modelo de lenguaje de 8B basado en Qwen3 que modela la secuencia de tokens musicales, un decodificador de profundidad de 0.6B que reconstruye los codebooks RVQ residuales, un DiT de flow-matching de 2.4B que genera la representación acústica y un vocoder que produce la forma de onda final. En este paquete, las tres primeras etapas se ejecutan en el chip Blackhole con precisión bfp8/bfp8/bf16, y el codificador de condición junto con el vocoder permanecen en la CPU del host.

El adaptador LoRA `terminusresearch/minimax-music3-lm-lora-fiona-crapple` se fusionó en los pesos del LM a fuerza 1.0. Según la model card, se entrenó sobre nueve pistas (aproximadamente 52 minutos) en un único estilo, y se activa incluyendo la frase `fiona crapple` en la descripción. No se documentan en la información disponible el número de tokens de entrenamiento del modelo base, la composición del dataset, ni si hubo RLHF o DPO. Tampoco se describe ninguna innovación técnica adicional más allá del propio pipeline de generación musical y su port a Tenstorrent.

## Capacidades

- Generación de canciones completas a partir de letras estructuradas (por ejemplo, con etiquetas `[Verse 1]`, `[Chorus]`) y una descripción textual del estilo musical.
- Control de estilo mediante instrucciones en lenguaje natural; la frase `fiona crapple` dirige la salida hacia el estilo del adaptador (cantautor de café, piano jazzy, contrabajo, batería con escobillas, voz femenina cruda).
- Salida de audio estéreo a 32 kHz (también admite 44100 Hz como `sample_rate` en la API).
- Formatos de respuesta de audio: `wav`, `flac`, `mp3` y `pcm`.
- Control de duración mediante `audio_duration` (segundos) o `max_new_tokens` (frames de audio, 25 por segundo).
- Reproducibilidad determinista: la misma semilla, letras y descripción produjeron el mismo archivo al repetir la petición en un mismo servidor (según la model card, un único par probado).
- API HTTP propia con endpoints de salud (`GET /v1/health`), listado (`GET /v1/models`), generación síncrona (`POST /v1/audio/speech`) y trabajos asíncronos (`POST /v1/music/jobs`, consulta de estado, descarga de audio y cancelación).
- Interfaz web Gradio en `http://127.0.0.1:20150/ui`, sin autenticación.
- No dispone de ruta compatible con OpenAI chat; la API es específica del modelo.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Generación de maquetas musicales para compositores: el modelo permite introducir letras con estructura de versos y estribillos y una descripción de estilo para obtener una grabación de referencia en estéreo a 32 kHz, útil para validar arreglos antes de entrar en estudio.
- Producción de música de fondo para vídeo y podcast: mediante la API de trabajos asíncronos (`POST /v1/music/jobs`) se pueden encolar piezas de duración controlada con `audio_duration` y descargarlas en `flac` o `mp3` cuando terminen, integrándolo en un pipeline de postproducción.
- Exploración de estilos con un adaptador especializado: incluyendo `fiona crapple` en las instrucciones se obtiene el estilo de cantautor de café para el que se entrenó el LoRA, útil para estudiar cómo un adaptador de pocas pistas desplaza la distribución de salida de un modelo grande.
- Investigación en despliegue sobre aceleradores Tenstorrent: el paquete sirve como referencia reproducible de cómo repartir un pipeline multimodal (LM + depth decoder + DiT en chip, vocoder en CPU) sobre un único Blackhole p150 con `ttnn` 0.80.0.
- Evaluación de latencia y throughput en hardware no-GPU: la API expone `frames_done` y tiempos por etapa en los trabajos completados, lo que permite medir el rendimiento real de la generación musical en el chip.
- Demostraciones interactivas: la página Gradio sin autenticación en el puerto 20150 facilita probar letras y descripciones en un entorno local o de laboratorio con un chip reservado.
- Generación de variaciones controladas: fijando `seed` junto con letras e instrucciones se pueden producir variantes reproducibles para comparar estilos o duraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente "No quality evaluation" y señala que la velocidad bajo carga es menor que la del paquete en contenedor y no se ha vuelto a medir en un host inactivo.

## Requisitos de hardware

- Hardware objetivo: un chip Tenstorrent Blackhole p150 (medido en un chip de una placa p300c). No es un modelo pensado para GPU convencionales.
- VRAM/espacio en chip: no disponible como cifra de VRAM; el modelo reparte LM (8B, bfp8), decodificador de profundidad (0.6B, bfp8) y DiT (2.4B, bf16) en el chip, y el codificador de condición y el vocoder en CPU.
- Almacenamiento en disco: aproximadamente 27 GB para los pesos, 1.6 GB para el entorno virtual y unos 22 GB de cachés tras el primer arranque (8.4 GB de caché de tensores, 12 GB de vistas de pesos y cachés, 1.1 GB de kernels compilados).
- Entorno: Python 3.12 en un venv construido con pines exactos desde `requirements.txt`; `ttnn==0.80.0` desde PyPI. No requiere imagen Docker.
- Despliegue: `tt-model serve <owner>/minimax-music3-fiona-crapple-blackhole`, o bien `bash install.sh` seguido de `bash run.sh`. El servidor usa uvicorn y escucha en 127.0.0.1:20150 por defecto (`HOST` y `PORT` configurables).
- Concurrencia: una canción a la vez; cola de 8 trabajos y respuesta `429` cuando está llena.
- Latencia y throughput: no disponibles. La model card advierte de que el primer arranque descarga los pesos, construye las cachés y compila kernels, y que la velocidad bajo carga no se ha re-medido en un host inactivo.
- En máquinas compartidas se recomienda adquirir un lease de chip antes de arrancar el servicio.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada, por lo que la comparación cuantitativa no está disponible. Cualitativamente, el modelo base MiniMax Music 3 de MiniMax es la referencia directa, del que este paquete es un derivado con adaptador y port a Blackhole; el adaptador `terminusresearch/minimax-music3-lm-lora-fiona-crapple` es el componente que introduce el estilo especializado. No se conocen en la información disponible otros modelos de generación musical con despliegue sobre aceleradores Tenstorrent para comparar parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Estado beta: la model card lo etiqueta como "Beta", con un solo host y un solo chip, y sin evaluación de calidad.
- Estilo muy restringido: el adaptador se entrenó con nueve pistas (unos 52 minutos) en un único estilo; fuera de ese estilo o sin la frase `fiona crapple`, el comportamiento no está documentado.
- Riesgo de alucinación y artefactos: no hay evaluación de calidad publicada; la fidelidad de letras, la coherencia musical y la calidad del audio no están verificadas.
- Reproducibilidad limitada: solo se probó un par de peticiones repetidas en un mismo servidor; no se garantiza determinismo entre versiones, revisiones de pesos o configuraciones.
- Duración variable: una canción termina cuando se acaban las letras, lo que puede ocurrir antes de la duración solicitada.
- Licencia: `minimax-music3-community-license` (etiqueta `license: other`); las restricciones concretas para uso comercial no están detalladas en la información disponible y deben consultarse en el enlace de licencia del modelo base.
- Seguridad del servicio: la página Gradio no tiene login y el servidor escucha por defecto en 127.0.0.1; si se expone en red, debe protegerse externamente. La clave bearer (`MUSIC3_API_KEY`) inhabilita la página porque esta no la envía.
- Dependencia de hardware específico: requiere un chip Tenstorrent Blackhole p150 y `ttnn` 0.80.0; no es desplegable en GPU convencionales sin adaptación.
- Arranque costoso: la primera ejecución descarga unos 27 GB de pesos y genera unos 22 GB de cachés.
- El repositorio de Hugging Face no contiene los pesos (0.0 GB); es necesario descargarlos del repositorio `episod/minimax-music3-fiona-crapple` en la revisión fijada.
- El modelo base debe fijarse explícitamente mediante `HF_MODEL` o `MUSIC3_SNAPSHOT`; sin ello, la aplicación se niega a arrancar para evitar cargar los pesos base de MiniMax Music 3.

## Enlaces

- Repositorio del paquete: https://huggingface.co/episod/minimax-music3-fiona-crapple-blackhole
- Repositorio de pesos: https://huggingface.co/episod/minimax-music3-fiona-crapple (revisión `53fc7557ea3101d3efbe5e50598bd0bea7f44344`)
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-Music3
- Licencia del modelo base: https://huggingface.co/MiniMaxAI/MiniMax-Music3/blob/main/LICENSE
- Adaptador LoRA: https://huggingface.co/terminusresearch/minimax-music3-lm-lora-fiona-crapple
- Resultados de búsqueda web: no relevantes (los enlaces devueltos corresponden a una cadena de estudios deportivos en París, sin relación con el modelo).
