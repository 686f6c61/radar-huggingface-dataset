# eole-nlp/silero-vad-v6.2-eole

## Resumen

`eole-nlp/silero-vad-v6.2-eole` es una conversion de formato del detector de actividad de voz (VAD) Silero VAD v6.2, distribuido originalmente con Silero v6.2.1 por el Silero Team. El modelo no ha sido reentrenado ni fine-tuneado: EOLE repaqueta las dos redes originales (8 kHz y 16 kHz) como safetensors en precisión FP32 para su uso nativo dentro del framework EOLE.

El modelo resuelve la deteccion de segmentos de habla en audio mono, devolviendo una probabilidad de voz por cada ventana de 32 ms. Es relevante porque permite recortar silencios antes de transcripciones con Whisper o Cohere Transcribe, reduciendo coste computacional y evitando alucinaciones típicas de modelos ASR sobre silencio.

La pieza no es un LLM: no genera texto, no transcribe, no identifica hablantes ni detecta idioma. Su aportacion es exclusivamente de integracion y empaquetado dentro de EOLE, manteniendo la licencia MIT del proyecto original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `silero_vad` (red neuronal de deteccion de actividad de voz, segun EOLE) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; procesa ventanas de 32 ms (256 muestras a 8 kHz, 512 muestras a 16 kHz) |
| Tipos de cuantizacion | FP32 unicamente en este repositorio |
| Idiomas soportados | independiente del idioma (deteccion de voz, no de idioma) |
| Licencia | MIT (Silero Team, copyright 2020-present) |
| Formato de pesos | safetensors (`config.json` + `model.00.safetensors`) |

## Arquitectura y entrenamiento

El modelo es una conversion de formato, no un entrenamiento nuevo. Las redes originales de Silero VAD v6.2 (dual-rate, 8 kHz y 16 kHz) fueron distribuidas como archivo TorchScript `silero_vad.jit` en el repositorio `snakers4/silero-vad` en la etiqueta v6.2.1. El conversor de EOLE (`eole convert silero`) verifica el SHA-256 del archivo JIT, extrae los pesos y los exporta como `config.json` y `model.00.safetensors` en FP32, sin cuantizacion, sin reentrenamiento y sin fine-tuning.

La inferencia se ejecuta con PyTorch puro dentro de EOLE, sin requerir TorchScript ni el paquete `silero-vad`. El detector emite una probabilidad de voz por cada ventana de 32 ms y `speech_chunks` agrupa esas probabilidades en segmentos de habla sobre la linea temporal original del audio. Los valores por defecto del checkpoint son `threshold=0.5`, `min_speech_duration_ms=250`, `min_silence_duration_ms=100` y `speech_pad_ms=30`.

No se han publicado en la informacion disponible detalles sobre datos de entrenamiento, composicion del dataset, tokens procesados ni uso de RLHF/DPO, dado que el autor de esta conversion no realizo entrenamiento alguno y remite al proyecto Silero VAD original para esa informacion.

## Capacidades

- Deteccion de actividad de voz (VAD) sobre audio mono a 8 kHz o 16 kHz.
- Emision de una probabilidad de voz por ventana de 32 ms (256 muestras a 8 kHz, 512 a 16 kHz).
- Agrupacion de ventanas en segmentos de habla con `speech_chunks`, devolviendo offsets de muestra sobre la linea temporal original.
- Extraccion de la puntuacion cruda por ventana mediante `vad.probabilities(waveform)`.
- Integracion con pipelines de transcripcion EOLE (Whisper, Cohere Transcribe) en dos modos: `segment` (agrupar habla en ventanas de transcripcion) y `chunk_skip` (descartar ventanas sin habla).
- Descarga desde Hugging Face Hub con cache offline y fijado por `vad.revision` a un commit SHA.
- No realiza transcripcion, no identifica hablantes ni detecta idioma.

## Casos de uso

- Preprocesado para transcripcion ASR: usar `vad_mode: segment` en la configuracion de `eole predict` para agrupar segmentos de habla antes de pasar el audio a Whisper, reduciendo la duracion total enviada al modelo ASR.
- Filtrado de silencio en pipelines de audio: usar `vad_mode: chunk_skip` para descartar ventanas sin voz antes de la transcripcion, evitando alucinaciones tipicas de los modelos ASR sobre regiones de silencio.
- Extraccion de regiones de habla con offsets: llamar a `speech_chunks` sobre la forma de onda y usar `waveform[start:end]` para recortar cada intervencion y almacenarla por separado para posteriores etapas.
- Enrutado y activacion en asistentes de voz: detectar si existe voz antes de invocar un modelo ASR o un TTS, ahorrando computo en escenarios con audio mayoritariamente silencioso o ruidoso.
- Monitorizacion de grabaciones largas: pasar `vad.probabilities` por una grabacion para obtener una linea temporal de actividad vocal y calcular proporciones de habla/silencio o segmentar audios de reuniones.
- Segmentacion de audios de reunion para diarizacion posterior: obtener primero las regiones de habla con VAD y entregar cada chunk a un sistema de diarizacion o reconocimiento de hablante externo.
- Deteccion de silencios en produccion de audio: usar el detector para marcar regiones aptas para insercion de cuñas o corte en flujos de edicion automatica, ajustando `min_speech_duration_ms` segun la aplicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El repositorio no incluye tablas de evaluacion propias. Para metricas del modelo original, el autor remite al proyecto Silero VAD en GitHub (etiqueta v6.2.1). No se dispone de cifras verificables sobre tasa de falsos positivos, tasa de falsos negativos ni latencia por ventana en la informacion consultada.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El modelo se distribuye en FP32 y es de tamano reducido (repositorio listado como 0.0 GB), por lo que previsiblemente cabe en cualquier GPU consumer, aunque la cifra exacta no consta en la ficha.
- GPU recomendadas: no disponibles; el modelo es lo suficientemente pequeno para ejecutarse en CPU o en cualquier GPU consumer moderna, pero no se documentan cifras.
- Cabe en consumer GPU: previsiblemente si en cualquier GPU con soporte PyTorch, si bien la informacion disponible no aporta mediciones concretas.
- Opciones de despliegue: framework EOLE con soporte nativo de Silero VAD y carga desde Hugging Face. Requiere PyTorch y, para decodificar archivos de audio, `eole[audio]` y FFmpeg. No requiere TorchScript ni el paquete `silero-vad`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|
| `eole-nlp/silero-vad-v6.2-eole` | VAD | MIT | safetensors FP32 (EOLE) | Hugging Face Hub |
| Silero VAD v6.2 (original) | VAD | MIT | TorchScript JIT | GitHub `snakers4/silero-vad` v6.2.1 |
| Otros VAD (WebRTC, pyannote) | VAD | no disponible en esta informacion | no disponible | no disponible |

La comparativa relevante es con la version TorchScript original de Silero VAD v6.2: misma red, mismos pesos, misma licencia MIT; la diferencia estriba unicamente en el formato (safetensors FP32 y carga nativa en EOLE frente a TorchScript). No se dispone de datos de otros sistemas VAD en la informacion consultada.

## Limitaciones y advertencias

- Es exclusivamente un detector de actividad de voz: no transcribe, no separa hablantes, no clasifica idioma ni genera texto.
- Los valores por defecto (`min_speech_duration_ms=250`, `threshold=0.5`, `min_silence_duration_ms=100`, `speech_pad_ms=30`) pueden descartar emisiones breves; si se necesita capturar habla corta, hay que reducir `min_speech_duration_ms`.
- Esta conversion no introduce mejoras de rendimiento: cualquier limitacion del Silero VAD v6.2 original (sesgos del dataset de entrenamiento del Silero Team, sensibilidad al ruido o a dominios acusticos no vistos) permanece.
- No se han verificado en esta informacion datos de robustez frente a ruido, musica, acentos ni canales telefonicos.
- El uso comercial esta permitido por la licencia MIT, pero al redistribuir los pesos hay que incluir el aviso de copyright del Silero Team y el texto completo de la licencia (archivo `LICENSE` en el repositorio).
- El uso de la variante EOLE exige una version del framework EOLE con soporte nativo de Silero VAD y carga desde Hugging Face; sin esa version no se puede cargar `SileroVAD.from_file` sobre este repositorio.
- El repositorio aparece con 0 descargas y 0 likes en el momento de la consulta; no es un artefacto ampliamente probado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/eole-nlp/silero-vad-v6.2-eole
- Silero VAD (repositorio original, etiqueta v6.2.1): https://github.com/snakers4/silero-vad/tree/v6.2.1
- Pesos originales TorchScript: https://github.com/snakers4/silero-vad/blob/v6.2.1/src/silero_vad/data/silero_vad.jit
- Licencia MIT original: https://github.com/snakers4/silero-vad/blob/v6.2.1/LICENSE
- Framework EOLE: https://github.com/eole-nlp/eole
