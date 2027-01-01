# litert-community/Irodori-TTS-v5-Small-MF

## Resumen

Irodori-TTS-v5-Small-MF es un modelo de texto a voz (TTS) en japones desarrollado originalmente por Aratako y convertido a LiteRT/TFLite por la comunidad litert-community para su ejecucion en dispositivos. Sintetiza voz a 48 kHz a partir de texto japones, con soporte de descripcion de estilo de habla (caption) y clonacion de voz a partir de una grabacion de referencia.

El modelo emplea una arquitectura de difusion con un transformer (DiT) destilado con MeanFlow, acompanado de un predictor de duracion y un decodificador/encoder DAC-VAE. Esta version "MF" (MeanFlow) esta destilada para generar audio en 4 pasos de difusion, lo que reduce drasticamente la latencia frente a la version de 40 pasos. Los pesos se distribuyen como ficheros TFLite cuantizados para inferencia en CPU de movil.

Es relevante ahora porque demuestra TTS de alta calidad con clonacion de voz ejecutandose completamente en un telefono Android: en un Galaxy S26 sintetiza 5,1 segundos de voz en 1,35 segundos en CPU con 4 hilos, con apertura de modelos de unos 3 segundos. Esto lo posiciona como una opcion practica para aplicaciones de voz offline y con privacidad local. El repositorio ocupa 3,9 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion con transformer (DiT) destilado con MeanFlow, con DAC-VAE y predictor de duracion |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (limite de 256 tokens de texto y 128 tokens de caption descriptivo) |
| Tipos de cuantizacion | Cuantizacion TFLite (formato de pesos de LiteRT); esquema exacto no disponible |
| Idiomas soportados | Japones (ja) |
| Licencia | MIT |
| Formato de pesos | TFLite (LiteRT); pesos preparados en tiempo de ejecucion con XNNPACK en `.xnnpack/` (1,5 GB) |

## Arquitectura y entrenamiento

El pipeline es de sintesis por difusion: un codificador de texto (`text_encoder.tflite`), un predictor de duracion (`duration_predictor.tflite`), un transformer de difusion (`dit_meanflow.tflite`) y un decodificador DAC-VAE (`dacvae_decoder_250.tflite`), con un encoder DAC-VAE (`dacvae_encoder.tflite`) para extraer la voz de referencia. El transformer esta destilado con MeanFlow, una tecnica de destilacion que permite muestrear en 4 pasos; segun la model card, la destilacion se ha hecho sin captions de voz, por lo que no acepta descripciones sobre la voz en si (solo estilo de habla). El audio de salida es de 48 kHz.

Los detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada. La model card indica que la distillation MeanFlow admite un `seed` para variar la voz resultante cuando no se aporta una grabacion de referencia, y que para mantener la misma voz en varias frases conviene proporcionar una grabacion. El texto puede incluir etiquetas de estilo como `[calm, measured narration]`.

## Capacidades

- Sintesis de voz en japones a 48 kHz a partir de texto.
- Clonacion de voz a partir de una grabacion de referencia (`ref_wavs` en Python, `--ref-wav` en CLI).
- Control de estilo de habla mediante una descripcion corta en linguaje natural (`style_caption`, `--style-caption`), con un limite de 128 tokens.
- Generacion determinista con semilla: sin `seed` Python usa 0; en linea de comandos se sortea una nueva.
- Soporte de etiquetas de estilo en el texto, como `[calm, measured narration]`.
- Ejecucion en CPU en dispositivos Android mediante LiteRT y en escritorio (Linux x86-64, macOS con Apple Silicon).
- Control de la longitud del audio generado en bloques de 5 o 10 segundos para acotar memoria.

## Casos de uso

- Lectura de textos en una aplicacion movil offline: el modelo sintetiza frases en un telefono Android sin red; en un Galaxy S26 genera 5,1 s de audio en 1,35 s en CPU, apto para lectura de articulos o noticias.
- Asistentes de voz embebidos: con 3,1 s de apertura de modelos y 1,8 s por frase tras la primera, permite respuestas habladas de baja latencia sin depender de la nube.
- Clonacion de voz personal en dispositivos: la grabacion de referencia (de 4 a 30 s) permite dar al asistente la voz del usuario, util para libros hablados personales o mensajes de voz.
- Narracion con estilo controlado: la descripcion de estilo permite ajustar el tono a un contexto (por ejemplo, narracion calmada y pausada) sin reentrenar, ideal para audiolibros o tutoriales.
- Accesibilidad: sintetizar respuestas para personas con discapacidad visual en aplicaciones locales, con privacidad por no enviar texto a servidores externos.
- Integracion en aplicaciones Android nativas: el repositorio incluye la fuente de una app (`android/`) que sintetiza texto introducido por el usuario, sirviendo de plantilla para proyectos de voz on-device.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, etc.) en la informacion disponible; al ser un modelo TTS no son aplicables los benchmarks estandar de LLM. Si se proporcionan metricas de velocidad en la model card:

| Longitud de voz | Texto a sonido | Transformer (4 pasos) | Decoder |
|---:|---:|---:|---:|
| 1,2 s | 0,93 s | 0,16 s | 0,50 s |
| 3,0 s | 1,02 s | 0,27 s | 0,71 s |
| 5,1 s | 1,35 s | 0,29 s | 1,01 s |
| 8,3 s | 2,71 s | 0,64 s | 2,01 s |
| 10,2 s | 6,67 s | 2,62 s | 4,00 s |

Medidas en Galaxy S26 (SM-S942Q), app 1.1, build debug, CPU con 4 hilos, LiteRT 2.5.0. Con voz clonada o descripcion de estilo (app 1.2, release, 2026-12-30), la primera frase tarda entre 6,4 y 12,4 s incluyendo apertura de modelos y lectura de la grabacion, y las frases siguientes entre 1,7 y 3,2 s (frases de 4 s) o entre 7,4 y 8,7 s para textos mas largos.

## Requisitos de hardware

- Memoria: el script llego a ocupar 7,2 GB en pico en un Mac para texto solo; en una maquina x86, una grabacion o una descripcion anaden de 1,3 a 2,1 GB. En el Galaxy S26 la app ocupo hasta 7,4 GB con swap.
- VRAM estimada: no disponible (la ejecucion de referencia es en CPU); el repo pesa 3,9 GB.
- GPU: la app Android puede asignar el transformer de difusion a GPU con `backend auto`; el decodificador siempre corre en CPU. Con los ficheros antiguos, la GPU fue mas lenta (25,4 s frente a 13,2 s) por la carga; los ficheros nuevos no se han probado en GPU.
- Cabida en consumer GPU: no aplica en la configuracion por defecto (CPU on-device); no disponible para configuracion GPU de escritorio.
- Opciones de despliegue: LiteRT (`ai-edge-litert==2.5.0`), script Python `irodori_tts_litert.py`, app Android con codigo fuente en `android/`, y XNNPACK para pesos preparados.
- Latencia y throughput: segun la tabla de rendimiento anterior; la apertura de modelos tarda 3,4 s en el primer inicio de la app y 3,1 s despues (app 1.1), frente a 13,2 s de procesamiento para 5,1 s de voz en la version anterior.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Irodori-TTS-v5-Small-MF (LiteRT) | TTS por difusion, destilado MeanFlow (4 pasos) | no disponible | 256 tokens de texto / 128 de caption | hindi... solo japones | MIT | TFLite en Hugging Face, app Android |
| Irodori-TTS-v5-Small (LiteRT) | TTS por difusion (40 pasos) | no disponible | no disponible | japones | MIT | TFLite en Hugging Face (fuente: model card) |
| Irodori-TTS-v5-Small-MF (original, Aratako) | TTS por difusion, modelo base | no disponible | no disponible | japones | MIT (segun base_model) | Hugging Face (modelo base) |

No hay datos de benchmark comparativos disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta japones; no esta entrenado para otros idiomas.
- No acepta descripciones de la voz en si: la destilacion MeanFlow se hizo sin captions de voz. Para controlar la voz hay que aportar una grabacion o usar el modelo de 40 pasos.
- Limites de longitud: 256 tokens de texto y 128 tokens para la descripcion de estilo; superarlos produce errores.
- Alto uso de memoria: hasta 7,4 GB con swap en un telefono, y 7,2 GB en pico en escritorio; puede provocar el cierre del proceso en dispositivos con poca RAM.
- El decodificador siempre corre en CPU; el rendimiento en GPU es incierto (con versiones anteriores fue peor).
- Riesgo de alucinacion y sesgos: no hay informacion de evaluacion; al ser un modelo generativo de voz, la calidad y la fidelidad de la clonacion pueden degradarse con grabaciones cortas o ruidosas.
- Uso comercial: la licencia MIT lo permite, con la obligacion de mantener el aviso de copyright; no hay datos de restricciones adicionales del modelo base.
- La model card advierte de un cambio el 30 de diciembre de 2026: quien descargase antes de esa fecha debe volver a bajar `android/`, `irodori_tts_litert.py` y `dacvae_encoder.tflite`, por un problema de memoria con clonacion de voz.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/Irodori-TTS-v5-Small-MF
- Modelo base original: https://huggingface.co/Aratako/Irodori-TTS-v5-Small-MF
- Guia de inferencia del modelo original: https://github.com/Aratako/Irodori-TTS/blob/main/docs/inference.md
- Version de 40 pasos para LiteRT: https://huggingface.co/litert-community/Irodori-TTS-v5-Small
- LiteRT: https://ai.google.dev/edge/litert
- Paper referenciado (arXiv:2612.20156): https://arxiv.org/abs/2612.20156
