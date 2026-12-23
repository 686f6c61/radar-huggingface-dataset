# funasr/paraformer-en

## Resumen

Paraformer-en es un modelo de reconocimiento automático del habla (ASR) en inglés desarrollado por el equipo FunASR de Alibaba DAMO Academy, publicado en Hugging Face bajo el espacio de nombres `funasr`. Resuelve la transcripción offline de audio en inglés mediante una arquitectura no autorregresiva (Paraformer), lo que permite generar la secuencia completa de tokens en una sola pasada en lugar de decodificar token a token.

El modelo cuenta con 220 millones de parámetros, un vocabulario de 10.020 tokens y espera audio de 16 kHz en formato mono. Su relevancia actual radica en que ofrece una alternativa de código abierto, ligera y desplegable en CPU para pipelines de transcripción por lotes, con soporte nativo en la librería FunASR y compatibilidad con servidores compatibles con la API de OpenAI.

El repositorio de Hugging Face es un espejo del checkpoint PyTorch original publicado en ModelScope como `iic/speech_paraformer-large-vad-punc_asr_nat-en-16k-common-vocab10020`. No se trata de una variante TensorFlow 1.x de Paraformer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paraformer, ASR no autorregresivo |
| Parametros totales | 220M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio offline, sin ventana de streaming) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | other / model-license (enlace a FunASR en GitHub) |
| Formato de pesos | PyTorch (`model.pt`), tamano 887.289.223 bytes; SHA-256 `e11203abf1f449b4c6515dee494c017ee27a4b716730378473d827ad3c7fe41c` |
| Entrada | Audio de 16 kHz mono |
| Modo | Offline / no streaming |
| Framework | PyTorch a traves de FunASR |
| Vocabulario | 10.020 tokens |

## Arquitectura y entrenamiento

Paraformer es un transformer paralelo no autorregresivo para reconocimiento de voz de extremo a extremo, presentado en el articulo "Paraformer: Fast and Accurate Parallel Transformer for Non-autoregressive End-to-End Speech Recognition" (INTERSPEECH 2022). A diferencia de los modelos ASR autorregresivos que decodifican token a token, Paraformer predice la secuencia completa de tokens en una sola pasada, lo que reduce la latencia y simplifica el despliegue. El modelo incorpora un predictor de longitud (predictor de numero de tokens) para alinear la salida con la entrada de audio.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal mas alla de la propia naturaleza no autorregresiva del modelo.

## Capacidades

- Transcripcion de audio en ingles de forma offline (no streaming).
- Generacion de texto a partir de audio de 16 kHz mono en formato WAV u otros formatos admitidos por FunASR.
- Integracion con voice activity detection (`funasr/fsmn-vad`) para segmentar audio largo.
- Integracion con restauracion de puntuacion (`funasr/ct-punc`) para producir texto legible.
- Soporte de pipeline por lotes mediante `batch_size_s` en la API de FunASR.
- Exposicion mediante servidor compatible con la API de OpenAI (`/v1/audio/transcriptions`) a traves de `funasr-server`.
- No soporta streaming; para resultados parciales de baja latencia se recomienda un checkpoint Paraformer streaming.
- No se documentan capacidades de vision, audio generativo, tool calling ni agentes.

## Casos de uso

- Transcripcion por lotes de reuniones y llamadas: el modelo procesa audio offline y puede combinarse con `funasr/fsmn-vad` para segmentar grabaciones largas y con `funasr/ct-punc` para restaurar puntuacion, produciendo transcripciones legibles sin intervencion manual.
- Preparacion de subtitulos: al transcribir audio en ingles y generar texto con puntuacion, el modelo sirve como paso previo para la creacion de subtitulos en videos o podcasts, con revision humana posterior.
- Pipelines de analisis de llamadas de atencion al cliente: al ejecutarse en CPU y soportar procesamiento por lotes, permite transcribir grandes volumenes de grabaciones en entornos sin GPU dedicada.
- Servicio local compatible con la API de OpenAI: mediante `funasr-server` se puede exponer el modelo en `/v1/audio/transcriptions` y sustituir llamadas a APIs externas de transcripcion en aplicaciones existentes sin cambiar el cliente.
- Prototipado y evaluacion en investigacion: al ser un checkpoint ligero de 220M en PyTorch, es adecuado para experimentar con arquitecturas no autorregresivas y comparar frente a `funasr/conformer-en` usando el mismo audio de ejemplo.
- Procesamiento de audio en entornos con recursos limitados: el modelo puede ejecutarse en CPU con PyTorch y TorchAudio, lo que facilita su despliegue en servidores sin GPU o en contenedores ligeros.
- Transcripcion de contenido en ingles para indexacion o busqueda: las transcripciones generadas pueden alimentar sistemas de busqueda textual o analitica sobre grabaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el checkpoint pesa aproximadamente 0,9 GB en disco, por lo que la inferencia en GPU requiere al menos ese orden de memoria mas overhead de PyTorch.
- GPU recomendadas: no se especifican en la informacion disponible.
- Ejecucion en CPU: soportada explicitamente (`device="cpu"` en los ejemplos de la model card).
- Opciones de despliegue: FunASR (`AutoModel`), `funasr-server` con API compatible con OpenAI; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Proposito | Parametros | Contexto / modo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| funasr/paraformer-en | ASR offline en ingles | 220M | Offline, no streaming | other / model-license | Hugging Face (espejo de ModelScope) |
| funasr/conformer-en | ASR en ingles (comparativa del autor) | no disponible | no disponible | no disponible | Hugging Face |
| funasr/paraformer-zh | ASR offline en mandarin e ingles | no disponible | Offline | no disponible | Hugging Face |
| funasr/paraformer-zh-streaming | ASR streaming | no disponible | Streaming | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no es streaming; no produce resultados parciales de baja latencia.
- La calidad del reconocimiento puede degradarse con ruido intenso, hablantes solapados, acentos marcados, nombres propios poco comunes o terminologia especifica de dominio.
- Solo soporta ingles; no se documenta soporte multilingue.
- La licencia es `other` / `model-license` con enlace a FunASR en GitHub; es necesario revisar los terminos exactos antes de un uso comercial.
- Se recomienda validar la precision sobre audio representativo antes de usar en produccion y revisar las transcripciones antes de tomar decisiones criticas o de alto impacto.
- Riesgo de alucinacion: no se documenta explicitamente, pero como todo modelo ASR puede generar transcripciones incorrectas en audio ambiguo o de baja calidad.
- El audio debe remuestrearse a 16 kHz para resultados predecibles.

## Enlaces

- Hugging Face: https://huggingface.co/funasr/paraformer-en
- Checkpoint original en ModelScope: https://www.modelscope.cn/models/iic/speech_paraformer-large-vad-punc_asr_nat-en-16k-common-vocab10020
- Repositorio FunASR en GitHub: https://github.com/modelscope/FunASR
- Documentacion de FunASR: https://modelscope.github.io/FunASR/
- Guia de Python: https://www.funasr.com/en/docs/python-api.html
- Hub de despliegue de FunASR: https://www.funasr.com/
- Ejemplos de API compatible con OpenAI: https://github.com/modelscope/FunASR/tree/main/examples/openai_api
- Matriz de despliegue: https://github.com/modelscope/FunASR/blob/main/docs/deployment_matrix.md
- Issue tracker: https://github.com/modelscope/FunASR/issues
- Articulo Paraformer: https://arxiv.org/abs/2206.08317
- Modelo relacionado (Conformer-en): https://huggingface.co/funasr/conformer-en
- Modelo relacionado (fsmn-vad): https://huggingface.co/funasr/fsmn-vad
- Modelo relacionado (ct-punc): https://huggingface.co/funasr/ct-punc
- Modelo relacionado (paraformer-zh): https://huggingface.co/funasr/paraformer-zh
- Modelo relacionado (paraformer-zh-streaming): https://huggingface.co/funasr/paraformer-zh-streaming
