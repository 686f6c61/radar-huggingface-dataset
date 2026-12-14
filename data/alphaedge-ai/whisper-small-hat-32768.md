# alphaedge-ai/whisper-small-hat-32768

## Resumen

`whisper-small-hat-32768` es una versión recortada (trimming) de `openai/whisper-small` especializada en criollo haitiano (código de idioma `ht`), publicada por el usuario `alphaedge-ai`. El modelo reduce el vocabulario del Whisper original de 51.865 a 32.768 tokens, lo que elimina un 36,82 % de las entradas del vocabulario y reduce el número de parámetros de 241.734.912 a 227.068.416 (un 6,07 % menos). El resultado es un checkpoint de 0,5 GB de tamaño en el Hub, con una huella de memoria menor que el original.

La técnica de trimming consiste en identificar, mediante minería sobre un corpus de texto del idioma objetivo, qué tokens del vocabulario son realmente relevantes y eliminar el resto. En este caso se usaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para determinar el subconjunto de tokens que se conserva. El modelo mantiene la arquitectura encoder-decoder transformer de Whisper-small y la licencia Apache 2.0 del original.

Es relevante porque muestra una vía práctica de especialización de modelos ASR multilingües hacia un idioma concreto sin reentrenar: se reduce el tamaño del vocabulario y, con ello, la memoria necesaria, a cambio de perder cobertura en idiomas distintos del objetivo. El modelo está etiquetado como `endpoints_compatible` y `region:eu`, y su pipeline es `automatic-speech-recognition`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 227.068.416 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el tag indica `base_model:quantized` pero no se detallan esquemas) |
| Idiomas soportados | criollo haitiano (`ht`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-small`, un transformer encoder-decoder con atención estándar y una ventana de audio de 30 segundos a 16 kHz. No se ha reentrenado la red: la modificación consiste en recortar el vocabulario del tokenizador y de la matriz de embeddings/salida, eliminando los tokens que no aparecen en el corpus de minería del idioma objetivo. El vocabulario final tiene 32.768 tokens frente a los 51.865 del original.

La minería se realizó sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. No se dispone de información sobre el número total de tokens de audio usados, la composición del dataset de entrenamiento original de Whisper, ni si hubo etapas de ajuste fino o RLHF específicas para este checkpoint. La innovación técnica destacable es precisamente el método de trimming documentado en el blog de Hugging Face, que permite reducir el tamaño del modelo y su huella de memoria manteniendo un comportamiento cercano al original en el idioma seleccionado.

## Capacidades

- Reconocimiento automático de voz (ASR) en criollo haitiano, con transcripción de audio a 16 kHz.
- Traducción de audio a texto si se invoca la tarea `translate` de Whisper (la model card solo muestra el ejemplo de `transcribe`).
- Soporte de pipeline `automatic-speech-recognition` de `transformers` con `AutoProcessor` y `AutoModelForSpeechSeq2Seq`.
- Compatible con endpoints de inferencia (`endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, visión, audio más allá del ASR ni modo de razonamiento extendido.
- El modelo está especializado en un único idioma (`ht`); no se garantiza su funcionamiento en otros idiomas.

## Casos de uso

- Transcripción de reuniones y llamadas en criollo haitiano: el modelo puede procesar audio de 16 kHz y devolver texto en `ht` mediante el pipeline de `transformers`, con una huella de memoria menor que la de Whisper-small completo.
- Subtitulado de vídeo en criollo haitiano: al ser un modelo de 227 M de parámetros y 0,5 GB en disco, es viable ejecutarlo en servidores modestos o incluso en portátiles para generar subtítulos de contenido en `ht`.
- Atención al cliente en criollo haitiano: integrado en un pipeline de ASR previo a un sistema de respuesta, permite transcribir consultas de usuarios en `ht` con un coste de memoria reducido.
- Archivado y búsqueda de audio histórico: transcripción de grabaciones en criollo haitiano para indexación y búsqueda textual posterior.
- Investigación lingüística y sociolingüística: generación de transcripciones de corpus orales en `ht` para análisis de vocabulario y variación.
- Evaluación comparativa de técnicas de trimming: el checkpoint sirve como referencia para medir el impacto de reducir el vocabulario de Whisper en un idioma de bajos recursos.
- Despliegue en entornos con recursos limitados: al ser un 6,07 % más pequeño que Whisper-small, encaja mejor en dispositivos con poca VRAM o en contenedores con límites de memoria estrictos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta estadísticas de tamaño (vocabulario y parámetros) y no incluye métricas de WER, MMLU ni de otro tipo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 227 M de parámetros en fp32 serían aproximadamente 0,9 GB de pesos, y en fp16 alrededor de 0,45 GB, a lo que hay que sumar activaciones y buffers de audio.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer con al menos 2 GB de VRAM debería poder ejecutarlo en fp16.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas como RTX 3060, RTX 4060 o superiores, aunque no hay datos oficiales de latencia.
- Opciones de despliegue: pipeline de `transformers` (documentado en la model card), endpoints de inferencia de Hugging Face (`endpoints_compatible`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/whisper-small-hat-32768` | 227.068.416 | 32.768 | ht | apache-2.0 | Hugging Face |
| `openai/whisper-small` | 241.734.912 | 51.865 | multilingüe | apache-2.0 | Hugging Face |
| `openai/whisper-base` | no disponible en la información | no disponible | multilingüe | apache-2.0 | Hugging Face |

La comparativa se limita a los datos disponibles: el modelo recortado es un 6,07 % más pequeño en parámetros que Whisper-small y reduce el vocabulario un 36,82 %, a cambio de perder cobertura multilingüe. No se dispone de datos de rendimiento (WER) para comparar la calidad de transcripción frente al original.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en criollo haitiano (`ht`); los tokens eliminados del vocabulario pueden degradar el rendimiento en otros idiomas.
- No se han publicado métricas de calidad (WER) que confirmen que el rendimiento sea equivalente al de Whisper-small en `ht`.
- Riesgo de alucinación propio de los modelos Whisper en segmentos de audio con ruido o silencio.
- La model card no detalla sesgos conocidos ni la composición del corpus de minería más allá de los 200.000 textos de `lbourdois/fineweb-2-trimming`.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base `openai/whisper-small` y del dataset utilizado.
- El tag `base_model:quantized` sugiere una relación de cuantización con el modelo base, pero no se especifica el esquema de cuantización ni sus implicaciones de precisión.
- El número de descargas (29) y de likes (0) es muy bajo, por lo que no hay evidencia comunitaria de uso en producción.
- No se documentan opciones de despliegue fuera de `transformers` ni requisitos de hardware verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-small-hat-32768
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
