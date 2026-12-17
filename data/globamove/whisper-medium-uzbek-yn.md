# GlobaMove/whisper-medium-uzbek-yn

## Resumen

Whisper Medium · Uzbek es un checkpoint de reconocimiento automático del habla (ASR) para uzbeko, publicado por GlobaMove como réplica del checkpoint original de Yorkinjon (`Yorkinjon/whisper-medium-uzbek-yn`). El modelo se basa en la arquitectura Whisper Medium de OpenAI, un transformer encoder-decoder diseñado para transcripción de audio, con 763.857.920 parámetros y un repositorio de 3,1 GB en formato safetensors compatible con la librería `transformers`.

Su relevancia radica en que ofrece una solución de transcripción específica para uzbeko, un idioma con menos recursos que los principales idiomas europeos y asiáticos, y lo hace con un pipeline estándar de Hugging Face que se puede cargar en una línea de código. La model card indica que se conservan los pesos y archivos de procesador originales, sin evaluación ni declaración de licencia en el repositorio de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder para ASR) |
| Parametros totales | 763.857.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s típica de Whisper, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | uzbeko (`uz`) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Whisper de OpenAI en su variante Medium: un encoder de audio que procesa espectrogramas log-Mel y un decoder autorregresivo que genera tokens de texto, con atención encoder-decoder. El tamaño de pesos indicado (763.857.920 parámetros) coincide con el checkpoint Whisper Medium estándar.

La model card no proporciona información sobre los datos de entrenamiento, el número de tokens, la composición del dataset ni si se aplicaron técnicas de ajuste como fine-tuning supervisado, RLHF o DPO. Tampoco se documenta ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.). El autor indica únicamente que se preservan los pesos y archivos de procesador originales del checkpoint de Yorkinjon.

## Capacidades

- Transcripción de voz a texto en uzbeko a partir de audio.
- Pipeline `automatic-speech-recognition` compatible con `transformers`.
- Carga directa mediante `pipeline("automatic-speech-recognition", model="GlobaMove/whisper-medium-uzbek-yn")`.
- Etiqueta `endpoints_compatible`, lo que indica compatibilidad con endpoints de Hugging Face.
- No se documentan capacidades de traducción, diarización, tool calling, agentes ni modos de razonamiento extendido.
- Capacidades multilingües: limitadas al uzbeko según el campo `language: uz`; no se confirma soporte para otros idiomas.

## Casos de uso

- Transcripción de reuniones y entrevistas en uzbeko: el modelo convierte grabaciones de audio en texto plano mediante el pipeline estándar de `transformers`, adecuado para documentar conversaciones internas.
- Subtitulado de vídeo en uzbeko: se puede integrar en un pipeline que extraiga audio, ejecute el ASR y genere archivos de subtítulos, revisando manualmente nombres, fechas y números como advierte la model card.
- Atención al cliente con voz: transcripción de llamadas o mensajes de voz para alimentar sistemas de análisis de calidad o búsqueda sobre transcripciones.
- Archivado y búsqueda de contenido oral: indexación de grabaciones históricas o institucionales en uzbeko para permitir búsqueda por texto.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en contenidos en uzbeko.
- Análisis de datos de campo: transcripción de entrevistas o notas de voz recogidas en investigación cualitativa o encuestas en uzbeko.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por el tamaño del checkpoint (763,8 M de parámetros y 3,1 GB en safetensors) se sitúa en el rango de varios GB en precisión completa, aunque no hay cifras oficiales.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del checkpoint sugiere que podría ejecutarse en GPUs de consumo con suficiente VRAM, pero no hay datos oficiales.
- Opciones de despliegue: `transformers` (pipeline de ASR) y endpoints compatibles de Hugging Face; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparativas en la información proporcionada. Como referencia estructural, el modelo comparte arquitectura y tamaño con el checkpoint Whisper Medium original de OpenAI, pero no hay resultados publicados que permitan comparar rendimiento en uzbeko.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GlobaMove/whisper-medium-uzbek-yn | 763.857.920 | no disponible | no disponible | Hugging Face |
| Whisper Medium (OpenAI) | ~769 M | no disponible | no disponible en esta ficha | Hugging Face / OpenAI |
| Yorkinjon/whisper-medium-uzbek-yn | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- La model card advierte de revisar nombres, fechas y números contra la grabación antes de confiar en una transcripción.
- No hay declaración de licencia en el repositorio de origen ni en el actual; es necesario comprobar los términos aplicables antes de cualquier reutilización, especialmente comercial.
- No se han publicado evaluaciones (WER, CER u otras métricas) que permitan estimar la calidad real en uzbeko.
- El modelo está etiquetado únicamente para uzbeko; no se garantiza el rendimiento en otros idiomas.
- Riesgo de alucinación en pasajes de audio con ruido, silencios o habla solapada, comportamiento conocido en modelos Whisper.
- No se documentan sesgos específicos, pero al no haber evaluación publicada no se puede descartar sesgo lingüístico o de dominio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GlobaMove/whisper-medium-uzbek-yn
- Checkpoint original de Yorkinjon: https://huggingface.co/Yorkinjon/whisper-medium-uzbek-yn/tree/1966ed9693818b3ff6df1b728eb79367f1d69335
- Perfil del autor en Hugging Face: https://huggingface.co/GlobaMove
- Perfil de Yorkinjon en Hugging Face: https://huggingface.co/Yorkinjon
