# ampixa/rani-asr

## Resumen

Rani ASR es un modelo de reconocimiento automatico del habla (ASR) especializado en nepalí (codigo ISO `ne`), desarrollado por el usuario ampixa y publicado en Hugging Face bajo el identificador `ampixa/rani-asr`. El modelo se distribuye en formato NeMo (NVIDIA) y emplea una arquitectura de tipo Conformer, el estandar de facto en ASR moderno por su combinacion de convoluciones locales y atencion global, que captura tanto patrones acusticos finos como dependencias de largo alcance en la señal de audio.

El modelo resuelve un problema concreto: la escasez de sistemas ASR de calidad para nepalí, un idioma con mas de 30 millones de hablantes pero con recursos limitados en comparacion con lenguas mayoritarias. Al estar empaquetado para la libreria NeMo, se integra directamente en pipelines de transcripcion basados en NVIDIA NeMo y en el ecosistema de despliegue de NVIDIA (Riva, Triton).

Es relevante ahora por su especializacion linguistica y por su formato de distribucion: un repositorio de 2,0 GB en pesos NeMo, con acceso restringido (gated) sujeto a una licencia propia (`rani-model-licence`), lo que obliga a aceptar condiciones antes de su descarga. No se dispone de informacion publica sobre el numero de parametros, el volumen de datos de entrenamiento ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (NeMo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; ventana de audio no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | nepalí (`ne`) |
| Licencia | rani-model-licence (licencia propia, acceso gated) |
| Formato de pesos | NeMo (`.nemo`); repo de 2,0 GB |

## Arquitectura y entrenamiento

La arquitectura es un Conformer, segun los tags del repositorio. El Conformer combina bloques convolucionales (que modelan estructura acustica local y son robustos a variaciones de habla) con mecanismos de auto-atencion (que capturan contexto temporal amplio). Es la base habitual de los modelos ASR de NVIDIA NeMo y encaja bien con tareas de transcripcion en idiomas de recursos medios.

No se dispone de informacion sobre el numero de parametros, el volumen de datos de entrenamiento, la composicion del corpus (horas de audio, dominio, calidad de transcripciones), ni sobre el uso de tecnicas como SpecAugment, speed perturbation, RLHF o decodificacion especulativa. Tampoco se detalla si el modelo es end-to-end con CTC, RNN-T o un hibrido, ni si incorpora un modelo de lenguaje externo para el rescoring. Toda esta informacion figura como no disponible en la ficha del repositorio.

## Capacidades

- Reconocimiento automatico del habla (transcripcion audio a texto) en nepalí.
- Integracion nativa con la libreria NeMo de NVIDIA, lo que permite cargarlo con las APIs estandar de ASR de NeMo.
- Compatible con pipelines de inferencia de NVIDIA (Riva, Triton) por su empaquetado `.nemo`.
- Capacidad multilingue limitada al nepalí; no se declaran otros idiomas.
- No se declaran capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento extendido; es un modelo puramente ASR.
- No se especifican capacidades de diarizacion, puntuacion automatica ni normalizacion de texto.

## Casos de uso

- Transcripcion de reuniones y entrevistas en nepalí: el modelo convierte audio de voz en texto para equipos que operan en Nepal, con la ventaja de estar especializado en el idioma y no depender de modelos multilingues genericos que suelen degradarse en lenguas de recursos medios.
- Subtitulado de contenido audiovisual: integrado en un pipeline NeMo, permite generar subtitulos para videos, podcasts o material educativo en nepalí, reduciendo el coste frente a la transcripcion manual.
- Atencion al cliente en centros de contacto: transcripcion de llamadas en nepalí para analitica de calidad, busqueda de palabras clave y generacion de resumenes posteriores mediante un LLM.
- Documentacion clinica o administrativa dictada: transcripcion de notas de voz en entornos donde el personal trabaja en nepalí, siempre con revision humana dada la ausencia de benchmarks publicos.
- Investigacion linguistica y creacion de corpus: generacion de transcripciones a escala para construir datasets de texto en nepalí, utiles para entrenar otros modelos (LLM, TTS, traduccion).
- Accesibilidad: conversion de audio a texto para personas con discapacidad auditiva en comunidades nepaloparlantes, desplegado en servidores con GPU NVIDIA mediante NeMo o Riva.
- Procesamiento por lotes de archivos de audio historicos o de archivo: el formato NeMo facilita scripts de inferencia por lotes sobre grandes colecciones de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No constan valores de WER (word error rate), CER ni comparaciones con otros modelos ASR para nepalí en la ficha del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision al no conocerse el numero de parametros. El repositorio pesa 2,0 GB, lo que sugiere que el modelo cabe holgadamente en GPUs de consumo, pero es una estimacion indirecta.
- GPU recomendadas: cualquier GPU NVIDIA compatible con NeMo; para produccion se suelen emplear A100, H100 o L4. Para pruebas, una RTX 3090 o RTX 4090 es suficiente si el modelo es de tamano moderado.
- Cabe en GPU de consumo: probablemente si, dado el tamano del repositorio (2,0 GB), aunque no se confirma en la documentacion.
- Opciones de despliegue: NVIDIA NeMo (libreria nativa), NVIDIA Riva, NVIDIA Triton Inference Server. No se declara soporte para llama.cpp, Ollama, vLLM ni TGI, que estan orientados a modelos de lenguaje y no a ASR NeMo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Arquitectura | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Rani ASR (ampixa) | nepalí | Conformer (NeMo) | no disponible | no disponible | rani-model-licence (gated) | Hugging Face, acceso restringido |
| Whisper (OpenAI) | multilingue (incluye nepalí) | Transformer encoder-decoder | 39M–1,55B segun variante | 30 s de audio por ventana | MIT | Abierto, ampliamente disponible |
| NVIDIA NeMo multilingual ASR | multilingue | Conformer / FastConformer | no disponible | no disponible | NVIDIA Open Model License | Abierto en NGC / Hugging Face |

Whisper sirve como referencia practica: es multilingue, incluye nepalí y su licencia MIT permite uso comercial sin restricciones adicionales, aunque su rendimiento en nepalí puede ser inferior al de un modelo especializado. Los modelos ASR multilingues de NVIDIA NeMo ofrecen una alternativa con la misma infraestructura de despliegue. No se dispone de datos de rendimiento de Rani ASR que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar la licencia `rani-model-licence` en Hugging Face antes de descargar los pesos.
- Licencia propia no estandar: al no ser una licencia OSI conocida, es imprescindible revisar las condiciones antes de cualquier uso comercial o redistribucion.
- Ausencia total de benchmarks publicos: no hay evidencia cuantitativa de calidad (WER/CER), por lo que no se recomienda produccion sin una evaluacion propia sobre datos representativos.
- Riesgo de alucinacion en ASR: los modelos de reconocimiento pueden generar texto plausible cuando el audio es ruidoso o ininteligible; se recomienda revision humana en dominios sensibles (clinico, legal).
- Cobertura linguistica unica: solo nepalí; no soporta code-switching con ingles u otros idiomas de forma declarada.
- Sesgos potenciales: al desconocerse el corpus de entrenamiento, no se puede evaluar el sesgo por dialecto, genero, edad o acento regional.
- Sin informacion sobre robustez a ruido, audio telefónico o habla espontanea.
- Popularidad muy baja (41 descargas, 2 likes): comunidad reducida, poco soporte y escasa validacion externa.
- Dependencia del ecosistema NeMo: el despliegue fuera de NVIDIA NeMo/Riva requiere conversion y no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ampixa/rani-asr
- Libreria NeMo (NVIDIA): https://github.com/NVIDIA/NeMo
- NVIDIA Riva: https://www.nvidia.com/en-us/ai-data-science/products/riva/
- NVIDIA Triton Inference Server: https://github.com/triton-inference-server/server
- Whisper (OpenAI), referencia multilingue: https://github.com/openai/whisper
