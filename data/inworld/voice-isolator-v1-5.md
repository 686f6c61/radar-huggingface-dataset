# inworld/voice-isolator-v1.5

## Resumen

Inworld Voice Isolator v1.5 es un modelo de separación de fuentes y mejora de voz de banda completa a 48 kHz desarrollado por Inworld AI. Su propósito es aislar la voz principal (o todas las voces, o las voces frente al acompañamiento en estéreo) eliminando ruido de fondo y música de grabaciones, manteniendo la reverberación natural de la sala cuando se usa en modo offline. Es la versión offline de la familia Voice Isolator de Inworld, afinada a partir del modelo base `inworld/voice-isolator`.

El modelo se distribuye bajo licencia Apache-2.0 con un paquete Python específico (`inworld-voice-isolation`), lo que facilita su integración en pipelines de audio. Con 131 millones de parámetros (64 millones en la variante dedicada a voz) y una ventana de contexto de 8 segundos para voz y 12 segundos para voces en canciones, está orientado a tareas de postproducción y limpieza de audio. Incluye además un modo streaming con 20 o 40 ms de look-ahead, aunque la versión streaming usa un checkpoint distinto (`voice-isolator-v1-realtime`, 58M parámetros).

Su relevancia actual radica en que ofrece separación de voz a 48 kHz de banda completa con licencia permisiva, algo poco común en el ecosistema open source, y con una API de línea de comandos y Python lista para producción. El repositorio de pesos ocupa aproximadamente 0,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de separacion de audio, sin detalle arquitectonico en la model card) |
| Parametros totales | 131M (offline); 64M en variante solo voz; 58M en la variante realtime |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8 s para voz, 12 s para voces en canciones (ventana offline); 0, 20 o 40 ms de look-ahead en streaming |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (el modelo opera sobre audio, no sobre texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (descarga via paquete `inworld-voice-isolation` y checkpoints en Hugging Face) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo (tipo de red, atención, capas, etc.), por lo que no es posible describirla con rigor. Sí se especifican las modalidades de operación: un modo offline con contexto de 8 segundos para voz y 12 segundos para voces en canciones, y un modo streaming con 0, 20 o 40 ms de look-ahead que reporta 63 ms de latencia algorítmica con 20 ms de look-ahead.

El modelo se presenta como un finetune de `inworld/voice-isolator`. No se indica en la model card el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO (poco habituales en tareas de separación de audio). Tampoco se detallan innovaciones técnicas específicas más allá de las ventanas de contexto y las políticas de salida (`foreground`, `both`, `vocals`).

## Capacidades

- Separación de voz y ruido de fondo en grabaciones a 48 kHz con salida en float32 WAV.
- Política `foreground`: aísla al hablante principal y genera un segundo fichero con el fondo.
- Política `both`: conserva a todos los hablantes de una conversación (útil en entrevistas).
- Política `vocals`: separa voces y acompañamiento en estéreo para canciones.
- Eliminación de ruido y música de fondo en modo offline, preservando la reverberación natural de la sala.
- Modo streaming con chunks de cualquier tamaño y look-ahead configurable (0, 20 o 40 ms).
- Soporte de audio estéreo (carga con `mono=False`).
- Preservación de la frecuencia de muestreo de entrada (`--output-sr 0`) o salida forzada a 48 kHz.
- No es un modelo de texto: no tiene capacidades de generación de lenguaje, código, matemáticas ni tool calling.

## Casos de uso

- Limpieza de podcast y entrevistas: con la política `both` el modelo conserva a todos los hablantes y elimina ruido de fondo, manteniendo 8 segundos de contexto por ventana para no perder coherencia entre frases.
- Postproducción de vídeo y doblaje: la salida a 48 kHz de banda completa permite integrar la voz limpia directamente en timelines de edición profesional sin resampleo.
- Producción musical y karaoke: la política `vocals` en estéreo separa voz y acompañamiento, útil para remezclas o para generar pistas instrumentales.
- Atención al cliente en directo: el modo streaming con 20 ms de look-ahead y 63 ms de latencia algorítmica permite limpiar audio en llamadas y streams en tiempo real, aunque solo con la variante realtime.
- Pódcasts y grabaciones de campo: eliminar ruido ambiental y música de fondo en grabaciones hechas con micrófonos imperfectos antes de publicarlas.
- Pipelines de transcripción automática: preprocesar audio para modelos ASR, reduciendo errores causados por ruido de fondo y música.
- Archivado y restauración de audio: recuperar la voz principal de grabaciones históricas con reverberación de sala, evitando sobreprocesar la señal.

## Benchmarks y rendimiento

La model card menciona el benchmark propio **Inworld VIBE** (Voice Isolation Benchmark and Evals), que clasifica aisladores de voz a 48 kHz en dos tablas, incluyendo una tabla de denoising. Sin embargo, no se incluyen en la información proporcionada los valores numéricos de los resultados ni las métricas concretas (peso, puntuaciones por sistema, etc.).

No se han publicado resultados de benchmarks en la información disponible más allá de la referencia cualitativa al benchmark VIBE.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repositorio de pesos ocupa 0,5 GB, por lo que el modelo es de tamaño reducido (131M parámetros).
- GPU recomendadas: NVIDIA A100 (probado por el autor junto con CPU). No se especifican otras GPU.
- Compatibilidad con consumer GPU: el tamaño del modelo (0,5 GB de repo) sugiere que cabe en GPU de consumo, pero el autor no lo confirma explícitamente.
- Aceleración: CUDA, Apple silicon (MPS con PyTorch 2.6+) y CPU, seleccionado en ese orden.
- Requisitos de software: Python 3.10+ y PyTorch 2.1+.
- Opciones de despliegue: paquete `inworld-voice-isolation` con CLI `voice-isolate` y API Python `voice_isolation.VoiceIsolator`. No se indican integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo de audio-to-audio).
- Latencia y throughput: en modo streaming con 20 ms de look-ahead se reportan 63 ms de latencia algorítmica. El throughput y la latencia en GPU no se especifican.
- Ajustes de memoria: en CPU se recomienda `--chunk-seconds 4 --overlap-seconds 1` si la memoria es escasa, con posible impacto en calidad.

## Comparativa con modelos similares

No se proporcionan en la información datos de modelos alternativos (por ejemplo, otros separadores de voz open source como Demucs, Spleeter o similares). La model card únicamente compara entre las dos variantes propias de Inworld:

| Modelo | Uso | Salida | Contexto | Parametros | Licencia |
|---|---|---|---|---|---|
| `voice-isolator-v1.5` (offline) | Voz o canciones | Hablante principal, todos o voces en estereo | 8 s voz / 12 s voces | 131M (64M solo voz) | Apache-2.0 |
| `voice-isolator-v1-realtime` | Llamadas y streams | Hablante principal | 0, 20 o 40 ms look-ahead | 58M | Apache-2.0 |

Comparativa con modelos de terceros: no disponible.

## Limitaciones y advertencias

- Las voces pueden perder brillo cuando hay batería muy alta y pueden desaparecer en notas sostenidas o procesadas.
- El modelo no reconstruye información que la grabación ha perdido, como frecuencias altas ausentes.
- Con la política `vocals` el modelo estima el acompañamiento, por lo que las dos pistas pueden no sumar exactamente la entrada.
- El modo offline preserva la reverberación natural de la sala: si se busca una voz totalmente seca, puede requerir procesado adicional.
- Ventanas de contexto cortas (por ejemplo, 4 s en CPU) reducen el contexto disponible y pueden degradar la calidad.
- El modelo mantiene la entrada y la salida completas en memoria: grabaciones largas consumen RAM proporcionalmente.
- No hay información sobre sesgos, idiomas (el modelo no procesa texto) ni sobre rendimiento en otros idiomas de habla.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las dependencias (PyTorch, paquete) y los términos del autor.
- La model card no detalla la arquitectura interna ni los datos de entrenamiento, lo que dificulta evaluar riesgos de alucinación/artefactos de audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inworld/voice-isolator-v1.5
- Repositorio GitHub: https://github.com/inworld-ai/voice-isolator
- Demo interactiva: https://github.com/inworld-ai/voice-isolator/blob/main/demo/README.md
- Notebook de limpieza de audio: https://github.com/inworld-ai/voice-isolator/blob/main/examples/audio_cleanup.ipynb
- Guía de configuración para agentes: https://github.com/inworld-ai/voice-isolator/blob/main/AGENTS.md#setting-up-the-voice-isolator-for-a-user
- Código de verificación de pesos: https://github.com/inworld-ai/voice-isolator/blob/main/src/inworld/voice_isolation/registry.py
- Checkpoint realtime: https://huggingface.co/inworld/voice-isolator
