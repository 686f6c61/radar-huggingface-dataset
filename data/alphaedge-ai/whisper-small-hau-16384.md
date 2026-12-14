# alphaedge-ai/whisper-small-hau-16384

## Resumen

`alphaedge-ai/whisper-small-hau-16384` es una versión podada (trimmed) de `openai/whisper-small`, optimizada para reconocimiento automático del habla (ASR) en hausa (`ha`). El autor, `alphaedge-ai`, aplica la técnica de trimming descrita por Loïck Bourdois y colaboradores, que reduce el vocabulario del tokenizador de 51.865 a 16.384 tokens eliminando los tokens poco relevantes para el idioma objetivo. El resultado es un modelo un 11,27 % más pequeño en número de parámetros (214.485.504 frente a 241.734.912) y con una huella de memoria notablemente menor, manteniendo la arquitectura y los pesos del Whisper original en todo lo demás.

La poda se realizó a partir de 200.000 textos del conjunto `lbourdois/fineweb-2-trimming`, que se usaron para identificar qué tokens del vocabulario son prescindibles para el hausa. El modelo conserva la licencia Apache 2.0 del original y se distribuye en formato safetensors compatible con la librería `transformers` y con los endpoints de Hugging Face.

Su relevancia radica en que permite desplegar ASR en hausa con menos VRAM y menor tamaño de repositorio (0,4 GB) sin reentrenar el modelo, algo útil en entornos con recursos limitados o para servir la tarea en regiones con infraestructura modesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer seq2seq para ASR) |
| Parametros totales | 214.485.504 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper; no se indica en la model card) |
| Tipos de cuantizacion | no disponible (se distribuye en safetensors; admite las cuantizaciones habituales de transformers, no especificadas) |
| Idiomas soportados | hausa (`ha`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda íntegramente la arquitectura de `openai/whisper-small`: un transformer encoder-decoder entrenado con supervisión débil a gran escala para transcripción y traducción de voz (Radford et al., 2022). No se ha reentrenado ni ajustado con datos nuevos; la única modificación es la reducción del vocabulario del tokenizador de 51.865 a 16.384 tokens (una reducción del 68,41 % en el vocabulario y del 11,27 % en parámetros totales).

El proceso de trimming consistió en muestrear 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para determinar qué tokens del vocabulario resultan prescindibles para el hausa, y eliminar los restantes. Al conservar los pesos del modelo original para los tokens retenidos, el comportamiento esperado es equivalente al de `whisper-small` en hausa, con menor consumo de memoria. No se documentan datos de RLHF, DPO ni innovaciones técnicas adicionales más allá del propio método de trimming.

## Capacidades

- Reconocimiento automático del habla (transcripción) en hausa.
- Traducción de voz a texto (la tarea `translate` de Whisper está soportada por la arquitectura, aunque la model card solo ejemplifica `transcribe`).
- Procesamiento de audio a 16 kHz (frecuencia de muestreo requerida por Whisper).
- Integración con el pipeline `automatic-speech-recognition` de `transformers`.
- Compatibilidad con los endpoints de Hugging Face (`endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, visión, audio más allá de ASR ni modo de razonamiento.

## Casos de uso

- Transcripción de reuniones y entrevistas en hausa: el modelo convierte audio de 16 kHz en texto con un pipeline de `transformers`, adecuado para generar actas o subtítulos en contextos donde el hausa es la lengua de trabajo.
- Subtitulado de contenido audiovisual en hausa: al ser un modelo de 214 M de parámetros y 0,4 GB de repositorio, puede ejecutarse en servidores modestos para generar subtítulos de vídeos o podcasts.
- Atención al cliente por voz en hausa: permite transcribir llamadas o mensajes de voz para alimentar sistemas de ticketing o análisis de calidad, con menor huella de memoria que el Whisper original.
- Investigación lingüística y corpus de hausa: útil para transcribir grabaciones de campo y construir corpus etiquetados, aprovechando que el vocabulario está adaptado al idioma.
- Despliegue en entornos con recursos limitados: al reducir parámetros y vocabulario, encaja en instancias con poca VRAM o incluso en CPU para transcripción por lotes.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en contenidos en hausa, con un coste de infraestructura reducido.
- Integración en pipelines de datos: transcripción masiva de audio para entrenar o evaluar otros modelos de lenguaje en hausa, usando el pipeline de `transformers` con `generate_kwargs={"language": "hau", "task": "transcribe"}`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 214 M de parámetros en fp32 el peso ronda los 0,86 GB, y en fp16/bf16 aproximadamente 0,43 GB, más el overhead de activaciones y del feature extractor.
- GPU recomendadas: no se especifican en la model card; por tamaño, cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente, y también GPU de datacenter como A100 o H100 sin problema.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 2 GB de VRAM en fp16, aunque el dato no está confirmado por el autor.
- Opciones de despliegue: pipeline `automatic-speech-recognition` de `transformers` (documentado); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que en general no son el camino habitual para Whisper.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/whisper-small-hau-16384` | 214.485.504 | no disponible (ventana de audio de 30 s de Whisper) | hausa (`ha`) | apache-2.0 | Hugging Face |
| `openai/whisper-small` | 241.734.912 | no disponible (ventana de audio de 30 s de Whisper) | multilingüe | apache-2.0 | Hugging Face |
| `openai/whisper-base` | no disponible en la informacion proporcionada | no disponible | multilingüe | apache-2.0 | Hugging Face |

El modelo trimmed ofrece un 11,27 % menos de parámetros y un vocabulario un 68,41 % menor que `whisper-small`, a cambio de perder cobertura multilingüe fuera del hausa. Frente a `whisper-base`, no se dispone de datos comparativos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está optimizado exclusivamente para hausa; el propio autor advierte de que puede no funcionar bien en otros idiomas porque se eliminaron tokens del vocabulario.
- Riesgo de alucinación propio de Whisper en segmentos de audio ambiguos o con ruido; no se documenta evaluación específica para esta versión podada.
- No hay benchmarks publicados que confirmen que el rendimiento en hausa sea idéntico al del modelo original, solo la expectativa del autor.
- La licencia Apache 2.0 permite uso comercial, pero debe respetarse la atribución correspondiente.
- El modelo tiene 22 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- No se documentan requisitos de hardware ni latencias, por lo que el despliegue en producción requiere pruebas propias.
- La fecha de creación (2026-05-29) y actualización (2026-12-14) son las registradas en el Hub; conviene verificar la vigencia de los enlaces y del dataset asociado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-small-hau-16384
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Imagen de estadísticas del modelo: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/whisper-small-16384.png
