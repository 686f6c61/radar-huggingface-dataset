# alphaedge-ai/whisper-small-bul-16384

## Resumen

`alphaedge-ai/whisper-small-bul-16384` es una version recortada (trimmed) de `openai/whisper-small`, optimizada especificamente para bulgaro mediante reduccion del vocabulario. El modelo reduce el vocabulario de 51.865 a 16.384 tokens (un 68,41% menos), lo que se traduce en una disminucion del 11,27% en el numero total de parametros: de 241.734.912 a 214.485.504. El autor es alphaedge-ai y se distribuye bajo licencia Apache 2.0 en formato safetensors para la libreria transformers.

La reduccion de vocabulario se realizo con el metodo de trimming documentado por Hugging Face, usando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes del bulgaro. El resultado es un modelo de reconocimiento automatico del habla (ASR) con menor huella de memoria y menor tamano de repositorio (0,4 GB), pensado para despliegues en entornos con recursos limitados donde solo se necesita transcripcion en bulgaro.

Su relevancia radica en que demuestra una via practica de comprimir modelos Whisper sin reentrenar desde cero, manteniendo la arquitectura original y reduciendo costes de almacenamiento y despliegue. El coste es la perdida de cobertura multilingue: los tokens eliminados afectan a otros idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer para speech-to-text) |
| Parametros totales | 214.485.504 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion posterior via transformers/bitsandbytes) |
| Idiomas soportados | bulgaro (bg) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura encoder-decoder de `openai/whisper-small`, entrenada originalmente por OpenAI con supervision debil a gran escala (paper arXiv:2212.04356). No se ha reentrenado desde cero: la adaptacion consiste en una reduccion del vocabulario del tokenizer y de las capas de embedding/proyeccion asociadas, pasando de 51.865 a 16.384 tokens. La seleccion de tokens se hizo minando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para el bulgaro.

La innovacion tecnica es el metodo de trimming: se conservan los tokens mas frecuentes del idioma objetivo y se eliminan el resto, reduciendo el numero de parametros un 11,27% y el tamano del repositorio a 0,4 GB. No se dispone de informacion sobre datos de audio de entrenamiento adicionales, fases de RLHF/DPO ni tecnicas de decodificacion especulativa en la informacion proporcionada.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en bulgaro.
- Pipeline `automatic-speech-recognition` compatible con transformers.
- Entrada de audio a 16 kHz (frecuencia de muestreo requerida por Whisper).
- Generacion de transcripciones con `generate_kwargs` para fijar idioma (`bulgarian`) y tarea (`transcribe`).
- Compatible con endpoints de inferencia (`endpoints_compatible` en tags).
- No se documentan capacidades de traduccion, tool calling, agentes, vision ni audio mas alla de ASR en la informacion disponible.

## Casos de uso

- Transcripcion de reuniones y llamadas en bulgaro: el modelo convierte audio de 16 kHz en texto con un pipeline estandar de transformers, adecuado para equipos que operan en bulgaro y necesitan actas automaticas.
- Subtitulado de contenido audiovisual en bulgaro: integrado en un pipeline de procesamiento de video, genera transcripciones que luego se sincronizan como subtitulos, con menor huella de memoria que el whisper-small original.
- Atencion al cliente por voz en bulgaro: permite transcribir grabaciones o llamadas para analitica, busqueda y compliance, aprovechando el menor tamano del modelo para despliegue en servidores modestos.
- Despliegue en el borde (edge) o entornos con recursos limitados: al ocupar 0,4 GB y tener 214M de parametros, puede ejecutarse en CPUs o GPUs consumer para transcripcion local en bulgaro.
- Investigacion en compresion de modelos ASR: sirve como caso de estudio reproducible del metodo de trimming y de su impacto en el rendimiento por idioma.
- Procesamiento por lotes de archivos de audio en bulgaro: la reduccion de parametros disminuye el coste de inferencia en pipelines batch de transcripcion masiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el modelo "deberia rendir de forma similar al original" con 16.384 tokens, pero no aporta cifras de WER ni comparativas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 214M de parametros en fp32 el modelo ronda los 0,9 GB de pesos, y en fp16 aproximadamente 0,45 GB, mas overhead de activaciones.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien GPUs de datacenter (A100, H100) para alto throughput.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: transformers (pipeline `automatic-speech-recognition`), endpoints de inferencia de Hugging Face; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-small-bul-16384 | 214.485.504 | 16.384 | 30 s (Whisper) | apache-2.0 | Hugging Face |
| openai/whisper-small | 241.734.912 | 51.865 | 30 s (Whisper) | apache-2.0 | Hugging Face |
| whisper-small (otras variantes trimmed) | no disponible | no disponible | 30 s (Whisper) | no disponible | no disponible |

La comparativa directa es con `openai/whisper-small`: el modelo recortado reduce parametros un 11,27% y vocabulario un 68,41%, a cambio de perder cobertura multilingue. No se dispone de datos de rendimiento (WER) para comparar calidad de transcripcion.

## Limitaciones y advertencias

- El modelo esta especializado en bulgaro; los tokens eliminados degradan o impiden el rendimiento en otros idiomas.
- No hay benchmarks publicados que confirmen que el rendimiento en bulgaro iguala al de `openai/whisper-small`.
- Riesgo de alucinacion y errores de transcripcion propio de los modelos Whisper, especialmente con audio ruidoso o acentos no vistos.
- Requiere audio a 16 kHz; no se documenta soporte para otras frecuencias sin remuestreo.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de las condiciones de la licencia.
- El modelo tiene muy pocas descargas (31) y 0 likes, por lo que la validacion comunitaria es escasa.
- No se documentan cuantizaciones oficiales ni formatos GGUF/ONNX en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-small-bul-16384
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Whisper: https://arxiv.org/abs/2212.04356
