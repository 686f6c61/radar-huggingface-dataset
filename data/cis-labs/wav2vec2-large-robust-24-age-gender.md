# Cis-Labs/wav2vec2-large-robust-24-age-gender

## Resumen

`wav2vec2-large-robust-24-age-gender` es un modelo de clasificación de audio desarrollado por Cis-Labs que estima la edad y el genero del hablante a partir de una senal de voz. Se construye sobre el checkpoint preentrenado `facebook/wav2vec2-large-robust` (318 millones de parametros, entrada a 16 kHz) y anade dos cabezas de clasificacion: una regresion de edad normalizada (0 a 1, multiplicada por 100 da anios) y una clasificacion de tres clases (mujer, hombre, nino).

Su principal valor practico es la compatibilidad directa con `audeering/wav2vec2-large-robust-24-ft-age-gender`: mantiene los mismos nombres y formas de tensores, el mismo codigo de clases y las mismas salidas, de modo que el codigo existente funciona simplemente cambiando el identificador del modelo. Ademas, sus resultados declarados mejoran de forma notable al modelo de referencia, especialmente en la deteccion de voces infantiles.

El modelo se distribuye con licencia Apache-2.0, pesa 2,5 GB en el repositorio y esta disponible en formato safetensors para la libreria transformers. Esta pensado para tareas de moderacion, analitica de audiencia, personalizacion de experiencias de voz y preprocesado de pipelines de reconocimiento de hablante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 (transformer convolucional + encoder de 24 capas) con dos cabezas de clasificacion lineal |
| Parametros totales | 317.542.020 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio a 16 kHz; ventana efectiva limitada por el encoder convolucional) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | en, ca, de, es, fr, ja |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers, pytorch) |

## Arquitectura y entrenamiento

La arquitectura es un Wav2Vec2 grande con extractor convolucional de caracteristicas y un encoder transformer de 24 capas, heredado del checkpoint `facebook/wav2vec2-large-robust`. Sobre el embedding medio (pooling temporal de 1024 dimensiones) se aplican dos cabezas: una regresion de un unico valor para la edad y una clasificacion de tres clases para genero y condicion infantil. La salida incluye tambien el embedding de 1024 dimensiones, lo que permite reutilizarlo como extractor de caracteristicas.

El entrenamiento combina cuatro corpora: Common Voice (CC0-1.0, seis idiomas), VCTK (CC-BY-4.0), speechocean762 (CC-BY-4.0, fuente de la clase infantil) y LibriTTS-R (CC-BY-4.0, solo para genero). La evaluacion se realizo sobre 33.943 clips retenidos de 5.053 hablantes no vistos, aunque el autor advierte que los hablantes de test provienen de los mismos corpus de entrenamiento. No se detalla en la informacion disponible el numero total de horas de audio, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a una tarea de clasificacion).

## Capacidades

- Estimacion de edad del hablante como valor continuo normalizado (0 a 1, x 100 = anios).
- Clasificacion de genero en tres clases: mujer, hombre y nino.
- Deteccion de voces infantiles con recall del 92,5% en el conjunto agregado.
- Extraccion de embeddings de 1024 dimensiones por clip de audio, utiles para tareas posteriores (verificacion de hablante, clustering, analitica).
- Soporte multilingue en seis idiomas: ingles, catalan, aleman, espanol, frances y japones.
- Compatibilidad directa con el codigo y las salidas de `audeering/wav2vec2-large-robust-24-ft-age-gender`.
- No dispone de tool calling, capacidades de agente, generacion de texto ni razonamiento multi-paso; es exclusivamente un modelo de clasificacion de audio.

## Casos de uso

- Moderacion de contenido de voz: clasificar clips como voz infantil antes de permitir acceso a funcionalidades restringidas por edad, usando la clase `child` con recall del 92,5%.
- Analitica de audiencia en plataformas de audio: agregar estimaciones de edad y genero por segmento para informes de demografia de oyentes, aprovechando el MAE de 6,95 anios.
- Personalizacion de asistentes de voz: adaptar tono, velocidad y contenido de la respuesta segun el perfil estimado del hablante en tiempo real.
- Enriquecimiento de transcripciones y datasets: anotar automaticamente corpus de audio con metadatos de edad y genero para entrenar otros modelos o para busqueda facetada.
- Preprocesado en pipelines de reconocimiento de hablante: usar los embeddings de 1024 dimensiones como caracteristicas de entrada en sistemas de verificacion o diarizacion.
- Investigacion en linguistica y ciencias sociales: analisis de corpus multilingues (en, ca, de, es, fr, ja) para estudios de variacion por edad y genero.
- Filtrado de calidad en grabaciones: detectar voces infantiles o perfiles demograficos concretos para enrutar muestras a revisores especializados.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Conjunto de evaluacion | MAE edad (anios) | Precision decada | UAR genero | Precision adulto F/M | Recall infantil |
|---|---|---|---|---|---|
| Hablantes retenidos, todas las fuentes | 6,95 | 0,4377 | 0,958 | 0,9773 | 0,925 |
| Common Voice 27.0 (habla leida) | 7,00 | 0,4358 | 0,9772 | 0,9782 | no disponible |
| VCTK 0.92 | 5,19 | 0,4896 | 0,9904 | 0,9896 | no disponible |
| speechocean762 | 4,56 | 0,5479 | 0,7493 | 0,9214 | 0,925 |
| LibriTTS-R | no disponible | no disponible | 0,9656 | 0,9627 | no disponible |

Comparacion declarada por el autor frente al modelo de referencia en el conjunto agregado: `audeering` 24L obtiene MAE de 9,68 anios, precision adulto F/M de 96,1% y recall infantil de 18,0%; `audeering` 6L obtiene 9,32 anios, 96,7% y 16,5% respectivamente.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,3 GB solo para pesos (318 M parametros x 4 bytes), mas activaciones; en la practica 2-3 GB.
- En fp16/bf16: alrededor de 0,65 GB de pesos; cabe holgadamente en GPUs consumer de 4 GB o mas.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090, A100, H100). Para lotes grandes o alto throughput, A100/H100 o RTX 4090.
- CPU: viable para inferencia de clips cortos, aunque con mayor latencia; util para despliegues de bajo volumen.
- Opciones de despliegue: transformers (pytorch), pipeline de `audio-classification`, endpoints de Hugging Face (tag `endpoints_compatible`). No se han publicado variantes GGUF para llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | MAE edad (agregado) | Precision adulto F/M | Recall infantil | Licencia |
|---|---|---|---|---|---|---|
| Cis-Labs/wav2vec2-large-robust-24-age-gender | 318 M | audio 16 kHz | 6,95 anios | 97,7% | 92,5% | Apache-2.0 |
| audeering/wav2vec2-large-robust-24-ft-age-gender | ~318 M | audio 16 kHz | 9,68 anios | 96,1% | 18,0% | no disponible en la informacion |
| audeering/wav2vec2-large-robust-6-ft-age-gender | ~318 M (6 capas) | audio 16 kHz | 9,32 anios | 96,7% | 16,5% | no disponible en la informacion |

La ventaja principal frente a las alternativas de audeering es la deteccion de voces infantiles, con un recall muy superior (92,5% frente a 18,0% y 16,5%), a costa de un modelo de 24 capas en lugar de 6. La compatibilidad binaria con el modelo de audeering facilita la migracion sin reescribir codigo.

## Limitaciones y advertencias

- Los hablantes del conjunto de test provienen de los mismos corpus de entrenamiento, lo que puede sobreestimar el rendimiento en dominios nuevos; el autor lo advierte explicitamente.
- El MAE de edad de 6,95 anios implica un error considerable para aplicaciones que requieran precision fina; la precision por decada es solo del 43,8%.
- El recall de genero cae al 74,9% en speechocean762, lo que sugiere sensibilidad al dominio y a la calidad de grabacion.
- Riesgo de sesgo demografico: el rendimiento puede variar segun acento, idioma, edad real y condiciones acusticas; no se documentan analisis de equidad por subgrupo.
- La clase `child` se aprende principalmente de speechocean762, un corpus de habla infantil en ingles; la generalizacion a otros idiomas no esta cuantificada.
- La salida de genero es una clasificacion binaria mas infantil, sin cubrir identidades no binarias; debe tratarse con cautela en productos orientados a usuarios.
- No se han publicado variantes cuantizadas (GGUF, ONNX) en la informacion disponible, lo que limita el despliegue en entornos sin PyTorch.
- La licencia Apache-2.0 permite uso comercial, pero los corpus de entrenamiento tienen licencias propias (CC0-1.0, CC-BY-4.0) que conviene revisar para cumplimiento.
- El modelo no genera texto ni razona; cualquier uso como "asistente" requeriria combinarlo con otro modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cis-Labs/wav2vec2-large-robust-24-age-gender
- Modelo base: https://huggingface.co/facebook/wav2vec2-large-robust
- Modelo de referencia (compatible): https://huggingface.co/audeering/wav2vec2-large-robust-24-ft-age-gender
- Codigo de entrenamiento y evaluacion: https://github.com/Cis-Labs-Hub/age-gender
- Guia de uso de audeering: https://github.com/audeering/w2v2-age-gender-how-to
- Paper de referencia citado en los tags: https://arxiv.org/abs/2306.16962
- Dataset VCTK: https://huggingface.co/datasets/kth-tmh/vctk
- Dataset speechocean762: https://huggingface.co/datasets/mispeech/speechocean762
- Dataset LibriTTS-R: https://huggingface.co/datasets/mythicinfinity/libritts_r
