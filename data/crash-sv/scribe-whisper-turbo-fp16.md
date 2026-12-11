# crash-sv/scribe-whisper-turbo-fp16

## Resumen

`crash-sv/scribe-whisper-turbo-fp16` es una conversión a CTranslate2 en precisión float16 de Whisper large-v3-turbo, el modelo de reconocimiento automático del habla (ASR) de OpenAI. Lo publica el desarrollador Crash-SV como dependencia descargable de Scribe SV, una utilidad de dictado y traducción para Windows. El repositorio no contiene ningún reentrenamiento ni ajuste fino: es una copia sin cambios de `deepdml/faster-whisper-large-v3-turbo-ct2`, la conversión a CTranslate2 publicada por deepdml (David Jimenez), que a su vez deriva de `openai/whisper-large-v3-turbo`.

El interés practico del artefacto es de empaquetado y distribución, no de investigación: permite que una aplicación de escritorio descargue bajo demanda un modelo ASR listo para `faster-whisper` en lugar de incluirlo en el instalador, y evita depender de espejos de terceros. Se separa deliberadamente de la variante int8 (`crash-sv/scribe-whisper-turbo-int8`, unos 0,8 GB) para que un usuario sin GPU no tenga que descargar los aproximadamente 1,5 GB de pesos float16.

Al tratarse de Whisper large-v3-turbo, hereda la arquitectura encoder-decoder transformer de Whisper con 809 millones de parámetros y ventana de audio de 30 segundos por segmento, con detección de idioma y traducción al inglés integradas. La licencia MIT del modelo original se mantiene en esta republicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo), convertido a CTranslate2 |
| Parametros totales | 809 millones (Whisper large-v3-turbo; dato del modelo base, no verificado en la informacion proporcionada) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | ventana de audio de 30 segundos por segmento (caracteristica de Whisper; no confirmado en la model card) |
| Tipos de cuantizacion | float16 en este repositorio; int8 en `crash-sv/scribe-whisper-turbo-int8` |
| Idiomas soportados | ru, en (etiquetados en el repositorio); Whisper large-v3-turbo soporta multilingue, pero la model card no detalla la lista completa |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (`model.bin`, `config.json`, `preprocessor_config.json`, `tokenizer.json`, `vocabulary.json`) |

## Arquitectura y entrenamiento

No hay entrenamiento propio. El repositorio es una copia byte a byte de `deepdml/faster-whisper-large-v3-turbo-ct2`, que convierte los pesos de `openai/whisper-large-v3-turbo` al formato de CTranslate2 con precisión float16. La model card lo afirma explicitamente: "Nothing was retrained or fine-tuned". Por tanto, la arquitectura es la de Whisper large-v3-turbo: encoder-decoder transformer con atención, entrada de log-mel spectrogram en ventanas de 30 segundos, tokens de idioma y tarea (transcribir o traducir) y decodificación autorregresiva con beam search.

La innovación relevante está en la conversión, no en el modelo: CTranslate2 aplica optimizaciones de inferencia (fusión de operadores, gestión de memoria, cuantización opcional) que hacen viable ejecutar Whisper large en CPU o en GPU de consumo. `faster-whisper` se apoya en esa representación para ofrecer decodificación con beam search, filtro VAD y cuantización float16/int8. La model card no documenta el dataset de entrenamiento original ni detalles de RLHF, porque no forman parte del trabajo de este repositorio.

## Capacidades

- Transcripción de voz a texto en ruso e inglés (idiomas etiquetados), con detección automática de idioma heredada de Whisper.
- Traducción de audio a texto en inglés, tarea nativa de Whisper.
- Segmentación con marcas de tiempo, útil para subtitulado.
- Filtro VAD opcional (`vad_filter=True`) para descartar silencios y reducir alucinaciones en tramos sin habla.
- Beam search configurable (`beam_size`), que permite ajustar precisión frente a latencia.
- Ejecución en GPU con `compute_type="float16"` mediante `faster-whisper`.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente ASR.
- No tiene visión, audio generativo ni modo de razonamiento explícito.

## Casos de uso

- Dictado por voz en aplicaciones de escritorio: es el caso de uso original de Scribe SV; el modelo transcribe en streaming por segmentos de 30 segundos y encaja en una utilidad Windows que captura el micrófono y escribe en el campo activo.
- Subtitulado automático de vídeo en ruso e inglés: la salida con marcas de tiempo permite generar ficheros SRT; el beam search configurable mejora la precisión en audio con ruido.
- Transcripción de reuniones y notas de voz: con `vad_filter=True` se eliminan silencios y se reduce el coste de cómputo en grabaciones largas divididas en segmentos.
- Traducción de audio ruso a texto inglés: la tarea de traducción integrada evita un pipeline separado de ASR más traducción.
- Indexación y búsqueda de archivos de audio: transcribir un archivo de audio a texto permite alimentar un motor de búsqueda o un sistema de recuperación documental.
- Preprocesado para pipelines de NLP: convertir entrevistas o podcasts a texto antes de aplicar análisis de sentimiento, resumen o extracción de entidades.
- Despliegue en CPU sin GPU: la variante int8 del mismo autor (repositorio separado) cubre este escenario con aproximadamente 0,8 GB de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de WER, latencia ni throughput; solo menciona que las mediciones de precisión del autor se tomaron sobre estos bytes exactos, sin dar cifras.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 809 millones de parámetros en float16, los pesos ocupan aproximadamente 1,5 GB; el consumo real depende del beam size y de la longitud de audio.
- GPU recomendadas: no especificadas en la model card. Cualquier GPU con soporte CUDA y al menos unos pocos GB de VRAM libre es candidata por el tamaño del modelo, pero el autor no publica una lista.
- GPU de consumo: el tamaño de pesos (1,5 GB en float16) sugiere que cabe en GPUs de consumo con suficiente VRAM, aunque no hay confirmación del autor.
- Despliegue: `faster-whisper` con CTranslate2 (`device="cuda"`, `compute_type="float16"`), tal como muestra el ejemplo de la model card. También existe la variante int8 para CPU.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| crash-sv/scribe-whisper-turbo-fp16 | 809 M (modelo base) | 30 s por segmento | MIT | CTranslate2 float16 | Copia sin cambios de deepdml/faster-whisper-large-v3-turbo-ct2 |
| crash-sv/scribe-whisper-turbo-int8 | 809 M (modelo base) | 30 s por segmento | MIT | CTranslate2 int8 | Misma base, pensada para CPU, ~0,8 GB |
| deepdml/faster-whisper-large-v3-turbo-ct2 | 809 M | 30 s por segmento | MIT | CTranslate2 | Origen directo de este repositorio |
| openai/whisper-large-v3-turbo | 809 M | 30 s por segmento | MIT | PyTorch (safetensors) | Modelo original de OpenAI |

No se dispone de datos de rendimiento comparativo (WER, latencia) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo nuevo: cualquier limitación de Whisper large-v3-turbo se hereda sin cambios (alucinaciones en silencios o música, errores en audio con ruido, sesgos del corpus de entrenamiento original).
- Solo se etiquetan ruso e inglés; aunque Whisper es multilingüe, el autor no valida otros idiomas en este repositorio.
- Riesgo de alucinación en tramos sin habla; se recomienda `vad_filter=True` en producción.
- La ventana de 30 segundos por segmento obliga a trocear audios largos; la calidad en fronteras de segmento puede degradarse.
- Licencia MIT, que permite uso comercial, pero el aviso legal del repositorio exige mantener la atribución a OpenAI y a deepdml/David Jimenez por la conversión.
- El repositorio tiene 3 descargas y 0 likes en el momento de la consulta: es un artefacto de distribución de una aplicación concreta, no un modelo con comunidad ni soporte.
- Depende de la librería `ctranslate2` y de `faster-whisper`; no es cargable directamente con `transformers`.
- La fecha de creación indicada (2026-08-24) es la que figura en los metadatos del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/crash-sv/scribe-whisper-turbo-fp16
- Variante int8: https://huggingface.co/crash-sv/scribe-whisper-turbo-int8
- Conversión CTranslate2 de origen: https://huggingface.co/deepdml/faster-whisper-large-v3-turbo-ct2
- Modelo original de OpenAI: https://huggingface.co/openai/whisper-large-v3-turbo
- Licencia MIT de Whisper: https://raw.githubusercontent.com/openai/whisper/main/LICENSE
- Aplicación Scribe SV: https://github.com/Crash-SV
