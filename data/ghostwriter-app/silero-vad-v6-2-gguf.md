# ghostwriter-app/silero-vad-v6.2-gguf

## Resumen

Silero VAD v6.2 en formato GGUF es una conversión del detector de actividad de voz (VAD) de referencia de Silero Team, empaquetado para su uso con el runtime transcribe.cpp. No es un modelo de transcripción ni un modelo de lenguaje: su función es clasificar cada fotograma de audio como voz o no-voz, produciendo probabilidades por fotograma y segmentos de habla en modo offline. El modelo original lo desarrolla el equipo de Silero (snakers4) y esta conversión la publica el usuario ghostwriter-app bajo licencia MIT.

La relevancia de esta ficha es acotada: se trata de un artefacto de conversión de formato, no de un modelo nuevo. El interés práctico está en que permite integrar el VAD de Silero en pipelines basados en transcribe.cpp (y por extensión en el ecosistema ggml/whisper.cpp) sin depender de TorchScript ni de PyTorch en producción. El modelo es extremadamente pequeno (309.633 parámetros segun los metadatos de safetensors) y el archivo GGUF F32 ocupa aproximadamente 1 MB.

La arquitectura subyacente de Silero VAD es una red neuronal recurrente ligera (no un transformer) entrenada especificamente para deteccion de voz en audio de 8 kHz y 16 kHz. Esta conversión se valida contra la referencia TorchScript 6.2.3 en CPU con precisión F32, y el autor declara un factor de tiempo real (RTF) de 1630,87 en CPU sobre hardware M4, lo que indica un coste computacional despreciable frente a la duracion del audio procesado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal recurrente ligera para clasificacion de audio por fotograma (VAD); no es un transformer |
| Parametros totales | 309.633 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa audio en flujo continuo por fotogramas) |
| Tipos de cuantizacion | F32 (unica cuantizacion publicada en el repo) |
| Idiomas soportados | no disponible (deteccion de voz independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | GGUF (F32); el original esta en TorchScript |
| Tamano del repo | 0,0 GB (archivo F32 de aproximadamente 1 MB) |
| Frecuencia de muestreo | la del modelo original (8 kHz y 16 kHz segun la referencia Silero) |
| Modo streaming | si |
| Timestamps | ninguno |
| Traduccion | no |
| Deteccion de idioma | no |

## Arquitectura y entrenamiento

El modelo base Silero VAD es una red neuronal recurrente de muy baja capacidad disenada para inferencia en tiempo real en CPU. Opera sobre ventanas cortas de audio y emite una probabilidad de voz por fotograma; en modo offline agrupa fotogramas consecutivos en segmentos de habla. Esta conversión GGUF preserva los pesos del commit upstream 5cd7945 de snakers4/silero-vad (fijado el 2026-10-09) y se valida contra la referencia TorchScript 6.2.3 en CPU con F32 en el commit 2674b95d de transcribe.cpp (2026-10-10).

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens de audio ni si hubo etapas de ajuste fino especificas en la documentacion proporcionada. La innovacion tecnica relevante de esta publicacion no esta en el modelo sino en el empaquetado: la conversion a GGUF permite cargar el VAD en transcribe.cpp mediante el rol VAD (`include/transcribe/vad.h`), con dos modos de uso: segmentacion offline mediante `transcribe_vad_run` y probabilidades por fotograma en streaming mediante `transcribe_vad_stream_feed`. Ademas, transcribe.cpp puede cargar los binarios `ggml-silero-v5.1.2.bin` y `v6.2.0.bin` de whisper.cpp, lo que facilita la interoperabilidad con pipelines existentes.

## Capacidades

- Deteccion de actividad de voz por fotograma con probabilidad asociada.
- Segmentacion offline de habla: agrupa fotogramas en segmentos de voz.
- Modo streaming: alimenta fotogramas y obtiene probabilidades en vivo.
- Independiente del idioma: clasifica voz frente a no-voz, no transcribe.
- Integracion nativa con transcribe.cpp mediante API C (`vad.h`).
- Compatible con el ecosistema ggml/whisper.cpp (carga de binarios silero v5.1.2 y v6.2.0).
- No soporta tool calling, agentes, vision, audio generativo ni razonamiento multi-paso.
- No realiza deteccion de idioma ni traduccion.

## Casos de uso

- Preprocesado de pipelines de ASR: usar el VAD para recortar silencios antes de pasar el audio a un modelo de transcripcion, reduciendo coste y latencia en whisper.cpp o transcribe.cpp.
- Segmentacion de reuniones y podcasts: dividir grabaciones largas en segmentos de habla para su procesamiento por lotes o para generar capitulos.
- Deteccion de turnos en diarizacion: emplear los segmentos de voz como base para asignar hablantes en pipelines de diarizacion.
- Filtrado de audio en produccion: descartar fragmentos sin voz en ingesta de llamadas o grabaciones de contact center antes de almacenarlas.
- Streaming en vivo: usar `transcribe_vad_stream_feed` para activar la grabacion o el ASR solo cuando hay voz, ahorrando ancho de banda y computo.
- Integracion en aplicaciones C/C++ embebidas: al ocupar aproximadamente 1 MB en F32 y ejecutarse en CPU, es adecuado para dispositivos con recursos limitados.
- Control de calidad de datasets de audio: detectar automaticamente muestras sin habla o con proporcion de voz anomala antes de entrenar modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento declarado es el factor de tiempo real (RTF) en CPU sobre hardware M4: 1630,87, lo que implica que procesa audio mucho mas rapido que tiempo real. No se proporcionan metricas de precision, recall ni AUC frente a la referencia.

## Requisitos de hardware

- VRAM estimada: practicamente nula; el modelo corre en CPU por defecto y el archivo F32 ocupa aproximadamente 1 MB.
- GPU recomendadas: no necesarias; cualquier CPU moderna es suficiente. GPU opcional si se integra en un pipeline mayor.
- Cabe en cualquier GPU consumer e incluso en dispositivos embebidos; el cuello de botella no es el modelo.
- Opciones de despliegue: transcribe.cpp (CLI `transcribe-cli` y API C `vad.h`); compatible con binarios silero de whisper.cpp.
- Latencia y throughput: RTF de 1630,87 en CPU M4 segun el autor; no se publican cifras de latencia absoluta ni de throughput en otros equipos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Silero VAD v6.2 (esta conversion) | 309.633 | no aplica (streaming) | MIT | GGUF F32 | Conversion para transcribe.cpp; RTF 1630,87 en CPU M4 |
| Silero VAD v6.2 original | 309.633 | no aplica | MIT | TorchScript | Referencia upstream; requiere PyTorch/TorchScript |
| silero-vad v5.1.2 (whisper.cpp) | no disponible | no aplica | MIT | binario ggml | Cargable por transcribe.cpp; version anterior |
| WebRTC VAD | no disponible | no aplica | BSD | libreria C | Algoritmo clasico, sin red neuronal; menor robustez en ruido |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de transcripcion: solo detecta voz; no genera texto ni etiquetas semanticas.
- Solo se publica cuantizacion F32; no hay variantes cuantizadas a menor precision en el repo.
- Los metadatos de idiomas no estan disponibles; aunque la deteccion de voz es agnostica al idioma, no se documenta el rendimiento por idioma.
- Riesgo de falsos positivos en audio con ruido, musica o habla superpuesta; no se publican metricas de error.
- El modelo se valida solo contra la referencia TorchScript 6.2.3 en CPU/F32; no hay validacion documentada en GPU ni en otras precisiones.
- Licencia MIT permite uso comercial, pero se recomienda revisar el NOTICE y la licencia upstream para atribucion.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y poco contrastado por la comunidad.
- Depende del runtime transcribe.cpp y de su version concreta (commit 2674b95d); cambios en el runtime pueden afectar la compatibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/ghostwriter-app/silero-vad-v6.2-gguf
- Repo upstream Silero VAD: https://github.com/snakers4/silero-vad
- Commit upstream fijado: https://github.com/snakers4/silero-vad/commit/5cd7945
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validacion transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/2674b95d
- Documentacion del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/silero-vad-v6.2.md
- Uso de VAD en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/vad.md
- Descarga directa F32: https://huggingface.co/handy-computer/silero-vad-v6.2-gguf/resolve/main/silero-vad-v6.2-F32.gguf
- Licencia en el repo: https://huggingface.co/handy-computer/silero-vad-v6.2-gguf/blob/main/LICENSE
- NOTICE: https://huggingface.co/handy-computer/silero-vad-v6.2-gguf/blob/main/NOTICE
