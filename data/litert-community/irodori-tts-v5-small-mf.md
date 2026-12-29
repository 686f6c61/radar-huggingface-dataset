# litert-community/Irodori-TTS-v5-Small-MF

## Resumen
Irodori-TTS-v5-Small-MF para LiteRT es una conversión a formato TFLite del modelo de síntesis de voz japonesa Irodori-TTS-v5-Small-MF de Aratako, optimizada para inferencia en dispositivo (on-device) mediante LiteRT 2.5.0. El modelo genera audio a 48 kHz a partir de texto japonés, admite descripciones de estilo de habla y clonación de voz a partir de una grabación de referencia.

La relevancia de esta versión radica en su orientación a despliegue móvil: incluye una app Android en el repositorio y un script Python que sintetiza 5,1 segundos de voz en 1,3 segundos en una Galaxy S26 usando CPU con 4 hilos (una vez cargados los modelos), frente a los 13,2 segundos de la versión anterior. La mejora se logra mediante grafos de varias longitudes, pesos de 8 bits en el transformer de difusión y decodificación en coma flotante de 16 bits en ARM.

La ficha analiza la versión cuantizada y empaquetada para LiteRT; el modelo base aritmético es Aratako/Irodori-TTS-v5-Small-MF.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Text-to-speech con transformer de difusión (MeanFlow, 4 pasos) y decodificador DAC-VAE; integra codificador de texto, predictor de duración, transformer de difusión y decodificador |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de contexto textual); límites de entrada: 256 tokens de texto y 128 tokens de etiqueta de estilo |
| Tipos de cuantizacion | Pesos de 8 bits en el transformer de difusión; decodificador en float16 en ARM; resto de compuertas sin cuantizar especificada |
| Idiomas soportados | Japonés (ja) |
| Licencia | MIT |
| Formato de pesos | TFLite (LiteRT); archivos: text_encoder.tflite, duration_predictor.tflite, dit_meanflow.tflite, dacvae_decoder_250.tflite; caché de pesos preparada en `.xnnpack/` (1,5 GB) |
| Muestreo de audio | 48 kHz |
| Tamaño del repositorio | 3,9 GB |
| Librería | litert (ai-edge-litert 2.5.0) |

## Arquitectura y entrenamiento
El sistema se compone de cuatro redes TFLite: un codificador de texto, un predictor de duración, un transformer de difusión basado en MeanFlow destilado a 4 pasos y un decodificador DAC-VAE. El transformer de difusión utiliza pesos de 8 bits y el decodificador emplea float16 en procesadores ARM compatibles. Los grafos se exportan en varias longitudes para evitar que una frase corta pague el coste de una de 10 segundos, y las convoluciones transpuestas del decodificador se sustituyeron por convoluciones simples para acelerar la ejecución en CPU.

La versión MeanFlow fue destilada sin etiquetas de "Voice caption", por lo que no acepta una descripción del timbre de la voz; para controlar el timbre debe aportarse una grabación de referencia (`ref_wavs`). Sí se admite una descripción del estilo de habla (`style_caption`) o etiquetas en el texto como `[calm, measured narration]`. Los datos de entrenamiento (número de horas, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

## Capacidades
- Generación de voz japonesa a 48 kHz a partir de texto.
- Control del estilo de habla mediante descripción textual (límite de 128 tokens).
- Clonación de voz condicionada por una grabación de referencia (`ref_wavs` / `--ref-wav`).
- Etiquetas de estilo embebidas en el texto, como `[calm, measured narration]`.
- Generación determinista fijando semilla (`seed`); sin semilla, el script Python usa 0 y la línea de comandos sortea una.
- Ejecución en dispositivo (Android y escritorio Linux x86-64 / macOS Apple Silicon M-series) sin dependencia de red.
- App Android de referencia incluida en `android/` con botón de reproducción.
- Soporte de backend de inferencia: CPU por defecto; en la app Android, el transformer de difusión puede ejecutarse en GPU (`backend auto`); el decodificador permanece en CPU.

## Casos de uso
- **Lectura de textos largos en apps Android**: el modelo sintetiza frases de hasta 256 tokens y mantiene los modelos abiertos entre frases (`Runner`), reduciendo el coste por oración de 13,2 s a 1,3 s para 5,1 s de audio en CPU de Galaxy S26. Adecuado para lectores de pantalla o narración de noticias.
- **Asistentes de voz embebidos sin conexión**: al ejecutarse íntegramente en dispositivo con LiteRT, el modelo permite asistentes locales con latencia controlada (0,26 s para 1,2 s de voz en M4 Max CPU; 0,46 s para 5,1 s).
- **Clonación de voz de una referencia**: con `ref_wavs` o `--ref-wav` se reutiliza el timbre de una grabación para varias frases, útil en aplicaciones de accesibilidad donde el usuario desea conservar su voz.
- **Control de estilo para locución**: `style_caption` con descripciones como "落ち着いた、ゆっくりした話し方。" permite adaptar prosodia a contextos (narración lenta, instrucciones).
- **Audioguías y notificaciones en japonés**: el muestreo a 48 kHz y la generación determinista por semilla facilitan reproducir banners de voz consistentes y en caché.
- **Prototipado en escritorio**: el script Python `irodori_tts_litert.py` permite generar WAV en Linux x86-64 y macOS M-series sin GPU, con un pico de memoria de 7,2 GB.
- **Canalización de voz sin descripción**: sin `style_caption` ni `ref_wavs` el modelo elige el timbre según el texto y la semilla; adecuado para prototipos rápidos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad (MOS, MMLU, etc.) en la información disponible. La model card aporta mediciones de latencia y de compresión de salida:

**Latencia en Galaxy S26 (SM-S942Q), CPU 4 hilos, LiteRT 2.5.0, mediana de 5 ejecuciones, modelos abiertos:**

| Voz (s) | Texto a sonido (s) | Transformer 4 pasos (s) | Decodificador (s) |
|---:|---:|---:|---:|
| 1,2 | 0,93 | 0,16 | 0,50 |
| 1,9 | 0,64 | 0,14 | 0,46 |
| 3,0 | 1,02 | 0,27 | 0,71 |
| 3,9 | 1,36 | 0,29 | 0,98 |
| 5,1 | 1,35 | 0,29 | 1,01 |
| 5,8 | 2,14 | 0,68 | 1,41 |
| 8,3 | 2,71 | 0,64 | 2,01 |
| 10,2 | 6,67 | 2,62 | 4,00 |

Carga de modelos: 3,4 s en el primer arranque de la app y 3,1 s en arranques posteriores.

**Comparativa Mac M4 Max CPU, LiteRT 2.5.0 (mediana de 7 ejecuciones, modelos abiertos, frente a la versión anterior que reabría modelos por frase):**

| Voz (s) | Versión anterior (s) | Versión actual (s) |
|---:|---:|---:|
| 1,2 | 3,23 | 0,26 |
| 1,9 | 3,17 | 0,27 |
| 3,9 | 3,19 | 0,46 |
| 5,1 | 3,24 | 0,46 |
| 7,6 | 3,22 | 0,88 |

**Calidad por reconocimiento (Whisper large-v3-turbo, 40 frases japonesas, 644 caracteres):** 5 caracteres erróneos con pesos de 16 bits frente a 6 con pesos de 8 bits. La comparación de formas de onda entre versiones (26 peticiones en x86, una con descripción y una con grabación) muestra la misma duración y acuerdo de 71 dB o superior.

## Requisitos de hardware
- **Memoria en ejecución**: el script Python alcanzó un pico de 7,2 GB en escritorio; la app Android, 6,5 GB en Galaxy S26.
- **Almacenamiento**: 3,9 GB para el repositorio; caché de pesos preparada de 1,5 GB en `.xnnpack/`.
- **CPU**: el script y la app usan CPU por defecto; 4 hilos recomendados (la app usa 4 hilos).
- **GPU**: en la app Android se puede delegar el transformer de difusión a GPU con `backend auto`; con los archivos anteriores una frase pasó de 13,2 s a 25,4 s por el coste de carga, y los archivos nuevos no se probaron en GPU. El decodificador siempre ejecuta en CPU.
- **Plataformas probadas**: Linux x86-64, macOS con M4 Max (script); Galaxy S26 (app Android).
- **Requisitos de Python**: Python 3.11 o superior; dependencias `ai-edge-litert==2.5.0`, `numpy`, `soundfile`, `tokenizers<1`, `huggingface_hub`.
- **No cabe en GPUs de consumo con holgura para todas las etapas**: no hay datos publicados de VRAM para GPU de consumo; el requisito de memoria indicado por el autor (7,2 GB pico) se refiere a memoria del proceso.
- **Latencia y throughput estimados**: ver tabla de rendimiento; ratio aproximado de 0,26 s por segundo de audio en M4 Max y 1,3 s por 5,1 s de voz en Galaxy S26.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto/entrada | Licencia | Despliegue | Estado |
|---|---|---|---|---|---|
| litert-community/Irodori-TTS-v5-Small-MF | no disponible | 256 tokens de texto, 128 de estilo | MIT | LiteRT (TFLite), Android, Python | Disponible |
| litert-community/Irodori-TTS-v5-Small (40 pasos) | no disponible | no disponible | MIT | LiteRT | Disponible; admite descripción de timbre (Voice caption), según la model card |
| Aratako/Irodori-TTS-v5-Small-MF | no disponible | no disponible | MIT | Modelo base original; guía en GitHub | Disponible |
| Versión anterior de litert-community (archivos previos) | no disponible | no disponible | MIT | LiteRT | Reemplazada; 13,2 s por 5,1 s de voz en Galaxy S26 |

La comparativa se limita a las variantes del mismo sistema; no se ofrecen otros modelos TTS comparables en la información disponible.

## Limitaciones y advertencias
- **Sólo japonés**: el modelo está entrenado únicamente para japonés (`language: ja`).
- **Sin control de timbre por texto**: la versión MeanFlow destilada no acepta descripciones de la voz; para fijar un timbre hay que proporcionar una grabación de referencia o usar la variante de 40 pasos.
- **Límites de entrada**: el texto se trunca o falla si supera 256 tokens; la descripción de estilo supera el límite en 128 tokens.
- **Consumo de memoria elevado**: 7,2 GB en escritorio y 6,5 GB en Galaxy S26; el proceso puede morir si falta memoria.
- **Sin evaluación humana**: las comprobaciones de calidad se basan en comparaciones numéricas y reconocimiento automático (Whisper), no en pruebas de escucha perceptiva.
- **Determinismo**: con pesos de 8 bits el mismo texto y semilla ya no producen el mismo resultado que con los pesos de 16 bits previos.
- **Dependencia de backend**: GPU no validada con los archivos nuevos; el decodificador permanece en CPU.
- **Licencia MIT**: permite uso comercial y modificación; no obstante, la clonación de voz conlleva riesgos legales y éticos en varios países.
- **Riesgo de alucinación en síntesis**: no aplica como en LLM, pero el texto fuera de dominio o mal tokenizado puede degradar la inteligibilidad.

## Enlaces
- Hugging Face: https://huggingface.co/litert-community/Irodori-TTS-v5-Small-MF
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v5-Small-MF
- Variante 40 pasos con Voice caption: https://huggingface.co/litert-community/Irodori-TTS-v5-Small
- Guía de inferencia del proyecto original: https://github.com/Aratako/Irodori-TTS/blob/main/docs/inference.md
- LiteRT: https://ai.google.dev/edge/litert
- Referencia arXiv: arxiv:2612.20156 (citado en los tags del modelo)
