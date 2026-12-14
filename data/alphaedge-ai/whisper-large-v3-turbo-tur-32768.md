# alphaedge-ai/whisper-large-v3-turbo-tur-32768

## Resumen

whisper-large-v3-turbo-tur-32768 es una variante "trimmed" del modelo de reconocimiento automático del habla openai/whisper-large-v3-turbo, publicada por alphaedge-ai. El modelo reduce el vocabulario original de 51.865 tokens a 32.768 tokens (una reducción del 36,82 %) mediante la técnica de trimming, lo que rebaja el número de parámetros de 808.878.080 a 784.432.640 (un 3,02 % menos) y reduce la huella de memoria del modelo.

La poda del vocabulario se realizó a partir de 200.000 textos del dataset lbourdois/fineweb-2-trimming, conservando los tokens más relevantes para el turco y eliminando los que no se usan habitualmente en ese idioma. El resultado es un modelo especializado en transcripción de turco con un repositorio de 1,6 GB en formato safetensors.

Es relevante porque permite desplegar un Whisper large-v3-turbo con menor consumo de memoria para un caso de uso monolingüe concreto (turco), manteniendo la arquitectura y el pipeline estándar de transformers. La contrapartida es que el rendimiento en otros idiomas puede degradarse al haberse eliminado tokens de su vocabulario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer para speech-to-text) |
| Parametros totales | 784.432.640 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estándar de transformers) |
| Idiomas soportados | turco (tr) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de openai/whisper-large-v3-turbo: un transformer encoder-decoder diseñado para reconocimiento automático del habla, con entrada de audio muestreada a 16 kHz y procesamiento en ventanas de 30 segundos. No se ha reentrenado la red: la única modificación respecto al modelo base es la reducción del vocabulario del tokenizer de 51.865 a 32.768 tokens, lo que elimina las filas correspondientes de la capa de embeddings y de la proyección de salida, reduciendo los parámetros totales en un 3,02 %.

La selección de tokens se hizo con la técnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming", minando 200.000 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens relevantes para el turco. No se dispone de información sobre datos de entrenamiento adicionales, RLHF/DPO ni innovaciones técnicas más allá de la propia poda de vocabulario.

## Capacidades

- Reconocimiento automático del habla (ASR) en turco, con la tarea de transcripción configurable mediante `generate_kwargs`.
- Transcripción de audio en ventanas de 30 segundos, con procesamiento de audio a 16 kHz.
- Compatible con el pipeline `automatic-speech-recognition` de transformers y con endpoints compatibles según los tags del Hub.
- Capacidad multilingüe limitada: el vocabulario podado está optimizado para turco, por lo que el rendimiento en otros idiomas puede degradarse.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripción de reuniones y llamadas en turco: el modelo puede convertir grabaciones de audio en texto mediante el pipeline de transformers, con la ventaja de un menor consumo de memoria respecto al Whisper large-v3-turbo completo.
- Subtitulado automático de vídeo en turco: integrable en pipelines de postproducción que necesiten generar subtítulos a partir de pistas de audio, usando la tarea `transcribe`.
- Atención al cliente con voz: transcripción de llamadas entrantes en turco para alimentar sistemas de análisis de calidad o búsqueda sobre conversaciones.
- Archivado y búsqueda de contenido audiovisual: indexación de audio en turco para permitir búsquedas textuales sobre grabaciones históricas.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en contenido en turco.
- Procesamiento por lotes en entornos con VRAM limitada: al reducir el tamaño del modelo, es adecuado para despliegues en GPU de gama media donde el modelo completo no cabría con el mismo margen de memoria.
- Integración en pipelines de CI/CD para pruebas de regresión de ASR en turco: el modelo sirve como referencia ligera para validar transcripciones en entornos de test.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repo ocupa 1,6 GB en safetensors, por lo que la inferencia en fp32 requeriría aproximadamente 3,1 GB de VRAM solo para pesos, y en fp16 aproximadamente 1,6 GB, más el overhead de activaciones.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU consumer: previsiblemente sí en GPU con al menos 4 GB de VRAM en fp16, aunque no se confirma en la información disponible.
- Opciones de despliegue: transformers (pipeline `automatic-speech-recognition`), endpoints compatibles según los tags del Hub; no se documentan otras opciones como vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| whisper-large-v3-turbo-tur-32768 | 784.432.640 | 32.768 | turco | apache-2.0 | no disponible |
| openai/whisper-large-v3-turbo | 808.878.080 | 51.865 | multilingüe | apache-2.0 | no disponible |
| whisper-large-v3 | no disponible | no disponible | multilingüe | apache-2.0 | no disponible |

El modelo trimmed reduce parámetros y vocabulario respecto al base, a costa de perder cobertura multilingüe. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El rendimiento en idiomas distintos del turco puede degradarse, ya que se eliminaron tokens del vocabulario no habituales en el idioma seleccionado.
- No se han publicado benchmarks que confirmen que el rendimiento en turco sea equivalente al del modelo base.
- Riesgo de alucinación en transcripciones de audio con ruido o acentos no representados en los datos de poda.
- La licencia apache-2.0 permite uso comercial, pero se recomienda verificar las obligaciones de atribución del modelo base y del dataset utilizado.
- El modelo está pensado para transcripción; no se documentan capacidades de traducción ni de otras tareas de Whisper.
- El tamaño del repositorio (1,6 GB) y el número de descargas (23) sugieren un modelo poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/whisper-large-v3-turbo-tur-32768
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
