# cagataydev/nemotron-3.5-asr-streaming-0.6b-mlx-4bit

## Resumen

Nemotron 3.5 ASR streaming 0.6B MLX 4-bit es una cuantizacion del modelo de reconocimiento automatico del habla (ASR) Nemotron 3.5 ASR streaming 0.6B de NVIDIA, adaptada por el usuario cagataydev para el framework MLX de Apple. El modelo original resuelve la transcripcion de voz en tiempo real con deteccion automatica de idioma y puntuacion, y esta version lo comprime a 4 bits para que pueda ejecutarse en hardware de Apple, incluidos dispositivos iOS.

La relevancia de esta ficha radica en que reduce el peso del modelo hasta los 478 MB, lo que permite inferencia local en iPhone y Mac sin depender de servicios en la nube. El modelo base tiene 0,6 mil millones de parametros y soporta 34 idiomas, entre ellos el castellano. Esta version mantiene la licencia OpenMDW-1.1 del original.

La cuantizacion afecta a 223 capas lineales y de embedding, mientras que las capas de convolucion y normalizacion se conservan en bf16. No se han publicado metricas de precision para estos archivos cuantizados, por lo que la evaluacion de calidad debe remitirse al modelo original de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR de NVIDIA; la model card no detalla la arquitectura interna) |
| Parametros totales | 0,6 mil millones (segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits con group size 64 (223 capas lineales y de embedding); convolucion y normalizacion en bf16 |
| Idiomas soportados | 34: en, es, de, fr, it, ar, ja, ko, pt, ru, hi, zh, vi, he, nl, cs, da, pl, no, sv, th, tr, bg, el, et, fi, hr, hu, lt, lv, ro, sk, uk, mt, sl |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La model card de esta cuantizacion no describe la arquitectura interna del modelo base. Se sabe que el modelo original es un ASR de NVIDIA disenado para transcripcion en streaming, con deteccion automatica de idioma y anadido de puntuacion. El proceso de cuantizacion partio de la conversion bf16 publicada por mlx-community y aplico cuantizacion de 4 bits con group size 64 a 223 capas lineales y de embedding, manteniendo convoluciones y normalizaciones en bf16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas especificas del modelo base en la informacion proporcionada. La model card advierte que algunos idiomas del modelo original requieren fine-tuning antes de ser utilizables.

## Capacidades

- Transcripcion de voz a texto en tiempo real (streaming) con entrada de audio a 16 kHz mono.
- Deteccion automatica del idioma de la senal de audio, con opcion de forzar un idioma concreto (por ejemplo, "tr-TR").
- Anadido automatico de puntuacion al texto transcrito.
- Soporte multilingue de 34 idiomas, incluidos castellano, ingles, aleman, frances, italiano, arabe, japones, coreano, portugues, ruso, hindi, chino, vietnamita, hebreo, neerlandes, checo, danes, polaco, noruego, sueco, tailandes, turco, bulgaro, griego, estonio, finlandes, croata, hungaro, lituano, leton, rumano, eslovaco, ucraniano, maltes y esloveno.
- Ejecucion en GPU de Apple mediante MLX, con soporte para iOS a traves de mlx-audio-swift.
- API de sesion de streaming con metodos step y finish para procesar audio a medida que llega.
- No se mencionan capacidades de tool calling, agentes, vision ni audio generativo.

## Casos de uso

- Transcripcion en directo en aplicaciones iOS: el modelo, con 478 MB, cabe en un iPhone y permite dictado o subtitulado en tiempo real sin conexion, usando la API de sesion de streaming de mlx-audio-swift.
- Subtitulado de reuniones y videollamadas en Mac: la deteccion automatica de idioma y la puntuacion permiten generar transcripciones legibles de conversaciones multilingues sin enviar audio a servidores externos.
- Asistentes de voz para accesibilidad: personas con movilidad reducida pueden dictar texto en cualquiera de los 34 idiomas soportados directamente en el dispositivo.
- Notas de voz transcritas en aplicaciones de productividad: integracion en apps de macOS o iOS que convierten grabaciones en texto con puntuacion, manteniendo la privacidad del audio en local.
- Investigacion en procesamiento de habla: el modelo cuantizado sirve como banco de pruebas de bajo coste para experimentos de ASR en hardware Apple, comparando la calidad frente a las versiones de 5, 6 y 8 bits.
- Prototipado rapido de interfaces de voz: desarrolladores que necesitan validar un flujo de speech-to-text en Swift o Python con mlx-audio pueden hacerlo sin GPU dedicada ni infraestructura cloud.
- Traduccion asistida en campo: con deteccion automatica de idioma, el modelo puede transcribir conversaciones en entornos sin conectividad, por ejemplo en trabajo de campo o viajes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la precision de estos archivos cuantizados aun no se ha medido y que las cifras se anadiran cuando esten disponibles. Los resultados del modelo original de NVIDIA figuran en su propia model card.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,5 GB y el archivo de 4 bits pesa 478 MB; el modelo cabe holgadamente en la memoria unificada de cualquier Mac moderno o iPhone reciente.
- GPU recomendadas: GPU de Apple (serie M) mediante MLX; en iPhone, MLX ejecuta el modelo en la GPU del dispositivo.
- Cabe en GPU de consumo: si, en cualquier Mac con chip Apple Silicon; tambien en iPhone. No esta pensado para GPU NVIDIA, ya que el formato es MLX.
- Opciones de despliegue: mlx-audio (Python) y mlx-audio-swift (Swift/iOS). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son compatibles con este formato.
- Latencia y throughput: no disponibles. La model card advierte que en iOS el sistema no permite trabajo en GPU mientras la aplicacion esta en segundo plano, lo que limita el streaming continuo en ese escenario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| cagataydev/nemotron-3.5-asr-streaming-0.6b-mlx-4bit | 0,6 mil millones | no disponible | 34 | OpenMDW-1.1 | MLX safetensors, 4 bits (478 MB) |
| cagataydev/nemotron-3.5-asr-streaming-0.6b-mlx-8bit | 0,6 mil millones | no disponible | 34 | OpenMDW-1.1 | MLX safetensors, 8 bits (756 MB) |
| cagataydev/nemotron-3.5-asr-streaming-0.6b-mlx-6bit | 0,6 mil millones | no disponible | 34 | OpenMDW-1.1 | MLX safetensors, 6 bits (617 MB) |
| cagataydev/nemotron-3.5-asr-streaming-0.6b-mlx-5bit | 0,6 mil millones | no disponible | 34 | OpenMDW-1.1 | MLX safetensors, 5 bits (547 MB) |
| nvidia/nemotron-3.5-asr-streaming-0.6b | 0,6 mil millones | no disponible | 34 | OpenMDW-1.1 | no disponible (modelo base) |

Las alternativas directas son las otras cuantizaciones del mismo autor y el modelo original de NVIDIA. No se dispone de datos de benchmarks para comparar el rendimiento entre ellas en la informacion proporcionada.

## Limitaciones y advertencias

- Precision no verificada: la model card afirma que la precision de estos archivos cuantizados aun no se ha medido, por lo que no hay garantia de que la cuantizacion a 4 bits preserve la calidad del modelo original.
- Idiomas incompletos: la propia model card advierte que algunos de los 34 idiomas del modelo original necesitan fine-tuning antes de ser utilizables.
- Dependencia de plataforma: el formato MLX solo funciona en hardware de Apple; no es desplegable en GPU NVIDIA, AMD ni en servidores Linux convencionales.
- Limitacion en iOS: el sistema no permite trabajo en GPU con la aplicacion en segundo plano, lo que restringe el streaming continuo en iPhone.
- Riesgo de alucinacion en transcripcion: como todo modelo ASR, puede generar texto plausible pero incorrecto en audio ruidoso o con acentos no representados en el entrenamiento; no se aportan datos sobre sesgos.
- Licencia OpenMDW-1.1: es necesario revisar los terminos completos en el enlace oficial antes de un uso comercial, ya que la model card solo indica el nombre de la licencia.
- Sin datos de rendimiento: no hay cifras de latencia, throughput ni WER (word error rate) publicadas para esta version.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/nemotron-3.5-asr-streaming-0.6b-mlx-4bit
- Version de 8 bits: https://huggingface.co/cagataydev/nemotron-3.5-asr-streaming-0.6b-mlx-8bit
- Version de 6 bits: https://huggingface.co/cagataydev/nemotron-3.5-asr-streaming-0.6b-mlx-6bit
- Version de 5 bits: https://huggingface.co/cagataydev/nemotron-3.5-asr-streaming-0.6b-mlx-5bit
- Modelo base de NVIDIA: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Conversion bf16 de mlx-community: https://huggingface.co/mlx-community/nemotron-3.5-asr-streaming-0.6b
- Repositorio mlx-audio: https://github.com/Blaizzy/mlx-audio
- Repositorio mlx-audio-swift: https://github.com/Blaizzy/mlx-audio-swift
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
