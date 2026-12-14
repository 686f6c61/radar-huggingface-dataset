# alphaedge-ai/whisper-tiny-bos-32768

## Resumen

whisper-tiny-bos-32768 es una variante podada (trimmed) de openai/whisper-tiny, el modelo de reconocimiento automatico del habla (ASR) publicado por OpenAI en 2022. Lo desarrolla el usuario alphaedge-ai y su proposito es especializar el modelo original para el idioma bosnio (codigo ISO `bs`) reduciendo el vocabulario del tokenizer de 51.865 a 32.768 tokens, lo que elimina los tokens poco frecuentes en bosnio y disminuye el numero de parametros del modelo.

La poda se realiza con la tecnica de trimming documentada por Hugging Face, que recorta la matriz de embeddings y la capa de proyeccion de salida del decoder. El resultado es un modelo un 19,42% mas pequeno (30.427.392 parametros frente a 37.760.640 del original) y con una huella de memoria menor, manteniendo la arquitectura transformer encoder-decoder de Whisper y el mismo pipeline de inferencia.

Es relevante para quienes despliegan ASR en bosnio en entornos con recursos limitados: al reducir el peso del vocabulario, el modelo ocupa menos VRAM y puede ejecutarse en hardware mas modesto, a costa de perder capacidad multilingue. El repositorio ocupa 0,1 GB y se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 30.427.392 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible en la model card; compatible con cuantizacion estandar de transformers |
| Idiomas soportados | bosnio (`bs`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura original de Whisper-tiny: un encoder transformer que procesa espectrogramas mel de audio y un decoder autorregresivo que genera tokens de transcripcion, con conexiones de atencion cruzada entre ambos. Whisper fue entrenado por OpenAI con supervision debil a gran escala sobre cientos de miles de horas de audio etiquetado de forma automatica, segun el paper Robust Speech Recognition via Large-Scale Weak Supervision (arXiv:2212.04356).

La innovacion de esta variante es exclusivamente la poda del vocabulario. Se emplearon 200.000 textos en bosnio del dataset lbourdois/fineweb-2-trimming para determinar que tokens del vocabulario original eran relevantes y cuales podian eliminarse. Tras el recorte, la matriz de embeddings y la capa de proyeccion de salida se reducen, lo que explica la bajada de parametros del 19,42% y del vocabulario del 36,82%. No se documenta un reentrenamiento posterior ni ajuste fino adicional; el modelo base es openai/whisper-tiny.

## Capacidades

- Transcripcion de voz a texto en bosnio con la API de `automatic-speech-recognition` de transformers.
- Procesamiento de audio muestreado a 16 kHz, tal como exige Whisper.
- Tareas de transcripcion (`transcribe`) y, potencialmente, traduccion (`translate`) segun los parametros de generacion de Whisper, aunque la model card solo documenta transcripcion.
- Manejo de audio de hasta 30 segundos por ventana; para audios mas largos se requiere segmentacion o el modo chunking del pipeline.
- No soporta tool calling ni function calling: es un modelo ASR, no un LLM conversacional.
- No dispone de modo thinking, vision ni audio generativo.
- Capacidad multilingue practicamente eliminada: solo se garantiza el rendimiento en bosnio.

## Casos de uso

- Transcripcion de reuniones y entrevistas en bosnio: el modelo convierte audio de hasta 30 segundos por fragmento en texto, adecuado para actas y notas en entornos donde el bosnio es el idioma principal.
- Subtitulado automatico de contenido audiovisual bosnio: se integra en pipelines que segmentan el audio y generan subtitulos en formato SRT o VTT para plataformas de video.
- Atencion al cliente por voz en bosnio: permite transcribir llamadas o mensajes de voz antes de pasarlos a un sistema de analisis o a un agente conversacional.
- Investigacion linguistica y corpus orales: util para transcribir grabaciones de campo o entrevistas en bosnio y construir corpus textuales a partir de audio.
- Despliegue en dispositivos con recursos limitados: al tener 30,4 millones de parametros y un repositorio de 0,1 GB, cabe en CPU y en GPUs de gama baja, lo que lo hace apto para prototipos y aplicaciones embebidas.
- Preprocesado de audio en pipelines de datos: transcripcion masiva de audio bosnio para alimentar sistemas de busqueda, indexacion o analisis de sentimiento sobre texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta metricas de tamano (reduccion del 36,82% en vocabulario y del 19,42% en parametros) y no incluye WER, MMLU ni otras evaluaciones comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision fp32 para los 30,4 millones de parametros; en la practica, el modelo completo en fp32 ocupa en torno a 120 MB de pesos, mas el overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4060, T4, L4 y superiores. Tambien es viable en CPU.
- Cabe holgadamente en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: transformers con el pipeline `automatic-speech-recognition`, y potencialmente llama.cpp, Ollama o TGI si se generan conversiones compatibles (no documentadas en la model card).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-tiny-bos-32768 | 30,4 M | ventanas de 30 s de audio | bosnio | apache-2.0 | Hugging Face |
| openai/whisper-tiny | 37,8 M | ventanas de 30 s de audio | multilingue (99 idiomas) | apache-2.0 | Hugging Face |
| openai/whisper-base | 74,4 M | ventanas de 30 s de audio | multilingue (99 idiomas) | apache-2.0 | Hugging Face |

El modelo podado ofrece menor tamano y menor huella de memoria que whisper-tiny, pero pierde la cobertura multilingue. Frente a whisper-base, es aproximadamente la mitad de grande, aunque no hay datos de WER que permitan comparar precision.

## Limitaciones y advertencias

- Solo soporta bosnio: los tokens eliminados del vocabulario degradan el rendimiento en cualquier otro idioma, incluidos idiomas cercanos como croata o serbio.
- No se han publicado evaluaciones de WER; se desconoce si la poda afecta a la precision en comparacion con whisper-tiny.
- Riesgo de alucinacion en audio con ruido, silencios largos o habla no bosnia, comportamiento inherente a la familia Whisper.
- Ventana de audio de 30 segundos por defecto; audios mas largos requieren segmentacion manual o chunking del pipeline.
- Sesgos heredados del entrenamiento original de Whisper: posibles errores sistematicos en acentos, dialectos o vocabulario tecnico del bosnio.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y del dataset de minado.
- Modelo con muy pocas descargas (28) y sin likes: no hay evidencia de validacion por parte de la comunidad.
- No apto para tareas de razonamiento, generacion de texto libre ni agentes; es exclusivamente un modelo ASR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-tiny-bos-32768
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Blog de introduccion a trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
