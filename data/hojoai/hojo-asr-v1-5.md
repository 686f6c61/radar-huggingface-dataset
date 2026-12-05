# HojoAI/Hojo-ASR-V1.5

## Resumen

Hojo-ASR-V1.5 es un modelo de reconocimiento automatico del habla (ASR) conversacional desarrollado por HojoAI. Se construye sobre el marco clasico encoder-adapter-LLM, empleando un decodificador basado en Qwen3 junto con una arquitectura propia de fusion acustica multiframe que combina caracteristicas acusticas de grano fino con la capacidad semantica del modelo de lenguaje. El modelo esta disenado para escenarios reales complejos: entornos con ruido, pronunciacion informal, correcciones orales y alternancia de codigo chino-ingles.

La version 1.5 incorpora mas datos de entrenamiento en ingles y un proceso de aprendizaje por refuerzo refinado respecto a la V1, ademas de optimizaciones sustanciales en la velocidad de inferencia. El modelo soporta reconocimiento de mandarin, ingles, cantonés y dialecto sichuanes, y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial y desarrollo secundario.

El repositorio ocupa 23,9 GB en formato safetensors y acumula 114 descargas en Hugging Face. Se trata de un modelo especializado en transcripcion, no de un LLM generativo de proposito general, por lo que su evaluacion se centra en tasas de error de palabra (WER) sobre conjuntos de datos publicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-Adapter-LLM con decodificador Qwen3 y fusion acustica multiframe |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (mandarin), ingles, cantonés, dialecto sichuanes |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema encoder-adapter-LLM: un encoder acustico procesa la senal de audio, un adaptador proyecta las representaciones hacia el espacio del decodificador, y un LLM basado en Qwen3 genera la transcripcion. La innovacion principal declarada es una arquitectura de fusion acustica multiframe personalizada que aprovecha caracteristicas acusticas de grano fino junto con la capacidad semantica del LLM. El entrenamiento se realizo en multiples etapas modulares combinadas con aprendizaje por refuerzo, orientado a mejorar el rendimiento en escenarios dificiles.

Respecto a la V1, la version 1.5 anade mas datos de entrenamiento en ingles y refina el proceso de RL, ademas de optimizar la velocidad de inferencia. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni los detalles del esquema de RLHF/DPO empleado. El modelo hace uso de Flash Attention (version >= 2.8.3, < 2.9) para la inferencia.

## Capacidades

- Transcripcion de voz a texto en mandarin, ingles, cantonés y dialecto sichuanes.
- Reconocimiento robusto en entornos con ruido y pronunciacion informal.
- Manejo de alternancia de codigo chino-ingles (code-switching) dentro de una misma emision.
- Soporte de correcciones orales (oral correction) en el habla espontanea.
- Procesamiento por lotes (batch) de audio, aceptando rutas de ficheros WAV, ficheros SCP o listas de bytes.
- Inferencia acelerada mediante Flash Attention.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion de reuniones corporativas: el modelo puede procesar audio de reuniones en ingles y chino con calidad conversacional, como demuestra su WER de 7,26 en AMI-Cleaned, adecuado para generar actas automaticas en entornos empresariales.
- Subtitulado de contenido audiovisual: con WER de 1,15 en LibriSpeech Clean y 1,70 en SPGISpeech, es apto para generar subtitulos de alta precision en grabaciones de estudio y locuciones claras.
- Atencion al cliente por voz: su tolerancia a ruido y pronunciacion informal permite transcribir llamadas de soporte para analitica, busqueda y control de calidad, incluyendo conversaciones con mezcla de chino e ingles.
- Transcripcion de earnings calls y contenido financiero: el WER de 5,90 en Earnings22-Cleaned lo hace util para procesar llamadas de resultados y generar transcripciones indexables para analistas.
- Documentacion clinica o legal dictada: la robustez ante correcciones orales facilita la transcripcion de dictados donde el hablante se autocorrige, reduciendo errores en textos especializados.
- Sistemas de subtitulado en directo para dialectos: al cubrir cantonés y sichuanes, permite ampliar la accesibilidad de plataformas de streaming o retransmisiones dirigidas a hablantes de estas variedades.
- Procesamiento por lotes de archivos de audio a gran escala: la API `run_infer` con soporte de batch y ficheros SCP permite integrar el modelo en pipelines de transcripcion masiva sobre GPU NVIDIA Ampere/Ada/Hopper.

## Benchmarks y rendimiento

Resultados de WER (menor es mejor) en conjuntos de datos publicos en ingles, segun la model card:

| Dataset | Hojo-ASR-V1.5 (WER) |
|---|---|
| AMI-Cleaned | 7,26 |
| Earnings22-Cleaned | 5,90 |
| Gigaspeech-Cleaned | 7,33 |
| LibriSpeech Clean | 1,15 |
| LibriSpeech Other | 2,62 |
| SPGISpeech | 1,70 |
| URGENT24 | 9,89 |
| Voice Arena Monsoon | 3,47 |
| Voxpopuli-AA-Cleaned | 2,03 |

No se proporcionan resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- GPU NVIDIA de arquitecturas Ampere, Ada o Hopper (requisito explicito de la model card); no se soportan GPUs sin CUDA o de generaciones anteriores.
- Toolkit CUDA 12.0 o superior y compilador de C++ para compilar Flash Attention.
- Python 3.10 o superior, PyTorch >= 2.9.1 y < 2.10, TorchAudio >= 2.9.1 y < 2.10, y librerias compartidas de FFmpeg para decodificacion de audio.
- VRAM estimada: no disponible en la informacion proporcionada; el tamano del repositorio es de 23,9 GB en safetensors, lo que orienta sobre el orden de magnitud de la memoria necesaria.
- No se confirma compatibilidad con GPUs de consumo (RTX 4090 u otras); la model card solo menciona Ampere/Ada/Hopper, que incluye algunas tarjetas de consumo, pero no se detalla.
- Despliegue mediante el paquete propio `hojo_asr_fa`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles, aunque la version 1.5 declara optimizaciones sustanciales de velocidad de inferencia respecto a la V1.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos ASR en la informacion proporcionada. A continuacion se indican las alternativas conocidas de la misma categoria, aunque sus especificaciones no se detallan aqui:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hojo-ASR-V1.5 | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Whisper (OpenAI) | no disponible | no disponible | MIT | Hugging Face |
| Qwen-Audio / Qwen2-Audio | no disponible | no disponible | no disponible | Hugging Face |

Los datos de parametros, contexto y rendimiento de los modelos alternativos no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse con datos de dominios concretos, puede presentar sesgos hacia vocabularios y acentos de esos corpus.
- Riesgo de alucinacion: como todo modelo basado en LLM, puede generar transcripciones plausibles pero incorrectas en audio de baja calidad o con ruido extremo, especialmente en URGENT24 (WER 9,89).
- Limitaciones de idioma: solo se declaran mandarin, ingles, cantonés y dialecto sichuanes; no se garantiza cobertura de otras lenguas o dialectos.
- Limitaciones de contexto: no se especifica la duracion maxima de audio procesable por llamada.
- Restricciones de licencia: Apache 2.0 permite uso comercial y desarrollo secundario, pero conviene revisar las obligaciones de atribucion y las dependencias de terceros (Qwen, WenetSpeech-Yue, WenetSpeech-Chuan).
- Dependencia de hardware: requiere GPU NVIDIA Ampere/Ada/Hopper y compilacion de Flash Attention, lo que limita el despliegue en entornos sin CUDA o con GPUs mas antiguas.
- No se documentan mecanismos de cuantizacion, lo que puede dificultar el despliegue en hardware con VRAM limitada.
- Para integracion en produccion, el autor ofrece soporte comercial (integracion, desarrollo de voz personalizada y licencias enterprise) previa consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HojoAI/Hojo-ASR-V1.5
- Modelo multi-idioma relacionado: https://huggingface.co/HojoAI/Hojo-ASR-Multi-V1
- Qwen (organizacion en Hugging Face): https://huggingface.co/Qwen
- WenetSpeech-Yue (repositorio): https://github.com/ASLP-lab/WenetSpeech-Yue
- WenetSpeech-Chuan (repositorio): https://github.com/ASLP-lab/WenetSpeech-Chuan
- Contacto comercial: developer@hojoai.com
