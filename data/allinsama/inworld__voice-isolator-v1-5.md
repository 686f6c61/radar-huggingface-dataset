# Allinsama/inworld__voice-isolator-v1.5

## Resumen

Inworld Voice Isolator v1.5 es un modelo de separacion e aislamiento de voz de banda completa a 48 kHz, publicado por Inworld AI y reempaquetado en el repositorio `Allinsama/inworld__voice-isolator-v1.5`. Su tarea es la de audio-a-audio: a partir de una grabacion con musica, ruido de fondo o multiples interlocutores, extrae la voz principal y, si se desea, la pista de fondo. El modelo esta pensado para uso offline sobre grabaciones, no para streaming en tiempo real (para eso existe el checkpoint realtime del mismo proyecto).

Se trata de una finetune del modelo base `inworld/voice-isolator` del mismo autor original, con licencia Apache 2.0, lo que permite uso comercial sin restricciones. La variante offline maneja ventanas de contexto de 8 segundos en habla y 12 segundos en vocales, con 131 millones de parametros en la configuracion completa y 64 millones en la configuracion especifica de habla. El repositorio ocupa aproximadamente 0,5 GB.

Su relevancia actual radica en que cubre una necesidad muy concreta del sector de audio (limpieza de grabaciones, separacion de voces en entrevistas, extraccion de voces en canciones) sin depender de servicios en la nube. El proyecto incluye una libreria propia (`inworld-voice-isolation`), CLI, demo interactiva y notebook de limpieza de audio, lo que reduce la friccion de adopcion. La model card tambien documenta un benchmark propio, Inworld VIBE (Voice Isolation Benchmark and Evals), orientado a aisladores de voz a 48 kHz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 131M (variante offline completa); 64M en configuracion de habla; 58M en la variante realtime |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8 s de audio en habla, 12 s en vocales (ventana de contexto offline); en realtime, look-ahead de 0, 20 o 40 ms |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de audio, no textual; procesa senal independientemente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el paquete descarga y verifica los pesos mediante el registro de la libreria `inworld-voice-isolation`) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo (tipo de red, atencion, capas, etc.) en la informacion proporcionada. Lo que si se documenta es la configuracion operativa: el modelo opera sobre audio a 48 kHz en formato float32, con ventanas de contexto de 8 s para habla y 12 s para vocales, y admite entrada mono o estereo. En modo offline devuelve la voz principal y, opcionalmente, la pista de fondo; en modo vocales estima el acompanamiento, con la advertencia de que las dos pistas pueden no sumar exactamente al audio de entrada.

Tampoco hay datos sobre volumen de entrenamiento, composicion del dataset ni si se emplearon tecnicas de RLHF/DPO, algo que no aplica habitualmente a modelos de separacion de fuente. Se menciona que el modelo "no reconstruye lo que una grabacion ha perdido", como frecuencias altas ausentes, y que preserva la reverberacion natural de la sala en modo offline. La model card referencia un benchmark propio, Inworld VIBE, que clasifica aisladores de voz a 48 kHz en dos tablas (una de denoising), aunque el contenido numerico de dichas tablas no esta disponible en la informacion proporcionada.

## Capacidades

- Eliminacion de ruido de fondo y musica en grabaciones de voz.
- Aislamiento de la voz principal sobre pistas de fondo complejas.
- Modo "both" para mantener a todos los interlocutores de una conversacion o entrevista.
- Modo "vocals" para separar voces y acompanamiento en canciones en estereo.
- Soporte de audio mono y estereo, con salida y entrada a 48 kHz en float32.
- Control de frecuencia de salida (`--output-sr 0` mantiene la frecuencia de entrada).
- Flujo de streaming con look-ahead configurable (0, 20 o 40 ms), orientado al modelo realtime.
- CLI (`voice-isolate`) y API Python (`VoiceIsolator`, `separate`, `isolate`, `stream`).
- Herramienta de diagnostico `voice-isolate-doctor` para verificar GPU/CPU antes de descargar pesos.
- Seleccion automatica de dispositivo: CUDA, MPS (Apple silicon con PyTorch 2.6+) y CPU.
- Carga de checkpoints por nombre, ruta local o `hf://<org>/<repo>/<file>@<revision>`.

## Casos de uso

- Limpieza de podcast y entrevistas: el modelo puede procesar grabaciones completas offline y entregar la voz principal limpia mas una pista de fondo separada, gracias a las ventanas de 8 s de contexto en habla y al modo `foreground` por defecto.
- Postproduccion de video para creadores: elimina ruido ambiente y musica sin recurrir a servicios en la nube, con salida a 48 kHz float32 apta para mezcla posterior.
- Separacion de voces en entrevistas con varios interlocutores: el modo `--policy both` conserva a todos los hablantes mientras descarta el ruido de fondo, util en grabaciones de campo o reportajes.
- Extraccion de vocales de canciones: el modo `--policy vocals` estima la pista de acompanamiento en estereo, util para karaokes, remixes o analisis musical, con la advertencia de que las pistas pueden no sumar exactamente al original.
- Pipeline de preprocesado para sistemas de reconocimiento de voz: limpiar audio antes de transcribir reduce errores de ASR en entornos ruidosos; la API Python permite integrarlo en un flujo batch.
- Limpieza de audio para agentes de voz y asistentes: el modo streaming (con 20 ms de look-ahead, 63 ms de latencia algoritmica) permite integrar el modelo realtime en llamadas o streams en directo.
- Restauracion de material de archivo: eliminar ruido de sala manteniendo la reverberacion natural del espacio, util para digitalizaciones de entrevistas o grabaciones historicas.
- Aplicaciones en local con Apple silicon: el soporte de MPS permite ejecutar el modelo en portatiles Mac sin GPU dedicada, con el modo offline por defecto y chunking ajustable si la memoria es limitada.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card menciona el benchmark Inworld VIBE (Voice Isolation Benchmark and Evals), que clasifica aisladores de voz a 48 kHz en dos tablas (siendo la primera la de denoising), pero los valores concretos no aparecen en la informacion proporcionada. Tampoco se detallan metricas como SNNR, SI-SNR, PESQ, STOI ni comparaciones numericas con modelos competidores.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo ocupa 0,5 GB en disco y los parametros (131M en configuracion completa, 64M en habla) apuntan a una huella de inferencia muy reducida en GPU.
- Probado en NVIDIA A100 y en CPU segun la model card; tambien se menciona Apple silicon con PyTorch 2.6+ mediante MPS.
- Cabe en GPU de consumo por el tamano del checkpoint (0,5 GB de repositorio); no se publican cifras concretas para RTX 4090, RTX 3090 u otras.
- Requisitos de software: Python 3.10+ y PyTorch 2.1+ (MPS con PyTorch 2.6+).
- Seleccion automatica de dispositivo: CUDA, MPS y CPU, en ese orden; se puede forzar con `--device`.
- Despliegue: libreria `inworld-voice-isolation` (pip), CLI `voice-isolate`, verificacion con `voice-isolate-doctor`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI porque no aplica a un modelo de audio.
- Latencia en streaming: 63 ms algorithmic latency con 20 ms de look-ahead (lookahead_frames=2); con 0 o 40 ms de look-ahead las cifras no se detallan.
- Nota de memoria: el isolator mantiene entrada y salida completas en memoria, por lo que grabaciones largas exigen mas RAM; en CPU con poca memoria se recomienda `--chunk-seconds 4 --overlap-seconds 1`, con posible impacto en calidad al reducir el contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inworld Voice Isolator v1.5 (offline, este modelo) | 131M (64M habla) | 8 s habla / 12 s vocales | 48 kHz | Apache 2.0 | Hugging Face (`Allinsama/inworld__voice-isolator-v1.5`) |
| Inworld Voice Isolator realtime (`inworld/voice-isolator`) | 58M | Look-ahead 0/20/40 ms | 48 kHz | Apache 2.0 | Hugging Face (`inworld/voice-isolator`) |
| Alternativas de separacion de fuente tipo Demucs o Spleeter | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos ni de fichas de modelos competidores en la informacion proporcionada. La comparativa mas cercana posible es la que el propio proyecto ofrece entre su variante offline y su variante realtime, recogida en la tabla anterior.

## Limitaciones y advertencias

- En modo vocales, las voces pueden perder brillo cuando hay baterias muy fuertes y pueden desaparecer en notas sostenidas o procesadas.
- Ninguna de las dos variantes reconstruye informacion perdida en la grabacion, como frecuencias altas ausentes.
- El modo `--policy vocals` estima el acompanamiento, de manera que las dos pistas pueden no sumar exactamente al audio de entrada.
- El modelo offline mantiene la entrada y la salida completas en memoria: grabaciones largas requieren mas RAM.
- Reducir el tamano de las ventanas de contexto (`--chunk-seconds`, `--overlap-seconds`) en CPU alivia la memoria pero puede degradar la calidad porque el modelo dispone de menos contexto.
- No hay informacion sobre sesgos, idiomas ni comportamiento multilingue especifico; al ser un modelo de audio, el rendimiento puede variar segun el tipo de habla, el idioma y las condiciones acusticas.
- El pipeline de streaming esta documentado para el modelo realtime; la variante offline v1.5 esta pensada para grabaciones.
- La licencia Apache 2.0 permite uso comercial sin restricciones, siempre que se cumplan las obligaciones de atribucion y aviso de licencia.
- El repositorio `Allinsama/inworld__voice-isolator-v1.5` registra 0 descargas y 0 likes en el momento de la consulta y es una copia reempaquetada del modelo original de Inworld AI; para produccion conviene usar el repo oficial `inworld/voice-isolator-v1.5`.

## Enlaces

- Repositorio Hugging Face (copia): https://huggingface.co/Allinsama/inworld__voice-isolator-v1.5
- Repositorio Hugging Face (modelo original, offline): https://huggingface.co/inworld/voice-isolator-v1.5
- Repositorio Hugging Face (variante realtime): https://huggingface.co/inworld/voice-isolator
- Repositorio GitHub del proyecto: https://github.com/inworld-ai/voice-isolator
- Demo interactiva: https://github.com/inworld-ai/voice-isolator/blob/main/demo/README.md
- Notebook de limpieza de audio: https://github.com/inworld-ai/voice-isolator/blob/main/examples/audio_cleanup.ipynb
- Guia de configuracion de agente: https://github.com/inworld-ai/voice-isolator/blob/main/AGENTS.md#setting-up-the-voice-isolator-for-a-user
- Registro de pesos de la libreria: https://github.com/inworld-ai/voice-isolator/blob/main/src/inworld/voice_isolation/registry.py
- Ejemplo de audio: https://raw.githubusercontent.com/inworld-ai/voice-isolator/main/demo/examples/sample_14.wav
