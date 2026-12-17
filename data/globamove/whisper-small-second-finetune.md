# GlobaMove/whisper-small-second-finetune

## Resumen

`GlobaMove/whisper-small-second-finetune` es un checkpoint de reconocimiento automatico del habla (ASR) basado en la arquitectura Whisper Small de OpenAI, redistribuido por la organizacion GlobaMove a partir de un fine-tune previo publicado por el usuario Yorkinjon. El modelo conserva los pesos y los ficheros de procesador del checkpoint original y se distribuye en formato `safetensors` compatible con la libreria `transformers`, con pipeline `automatic-speech-recognition`.

Se trata de un modelo de ~241,7 millones de parametros, el tamano estandar de Whisper Small, orientado a transcripcion de voz a texto. Su relevancia es limitada: se publica sin model card tecnica detallada, sin declaracion de licencia, sin idiomas declarados y sin resultados de evaluacion, por lo que debe considerarse un artefacto de redistribucion mas que un modelo con documentacion propia.

La ficha se limita a los datos disponibles en el repositorio de Hugging Face; cualquier aspecto no documentado se marca explicitamente como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder para speech-to-text) |
| Parametros totales | 241.734.912 (~242 M) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (Whisper Small procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible (pesos en `safetensors`; no se declaran variantes GGUF/INT8) |
| Idiomas soportados | no disponibles (no declarados en el repositorio) |
| Licencia | no disponible (el autor indica que el repositorio original no declara licencia) |
| Formato de pesos | `safetensors` |
| Tamano del repositorio | 1,0 GB |
| Pipeline | `automatic-speech-recognition` |
| Libreria | `transformers` |

## Arquitectura y entrenamiento

La arquitectura corresponde a Whisper Small: un encoder-decoder transformer disenado para transcripcion y traduccion de voz, que opera sobre espectrogramas log-Mel de 80 canales y ventanas de audio de 30 segundos. El checkpoint tiene 241.734.912 parametros, coherente con el Whisper Small original de OpenAI.

No se dispone de informacion sobre el proceso de fine-tune: no se documentan el dataset utilizado, el numero de tokens o horas de audio, la composicion del corpus, ni si hubo tecnicas de alineacion o ajuste adicional. La model card indica unicamente que se preservan los pesos y los ficheros de procesador del checkpoint original de Yorkinjon. Tampoco se documentan innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Transcripcion de voz a texto (speech-to-text) mediante el pipeline `automatic-speech-recognition` de `transformers`.
- Carga directa con `pipeline("automatic-speech-recognition", model="GlobaMove/whisper-small-second-finetune")`.
- Compatibilidad con el ecosistema `transformers` y con endpoints compatibles (tag `endpoints_compatible`).
- Capacidad multilingue: no confirmada; los idiomas no estan declarados en el repositorio.
- Tool calling / function calling: no disponible; no es una capacidad propia de un modelo ASR.
- Modo de razonamiento o agentes: no disponible.
- Capacidades de vision o audio adicionales: no documentadas.

## Casos de uso

- Transcripcion de reuniones y notas de voz: el modelo puede procesar ficheros de audio y devolver texto mediante el pipeline de `transformers`, adecuado para prototipos de actas automaticas siempre que se validen nombres, fechas y cifras contra la grabacion.
- Subtitulado de video en pipelines de postproduccion: integrable como paso ASR dentro de un flujo que genere ficheros de subtitulos a partir de pistas de audio.
- Indexacion y busqueda de contenido hablado: transcripcion de archivos de audio para alimentar un indice de texto y habilitar busqueda semantica o por palabras clave.
- Prototipado de asistentes de voz: uso como componente ASR en demos de agentes conversacionales o interfaces por voz.
- Accesibilidad: generacion de transcripciones para contenido audiovisual dirigido a personas con discapacidad auditiva.
- Evaluacion comparativa de checkpoints Whisper: al conservar los pesos originales, sirve como referencia para comparar fine-tunes alternativos sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el repositorio original no proporciona tarjeta de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-2 GB en precision completa (FP32) para los ~242 M de parametros, mas el overhead de activaciones y del procesador de audio; inferior en FP16/BF16.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; cabe en GPUs consumer como GTX 1660, RTX 3060, RTX 4090, y tambien en CPU para uso por lotes.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna.
- Opciones de despliegue: `transformers` (pipeline de ASR), servidores compatibles con la API de inferencia de Hugging Face (`endpoints_compatible`). No se declaran conversiones a GGUF, ONNX ni otros formatos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Licencia | Disponibilidad |
|---|---|---|---|---|
| GlobaMove/whisper-small-second-finetune | ~242 M | ventanas de 30 s (estandar Whisper) | no disponible | Hugging Face |
| openai/whisper-small | ~242 M | ventanas de 30 s | MIT (segun el modelo base de OpenAI) | Hugging Face |
| Yorkinjon/whisper-small-second-finetune | ~242 M | ventanas de 30 s | no disponible | Hugging Face (checkpoint de origen) |

La comparativa se limita a los datos disponibles; no se dispone de resultados de rendimiento para establecer diferencias cualitativas entre estos checkpoints.

## Limitaciones y advertencias

- Ausencia de licencia declarada: la model card advierte de que el repositorio original no declara licencia, por lo que el uso comercial queda sin cobertura legal clara hasta verificar los terminos aplicables.
- Sin evaluacion publicada: no hay benchmarks ni tarjeta de evaluacion que permitan estimar la calidad de la transcripcion.
- Idiomas no declarados: no se puede confirmar que idiomas soporta el fine-tune.
- Riesgo de errores en nombres, fechas y numeros: la propia model card recomienda revisar estos elementos contra la grabacion antes de confiar en la transcripcion.
- Sin documentacion del proceso de entrenamiento: no se conocen los datos de fine-tune, lo que dificulta evaluar sesgos o dominios de especializacion.
- Redistribucion sin cambios: al preservar los pesos originales, las limitaciones del checkpoint de origen se heredan integramente.
- Ventana de audio de 30 segundos: limitacion estructural de Whisper Small para audios largos, que requiere segmentacion previa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/GlobaMove/whisper-small-second-finetune
- Checkpoint original de Yorkinjon: https://huggingface.co/Yorkinjon/whisper-small-second-finetune/tree/29ddae6f885cca2bbc0a9472a86cb5b67d2272ed
- Perfil del autor en Hugging Face: https://huggingface.co/GlobaMove
- Perfil del autor original: https://huggingface.co/Yorkinjon
