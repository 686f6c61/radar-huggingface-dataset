# GetmanY1/wav2vec2-base-ebranch-17l-fi-471k-finetuned

## Resumen

El modelo `wav2vec2-base-ebranch-17l-fi-471k-finetuned` es un sistema de reconocimiento automático del habla (ASR) para finlandés, desarrollado por Yaroslav Getman y colaboradores del grupo de investigación en tecnología del habla de la Universidad Aalto (con la participación de Tamás Grósz, Tommi Lehtonen y Mikko Kurimo). Se trata de un modelo wav2vec 2.0 Base cuya pila de codificadores Transformer original ha sido sustituida por un codificador E-Branchformer de 17 capas, preentrenado de forma autosupervisada sobre 471.000 horas de audio en finlandés y posteriormente ajustado con CTC para transcripción.

El modelo resuelve el problema de la transcripción de voz en finlandés, un idioma con recursos limitados en comparación con el inglés, aprovechando audio de radiodifusión pública (archivo de radio y televisión de KUVI, VoxPopuli, corpus del Parlamento finlandés y Lahjoita puhetta). Es relevante porque forma parte de una línea de investigación que demuestra que el preentrenamiento a gran escala con arquitecturas híbridas (E-Branchformer, que combina atención global con convoluciones locales) supera a los Transformers y Conformers clásicos con un número de parámetros comparable.

Con 96,26 millones de parámetros y un tamaño de repositorio de 0,8 GB, el modelo se distribuye bajo licencia Apache 2.0 y está pensado para su uso con la librería `transformers` mediante código personalizado (`trust_remote_code=True`). Aunque su ventana de contexto no está expresada en tokens sino en audio de entrada a 16 kHz, el modelo procesa secuencias de audio de duración variable y está orientado a la transcripción de carácter general en finlandés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec 2.0 con codificador E-Branchformer (17 capas) |
| Parametros totales | 96.261.202 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada a 16 kHz, duración variable) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | finlandés (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,8 GB); checkpoint original en fairseq (`fairseq/checkpoint.pt`) |

## Arquitectura y entrenamiento

El modelo parte de wav2vec 2.0 Base, pero reemplaza el codificador Transformer estándar por un E-Branchformer de 17 capas con dimensión de modelo 512 y dimensión de feed-forward 1024, lo que resulta en 97 millones de parámetros según la model card (96,26 millones en los pesos safetensors). El E-Branchformer combina atención global con ramas convolucionales locales, lo que permite capturar dependencias de corto y largo alcance en la señal de audio. El codificador CNN de extracción de características se mantiene congelado durante el ajuste fino.

El preentrenamiento autosupervisado se realizó sobre 471.000 horas de audio en finlandés procedente del archivo de radio y televisión de KUVI (antiguo Instituto Nacional Audiovisual, KAVI), junto con los conjuntos de entrenamiento de Finnish VoxPopuli, el corpus del Parlamento finlandés y Lahjoita puhetta. El pipeline de filtrado de las 2,1 millones de horas de audio bruto incluyó detección de actividad de voz, deduplicación basada en transcripciones y filtrado por confianza de ASR (τ = −0,10). El entrenamiento se llevó a cabo con 125.000 actualizaciones, tasa de aprendizaje 6e-4 y aproximadamente 3 minutos de audio por GPU en 512 GPUs.

El ajuste fino se realizó con CTC sobre 4.600 horas de voz transcrita (Parlamento finlandés y Lahjoita puhetta) durante 16.000 actualizaciones, con unos 2,5 minutos de audio por GPU en 128 GPUs. La entrada es audio mono a 16 kHz con `do_normalize=False`. El código y las configuraciones están disponibles en el repositorio `aalto-speech/large-scale-monolingual-speech-foundation-models`.

## Capacidades

- Reconocimiento automático del habla (ASR) en finlandés mediante decodificación CTC.
- Transcripción de audio de radiodifusión, parlamento y corpus de voz espontánea.
- Procesamiento de audio mono a 16 kHz con normalización desactivada.
- Manejo de secuencias de audio de duración variable (no limitado a fragmentos cortos fijos).
- Inferencia con `transformers` mediante `AutoModelForCTC` y `Wav2Vec2Processor` con `trust_remote_code=True`.
- Compatibilidad con el checkpoint original de fairseq para reproducción de resultados.
- No soporta tool calling, function calling, agentes, visión, audio de salida ni modo de razonamiento explícito; es un modelo puramente acústico de transcripción.
- Capacidad multilingüe limitada al finlandés; no se documenta soporte para otros idiomas.

## Casos de uso

- Transcripción de archivos de radiodifusión: el modelo fue entrenado con audio de radio y televisión pública finlandesa, por lo que es adecuado para digitalizar y transcribir archivos históricos de KUVI y emisoras nacionales, aprovechando su robustez ante ruido y variabilidad de locutores.
- Subtitulado automático de contenido audiovisual en finlandés: puede integrarse en pipelines de generación de subtítulos para programas de televisión y vídeos, dado su rendimiento en el conjunto KAVI (WER 22,44 %, el mejor de su escala).
- Transcripción de sesiones parlamentarias: el ajuste fino incluyó el corpus del Parlamento finlandés, lo que lo hace idóneo para actas y registros de debates políticos con vocabulario especializado.
- Investigación lingüística y corpus orales: sirve para transcribir entrevistas, grabaciones de campo y corpus de habla espontánea (Lahjoita puhetta), facilitando análisis fonéticos y sociolingüísticos a escala.
- Accesibilidad para personas con discapacidad auditiva: generación de transcripciones en tiempo casi real de eventos, clases y reuniones en finlandés, desplegable en servidores con GPU.
- Evaluación comparativa de arquitecturas ASR: al ser un modelo de referencia con E-Branchformer, se usa en investigación para comparar Transformers, Conformers y E-Branchformer con parámetros equiparables.
- Integración en asistentes de voz locales: por su tamaño contenido (96 M de parámetros) y licencia Apache 2.0, puede desplegarse en entornos con requisitos de privacidad para transcribir comandos de voz en finlandés.

## Benchmarks y rendimiento

Resultados de WER (%) de los modelos Base ajustados (Tabla III del paper), con recuento de parámetros equiparable. LP = Lahjoita puhetta, FP = Parlamento finlandés, CV = Common Voice 16.1, KAVI = habla de radiodifusión real. En negrita, los mejores resultados a esta escala.

| Modelo | Params | LP | FP'16 | FP'20 | CV | FLEURS | KAVI |
|---|---|---|---|---|---|---|---|
| Transformer, 12 capas (baseline previo, 158K horas) | 95,0M | 22,27 | 10,92 | 8,42 | 10,61 | 13,27 | 27,45 |
| Transformer, 12 capas | 95,0M | 22,28 | 10,72 | 8,70 | 9,74 | 13,02 | 24,85 |
| Transformer, 18 capas | 95,1M | 21,33 | 10,64 | 8,66 | 8,99 | 12,71 | 23,91 |
| Conformer, 12 capas | 96,7M | 18,89 | 10,08 | 8,07 | 6,46 | 11,20 | 23,71 |
| Conformer, 17 capas | 96,5M | **18,50** | 9,83 | 7,94 | **5,69** | **10,56** | 22,71 |
| E-Branchformer, 12 capas | 98,4M | 19,14 | 10,10 | **7,80** | 6,91 | 11,53 | 22,89 |
| **E-Branchformer, 17 capas (este modelo)** | 96,6M | 18,80 | **9,54** | 7,85 | 6,19 | 11,09 | **22,44** |

El modelo obtiene el mejor WER en FP'16 (9,54 %) y KAVI (22,44 %), y resultados competitivos en el resto de conjuntos, con un rendimiento global cercano al Conformer de 17 capas.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 96 M de parámetros, los pesos en precisión FP32 ocupan aproximadamente 385 MB; en FP16, unos 193 MB. La VRAM total necesaria para inferencia en tiempo real es inferior a 2 GB, incluyendo buffers de audio y activaciones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente. Para procesamiento por lotes a gran escala se recomiendan A100, H100 o L40S; para uso individual, RTX 4090, RTX 3090, RTX 3060 o incluso GPUs integradas modernas.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo con 2 GB o más de VRAM (GTX 1650, RTX 2060, RTX 3050, etc.).
- Opciones de despliegue: `transformers` con `AutoModelForCTC` (requiere `trust_remote_code=True`), fairseq (checkpoint original), y potencialmente exportación a ONNX o TorchScript para producción. No se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje generativo.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Al ser un modelo CTC no autorregresivo, la inferencia es paralela sobre la secuencia de audio, lo que típicamente ofrece latencia baja en GPUs modernas, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Params | Contexto / entrada | WER KAVI | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| E-Branchformer 17 capas (este modelo) | 96,6M | Audio 16 kHz, duración variable | 22,44 | Apache 2.0 | Hugging Face |
| Conformer 17 capas (paper) | 96,5M | Audio 16 kHz, duración variable | 22,71 | no disponible (paper) | no disponible |
| Transformer 18 capas (paper) | 95,1M | Audio 16 kHz, duración variable | 23,91 | no disponible (paper) | no disponible |
| wav2vec 2.0 Base original (fairseq) | ~95M | Audio 16 kHz, duración variable | no disponible | MIT (fairseq) | fairseq / Hugging Face |

La comparación se limita a los modelos evaluados en el mismo paper, ya que no se dispone de datos de otros sistemas ASR finlandeses en la información proporcionada. El modelo supera a los Transformers y Conformers de parámetros similares en el conjunto KAVI y en FP'16, y queda ligeramente por detrás del Conformer de 17 capas en CV y FLEURS.

## Limitaciones y advertencias

- El modelo solo soporta finlandés; no se ha entrenado ni evaluado para otros idiomas.
- Riesgo de alucinación y errores de transcripción en audio con ruido, acentos no representados en el corpus de entrenamiento o vocabulario muy especializado (WER de hasta 22,44 % en habla de radiodifusión real).
- El WER en habla espontánea (Lahjoita puhetta, 18,80 %) sigue siendo elevado, lo que limita su uso en aplicaciones que requieran transcripción casi perfecta.
- Requiere `trust_remote_code=True` para cargar el modelo con `transformers`, lo que implica ejecutar código personalizado del autor; conviene auditar dicho código antes de usarlo en producción.
- La entrada debe ser audio mono a 16 kHz con `do_normalize=False`; un preprocesamiento incorrecto degrada el rendimiento.
- No dispone de puntuación ni capitalización automática; la salida CTC es texto en minúsculas sin signos de puntuación.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo se distribuye sin garantías y el autor no ofrece soporte oficial.
- No se documentan sesgos específicos, pero al entrenarse con audio de radiodifusión finlandesa puede tener un sesgo hacia variedades estándar y locutores profesionales.
- No se han publicado datos de cuantización ni de despliegue en entornos de bajos recursos más allá de la inferencia estándar en `transformers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GetmanY1/wav2vec2-base-ebranch-17l-fi-471k-finetuned
- Modelo base (preentrenado): https://huggingface.co/GetmanY1/wav2vec2-base-ebranch-17l-fi-471k
- Paper: https://arxiv.org/abs/2610.13102
- Repositorio de código y configuraciones: https://github.com/aalto-speech/large-scale-monolingual-speech-foundation-models
- Fork de fairseq para el checkpoint original: https://github.com/Getmany1/fairseq
- Perfil de Hugging Face del autor: https://huggingface.co/GetmanY1
- Perfil de LinkedIn del autor: https://www.linkedin.com/in/yaroslav-getman/
- Perfil de Hugging Face de Tamás Grósz: https://huggingface.co/Grosy
- Perfil de LinkedIn de Tamás Grósz: https://www.linkedin.com/in/tam%C3%A1s-gr%C3%B3sz-950a049a/
