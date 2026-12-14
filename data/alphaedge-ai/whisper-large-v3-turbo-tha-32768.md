# alphaedge-ai/whisper-large-v3-turbo-tha-32768

## Resumen

`whisper-large-v3-turbo-tha-32768` es una versión podada (*trimmed*) de `openai/whisper-large-v3-turbo`, publicada por `alphaedge-ai`, especializada en reconocimiento automático del habla en tailandés. La poda se ha realizado mediante reducción del vocabulario del tokenizador, pasando de 51.865 a 32.768 tokens (una reducción del 36,82 %), lo que deja el modelo en 784.432.640 parámetros frente a los 808.878.080 del original (un 3,02 % menos).

El objetivo es obtener un modelo de transcripción de voz para tailandés con una huella de memoria menor y sin cambios en la arquitectura base, de modo que pueda desplegarse en entornos con recursos más ajustados. Es relevante porque el tailandés es un idioma con recursos limitados en modelos ASR y porque la técnica de *trimming* permite adaptar modelos multilingües grandes a un único idioma sin reentrenar los pesos del encoder ni del decoder.

El modelo se distribuye en formato `safetensors` bajo licencia Apache 2.0, con un tamaño de repositorio de 1,6 GB, y está etiquetado para su uso con la librería `transformers` en la tarea `automatic-speech-recognition`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer seq2seq para ASR) |
| Parámetros totales | 784.432.640 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper; no especificada en la información) |
| Tipos de cuantización | no disponible (el repo publica pesos `safetensors` sin cuantizar; el tag `base_model:quantized` indica que el modelo es una versión reducida del base) |
| Idiomas soportados | tailandés (`th`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper: un encoder de audio y un decoder autorregresivo de tipo transformer, entrenados originalmente por OpenAI con supervisión débil a gran escala (paper arXiv:2212.04356). La variante `turbo` de `large-v3` reduce el número de capas del decoder respecto a `large-v3`, lo que acelera la inferencia a costa de una ligera pérdida de precisión.

Este modelo concreto no se ha reentrenado: es el resultado de aplicar la técnica de *trimming* descrita en el blog de Hugging Face, que consiste en eliminar del vocabulario los tokens poco frecuentes para el idioma objetivo y conservar los 32.768 más relevantes. Para seleccionar los tokens se han usado 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. El resultado es un modelo con el mismo encoder y decoder, pero con una matriz de embeddings y una capa de salida más pequeñas, lo que reduce el tamaño total en un 3,02 % y el vocabulario en un 36,82 %. No se indica en la información disponible si hubo ajuste fino posterior, RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla (ASR) en tailandés, con transcripción de audio a texto.
- Traducción de audio a texto si se configura la tarea `translate` en `generate_kwargs` (capacidad heredada de Whisper, aunque no se documenta explícitamente para este modelo).
- Procesamiento de audio a 16 kHz, tal como exige Whisper.
- Integración con el pipeline `automatic-speech-recognition` de `transformers`.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripción de reuniones y llamadas en tailandés: el modelo convierte audio de 16 kHz en texto plano mediante el pipeline de `transformers`, con un tamaño de 1,6 GB que facilita el despliegue en servidores modestos.
- Subtitulado automático de vídeo en tailandés: se puede integrar en un pipeline que extraiga el audio, lo remuestree a 16 kHz y genere subtítulos con el modelo, aprovechando que el vocabulario reducido acelera la decodificación.
- Atención al cliente por voz en tailandés: transcripción de grabaciones o streaming de llamadas para alimentar sistemas de análisis de sentimiento o búsqueda de texto, con menor consumo de memoria que el modelo original.
- Archivado y búsqueda de contenido audiovisual: indexación de podcasts o grabaciones en tailandés para permitir búsquedas por texto, usando el modelo como primer paso de un pipeline de ASR.
- Sistemas de accesibilidad: generación de transcripciones en tiempo real o diferido para personas con discapacidad auditiva en entornos de habla tailandesa.
- Evaluación de calidad de audio y datasets: uso del modelo para transcribir corpus de audio tailandés en tareas de investigación o validación de datos, con la ventaja de un footprint reducido.
- Despliegue en entornos con recursos limitados: al tener un 3,02 % menos de parámetros y un vocabulario un 36,82 % menor, es adecuado para contenedores o instancias con poca VRAM o RAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 784 M de parámetros en `safetensors` (aproximadamente 3,1 GB en fp32 o 1,6 GB en fp16/bf16), se estima que cabe en GPUs consumer de 4-8 GB en fp16, aunque no se confirma en la información.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: probablemente sí en GPUs con 4 GB o más en fp16, pero no se documenta.
- Opciones de despliegue: pipeline de `transformers` (documentado en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/whisper-large-v3-turbo-tha-32768` | 784.432.640 | 32.768 | tailandés | Apache 2.0 | Hugging Face |
| `openai/whisper-large-v3-turbo` | 808.878.080 | 51.865 | multilingüe | Apache 2.0 | Hugging Face |
| `openai/whisper-large-v3` | no disponible en la información | no disponible | multilingüe | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y a la variante `large-v3`, ya que no se han proporcionado datos de otros modelos ASR específicos para tailandés. La diferencia principal frente a `whisper-large-v3-turbo` es el vocabulario reducido y el menor tamaño, a cambio de perder cobertura de otros idiomas.

## Limitaciones y advertencias

- El modelo está optimizado únicamente para tailandés; según la model card, puede no funcionar bien en otros idiomas porque se eliminaron tokens poco usados en tailandés.
- Riesgo de alucinación inherente a Whisper en segmentos de audio con silencio o ruido, no cuantificado en la información disponible.
- No se han publicado benchmarks que confirmen que el rendimiento en tailandés sea equivalente al del modelo original.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base `openai/whisper-large-v3-turbo`.
- El modelo tiene muy pocas descargas (25) y 0 likes, lo que indica poca validación comunitaria.
- La fecha de creación (2026-06-01) y actualización (2026-12-14) son posteriores a la información de benchmarks disponible; no hay evidencia de evaluación independiente.
- No se documentan limitaciones de contexto más allá de la ventana de 30 s propia de Whisper.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-large-v3-turbo-tha-32768
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
