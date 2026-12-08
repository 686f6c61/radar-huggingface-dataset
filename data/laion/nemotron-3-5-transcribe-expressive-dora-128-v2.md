# laion/Nemotron-3.5-Transcribe-Expressive-DoRA-128-v2

## Resumen

Nemotron-3.5-Transcribe-Expressive-DoRA-128-v2 es un adaptador PEFT de tipo DoRA (Weight-Decomposed Low-Rank Adaptation) desarrollado por LAION sobre el modelo de audio-LLM NVIDIA-Nemotron-3.5-Transcribe-30B-A4B. Su funcion no es transcribir palabras, sino anadir a la transcripcion una capa de informacion paralinguistica: identidad y solapamiento de hablantes, timestamps a nivel de palabra, descripciones del perfil vocal y de la interpretacion, y deteccion de sonidos no verbales (suspiros, sollozos, risas, gritos, carraspeos). El resultado es un "guion de director" completo en lugar de una simple linea de texto.

El adaptador pesa solo 58 MB y se carga sobre el modelo base de NVIDIA, de 30B parametros totales y 4B activos (arquitectura MoE), por lo que no es necesario duplicar los pesos completos. La version v2 corrige los dos problemas principales de la v1: las alucinaciones de "estudio insonorizado" (que aparecian en el 100% de los clips con ruido) y los bucles de repeticion en las descripciones de vocal bursts. Para ello se limpio el corpus de entrenamiento (715k captions reescritas con Gemma-4-12B) y se anadio un segundo componente, EARS-Medium Acoustic Burst Gate, que verifica acusticamente cada burst antes de mantenerlo.

La relevancia actual esta en que cubre un nicho poco atendido: la transcripcion expresiva multihablante con control de alucinaciones, util para doblaje, subtitulado enriquecido, generacion de datos TTS y analisis paralinguistico. Soporta ingles, aleman, frances, espanol y neerlandes, y se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador DoRA (PEFT) sobre audio-LLM transformer MoE (modelo base NVIDIA-Nemotron-3.5-Transcribe-30B-A4B) |
| Parametros totales | 58 MB de pesos del adaptador; modelo base de 30B parametros totales |
| Parametros activos | 4B (modelo base, arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en, de, fr, es, nl |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/DoRA); requiere el modelo base nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B |
| Componente auxiliar | EARS-Medium Acoustic Burst Gate (`ears_burst_gate.py`), basado en laion/humaneness-ears-base-medium, <1 GB de VRAM, ~0,4 s por clip, analisis a 50 Hz |

## Arquitectura y entrenamiento

El adaptador se entrena con DoRA de rango 128 sobre las capas del audio-LLM base de NVIDIA, que combina un encoder de audio con un transformer MoE de 30B parametros totales y 4B activos. El adaptador anade la capacidad de generar etiquetas estructuradas: marcadores de hablante con rangos temporales, caption completa del perfil vocal, caption por segmento, timestamps por palabra y descripciones de vocal bursts. El entrenamiento se realizo sobre aproximadamente 715k captions que fueron reescritas con Gemma-4-12B para describir exclusivamente la voz humana (~31 palabras por caption), eliminando las referencias a "estudio insonorizado" que provocaban alucinaciones en la v1.

La innovacion principal de la v2 es el gating acustico: en lugar de sustituir las descripciones del DoRA por etiquetas de 53 clases del clasificador EARS-Medium (lo que reducia la precision de caption de 3,67 a 2,73), se mantiene el texto generado y se usa EARS-Medium como verificador. Se eliminan bursts con `end <= start`, duracion inferior a 80 ms, solapamiento en clusters de spam, o sin evidencia acustica (`frame_p < 0,32` y `onset_p < 0,35` en una ventana de ±0,25 s). Tambien se elimino el contexto de speaker-ID por audio de referencia de la v1, lo que libera capacidad de atencion y mejora el ASR en 16,7 puntos porcentuales.

## Capacidades

- Transcripcion ASR multihablante con diarizacion, incluido solapamiento de voces.
- Timestamps a nivel de palabra en segundos, aptos para karaoke, subtitulos y alineacion TTS.
- Generacion de caption completa del perfil vocal (tono, ritmo, timbre, estado emocional) sin alucinar entorno fisico.
- Generacion de caption por segmento con indicaciones de interpretacion ("actuacion").
- Deteccion y descripcion de vocal bursts no verbales: suspiros, risas, sollozos, gritos, gemidos, jadeos, carraspeos.
- Verificacion acustica de bursts mediante EARS-Medium, con supresion de falsos positivos y bucles.
- Soporte multilingue en ingles, aleman, frances, espanol y neerlandes.
- Salida estructurada con marcado explicito de rangos temporales, facil de parsear.
- Capacidad de razonamiento sobre el contenido hablado heredada del modelo base (no documentada de forma especifica en la informacion disponible).

## Casos de uso

- Subtitulado enriquecido para cine y series: el modelo genera subtitulos con timestamps por palabra y marcas de sonidos no verbales, utiles para subtitulos descriptivos (SDH) y para accesibilidad de personas con discapacidad auditiva.
- Doblaje y localizacion: las captions por segmento indican emocion y forma de entrega, lo que sirve como guia para actores de doblaje o para sistemas TTS expresivos que necesiten prosodia dirigida.
- Generacion de datasets TTS: la alineacion palabra-timestamp y las descripciones de estilo permiten construir corpus de entrenamiento para sintesis de voz expresiva sin etiquetado manual.
- Analisis de llamadas y atencion al cliente: la diarizacion con solapamiento y la deteccion de emociones (frustracion, risa, suspiro) permiten enrutar o priorizar conversaciones y auditar calidad.
- Investigacion paralinguistica: el modelo produce anotaciones ricas y verificadas acusticamente, utiles para estudios de emocion, turnos de palabra y fenomenos no verbales en corpus multilingues.
- Accesibilidad y transcripcion de reuniones: la salida estructurada por hablante y con marcas temporales facilita la generacion de actas y la busqueda dentro de grabaciones largas.
- Moderacion de contenido en audio: la deteccion de gritos, llanto o tono elevado puede alimentar sistemas de alerta en plataformas de audio y podcasts.

## Benchmarks y rendimiento

| Metrica | v1 | v2 (DoRA-128 + EARS gate) |
|---|---|---|
| Alucinaciones de "estudio insonorizado" en clips con ruido | 8/8 (100%) | 0/28 (0,0%) |
| Precision de caption (sustitucion por etiquetas EARS) | no disponible | 2,73 |
| Precision de caption (DoRA + gating) | no disponible | 3,67 |
| Blind Audio-Judge Burst Quality | 3,52 | 4,20 |
| Estabilidad (escala 5) | no disponible | 4,70 |
| Precision (escala 5) | no disponible | 4,45 |
| Mejora de ASR respecto a v1 | referencia | +16,7 pp |
| Bucles de spam en bursts | presentes | 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, WER por idioma) en la informacion disponible.

## Requisitos de hardware

- El adaptador ocupa 58 MB, pero requiere cargar el modelo base de 30B parametros totales (4B activos por token).
- VRAM estimada para el modelo base en bf16: en torno a 60 GB; con cuantizacion de 8 bits, aproximadamente 30 GB; con 4 bits, en torno a 15-16 GB (estimacion orientativa, no confirmada en la informacion disponible).
- EARS-Medium Acoustic Burst Gate: menos de 1 GB de VRAM adicional y aproximadamente 0,4 s por clip.
- GPU recomendadas: A100 80 GB o H100 para bf16 sin cuantizar; A100 40 GB o RTX 4090 24 GB con cuantizacion de 8 o 4 bits.
- En GPU de consumo: posible en RTX 4090 24 GB y RTX 3090 24 GB con cuantizacion agresiva; no cabe en GPU de 8-12 GB incluso a 4 bits.
- Opciones de despliegue: carga mediante PEFT sobre el modelo base; servidores compatibles con el base (vLLM, TGI) segun soporte del modelo de NVIDIA; el gate EARS es un script Python independiente.
- Latencia y throughput: no disponibles para el conjunto completo; solo se documenta ~0,4 s por clip para el gate acustico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salida paralinguistica | Idiomas | Licencia |
|---|---|---|---|---|---|
| Nemotron-3.5-Transcribe-Expressive-DoRA-128-v2 | 30B totales / 4B activos + adaptador 58 MB | no disponible | Si (bursts, captions, diarizacion) | en, de, fr, es, nl | Apache 2.0 |
| Whisper large-v3 | 1,55B | 30 s por ventana | No (solo texto) | multilingue | MIT |
| NVIDIA-Nemotron-3.5-Transcribe-30B-A4B (base) | 30B totales / 4B activos | no disponible | No documentado | no disponible | no disponible en la informacion |
| Qwen-Audio / Qwen2-Audio | 7B-8B | variable | Parcial (audio captioning generico) | multilingue | Apache 2.0 (segun version) |

La ventaja diferencial frente a Whisper es la salida estructurada con emocion y bursts verificados; frente al modelo base, el adaptador anade la capa expresiva sin reentrenar el LLM completo.

## Limitaciones y advertencias

- El adaptador no funciona de forma autonoma: exige descargar y ejecutar el modelo base de 30B, con el coste de VRAM asociado.
- Solo cubre cinco idiomas (en, de, fr, es, nl); otros idiomas no estan soportados segun la informacion disponible.
- La calidad de la diarizacion en solapamientos mejora respecto a v1, pero no se documentan metricas DER (Diarization Error Rate) en la informacion disponible.
- El gating acustico puede eliminar bursts reales muy breves (<80 ms) o de baja energia, por diseno del umbral.
- Riesgo de alucinacion residual en las captions generadas por el LLM, aunque la v2 lo reduce drasticamente en el caso de entorno fisico.
- El modelo se publico con 0 descargas y 0 likes en el momento de la ficha; no hay validacion independiente de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base de NVIDIA antes de desplegar en produccion.
- No hay datos publicos de WER por idioma ni de rendimiento en dominios acusticamente dificiles (musica, ruido industrial).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/laion/Nemotron-3.5-Transcribe-Expressive-DoRA-128-v2
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B
- Clasificador acustico EARS: https://huggingface.co/laion/humaneness-ears-base-medium
- Demo interactiva (Space): https://huggingface.co/spaces/laion/Nemotron-3.5-Transcribe-Expressive-Explorer
- App interactiva directa: https://laion-nemotron-3-5-transcribe-expressive-explorer.static.hf.space/
