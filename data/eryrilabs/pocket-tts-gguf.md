# EryriLabs/pocket-tts-GGUF

## Resumen

Pocket TTS es un modelo de síntesis de voz (text-to-speech) desarrollado por Kyutai y disenado para ejecutarse de forma eficiente en CPU. EryriLabs publica en este repositorio conversiones a formato GGUF del modelo base `kyutai/pocket-tts`, junto con los ficheros `mmproj` que contienen el codec Mimi y el codificador de hablante, lo que permite ejecutarlo directamente con el soporte nativo de Pocket TTS en `llama.cpp` (binario `llama-tts`).

El modelo ronda los 100 millones de parametros en la mayoria de variantes linguisticas (la variante francesa de 24 capas alcanza aproximadamente 300 millones), y el repositorio incluye un modelo completo por idioma: ingles, frances, aleman, italiano, portugues, espanol y gales. Los metadatos del Hub indican 79.623.168 parametros de pesos completos y un tamano total de repositorio de 2,4 GB.

Su relevancia actual radica en que ofrece sintesis de voz multilingue con clonacion de voz a partir de una referencia de audio, ejecutable en CPU a velocidades superiores al tiempo real (aproximadamente 5,5-6x en ingles y 2,9x en frances en un CPU de escritorio), sin necesidad de GPU. Ademas, la carpeta `welsh/` contiene un modelo entrenado desde cero por EryriLabs en gales, no una simple conversion de pesos de Kyutai.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (16 capas en la mayoria de idiomas; 24 capas en frances) con codec Mimi y codificador de hablante en el fichero mmproj |
| Parametros totales | 79.623.168 (metadatos del Hub); ~100M en la mayoria de variantes, ~300M en frances (24 capas) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16/F32 segun el convertidor, sin cuantizacion adicional |
| Idiomas soportados | en, fr, de, it, pt, es, cy |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (par modelo + mmproj por idioma) |

## Arquitectura y entrenamiento

Pocket TTS es un modelo de text-to-speech basado en transformer que Kyutai diseno para inferencia eficiente en CPU. Cada idioma se distribuye como un par de ficheros GGUF: el modelo principal y un fichero `mmproj` que empaqueta el codec Mimi y el codificador de hablante. El modelo genera audio a 24 kHz mono en WAV a aproximadamente 12,5 frames por segundo. La variante francesa proviene del checkpoint `french_24l` de Kyutai, con 24 capas en lugar de 16, lo que explica su mayor tamano (584 MB frente a 152 MB) y su menor factor de tiempo real.

La conversion se realizo con `convert_hf_to_gguf.py` de `llama.cpp` en el commit `9f0d017`, a partir de los checkpoints `languages/<nombre>` de `kyutai/pocket-tts` (frances desde `french_24l`), emitiendo tensores F16/F32 sin cuantizacion. La variante galesa (`welsh/`) es un modelo comunitario entrenado desde cero por EryriLabs con 173 horas de voz galesa con licencia abierta, usando la receta de Pocket TTS y el codec Mimi congelado de Kyutai; no contiene pesos de idioma de Kyutai. No se dispone de detalles sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Sintesis de voz multilingue en siete idiomas: ingles, frances, aleman, italiano, portugues, espanol y gales.
- Clonacion de voz a partir de un fichero de referencia de hablante (timbre), con la lengua fijada por los pesos del modelo.
- Ejecucion en CPU sin GPU, con soporte nativo en `llama.cpp` mediante el binario `llama-tts`.
- Salida de audio a 24 kHz mono en WAV a ~12,5 frames por segundo.
- Integracion con servidores compatibles con OpenAI (`POST /v1/audio/speech`) mediante `llama-tts-server`.
- Encadenamiento con modelos de audio de entrada (por ejemplo, Gemma 4 audio-in) para asistentes de voz locales, con ~1,3 s hasta el primer audio segun la documentacion del proyecto.
- Ajuste de temperatura de muestreo (la variante galesa esta ajustada a `--temp 0.3`).

## Casos de uso

- Asistentes de voz locales en CPU: el modelo sintetiza a 5,5-6x tiempo real en ingles en un CPU de escritorio, lo que permite construir asistentes de voz sin GPU; encadenado con un modelo de audio de entrada se obtiene un asistente completo con ~1,3 s hasta el primer audio.
- Lectura de texto en aplicaciones de accesibilidad: conversion de documentos o notificaciones a voz en siete idiomas con una referencia de hablante para personalizar el timbre, ejecutandose en equipos sin acelerador grafico.
- Generacion de audiolibros y narracion: sintesis por lotes de parrafos largos en varios idiomas; conviene dividir el texto en frases para evitar fallos de sonoridad en la variante galesa.
- Prototipado de interfaces conversacionales: el servidor compatible con OpenAI (`POST /v1/audio/speech`) permite sustituir APIs de TTS en desarrollo sin cambiar el codigo cliente.
- Doblaje y localizacion de contenido: un mismo clip de referencia en ingles controla correctamente todos los idiomas, lo que simplifica mantener un timbre coherente entre versiones linguisticas.
- Educacion y aprendizaje de idiomas: sintesis en frances, aleman, italiano, portugues, espanol y gales con voces personalizadas a partir de unos segundos de audio de referencia.
- Investigacion en TTS de bajos recursos: el modelo gales entrenado desde cero con 173 horas de audio sirve como referencia reproducible para idiomas con pocos datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card aporta mediciones de rendimiento de inferencia en lugar de metricas de calidad:

| Medicion | Valor |
|---|---|
| Factor de tiempo real, ingles (CPU de escritorio) | ~5,5-6x |
| Factor de tiempo real, frances (CPU de escritorio) | ~2,9x |
| Factor de tiempo real, gales en i9-13900K, 1 hilo | 0,65 |
| Factor de tiempo real, gales en i9-13900K, 8 hilos | 0,24 (~4x tiempo real) |
| WER de gales frente al original en PyTorch | igual dentro del ruido de muestreo |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso principal, ya que el modelo esta disenado para ejecutarse en CPU; no se dispone de cifras de VRAM para ejecucion en GPU.
- GPU recomendadas: no disponible; el proyecto enfatiza ejecucion en CPU sin GPU.
- Cabe en consumer GPU: no disponible; los ficheros son pequenos (152 MB por idioma, 584 MB frances, 613 MB gales), pero no se documenta despliegue en GPU.
- Opciones de despliegue: `llama.cpp` oficial (commit `9f0d017` o posterior) con el binario `llama-tts`; `llama-tts-server` para servidor HTTP compatible con OpenAI; edicion Jetson en `jetson-voice-assistant`.
- Latencia y throughput: ~5,5-6x tiempo real en ingles y ~2,9x en frances en CPU de escritorio; ~1,3 s hasta el primer audio en la cadena de asistente de voz con Gemma 4 audio-in segun la documentacion del proyecto; factor de tiempo real 0,24 en gales con 8 hilos en i9-13900K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EryriLabs/pocket-tts-GGUF | ~100M (~300M frances) | no disponible | en, fr, de, it, pt, es, cy | CC-BY-4.0 | GGUF para llama.cpp |
| kyutai/pocket-tts (base) | ~100M (~300M frances) | no disponible | en, fr, de, it, pt, es (segun repositorio base) | CC-BY-4.0 | Pesos originales en Hugging Face |
| Otras conversiones GGUF de Pocket TTS | no disponible | no disponible | no disponible | no disponible | GGUF sin mmproj, segun la model card |

La model card senala que existenen conversiones GGUF previas de Pocket TTS, pero que se distribuyen sin el proyector multimodal; segun el autor, estas son las primeras parejas completas modelo + `mmproj` que funcionan directamente con el soporte nativo de `llama-tts` en `llama.cpp`. No se dispone de datos de benchmarks comparativos con otros modelos TTS.

## Limitaciones y advertencias

- Un fichero de referencia de hablante es practicamente obligatorio: sin el, el modelo produce casi nada de audio.
- La referencia de voz solo aporta timbre; el idioma lo fijan los pesos del modelo.
- En espanol, evitar prompts que empiecen por `¡`: puede truncar la generacion tras una fraccion de segundo.
- La variante galesa falla una comprobacion de sonoridad en aproximadamente el 40% de las muestras, sobre todo en frases largas; conviene dividir el texto en frases, generar varias muestras y quedarse con la mejor, usando `--temp 0.3`.
- Los ficheros `mmproj` son por idioma (mismo tamano, pesos distintos): deben mantenerse emparejados con su modelo.
- Las voces de referencia deben ser propias o usarse con permiso.
- Licencia CC-BY-4.0: exige atribucion; no hay restriccion de uso comercial indicada en la informacion disponible.
- El proyecto se declara como lanzamiento independiente de hobby e investigacion, proporcionado "AS IS" y sin garantias; EryriLabs no es un proveedor comercial.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones de longitud de contexto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EryriLabs/pocket-tts-GGUF
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Voces de referencia: https://huggingface.co/kyutai/tts-voices
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Servidor compatible con OpenAI: https://github.com/dwain-barnes/llama-tts-server
- Edicion Jetson: https://github.com/dwain-barnes/jetson-voice-assistant
- Detalles de la variante galesa: `welsh/README.md` dentro del repositorio
- Paper referenciado en las etiquetas: arXiv:2509.06926
