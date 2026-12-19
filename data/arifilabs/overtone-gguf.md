# ArifiLabs/Overtone-GGUF

## Resumen

Overtone-GGUF es la version cuantizada en formato GGUF del modelo generativo de restauracion de audio Overtone (mrfakename/overtone), un sistema de audio-a-audio que reconstruye la banda armonica completa de 0 a 24 kHz para convertir audio de 24 kHz en audio de 48 kHz con calidad de estudio. La cuantizacion y el empaquetado GGUF los realiza ArifiLabs para su uso con el runtime nativo en C++20 llama-voice.cpp, con aceleracion Vulkan mediante fusion de kernels personalizados.

El modelo resuelve un problema concreto de produccion de audio: elevar la frecuencia de muestreo de voces sinteticas (TTS) y grabaciones de 24 kHz a 48 kHz sin artefactos, preservando el "aire" armonico de la banda alta. Con 30.780.998 parametros totales y pesos en F16 y Q8_0, el modelo ocupa entre 35 y 59 MiB, lo que lo hace apto para ejecucion local y sin dependencias de Python.

Es relevante ahora porque permite mastering offline de voz en hardware modesto con licencia Apache-2.0, ofreciendo una alternativa determinista y ligera frente a pipelines de superresolucion basados en Python. El repositorio incluye tres variantes: Base F16, Base Q8_0 (recomendada por el autor) y Small F16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo generativo de audio (audio-to-audio); detalles internos no disponibles |
| Parametros totales | 30.780.998 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | F16 y Q8_0 |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (overtone-base-f16.gguf, overtone-base-q8_0.gguf, overtone-small-f16.gguf) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo original mrfakename/overtone ni sobre su proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si se documenta es su funcion: un modelo generativo de restauracion de audio que reconstruye la banda armonica completa de 0 a 24 kHz para producir audio de 48 kHz en estereo o mono.

La innovacion tecnica de esta version GGUF reside en el runtime: llama-voice.cpp (C++20) implementa cuatro fusiones de kernels Vulkan personalizadas que aceleran la inferencia un 30,8 %, alcanzando entre 1,91x y 2,73x tiempo real en un SER7 con correlacion 1,000000 respecto al modelo de referencia. Ademas, incorpora una opcion `--overtone-pause-gate` de proteccion de silencios que evita artefactos en pasajes sin senal.

## Capacidades

- Restauracion de audio y superresolucion de 24 kHz a 48 kHz con reconstruccion de la banda armonica de 0 a 24 kHz.
- Generacion de audio en estereo y mono.
- Mastering de audio con salida en WAV de 24 bits (`--pcm24`).
- Proteccion de silencios mediante `--overtone-pause-gate`.
- Ejecucion offline sin Python mediante el CLI llama-voice-cli.
- Aceleracion por GPU con Vulkan (ggml-vulkan) y fusion de kernels.
- No soporta tool calling, agentes ni capacidades de texto: es un modelo exclusivamente de audio.

## Casos de uso

- Mastering de voz sintetica TTS: elevar locuciones generadas a 24 kHz hasta 48 kHz con calidad de estudio, usando la variante Base Q8_0 como opcion por defecto para produccion.
- Produccion de audiolibros: restaurar y remasterizar grabaciones de narracion a 48 kHz/24 bits para distribucion comercial, aprovechando la proteccion de silencios entre capitulos.
- Contenido para redes sociales: mejorar audio de reels y videos cortos donde el "aire" de la banda alta de 0 a 24 kHz aporta calidez percibida.
- Postproduccion de podcast: procesar entrevistas y voces grabadas a baja tasa de muestreo antes de la mezcla final, en un flujo offline reproducible.
- Restauracion de archivo: recuperar detalle armonico en material historico o comprimido que ha perdido frecuencias altas.
- Integracion en pipelines de audio locales: al ser GGUF y C++20 sin Python, puede incrustarse en herramientas de escritorio o servidores sin GPU dedicada con Vulkan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor reporta metricas de rendimiento del runtime: aceleracion del 30,8 % por fusion de kernels Vulkan, 1,91x a 2,73x tiempo real en un SER7 y correlacion 1,000000 frente al modelo de referencia.

## Requisitos de hardware

- VRAM estimada: muy baja; el archivo Q8_0 ocupa 35,2 MiB y el F16 58,8 MiB, por lo que cabe en cualquier GPU con Vulkan.
- GPU recomendadas: cualquier GPU compatible con Vulkan; el autor mide en un SER7 (APU con grafica integrada), lo que indica que no requiere GPU dedicada.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna con soporte Vulkan, e incluso en graficas integradas.
- Opciones de despliegue: llama-voice-cli con backend ggml-vulkan; no se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: 1,91x a 2,73x tiempo real en SER7 con la variante Base Q8_0.

## Comparativa con modelos similares

| Modelo | Enfoque | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|
| Overtone-GGUF (Base Q8_0) | Mastering de estudio, aire calido 0-24 kHz | 1,91x-2,73x RT (Vulkan) | Apache-2.0 | GGUF en este repo |
| AP-BWE-GGUF | Restauracion determinista sin siseo | 12x mas rapido que Overtone | no disponible | GGUF (coleccion ArifiLabs) |
| LavaSR-v2-GGUF | Streaming para asistentes de voz en vivo | 311x RT | no disponible | GGUF (coleccion ArifiLabs) |

## Limitaciones y advertencias

- Es un modelo de audio: no procesa texto, codigo ni tareas de lenguaje.
- El autor lo desaconseja para streaming en vivo; para ese caso recomienda LavaSR-v2-GGUF (311x RT).
- Para restauracion determinista sin siseo y mas rapida recomienda AP-BWE-GGUF.
- La correlacion 1,000000 se reporta frente al modelo de referencia en el runtime del autor; no hay validacion independiente publicada.
- No se documentan sesgos ni riesgos de alucinacion en el sentido de modelos de lenguaje, pero si posibles artefactos generativos en pasajes sin senal, mitigados con `--overtone-pause-gate`.
- Licencia Apache-2.0: permite uso comercial con atribucion; verificar los terminos del modelo base mrfakename/overtone.
- Depende del runtime llama-voice.cpp; no hay soporte documentado en otros motores de inferencia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ArifiLabs/Overtone-GGUF
- Modelo base: https://huggingface.co/mrfakename/overtone
- Runtime llama-voice.cpp: https://github.com/ArifiLabs/llama-voice.cpp
- Coleccion de Voice GGUFs: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Product Hub: https://arifilabs.com/llama-voice-cpp/
