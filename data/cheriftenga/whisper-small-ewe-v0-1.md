# cheriftenga/whisper-small-ewe-v0.1

## Resumen

`cheriftenga/whisper-small-ewe-v0.1` es un ajuste fino del modelo `openai/whisper-small` para reconocimiento automatico del habla (ASR) en lengua ewe, desarrollado por Cherif Tenga en el marco del proyecto `tg_nlp_toolkit`. El objetivo es dotar al ewe de un sistema de transcripcion robusto orientado a habla espontanea, un escenario historicamente desatendido por los modelos ASR multilingues comerciales, que suelen rendir mal en lenguas de bajos recursos.

El modelo parte de la arquitectura estandar de Whisper-small (encoder-decoder transformer con extraccion de caracteristicas Log-Mel de 80 canales) y se entrena sobre la porcion `ewe_asr` del corpus publico WAXAL, que contiene habla espontanea inducida por imagenes. Con 241,7 millones de parametros totales, el modelo es ligero y desplegable en hardware modesto, lo que lo hace relevante para iniciativas de preservacion linguistica y digitalizacion de archivos orales en Africa Occidental.

La relevancia actual reside en que cubre una lengua con escasa representacion en sistemas ASR y publica metricas concretas (WER del 30,2 % y CER del 9,6 % sobre el conjunto de test de WAXAL), ofreciendo un punto de partida medible para aplicaciones de transcripcion e indexacion de audio en ewe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper-small (encoder-decoder transformer, Seq2Seq) con extraccion Log-Mel de 80 canales |
| Parametros totales | 241.734.912 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper opera sobre ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | Ewe (ewe) |
| Licencia | CC-BY-4.0 (heredada del corpus WAXAL) o CC-BY-SA-4.0, segun la model card; el campo de licencia del repo no esta cumplimentado |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Whisper-small original: un encoder-decoder transformer con atencion multi-cabeza que procesa espectrogramas Log-Mel de 80 canales y genera transcripciones autorregresivamente. No introduce modificaciones arquitectonicas respecto al modelo base; el valor anadido proviene del ajuste fino sobre datos especificos del ewe.

El entrenamiento se realizo sobre la porcion `ewe_asr` del corpus WAXAL (`google/WaxalNLP`), con 15.049 extractos de entrenamiento y 1.915 de validacion (submuestreados a 250 para validacion intermedia y parada temprana). Los audios originales (MP3 a 44,1 kHz estereo) se convirtieron a mono 16 kHz y se filtraron segmentos con transcripcion no vacia y duracion entre 1,5 y 30 s. Se aplico precision mixta FP16, tasa de aprendizaje 1e-4, 500 pasos de warmup, 3 epocas, tamano de lote efectivo de 16 (8 por GPU con 2 pasos de acumulacion de gradientes) y checkpointing de activaciones. El entrenamiento se ejecuto en una GPU NVIDIA Tesla T4 en Google Colab, lo que confirma que el ajuste es reproducible con recursos limitados.

## Capacidades

- Transcripcion automatica de voz en ewe para habla espontanea y habla leida.
- Procesamiento de audio de hasta 30 s por ventana, segun el diseno estandar de Whisper.
- Manejo de audio con ruido de fondo y cortes, dado que el corpus de entrenamiento contiene habla espontanea con esas caracteristicas.
- Compatibilidad con la libreria `transformers` (clases `WhisperProcessor` y `WhisperForConditionalGeneration`).
- Soporte de inferencia en FP16 y en CPU/GPU mediante el ecosistema estandar de Hugging Face.
- No se documenta soporte de tool calling, capacidades de agente, vision, audio de entrada multimodal ni modo de razonamiento explicito.

## Casos de uso

- Transcripcion de archivos orales en ewe: el modelo convierte grabaciones de entrevistas, historias orales o programas de radio en texto, facilitando su indexacion y preservacion digital. Su entrenamiento sobre habla espontanea lo hace adecuado para material no guionizado.
- Subtitulacion de contenido audiovisual en ewe: permite generar subtitulos automaticos para videos educativos o divulgativos, reduciendo el trabajo manual de transcripcion.
- Atencion al ciudadano en lengua local: integrado en un pipeline de ASR + traduccion, puede transcribir consultas habladas en ewe para su procesamiento posterior en servicios publicos o sanitarios.
- Investigacion linguistica: sirve para generar corpus anotados de ewe a partir de grabaciones de campo, agilizando el analisis fonetico y lexico.
- Indexacion y busqueda de audio: al transcribir grabaciones, permite construir indices de texto sobre archivos de audio para busqueda por palabras clave en archivos de medios.
- Prototipado de asistentes de voz para lenguas de bajos recursos: con 241,7 M de parametros cabe en GPUs de consumo, lo que facilita el desarrollo de demos y pruebas de concepto en entornos con recursos limitados.
- Educacion y accesibilidad: transcripcion de clases o materiales formativos en ewe para estudiantes con discapacidad auditiva o para generar apuntes automaticos.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto de evaluacion |
|---|---|---|
| WER | 30,2 % | Test filtrado de WAXAL (ewe), 1.891 extractos |
| CER | 9,6 % | Test filtrado de WAXAL (ewe), 1.891 extractos |

Las metricas se calcularon con normalizacion de texto (NFKC, minusculas, eliminacion de puntuacion y colapso de espacios en blanco). No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 0,5 GB de pesos, con overhead adicional de activaciones y buffers; en la practica, menos de 2 GB para lotes pequenos.
- GPU recomendadas: NVIDIA Tesla T4 (la usada en entrenamiento), RTX 3060/4060 o superiores; tambien funciona en A100/H100 sin aprovechar su capacidad.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 4 GB de VRAM (GTX 1650, RTX 3050, etc.).
- Opciones de despliegue: `transformers` (referencia), `pipeline` de Hugging Face, y potencialmente llama.cpp/Ollama si se generan pesos GGUF (no documentado por el autor); vLLM y TGI no estan confirmados para este checkpoint.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | Idiomas | Licencia | WER reportado |
|---|---|---|---|---|---|
| cheriftenga/whisper-small-ewe-v0.1 | 241,7 M | ventanas de 30 s | Ewe | CC-BY-4.0 / CC-BY-SA-4.0 | 30,2 % (WAXAL ewe) |
| openai/whisper-small | 244 M | ventanas de 30 s | 99 idiomas (ewe no incluido de forma nativa) | MIT | no disponible para ewe |
| openai/whisper-base | 74 M | ventanas de 30 s | 99 idiomas | MIT | no disponible para ewe |
| Modelos ASR multilingues comerciales (p. ej. MMS de Meta) | variable | variable | cientos de idiomas | variable | no disponible para ewe |

La comparacion directa con alternativas para ewe es limitada porque la mayoria de modelos ASR multilingues no publican WER especifico para esta lengua. El modelo se distingue por ser un ajuste fino especifico y por ofrecer metricas verificables sobre WAXAL.

## Limitaciones y advertencias

- Sesgo regional: el corpus WAXAL esta dominado por hablantes de Ghana; el rendimiento sobre variantes del ewe de Togo u otras regiones puede ser inferior.
- Calidad del audio: el entrenamiento usa habla espontanea con ruido de fondo y cortes, lo que puede degradar la transcripcion en condiciones acusticas muy distintas.
- Validacion de las transcripciones: el corpus no ha pasado por una doble validacion exhaustiva, por lo que las transcripciones de referencia pueden contener aproximaciones.
- Fuera de alcance: no esta disenado para lenguas distintas del ewe ni para entornos industriales criticos sin evaluacion y adaptacion local previas.
- Licencia ambigua: la model card menciona CC-BY-4.0 o CC-BY-SA-4.0, pero el campo de licencia del repositorio no esta cumplimentado; conviene confirmar los terminos antes de un uso comercial.
- Riesgo de alucinacion: como todo modelo generativo Seq2Seq, puede producir texto plausible no presente en el audio, especialmente en segmentos ruidosos o silenciosos.
- Idiomas: no se documenta soporte multilingue; el modelo esta especializado exclusivamente en ewe.
- Madurez: version 0.1 con 45 descargas y sin likes; no hay evidencia de uso en produccion ni de validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cheriftenga/whisper-small-ewe-v0.1
- Modelo base: https://huggingface.co/openai/whisper-small
- Repositorio del proyecto: https://github.com/cheriftenga/tg_nlp_toolkit
- Corpus WAXAL: https://huggingface.co/datasets/google/WaxalNLP
