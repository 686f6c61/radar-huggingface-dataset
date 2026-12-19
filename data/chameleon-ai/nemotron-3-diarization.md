# chameleon-ai/nemotron-3-diarization

## Resumen

`chameleon-ai/nemotron-3-diarization` es un paquete de soporte de diarización de hablantes (speaker diarization) para el runtime OpenASR, derivado del modelo Nemotron 3 Diarization de NVIDIA. No es un modelo de generación de texto, sino un segmentador que produce actividad de hablante (speaker activity) sobre grabaciones de audio locales, identificando turnos de hasta 8 hablantes, incluyendo solapamientos.

El paquete está empaquetado en formato `.oasr` (contenedor respaldado por GGUF) con pesos de proyección en FP16 y tensores sensibles a paridad (normas, sesgos) en F32. Su propósito principal es habilitar la diarización anónima en inferencia local sin Python en tiempo de ejecución, mediante el runtime OpenASR escrito en Rust. Requiere un modelo ASR separado para la transcripción y, opcionalmente, un speaker embedder para identificación de voz.

Es relevante ahora porque permite ejecutar diarización de hablantes en CPU y GPU sin dependencias de Python, con un tamaño de paquete de 199 MB, lo que facilita su integración en pipelines de audio locales y despliegues embebidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sortformer (según la model card: "Sortformer tracks up to 8 speakers") |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (único build publicado; pesos de proyección en fp16, normas/sesgos en f32) |
| Idiomas soportados | no disponible (modelo de diarización, independiente del idioma) |
| Licencia | OpenMDW-1.1 (hereda la licencia del modelo upstream de NVIDIA) |
| Formato de pesos | `.oasr` (contenedor respaldado por GGUF), 199 MB |

## Arquitectura y entrenamiento

El modelo upstream es Nemotron 3 Diarization de NVIDIA, basado en arquitectura Sortformer, que rastrea hasta 8 hablantes incluyendo solapamientos. El paquete `.oasr` fue convertido desde `audio-cpp/Nemotron-3-Diarization-GGUF` (exportación BF16) mediante el importador de OpenASR (`tooling/nemotron/convert_nemotron.py`), con cuantización a FP16.

La conversión renombra tensores, omite una cabeza auxiliar adicional y almacena las matrices de proyección como FP16, manteniendo normas, sesgos y otros tensores sensibles a paridad en F32. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO, ya que la model card no lo detalla.

## Capacidades

- Diarización de hablantes con seguimiento de turnos de hasta 8 hablantes, incluyendo solapamientos.
- Modo anónimo: etiquetado local de hablantes sin necesidad de inscripción de voz (voice enrollment) ni speaker embedder.
- Producción de actividad de hablante sobre archivos de audio locales.
- Inferencia nativa en OpenASR (Rust), sin Python en tiempo de ejecución.
- Ejecución en CPU y GPU, optimizada para rendimiento según la model card.
- No incluye transcripción: requiere un modelo ASR separado (por ejemplo, `xasr-zh-en`).
- La identificación de voz (voice ID matching) requiere adicionalmente un speaker embedder y suficiente habla limpia.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas ni visión.

## Casos de uso

- Transcripción de reuniones con separación de hablantes: combinando el paquete con un modelo ASR como `xasr-zh-en` mediante `openasr transcribe meeting.wav --model xasr-zh-en --anonymous-diarize --speaker-segmenter nemotron-3-diarization`, se obtienen transcripciones etiquetadas por hablante sin requerir inscripción de voz.
- Procesamiento local de grabaciones confidenciales: al ejecutarse con OpenASR en Rust sin Python, permite diarizar audio sensible en máquinas locales sin enviar datos a la nube.
- Análisis de entrevistas y focus groups: el seguimiento de hasta 8 hablantes con solapamientos permite separar intervenciones en conversaciones grupales.
- Pipelines de audio embebidos: el paquete de 199 MB en formato `.oasr` es adecuado para despliegues con recursos limitados en CPU o GPU.
- Generación de actas y resúmenes por hablante: la salida de actividad de hablante puede alimentar post-procesado para atribuir intervenciones antes de resumir.
- Indexación y búsqueda en archivos de audio: la segmentación por hablante facilita la organización de grabaciones largas en segmentos atribuibles.
- Evaluación de calidad de grabaciones: la detección de solapamientos y turnos ayuda a diagnosticar problemas de captación en entornos con múltiples interlocutores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el paquete ocupa 199 MB en disco en FP16.
- GPU recomendadas: no disponible; la model card indica ejecución en CPU y GPU sin especificar modelos concretos.
- Cabe en GPU de consumo: no disponible de forma explícita, aunque el tamaño del paquete (199 MB) sugiere viabilidad en GPUs de consumo.
- Opciones de despliegue: runtime OpenASR (versión 0.2.5 o superior) con el paquete `nemotron-3-diarization:fp16`; también existe la conversión GGUF upstream `audio-cpp/Nemotron-3-Diarization-GGUF` para audio.cpp.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada; no disponible.

## Limitaciones y advertencias

- El modelo solo produce actividad de hablante; no transcribe audio. Requiere un modelo ASR separado.
- La identificación de voz (voice ID matching) requiere un speaker embedder adicional y suficiente habla limpia.
- Solo se publica un build FP16; no hay niveles de cuantización adicionales públicos.
- La conversión omite una cabeza auxiliar del modelo original, lo que puede afectar a funcionalidades no documentadas.
- Licencia OpenMDW-1.1: es necesario revisar los términos para uso comercial y redistribución, y retener la licencia y avisos de origen al redistribuir.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de idioma en la información disponible.
- El número de descargas y likes es 0, lo que indica un paquete recién publicado sin validación comunitaria.
- La fecha de creación (2026-12-19) y el tamaño del repo (0.2 GB) son los únicos metadatos de disponibilidad; no hay evidencia de pruebas en producción.

## Enlaces

- Hugging Face: https://huggingface.co/chameleon-ai/nemotron-3-diarization
- Modelo base GGUF: https://huggingface.co/audio-cpp/Nemotron-3-Diarization-GGUF
- Modelo upstream NVIDIA: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Repositorio OpenASR: https://github.com/QuintinShaw/openasr
- Web de OpenASR: https://openasr.org
