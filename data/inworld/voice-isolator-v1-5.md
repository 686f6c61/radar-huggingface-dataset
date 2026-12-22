# inworld/voice-isolator-v1.5

## Resumen

Voice Isolator v1.5 es un modelo de separacion de fuentes de audio y mejora del habla desarrollado por Inworld AI, disenado para aislar voces en grabaciones y emisiones en directo a 48 kHz en banda completa. Se distribuye como un pipeline `audio-to-audio` bajo licencia Apache-2.0 y se apoya en la libreria propia `inworld-voice-isolation`. El modelo elimina ruido de fondo y musica, y en modo offline conserva la reverberacion natural de la sala.

La version offline que contiene este repositorio emplea 131 millones de parametros en su variante completa (64 millones en la variante especifica para voz) y procesa ventanas de contexto de 8 segundos para habla y 12 segundos para voces cantadas. Existe una variante en tiempo real de 58 millones de parametros publicada en otro repositorio (`inworld/voice-isolator`) con look-ahead configurable de 0, 20 o 40 ms.

Su relevancia actual radica en que ofrece separacion de voz de calidad de estudio con pesos abiertos y licencia permisiva, algo poco comun en una categoria dominada por modelos propietarios o con licencias restrictivas. Ademas, soporta tres politicas de salida (locutor principal, todos los locutores o voces estereo), lo que cubre tanto entrevistas como canciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de separacion de audio, detalles de red no publicados) |
| Parametros totales | 131M (variante completa); 64M (variante de voz); 58M (variante en tiempo real) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8 s de habla, 12 s de voces (ventana de procesamiento offline) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo independiente del idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (el repo ocupa 0,5 GB; se carga mediante la libreria `inworld-voice-isolation`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de la red (tipo de transformer, capas, mecanismo de atencion, etc.). Lo que si se especifica es el diseno operativo: el modelo offline trabaja con ventanas de contexto de 8 segundos para habla y 12 segundos para voces cantadas, y produce salidas en WAV float32 a 48 kHz que suman al audio mono de entrada alineado. La variante en tiempo real funciona por chunks con look-ahead de 0, 20 o 40 ms, lo que se traduce en una latencia algoritmica de 63 ms con 20 ms de look-ahead.

No se han publicado datos sobre el numero de tokens o horas de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. El modelo es un finetune de `inworld/voice-isolator` (segun el campo `base_model_relation: finetune`). Una innovacion destacable es la politica de salida configurable: `foreground` (locutor principal), `both` (todos los locutores) y `vocals` (voces estereo con acompanamiento estimado), que permite adaptar el mismo checkpoint a entrevistas y a canciones.

## Capacidades

- Separacion de voz y ruido de fondo en grabaciones offline y en streaming.
- Eliminacion de musica de fondo en grabaciones de habla.
- Conservacion de la reverberacion natural de la sala en modo offline.
- Tres politicas de salida: locutor principal (`foreground`), todos los locutores (`both`) y voces estereo con acompanamiento (`vocals`).
- Procesamiento a 48 kHz en banda completa, con opcion de mantener la frecuencia de muestreo de entrada (`--output-sr 0`).
- Soporte de audio estereo para canciones (`mono=False`).
- Modo streaming con chunks de cualquier tamano y look-ahead configurable (0, 20 o 40 ms).
- Salida de voz y fondo por separado, con ficheros WAV float32 que suman al input alineado.
- No es un modelo de lenguaje: no tiene tool calling, agentes ni capacidades multilingues en el sentido textual.

## Casos de uso

- Limpieza de podcast y entrevistas: con `--policy both` el modelo separa a todos los locutores del ruido y la musica de fondo, manteniendo la reverberacion de la sala gracias a su ventana de contexto de 8 s. Es adecuado porque procesa audio de 48 kHz en banda completa sin degradar la calidad.
- Produccion musical y karaoke: con `--policy vocals` y carga estereo (`mono=False`), el modelo estima el acompanamiento y separa las voces, util para generar pistas instrumentales o acapellas.
- Atencion al cliente y grabacion de llamadas: en modo streaming con 20 ms de look-ahead (63 ms de latencia algoritmica) se puede aplicar supresion de ruido en tiempo real sobre llamadas VoIP antes de pasarlas a un ASR.
- Preamplificacion para pipelines de reconocimiento de voz: al eliminar ruido y musica antes de enviar el audio a un modelo ASR, se reduce la tasa de error en entornos ruidosos; el modelo es independiente del idioma.
- Emisiones en directo y streaming: la variante realtime (58M parametros) con look-ahead de 0, 20 o 40 ms permite integrar la supresion de ruido en OBS o en un servidor de streaming sin acumular latencia perceptible.
- Restauracion de archivo y contenido historico: el modelo offline puede limpiar grabaciones antiguas con ruido de fondo, aunque no reconstruye frecuencias altas perdidas (limitacion explicita de la model card).
- Integracion en agentes de voz: la libreria expone `VoiceIsolator()` y `isolate()`/`separate()` en Python, lo que facilita insertarlo como preprocesado en un pipeline de agente conversacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona el benchmark VIBE de Inworld, pero no incluye tablas de resultados numericos en el contenido proporcionado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 131M parametros en float32 el peso ronda los 0,5 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o mas; el repo ocupa 0,5 GB.
- GPU recomendadas: NVIDIA A100 (probada por el autor) y CPU (tambien probada). El modelo selecciona automaticamente CUDA, Apple silicon (MPS con PyTorch 2.6+) o CPU, en ese orden, y se puede forzar con `--device`.
- Cabe en GPU consumer: si, cualquier GPU NVIDIA con CUDA y al menos 4 GB de VRAM; tambien en Apple silicon via MPS.
- Opciones de despliegue: libreria propia `inworld-voice-isolation` (Python 3.10+, PyTorch 2.1+), CLI `voice-isolate` y `voice-isolate-doctor` para comprobar el dispositivo. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de audio).
- Latencia y throughput: en streaming, 63 ms de latencia algoritmica con 20 ms de look-ahead. Para modo offline en CPU con poca memoria se recomienda `--chunk-seconds 4 --overlap-seconds 1`. No se publican cifras de throughput.
- Memoria RAM: el modelo mantiene la entrada y la salida completas en memoria, por lo que grabaciones largas requieren RAM proporcional a su duracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inworld Voice Isolator v1.5 (offline) | 131M (64M voz) | 8 s habla / 12 s voces | Apache-2.0 | Hugging Face + libreria propia |
| Inworld Voice Isolator realtime | 58M | look-ahead 0/20/40 ms | Apache-2.0 | Hugging Face (`inworld/voice-isolator`) |
| Voice Isolator v1 | no disponible | no disponible | Apache-2.0 | Hugging Face (`inworld/voice-isolator`) |

No se dispone de datos de benchmarks ni de comparativas con modelos de terceros (Demucs, DeepFilterNet, etc.) en la informacion proporcionada, por lo que no se incluyen cifras comparativas.

## Limitaciones y advertencias

- Las voces pueden perder brillo bajo baterias fuertes o desaparecer en notas sostenidas o procesadas.
- El modelo no reconstruye lo que la grabacion perdio, como frecuencias altas ausentes.
- Con `--policy vocals`, el modelo estima el acompanamiento, por lo que las dos pistas pueden no sumar exactamente al audio de entrada.
- Los pesos requieren la version 1.5.0 del paquete `inworld-voice-isolation`, que aun no esta en GitHub ni en PyPI; `pip install inworld-voice-isolation` instala la 1.0.0, que ejecuta Voice Isolator v1.
- El modelo mantiene entrada y salida completas en memoria, lo que puede ser problematico con grabaciones muy largas en equipos con poca RAM.
- Ventanas de contexto mas cortas (`--chunk-seconds`) reducen el uso de memoria pero dan menos contexto al modelo, lo que puede afectar a la calidad.
- No se han publicado datos sobre sesgos, idiomas soportados ni evaluaciones de robustez fuera de los casos descritos.
- La licencia Apache-2.0 permite uso comercial, pero no se documentan restricciones adicionales ni condiciones de atribucion mas alla de las estandar de la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/inworld/voice-isolator-v1.5
- Repositorio GitHub: https://github.com/inworld-ai/voice-isolator
- Demo interactiva: https://github.com/inworld-ai/voice-isolator/blob/main/demo/README.md
- Notebook de limpieza de audio: https://github.com/inworld-ai/voice-isolator/blob/main/examples/audio_cleanup.ipynb
- Guia de configuracion para agentes: https://github.com/inworld-ai/voice-isolator/blob/main/AGENTS.md
- Modelo realtime: https://huggingface.co/inworld/voice-isolator
- Verificacion de pesos: https://github.com/inworld-ai/voice-isolator/blob/main/src/inworld/voice_isolation/registry.py
- PyTorch con CUDA: https://pytorch.org/get-started/locally/
