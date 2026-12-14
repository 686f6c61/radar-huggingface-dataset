# alphaedge-ai/whisper-small-cym-32768

## Resumen

`whisper-small-cym-32768` es una variante podada (trimmed) de `openai/whisper-small`, publicada por el usuario `alphaedge-ai`, especializada en reconocimiento automático del habla (ASR) en galés (código ISO `cy`). El modelo reduce el vocabulario del tokenizador original de 51.865 a 32.768 tokens, lo que se traduce en una reducción del 36,82 % en el tamaño del vocabulario y del 6,07 % en el número total de parámetros (de 241.734.912 a 227.068.416).

La poda se realizó mediante la técnica de trimming documentada por Hugging Face, usando 200.000 textos del conjunto de datos `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes para el galés y eliminar el resto. Al conservar la arquitectura y los pesos del modelo base, la variante mantiene un comportamiento esperado similar al original en galés, con una huella de memoria menor, lo que facilita su despliegue en entornos con recursos limitados.

Es relevante para desarrolladores que necesitan un modelo ASR ligero y de código abierto para galés, con licencia Apache 2.0 y compatible con el ecosistema `transformers`, sin necesidad de recurrir al modelo multilingual completo de 241 millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer para secuencia a secuencia) |
| Parametros totales | 227.068.416 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s en Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no especificada en la model card) |
| Idiomas soportados | galés (`cy`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper de `openai/whisper-small`: un transformer encoder-decoder entrenado para tareas de reconocimiento y traducción de voz, con entrada de audio muestreada a 16 kHz y ventanas de 30 segundos. El modelo base fue entrenado por OpenAI con supervisión débil a gran escala (paper arXiv:2212.04356).

La modificación respecto al original consiste exclusivamente en la reducción del vocabulario del tokenizador a 32.768 tokens mediante trimming, guiado por 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. No se documenta reentrenamiento adicional, ajuste fino ni cambios en los datos de entrenamiento originales. El repositorio ocupa 0,5 GB.

## Capacidades

- Reconocimiento automático del habla en galés a partir de audio de 16 kHz.
- Transcripción de audio en ventanas de hasta 30 segundos por pasada.
- Compatible con el pipeline `automatic-speech-recognition` de `transformers`.
- Soporte de `generate_kwargs` para fijar idioma (`welsh`) y tarea (`transcribe`).
- No se documentan capacidades de traducción, tool calling, agentes ni multimodalidad adicional.

## Casos de uso

- Transcripción de audio en galés para medios locales: el modelo puede convertir grabaciones de radio o televisión en gales en texto plano mediante el pipeline de `transformers`, con un coste de memoria inferior al modelo multilingual completo.
- Subtitulado automático de vídeo en galés: integrado en un pipeline de procesado de audio a 16 kHz, permite generar subtítulos para contenido educativo o institucional en galés.
- Archivado y búsqueda de grabaciones: transcripción de archivos históricos en galés para indexación y búsqueda textual posterior.
- Asistentes de voz para aplicaciones en galés: el modelo sirve como componente ASR en sistemas de dictado o comandos de voz con recursos de hardware limitados.
- Investigación lingüística: generación de transcripciones para corpus de galés con un modelo de menor huella que el original.
- Despliegue en entornos con GPU consumer: al reducir parámetros y vocabulario, es adecuado para inferencia en GPUs de gama media o en CPU con `transformers`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 227 millones de parámetros en `safetensors` (aproximadamente 0,5 GB de repositorio), la inferencia en precisión completa requiere del orden de 1 GB de VRAM, aunque no se documenta una cifra oficial.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: sí, por tamaño de parámetros (227 M), aunque no se especifican modelos concretos.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/whisper-small-cym-32768` | 227.068.416 | no disponible (ventana de 30 s) | galés | Apache 2.0 | Hugging Face |
| `openai/whisper-small` | 241.734.912 | no disponible (ventana de 30 s) | multilingüe | Apache 2.0 | Hugging Face |
| `openai/whisper-base` | no disponible en la informacion | no disponible | multilingüe | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El modelo está optimizado para galés; el rendimiento en otros idiomas puede degradarse porque se eliminaron tokens poco frecuentes en el idioma seleccionado.
- Riesgo de alucinación en transcripciones de audio con ruido o silencios, inherente a la familia Whisper.
- La ventana de audio está limitada a 30 segundos por pasada; audios más largos requieren segmentación.
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de los términos.
- No se documentan sesgos específicos ni evaluaciones de robustez para esta variante podada.
- No se han publicado benchmarks que confirmen el rendimiento tras el trimming.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-small-cym-32768
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
