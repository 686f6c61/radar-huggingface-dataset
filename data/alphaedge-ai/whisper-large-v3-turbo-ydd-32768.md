# alphaedge-ai/whisper-large-v3-turbo-ydd-32768

## Resumen

`whisper-large-v3-turbo-ydd-32768` es una variante podada (trimmed) del modelo de reconocimiento automático del habla `openai/whisper-large-v3-turbo`, publicada por el usuario `alphaedge-ai` y optimizada específicamente para el idioma yiddish (código `ydd`). La poda se ha realizado mediante la técnica de trimming descrita en el blog de Hugging Face, que reduce el vocabulario del tokenizer y, con ello, la matriz de embeddings y la cabeza de salida, eliminando los tokens poco relevantes para el idioma objetivo.

El resultado es un modelo un 3,02 % más pequeño que el original (784.432.640 parámetros frente a 808.878.080) y con un vocabulario de 32.768 tokens en lugar de 51.865, lo que supone una reducción del 36,82 % en el tamaño del vocabulario. El modelo conserva la arquitectura encoder-decoder de Whisper y la licencia Apache 2.0 del original, y está pensado para reducir la huella de memoria en inferencia sin degradar apreciablemente el rendimiento en yiddish.

Es relevante porque muestra una vía práctica de especialización de modelos ASR multilingües grandes hacia idiomas de bajos recursos: en lugar de reentrenar, se recorta el vocabulario usando un corpus de minería específico (125.061 textos del dataset `lbourdois/fineweb-2-trimming`), obteniendo un checkpoint más ligero y desplegable en entornos con menos VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder para speech-to-text) |
| Parametros totales | 784.432.640 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/ONNX no publicadas por el autor) |
| Idiomas soportados | yiddish (`ydd`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-large-v3-turbo`, un transformer encoder-decoder entrenado por OpenAI para reconocimiento automático del habla con supervisión débil a gran escala (paper arXiv:2212.04356). La variante *turbo* de Whisper large-v3 reduce el número de capas del decoder respecto a large-v3, lo que acelera la inferencia a costa de una ligera pérdida de precisión en algunas lenguas.

Sobre ese checkpoint base, `alphaedge-ai` aplica la técnica de **trimming**: se mina un conjunto de 125.061 textos del dataset `lbourdois/fineweb-2-trimming` para determinar qué tokens del vocabulario son relevantes para el yiddish, y se eliminan los demás. Esto reduce el vocabulario de 51.865 a 32.768 tokens (36,82 % menos) y los parámetros totales en un 3,02 %. No se ha realizado un reentrenamiento completo del modelo; el ajuste se limita a la poda del vocabulario y a la reindexación de las matrices de embeddings y de la proyección de salida. No se dispone de información sobre datos de entrenamiento adicionales, RLHF/DPO ni innovaciones de decodificación específicas más allá de las propias de Whisper.

## Capacidades

- Reconocimiento automático del habla (ASR) en yiddish, con transcripción de audio a texto.
- Traducción de audio a texto (task `translate`) heredada del pipeline de Whisper, aunque el modelo está optimizado para transcripción en yiddish.
- Procesamiento de audio a 16 kHz, ventana de 30 segundos por segmento (característica estándar de Whisper).
- Integración con la pipeline `automatic-speech-recognition` de `transformers` mediante `AutoProcessor` y `AutoModelForSpeechSeq2Seq`.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- No soporta tool calling, agentes, visión ni audio más allá de ASR estándar.
- Capacidad multilingüe muy limitada: al haberse eliminado tokens no usados en yiddish, el rendimiento en otros idiomas puede degradarse notablemente.

## Casos de uso

- **Transcripción de archivos de audio en yiddish**: el modelo convierte grabaciones (entrevistas, clases, podcasts) a texto en yiddish usando la pipeline de `transformers` con `language="yiddish"` y `task="transcribe"`. Es adecuado porque el vocabulario podado está especializado en yiddish y reduce el consumo de memoria frente al Whisper large-v3-turbo completo.
- **Subtitulado automático de vídeo en yiddish**: se puede integrar en un pipeline de generación de subtítulos que segmenta el audio en ventanas de 30 s y llama al modelo por lotes. La reducción de parámetros (3,02 %) y de vocabulario (36,82 %) permite desplegarlo en GPUs de gama media.
- **Archivo y digitalización de patrimonio oral**: instituciones que conservan grabaciones históricas en yiddish pueden transcribirlas a texto para indexación y búsqueda. El modelo es ligero (repo de 1,6 GB) y de licencia Apache 2.0, lo que facilita su uso en proyectos de archivo sin restricciones comerciales.
- **Investigación lingüística y sociolingüística**: extracción de corpus transcritos de yiddish para estudios de variación dialectal o análisis de discurso, aprovechando la ventana de 30 s y la salida de texto plano.
- **Asistentes de voz para comunidades yiddish-parlantes**: integración en aplicaciones de dictado o atención al cliente en yiddish, siempre que el resto del pipeline (LLM, TTS) soporte el idioma. El modelo actúa solo como componente ASR.
- **Evaluación comparativa de técnicas de trimming**: como checkpoint de referencia para medir el impacto de la poda de vocabulario en ASR de bajos recursos, comparándolo con el Whisper large-v3-turbo original en el mismo conjunto de evaluación en yiddish.
- **Despliegue en entornos con VRAM limitada**: al ser un 3 % más pequeño y con vocabulario reducido, es una opción para servidores con GPUs consumer (por ejemplo, RTX 3090/4090) donde el large-v3-turbo completo podría no caber con margen suficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de WER (word error rate) ni comparativas cuantitativas frente al modelo original en yiddish.

## Requisitos de hardware

- **VRAM estimada para inferencia**: el repo pesa 1,6 GB en safetensors (fp32/fp16 según el checkpoint). En fp16 se estima un consumo de VRAM de aproximadamente 2-3 GB incluyendo activaciones y buffers de audio; en fp32, alrededor de 4-5 GB. No se han publicado cifras oficiales.
- **GPU recomendadas**: cualquier GPU con al menos 4 GB de VRAM para fp16 (RTX 3060, RTX 4060, T4, L4). Para mayor throughput, A10G, L40S, A100 o H100.
- **Cabe en consumer GPU**: sí, en GPUs consumer con 4 GB o más de VRAM en fp16 (RTX 3060 12 GB, RTX 4070, RTX 4090, etc.).
- **Opciones de despliegue**: `transformers` (pipeline `automatic-speech-recognition`), endpoints de Hugging Face (tag `endpoints_compatible`), y potencialmente `faster-whisper` o `whisper.cpp` si se generan conversiones (no publicadas por el autor). No se ha confirmado soporte en vLLM ni TGI para este checkpoint.
- **Latencia y throughput estimados**: no disponibles. Al ser un modelo turbo con decoder reducido, se espera una latencia menor que Whisper large-v3, pero no hay mediciones publicadas para esta variante podada.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Contexto audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/whisper-large-v3-turbo-ydd-32768` | 784.432.640 | 32.768 | 30 s | apache-2.0 | Hugging Face (4 descargas) |
| `openai/whisper-large-v3-turbo` | 808.878.080 | 51.865 | 30 s | apache-2.0 | Hugging Face (modelo base) |
| `openai/whisper-large-v3` | ~1.550 M | 51.865 | 30 s | apache-2.0 | Hugging Face |
| `openai/whisper-large-v2` | ~1.550 M | 51.865 | 30 s | apache-2.0 | Hugging Face |

La comparativa se limita a la familia Whisper porque no se dispone de información sobre otros modelos ASR especializados en yiddish en la búsqueda realizada. Frente al large-v3-turbo original, este checkpoint reduce parámetros un 3,02 % y vocabulario un 36,82 %, a costa de perder cobertura multilingüe. Frente a large-v3 y large-v2, es sustancialmente más pequeño (aproximadamente la mitad de parámetros) gracias a la variante turbo.

## Limitaciones y advertencias

- **Rendimiento degradado en otros idiomas**: al eliminar tokens no usados en yiddish, el modelo puede fallar o producir transcripciones deficientes en cualquier idioma distinto del yiddish. No debe usarse como ASR multilingüe general.
- **Sesgos y alucinaciones**: Whisper es conocido por generar alucinaciones en segmentos de silencio oaudio ruidoso; esta variante hereda ese comportamiento y no se ha evaluado específicamente en yiddish.
- **Sin benchmarks publicados**: no hay métricas de WER ni comparativas cuantitativas con el original, por lo que el impacto real de la poda en precisión es desconocido.
- **Idioma de bajos recursos**: el yiddish tiene menos datos de entrenamiento que idiomas mayoritarios, lo que puede traducirse en mayor tasa de error y menor robustez ante acentos o ruido.
- **Licencia Apache 2.0**: permite uso comercial y modificación, pero exige mantener el aviso de licencia y la atribución correspondiente.
- **Modelo con muy poca tracción**: 4 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de validación en producción.
- **Dependencia de la técnica de trimming**: el proceso de minería de tokens usa un corpus concreto (`lbourdois/fineweb-2-trimming`); si el dominio de audio real difiere del corpus, podrían faltar tokens relevantes.
- **Formato de despliegue limitado**: solo se publican pesos en safetensors para `transformers`; no hay conversiones oficiales a GGUF, ONNX ni CTranslate2, lo que puede complicar el despliegue en entornos que no usen `transformers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-large-v3-turbo-ydd-32768
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Blog de introducción a trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
