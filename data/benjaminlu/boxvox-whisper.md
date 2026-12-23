# BenjaminLu/boxvox-whisper

## Resumen

boxvox-whisper es un repositorio de copia fijada (pinned copy) del modelo de reconocimiento automático del habla OpenAI Whisper large-v3 turbo, convertido a Core ML para su uso con WhisperKit. Lo publica el autor BenjaminLu (asociado a la aplicación Boxvox) con el objetivo de que la aplicación descargue en su primer arranque una versión inmutable del modelo, sin depender de que los archivos originales en otros repositorios cambien o desaparezcan.

No se trata de un modelo entrenado desde cero ni de un ajuste fino: el autor indica explícitamente que ningún archivo ha sido modificado y que todo el crédito corresponde a OpenAI (modelo base) y a Argmax (conversión a Core ML). El pipeline declarado es `automatic-speech-recognition`, la librería es `whisperkit` y el tamaño total del repositorio es de 1,6 GB.

Su relevancia es de tipo operativo más que de investigación: sirve como referencia reproducible para despliegues de Whisper large-v3 turbo en dispositivos Apple mediante Core ML, con licencia MIT y pesos en formato Core ML (paquetes `.mlmodelc`/`.mlpackage` generados por WhisperKit), acompañados de los archivos de tokenizer de `openai/whisper-large-v3`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder de Whisper (large-v3 turbo), convertido a Core ML para WhisperKit |
| Parametros totales | no disponible (el modelo base es Whisper large-v3 turbo; el repositorio no declara el recuento) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 segundos por segmento, característica estándar de Whisper; no confirmado en la información proporcionada) |
| Tipos de cuantizacion | no disponible (pesos en formato Core ML; no se detallan variantes de cuantización) |
| Idiomas soportados | no disponible en la ficha de Hugging Face (el modelo base Whisper large-v3 turbo es multilingüe, pero el repositorio no lista idiomas) |
| Licencia | MIT (modelo y conversión Core ML); tokenizer bajo Apache 2.0 |
| Formato de pesos | Core ML (carpeta `openai_whisper-large-v3-v20240930_turbo/`) más `tokenizer.json`, `tokenizer_config.json` y `config.json` |

## Arquitectura y entrenamiento

El repositorio no aporta información sobre entrenamiento propio: es una copia sin cambios de artefactos existentes. La carpeta `openai_whisper-large-v3-v20240930_turbo/` procede de `argmaxinc/whisperkit-coreml` en el commit `0f63a7800b00dd0226abd051b906c246e1907482`, y la carpeta `openai_whisper-large-v3-tokenizer/` procede de `openai/whisper-large-v3` en el commit `06f233fe06e710322aca913c1bc4249a0d71fce1`.

La arquitectura subyacente es la de Whisper large-v3 turbo: un transformer encoder-decoder para transcripción de audio, en su variante "turbo" de large-v3, optimizada para reducir el número de capas del decoder y acelerar la inferencia. La conversión a Core ML realizada por Argmax permite ejecutar el modelo con WhisperKit en hardware Apple (CPU, GPU y Neural Engine). No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) mediante el pipeline `automatic-speech-recognition`.
- Ejecución optimizada en dispositivos Apple a través de WhisperKit y Core ML.
- Copia reproducible y fijada por commit, pensada para descarga automática en el primer arranque de la aplicación Boxvox.
- Capacidades multilingües: no confirmadas en la información del repositorio (el modelo base Whisper large-v3 turbo es multilingüe, pero la ficha no lista idiomas).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (no aplica a un modelo ASR).
- Capacidades de visión, audio generativo o modo thinking: no disponibles.

## Casos de uso

- Transcripción de audio en aplicaciones macOS/iOS: integración directa con WhisperKit para convertir grabaciones o flujos de micrófono en texto ejecutando el modelo en Core ML sobre CPU, GPU o Neural Engine.
- Distribución reproducible en aplicaciones de escritorio: la copia fijada por commit garantiza que la app Boxvox descargue siempre la misma versión del modelo, evitando roturas por cambios o eliminación de los repositorios originales.
- Subtitulado y actas de reuniones en local: al ejecutarse en el dispositivo, permite transcribir reuniones o clases sin enviar audio a servidores externos.
- Pipelines de accesibilidad: generación de subtítulos en tiempo real para contenido pregrabado o streaming en entornos Apple, aprovechando la aceleración Core ML.
- Procesado por lotes de archivos de audio: transcripción de carpetas completas de grabaciones (podcasts, entrevistas, notas de voz) en un equipo Apple sin depender de APIs de pago.
- Prototipado de asistentes de voz: base ASR para pipelines locales de voz a texto combinados con modelos de lenguaje en el mismo dispositivo.
- Archivado y búsqueda de audio: transcripción masiva para indexar y buscar contenido hablado en repositorios locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye métricas de WER, latencia ni throughput.

## Requisitos de hardware

- VRAM: no disponible. El repositorio no detalla requisitos de memoria; el tamaño total del repo es de 1,6 GB.
- GPU recomendadas: no disponible. El formato Core ML está orientado a hardware Apple (Apple Silicon con GPU y Neural Engine); no se mencionan GPU NVIDIA.
- Compatibilidad con GPU de consumo: no confirmada en la información proporcionada; el despliegue previsto es en dispositivos Apple mediante WhisperKit.
- Opciones de despliegue: WhisperKit (librería declarada en la ficha); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| boxvox-whisper | no disponible | no disponible | no disponible | MIT (tokenizer Apache 2.0) | Hugging Face (145 descargas) |
| openai/whisper-large-v3-turbo | no disponible | no disponible | no disponible | MIT | Hugging Face (modelo base) |
| argmaxinc/whisperkit-coreml | no disponible | no disponible | no disponible | MIT | Hugging Face (origen de la conversión Core ML) |
| openai/whisper-large-v3 | no disponible | no disponible | no disponible | MIT | Hugging Face (origen del tokenizer) |

La comparativa se limita a los modelos de los que procede el repositorio; no se dispone de datos de rendimiento ni de recuento de parámetros en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo original: es una copia sin cambios de artefactos de OpenAI y Argmax; cualquier limitación de Whisper large-v3 turbo aplica igualmente.
- Sesgos conocidos: no disponibles en la información proporcionada (los sesgos del modelo base Whisper no se documentan en esta ficha).
- Riesgo de alucinación: no documentado en el repositorio; los modelos Whisper son conocidos por generar texto plausible en segmentos de silencio o ruido, pero esta ficha no aporta datos específicos.
- Idiomas: la ficha de Hugging Face no lista idiomas soportados, aunque el modelo base es multilingüe.
- Licencia: MIT para el modelo y la conversión; el tokenizer procede de `openai/whisper-large-v3` bajo Apache 2.0. Ambas permiten uso comercial con atribución.
- Dependencia de hardware Apple: el formato Core ML y WhisperKit están orientados a dispositivos Apple; no se documenta soporte para otras plataformas.
- Fecha de creación futura (2026-12-18) en los metadatos: conviene verificar la vigencia del repositorio antes de usarlo en producción.
- Sin benchmarks ni métricas de calidad publicadas: no es posible evaluar su rendimiento frente a otras conversiones sin pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/BenjaminLu/boxvox-whisper
- Aplicación Boxvox: https://getboxvox.com
- Conversión Core ML de origen (Argmax): https://huggingface.co/argmaxinc/whisperkit-coreml
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Tokenizer de origen: https://huggingface.co/openai/whisper-large-v3
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
