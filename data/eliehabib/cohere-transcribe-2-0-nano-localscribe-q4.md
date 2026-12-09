# eliehabib/cohere-transcribe-2.0-nano-localscribe-q4

## Resumen

Cohere Transcribe 2.0 Nano — Local Scribe Compact Q4 es una distribucion cuantizada a 4 bits del modelo de reconocimiento automatico del habla (ASR) CohereLabs/cohere-transcribe-2.0-nano, publicada por eliehabib. El paquete esta pensado especificamente para Local Scribe sobre Apple Silicon (macOS 14.2+), con tensores alineados a 16 KiB que se mapean directamente en buffers de la GPU Metal sin conversion en el arranque. El bundle completo pesa 254,4 MB (weights.bin, index.json y vocab.json), frente a los 885,8 MB de la version FP16, lo que supone una reduccion de 3,48x.

El modelo base lo desarrolla Cohere Labs bajo licencia Apache 2.0 y cubre 14 idiomas: ingles, arabe, frances, aleman, espanol, italiano, portugues, neerlandes, polaco, griego, chino, japones, coreano y vietnamita, con deteccion automatica de idioma mediante el flag `--lang auto`. La ficha se centra en esta variante cuantizada, que conserva la calidad del original: el autor reporta 0/67 diferencias visibles y 0/53 en el conjunto de validacion (holdout) en ingles y arabe humano real (FLEURS) frente a la linea base FP16, es decir, una regresion de WER del 0,00 %.

Su relevancia practica es la transcripcion local en equipos de consumo Apple: el modelo cabe en un repo de 0,3 GB, arranca en 14,8 ms p50 (medido sobre 6,4 s de audio en un M5 Max con Metal 3.1) y evita cualquier dependencia de servicios en la nube. No obstante, la informacion disponible es escasa: no se publican parametros, arquitectura detallada ni benchmarks estandar, por lo que muchos campos de esta ficha quedan marcados como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de Cohere Labs; encoder y decoder con atencion, segun los nombres de tensor q4_k64 y q4_g32) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits: encoder q4_k64 y decoder q4_g32; pesos alineados a 16 KiB para mmap en Metal |
| Idiomas soportados | en, ar, fr, de, es, it, pt, nl, pl, el, zh, ja, ko, vi (14 idiomas, deteccion automatica) |
| Licencia | Apache 2.0 |
| Formato de pesos | weights.bin, index.json y vocab.json (bundle propietario de Local Scribe, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base CohereLabs/cohere-transcribe-2.0-nano. Los nombres de los tensores cuantizados indican una estructura encoder-decoder: el encoder emplea cuantizacion q4_k64 y el decoder q4_g32, ambos con bloques de 4 bits. Esta variante no reentrena ni modifica los pesos originales: aplica cuantizacion post-entrenamiento y los empaqueta en un bundle optimizado para mmap directo en buffers de Metal, con alineacion de 16 KiB para evitar copias intermedias al arrancar.

Tampoco se especifican el volumen de datos de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO; al tratarse de un modelo ASR, lo habitual seria entrenamiento supervisado sobre pares audio-transcripcion, pero este dato no aparece en la informacion proporcionada. La innovacion destacable de esta distribucion es el empaquetado: la conversion a 4 bits se valida contra FP16 con 0/67 y 0/53 diferencias en ingles y arabe (FLEURS), y el arranque sin conversion permite latencias de 14,8 ms p50 sobre 6,4 s de audio en un M5 Max con Metal 3.1.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en 14 idiomas: en, ar, fr, de, es, it, pt, nl, pl, el, zh, ja, ko y vi.
- Deteccion automatica de idioma mediante el flag `--lang auto`.
- Ejecucion local en Apple Silicon con aceleracion Metal (macOS 14.2+), sin conexion a servicios externos.
- Carga rapida mediante mmap de tensores alineados a 16 KiB, sin conversion en el arranque.
- Bundle compacto de 254,4 MB que facilita su distribucion y uso en equipos con almacenamiento limitado.
- No se documentan capacidades de traduccion, diarizacion de hablantes, marcas de tiempo, tool calling ni agentes; no disponibles.

## Casos de uso

- Transcripcion de reuniones en local: el modelo convierte audio de reuniones en texto sin enviar datos a la nube, lo que encaja en entornos con requisitos de privacidad y en equipos Mac con GPU Metal.
- Subtitulado de contenido audiovisual multilingue: con 14 idiomas y deteccion automatica, se puede procesar material en espanol, ingles, arabe o japones con un unico pipeline y el flag `--lang auto`.
- Dictado y notas de voz en aplicaciones de escritorio para macOS: el bundle de 254,4 MB y el arranque sin conversion (14,8 ms p50) permiten integrarlo en apps ligeras sin penalizar el tiempo de inicio.
- Investigacion en ASR multilingue: sirve como linea base cuantizada para comparar calidad frente a FP16 en idiomas como arabe o griego, donde los recursos suelen ser escasos.
- Procesamiento por lotes de archivos de audio en estaciones de trabajo Apple: la reduccion de 3,48x en tamano y la carga via mmap facilitan ejecutar transcripciones largas en equipos de consumo.
- Prototipado rapido de funcionalidades de voz: al ser un paquete pequeno y con licencia Apache 2.0, se puede incorporar en demos y pruebas de concepto sin infraestructura GPU dedicada.
- Transcripcion de entrevistas y material de campo en ciencias sociales: el procesamiento local evita subir grabaciones sensibles y cubre entrevistas en varios idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (WER sobre LibriSpeech, MMLU u otros) en la informacion disponible. El autor solo reporta las siguientes metricas de validacion de la cuantizacion:

| Metrica | Resultado |
|---|---|
| Tamano del bundle | 254,4 MB frente a 885,8 MB en FP16 (3,48x menor) |
| Diferencias visibles frente a FP16 | 0/67 (ingles y arabe FLEURS) |
| Diferencias en holdout frente a FP16 | 0/53 |
| Regresion de WER | 0,00 % |
| Latencia de arranque | 14,8 ms p50 sobre 6,4 s de audio (M5 Max, Metal 3.1) |

## Requisitos de hardware

- VRAM/ memoria unificada: el bundle ocupa 254,4 MB en disco; la memoria necesaria en inferencia no se especifica, pero al mapearse directamente en buffers Metal el consumo sera del orden del tamano de los pesos mas el estado de activacion.
- Plataforma: Apple Silicon con macOS 14.2 o superior y Metal 3.1 (medicion realizada en un M5 Max).
- GPU recomendadas: chips Apple Silicon (serie M); no se documenta soporte para GPU NVIDIA, AMD ni CPU x86.
- Cabe en GPU de consumo: si, en equipos Apple Silicon; no hay datos para GPU dedicadas de consumo como RTX 4090.
- Opciones de despliegue: Local Scribe sobre Metal; no se documentan vLLM, llama.cpp, Ollama ni TGI para este formato de pesos.
- Latencia y throughput: 14,8 ms p50 de arranque sobre 6,4 s de audio en M5 Max; no se publican cifras de throughput en tiempo real ni de latencia por segundo de audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano Local Scribe Q4 (esta ficha) | no disponible | no disponible | 14 | Apache 2.0 | bundle Local Scribe (4 bits) | Hugging Face, 0 descargas |
| CohereLabs/cohere-transcribe-2.0-nano (FP16) | no disponible | no disponible | 14 | Apache 2.0 | pesos originales FP16 | Hugging Face (modelo base) |
| Whisper (variantes de OpenAI) | no disponible en esta busqueda | no disponible | multilingue | licencia segun variante | safetensors, GGUF, etc. | amplia |
| Otros modelos ASR cuantizados para Apple Silicon | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion cuantitativa con alternativas no puede realizarse con la informacion proporcionada; solo se dispone del contraste directo con la version FP16 del mismo modelo base.

## Limitaciones y advertencias

- Informacion tecnica incompleta: no se publican parametros, contexto, arquitectura detallada ni composicion del entrenamiento, lo que dificulta evaluar su idoneidad frente a otras alternativas.
- Validacion limitada: la comprobacion de calidad frente a FP16 se limita a ingles y arabe (FLEURS); no hay evidencia publicada para el resto de idiomas, incluido el espanol.
- Dependencia de plataforma: el bundle esta disenado para Apple Silicon y Metal (macOS 14.2+); no es portable a otros entornos sin reconversion.
- Formato propietario: los pesos no estan en safetensors ni GGUF, por lo que no se pueden cargar directamente en frameworks estandar como transformers, llama.cpp o vLLM.
- Riesgo de alucinacion y errores de transcripcion: como todo modelo ASR, puede producir texto incorrecto en audio con ruido, acentos marcados o vocabulario tecnico; no se documentan tasas de error por idioma.
- Sesgos: no se dispone de informacion sobre sesgos demograficos, dialectales o de dominio.
- Licencia: Apache 2.0 permite uso comercial, pero se debe mantener la atribucion a Cohere Labs y revisar los terminos del modelo base.
- Madurez: el repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (9 de diciembre de 2026), por lo que carece de validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/eliehabib/cohere-transcribe-2.0-nano-localscribe-q4
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales sobre esta variante.
