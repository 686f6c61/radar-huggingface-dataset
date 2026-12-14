# alphaedge-ai/whisper-small-bre-16384

## Resumen

`whisper-small-bre-16384` es una versión recortada (trimmed) de `openai/whisper-small`, desarrollada por alphaedge-ai y optimizada específicamente para el idioma bretón (código `br`). El modelo aplica la técnica de trimming de vocabulario, reduciendo el vocabulario original de Whisper de 51.865 tokens a 16.384, lo que elimina los tokens poco relevantes para el bretón y reduce el tamaño total del modelo en un 11,27% (de 241.734.912 a 214.485.504 parámetros).

El objetivo es ofrecer un modelo de reconocimiento automático del habla (ASR) más ligero y con menor huella de memoria para despliegues en bretón, manteniendo un rendimiento similar al modelo original. Es relevante para proyectos que necesitan ASR en una lengua minoritaria europea con recursos limitados de cómputo o memoria, ya que el recorte de vocabulario reduce el tamaño del repositorio a 0,4 GB y facilita su despliegue en entornos con restricciones.

La arquitectura subyacente es la de Whisper (encoder-decoder transformer con espectrograma log-Mel como entrada), con una ventana de contexto de audio estándar de Whisper (30 segundos por segmento). El modelo está publicado bajo licencia Apache 2.0 y es compatible con la librería `transformers` y con endpoints de Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer, ASR seq2seq) |
| Parámetros totales | 214.485.504 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio estándar de Whisper: 30 s por segmento) |
| Tipos de cuantización | No disponible (pesos en safetensors; compatible con cuantización estándar de transformers) |
| Idiomas soportados | Bretón (`br`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-small`, un transformer encoder-decoder entrenado por OpenAI para reconocimiento automático del habla mediante supervisión débil a gran escala (paper arXiv:2212.04356). Sobre esa base, alphaedge-ai aplicó la técnica de trimming de vocabulario descrita en el blog de Hugging Face "Introduction to Trimming": se minaron 54.409 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes para el bretón y se eliminaron del vocabulario los tokens poco usados en ese idioma.

El resultado es un vocabulario de 16.384 tokens (frente a 51.865 del original, una reducción del 68,41%) y un modelo un 11,27% más pequeño. No se indica en la información disponible si hubo un reentrenamiento adicional tras el recorte o si los pesos se ajustaron únicamente por recorte de la matriz de embeddings y de la capa de salida. Tampoco se detallan datos sobre RLHF, DPO ni innovaciones técnicas adicionales más allá del propio trimming.

## Capacidades

- Reconocimiento automático del habla (transcripción) en bretón.
- Traducción de audio a texto dentro del pipeline estándar de Whisper (tarea `transcribe`; la tarea `translate` no está confirmada para este modelo recortado).
- Integración con la pipeline `automatic-speech-recognition` de `transformers` mediante `AutoModelForSpeechSeq2Seq` y `AutoProcessor`.
- Entrada de audio a 16 kHz (frecuencia de muestreo requerida por Whisper).
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento; es un modelo exclusivamente ASR.

## Casos de uso

- Transcripción de audio en bretón para medios locales o archivos sonoros: el modelo convierte grabaciones a 16 kHz en texto con un pipeline estándar de `transformers`, usando `generate_kwargs={"language": "breton", "task": "transcribe"}`.
- Subtitulado automático de contenido audiovisual en bretón: al ser un modelo de 214 M de parámetros y 0,4 GB de repositorio, puede ejecutarse en servidores modestos para generar subtítulos de vídeos o programas de televisión en esta lengua.
- Digitalización de patrimonio oral (entrevistas, grabaciones históricas): el recorte de vocabulario reduce el coste de memoria, lo que facilita procesar lotes grandes de audio en infraestructura limitada.
- Asistentes de voz para lenguas minoritarias: el modelo sirve como componente ASR en aplicaciones de dictado o interfaces habladas en bretón, donde el tamaño reducido permite despliegue en edge o en contenedores pequeños.
- Investigación en lingüística computacional del bretón: permite transcribir corpus orales para estudios fonéticos o léxicos con un modelo ajustado al vocabulario de la lengua.
- Integración en pipelines de accesibilidad: generación de transcripciones para personas con discapacidad auditiva en contenidos en bretón, con menor huella de memoria que el Whisper-small original.
- Evaluación comparativa de técnicas de trimming: sirve como caso de estudio reproducible para medir el impacto del recorte de vocabulario en ASR de lenguas de bajos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica que el modelo "debería rendir de forma similar al original" con 16.384 tokens, sin cifras de WER ni comparativas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 214 M de parámetros en fp32 se sitúa en torno a 0,9 GB de pesos, y en fp16/bf16 alrededor de 0,45 GB, más el overhead de activaciones y del feature extractor.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente (por ejemplo, RTX 3060, RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer con 2 GB o más de VRAM; también es viable en CPU.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), endpoints de Hugging Face; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (Whisper no es un modelo de texto estándar para esos motores).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| `alphaedge-ai/whisper-small-bre-16384` | 214.485.504 | 16.384 | Bretón | Apache 2.0 | Versión trimmed de Whisper-small |
| `openai/whisper-small` | 241.734.912 | 51.865 | Multilingüe | Apache 2.0 | Modelo base original |
| `openai/whisper-tiny` | No disponible en la información | No disponible | Multilingüe | Apache 2.0 | Alternativa más pequeña de la familia Whisper |

No se dispone de datos de benchmarks que permitan comparar el rendimiento (WER) de este modelo frente a `openai/whisper-small` o `openai/whisper-tiny` en bretón.

## Limitaciones y advertencias

- El modelo está optimizado exclusivamente para bretón; la model card advierte de que puede no funcionar bien en otros idiomas porque se eliminaron tokens no usados en la lengua seleccionada.
- El recorte de vocabulario puede degradar el rendimiento en dominios con vocabulario especializado (nombres propios, términos técnicos) si esos tokens fueron eliminados.
- Riesgo de alucinación en transcripciones: como todos los modelos Whisper, puede generar texto plausible en segmentos de audio ambiguos o con ruido.
- No se han publicado métricas de evaluación (WER) que confirmen el rendimiento real tras el trimming.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar el cumplimiento de las condiciones de atribución del modelo base de OpenAI.
- No se documentan sesgos específicos; al estar ajustado a una única lengua, los sesgos serán los heredados de Whisper-small y del corpus de minería (`lbourdois/fineweb-2-trimming`).
- El modelo tiene muy pocas descargas (27) y 0 likes en el momento de la consulta, lo que sugiere poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-small-bre-16384
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
