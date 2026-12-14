# alphaedge-ai/whisper-large-v3-turbo-hin-16384

## Resumen

`whisper-large-v3-turbo-hin-16384` es una versión "trimmed" (podada) de `openai/whisper-large-v3-turbo` publicada por alphaedge-ai, optimizada específicamente para hindi. La poda consiste en reducir el vocabulario del tokenizador de 51.865 a 16.384 tokens (una reducción del 68,41%), lo que elimina los tokens poco frecuentes en hindi y reduce el número de parámetros del modelo de 808.878.080 a 763.461.120 (un 5,61% menos).

El modelo mantiene la arquitectura encoder-decoder de Whisper (transformer con encoder de audio y decoder autoregresivo) y está pensado para transcripción de voz en hindi con una huella de memoria menor que el modelo original. Es relevante porque permite desplegar un modelo de reconocimiento automático del habla (ASR) de calidad cercana a Whisper large-v3-turbo en entornos con restricciones de memoria, a costa de perder cobertura multilingüe.

La selección del vocabulario se realizó mediante minería sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. El modelo se distribuye en formato safetensors con licencia Apache 2.0 y es compatible con la librería transformers y con endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 763.461.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s en Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; sin variantes GGUF publicadas) |
| Idiomas soportados | hindi (hi) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-large-v3-turbo`, un transformer encoder-decoder diseñado para ASR: el encoder procesa espectrogramas de audio (ventanas de 30 segundos a 16 kHz) y el decoder genera la transcripción de forma autoregresiva. Whisper fue entrenado con supervisión débil a gran escala (paper arXiv:2212.04356).

La única modificación respecto al modelo base es la poda del vocabulario: se eliminaron los tokens no frecuentes en hindi, reduciendo el tamaño del embedding y de la capa de salida del decoder. El vocabulario final es de 16.384 tokens. No se ha realizado un reentrenamiento completo del modelo tras la poda; la model card indica que el rendimiento debería ser similar al original en hindi, pero puede degradarse en otros idiomas. No se dispone de información sobre el proceso de minería más allá de los 200.000 textos utilizados del dataset `lbourdois/fineweb-2-trimming`.

## Capacidades

- Reconocimiento automático del habla (ASR) en hindi, con salida de texto.
- Transcripción de audio de hasta 30 segundos por ventana, con la posibilidad de encadenar ventanas para audios más largos mediante el pipeline de transformers.
- Tarea de transcripción (`task: transcribe`); no se documenta soporte explícito de traducción en la model card.
- Compatible con el pipeline `automatic-speech-recognition` de transformers.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR estándar de Whisper.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripción de reuniones y llamadas en hindi: el modelo puede procesar audio de 16 kHz y generar transcripciones con una huella de memoria menor que Whisper large-v3-turbo, adecuado para despliegues en servidores con VRAM limitada.
- Subtitulado automático de vídeo en hindi: integrable en pipelines de postproducción para generar subtítulos a partir de pistas de audio, aprovechando la compatibilidad con transformers.
- Atención al cliente en hindi: transcripción de grabaciones de call centers para análisis de calidad y generación de informes, con menor coste de memoria que el modelo original.
- Indexación y búsqueda de contenido en audio: conversión de archivos de audio en hindi a texto para alimentar motores de búsqueda o sistemas RAG.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en contenido en hindi, desplegable en hardware modesto.
- Investigación en ASR para hindi: punto de partida para experimentos de ajuste fino o evaluación de técnicas de poda de vocabulario, dado que el modelo es una versión reducida del base.
- Procesamiento por lotes en CPU/GPU de bajo perfil: al reducir parámetros y vocabulario, es viable para transcripciones offline en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 763 millones de parámetros en safetensors (1,5 GB de repo), la inferencia en fp16 requiere aproximadamente 1,5-2 GB de VRAM, más overhead de activaciones.
- GPU recomendadas: no disponible; por tamaño, cabe en GPUs consumer como RTX 3060, RTX 4070 o superiores, así como en A100/H100 para despliegues de mayor escala.
- Cabe en consumer GPU: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM en fp16.
- Opciones de despliegue: transformers (pipeline `automatic-speech-recognition`), endpoints compatibles según los tags del Hub; no se documentan variantes GGUF para llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-large-v3-turbo-hin-16384 | 763.461.120 | 30 s por ventana | hindi | apache-2.0 | Hugging Face |
| openai/whisper-large-v3-turbo | 808.878.080 | 30 s por ventana | multilingüe | apache-2.0 (según modelo base) | Hugging Face |
| openai/whisper-large-v3 | no disponible en la informacion | 30 s por ventana | multilingüe | apache-2.0 (según modelo base) | Hugging Face |

La ventaja del modelo podado es un 5,61% menos de parámetros y un vocabulario un 68,41% menor, lo que reduce memoria; la desventaja es la pérdida de cobertura multilingüe y la ausencia de benchmarks publicados que confirmen la paridad de rendimiento en hindi.

## Limitaciones y advertencias

- El modelo está optimizado solo para hindi; el rendimiento en otros idiomas puede degradarse significativamente porque se eliminaron tokens no frecuentes en hindi.
- No se han publicado benchmarks que validen el rendimiento frente al modelo original; la model card solo afirma que "debería" ser similar.
- Riesgo de alucinación inherente a Whisper en segmentos de audio ambiguos o con ruido.
- La ventana de audio de Whisper es de 30 segundos; audios más largos requieren segmentación y pueden acumular errores.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución correspondientes.
- El modelo es una poda del base sin reentrenamiento completo; puede presentar degradaciones en dominios específicos no representados en los 200.000 textos de minería.
- No se documentan cuantizaciones GGUF ni soporte en llama.cpp/Ollama, lo que limita opciones de despliegue en CPU.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/whisper-large-v3-turbo-hin-16384
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
