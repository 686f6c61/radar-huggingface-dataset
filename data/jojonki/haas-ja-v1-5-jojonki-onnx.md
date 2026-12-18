# jojonki/Haas-ja-v1.5-jojonki-ONNX

## Resumen

Haas-ja-v1.5-jojonki-ONNX es un modelo de reconocimiento automático del habla (ASR) en japones, derivado por fine-tuning de `third-intelligence/Haas-ja-v1.5` (629,0 M de parametros) y convertido a ONNX Runtime en precision `int8`. Lo publica el usuario jojonki y esta especializado en la voz de un unico hablante (`jojonki`), con dictado en susurros y microfono concreto (Ulanzi VibeKey AU05), por lo que es un modelo personal y no un ASR japones de proposito general.

La relevancia tecnica reside en su despliegue: funciona sin PyTorch ni NeMo, solo con `onnxruntime`, `numpy` y `soundfile`, y soporta reconocimiento offline, streaming con 0,8 s de latencia algoritmica (`chunk=2, right=8`), modos de salida `verbatim` e `intended` (eliminacion de muletillas), modo Focus con voiceprint (`speaker.onnx`) y vocabulario personalizado. El directorio `int8` ocupa 733 MiB, con `encoder_weights.bin` (625 MiB) compartido entre los grafos offline y streaming.

En evaluacion sobre grabaciones no vistas (Apple Silicon CPU, 6 hilos, greedy), el modelo reduce la tasa de error de lectura del 4,37 % al 1,29 % en `test` de 30 frases de voz normal y del 6,88 % al 3,40 % en 50 frases susurradas, respecto al base oficial `int8` en modo offline/`intended`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decoder TDT (Token-and-Duration Transducer); encoder de 24 capas |
| Parametros totales | 629,0 M (modelo base `third-intelligence/Haas-ja-v1.5`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ASR por chunks; streaming con `chunk=2, right=8`, 0,8 s de latencia) |
| Tipos de cuantizacion | `int8` (convertido con `ondevice.onnx.convert --precision int8`); existe variante `sherpa-onnx` cuantizada de 459 MB |
| Idiomas soportados | japones (`ja`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX Runtime (`encoder.onnx`, `encoder_stream.onnx`, `encoder_stream_fast.onnx`, `decoder_step.onnx`, `decoder_joint.onnx`, `speaker.onnx`) + `encoder_weights.bin` y `decoder.bin`; tokenizer y vocabulario en JSON |

## Arquitectura y entrenamiento

El modelo parte de `third-intelligence/Haas-ja-v1.5`, un ASR japones de 629,0 M de parametros con arquitectura FastConformer y decoder TDT. El fine-tuning se realizo actualizando exclusivamente las 24 capas del encoder, manteniendo congelados la Prediction Network, la Joint Network, las etiquetas de modo (`mode_tags`), el `speaker_embedder`, la `speaker_modulation` y todas las capas BatchNorm. La perdida utilizada fue TDT, con AdamW (`lr=1.0e-5`, cosine decay, warmup del 8 %, `weight_decay=1e-3`), batch efectivo de 16 y 10 epocas en una Colab L4 con `bf16-mixed`.

El conjunto de entrenamiento suma 1.498 audios: 216 frases de voz normal con 3 aumentos cada una (648 audios), 150 frases susurradas con 3 aumentos (450 audios) y una seleccion de 400 audios (aproximadamente 47 minutos) de `jojonki/lnlp-speech-ja`. Aunque el entrenamiento fue solo offline, la adaptacion con tasa de aprendizaje baja unicamente en el encoder mejoro sustancialmente el streaming: la tasa de error en voz susurrada bajo de 14,82 % a 3,56 % y en voz normal de 5,64 % a 1,31 %. La conversion a ONNX comparte `encoder_weights.bin` entre los grafos offline y streaming para evitar duplicar 625 MiB.

## Capacidades

- Reconocimiento de voz japones offline y en streaming (0,8 s de latencia algoritmica con `chunk=2, right=8`).
- Modos de salida `verbatim` (transcripcion literal) e `intended` (eliminacion de muletillas).
- Modo Focus con condicionamiento de hablante: registro de voiceprint on-device con `speaker.onnx`.
- Vocabulario personalizado (custom dictionary) para terminos propios.
- Adaptacion a dictado susurrado y a un microfono concreto.
- Ejecucion sin PyTorch ni NeMo, solo `onnxruntime`, `numpy` y `soundfile`.
- Entrada de audio a 16 kHz mono en `float32`.
- No soporta traduccion, vision, tool calling ni razonamiento multi-paso; es exclusivamente un modelo ASR.

## Casos de uso

- Dictado personal en escritorio: el modelo transcribe la voz del propio usuario en modo `intended` con eliminacion de muletillas, con 1,29 % de error en voz normal y 43 ms de tiempo de inferencia mediano, adecuado para escritura rapida en un editor.
- Dictado en susurros en entornos compartidos: entrenado especificamente con voz susurrada, alcanza 3,40 % de error en 50 frases, lo que permite dictar en oficinas o bibliotecas sin molestar.
- Integracion en aplicaciones de escritorio tipo KoeBoard: el formato ONNX y la API `OnnxTranscriber` permiten incrustar el reconocimiento en una app local sin dependencias de Python pesadas.
- Transcripcion en streaming de reuniones o notas de voz: el modo streaming con 0,8 s de latencia permite mostrar texto parcial mientras se habla.
- Filtrado por hablante en grabaciones propias: el modo Focus con `speaker.onnx` permite priorizar la voz registrada del usuario frente a otras voces del entorno.
- Reconocimiento con jerga tecnica: el vocabulario personalizado permite anadir nombres de proyectos, siglas o terminos que el modelo base no reconoce.
- Prototipado de pipelines ASR en ONNX Runtime: sirve como referencia de conversion `int8` con grafos offline y streaming compartiendo pesos.

## Benchmarks y rendimiento

Evaluacion sobre grabaciones no usadas en entrenamiento, en CPU Apple Silicon (6 hilos, greedy), con el mismo preprocesado que KoeBoard.

| Modelo / modo | Voz normal `test` 30 frases (error / exactas) | Voz normal `dev` 50 frases (error / exactas) | Susurro `test` 50 frases (error / exactas) | Tiempo mediano (susurro 50 frases) |
|---|---|---|---|---|
| v1.5 base (oficial `int8`, offline / `intended`) | 4,37 % / 12/30 | 6,94 % / 23/50 | 6,88 % / 19/50 | 42 ms |
| v1.5 base (oficial `int8`, stream 0,8 s / `intended`) | 4,57 % / 12/30 | 5,64 % / 24/50 | 14,82 % / 10/50 | no disponible (por chunks) |
| Este modelo (offline / `intended`) | 1,29 % / 20/30 | 1,72 % / 34/50 | 3,40 % / 32/50 | 43 ms |
| Este modelo (offline / `intended` + Focus) | 1,39 % / 19/30 | 1,47 % / 36/50 | 3,08 % / 32/50 | 44 ms |
| Este modelo (stream 0,8 s / `intended`) | 1,39 % / 19/30 | 1,31 % / 34/50 | 3,56 % / 29/50 | no disponible (por chunks) |

No se han publicado resultados de benchmarks estandar (como MMLU o HumanEval) en la informacion disponible; las cifras anteriores son evaluaciones propias del autor sobre su voz y su microfono.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el directorio `int8` ocupa 733 MiB en disco y el modelo puede ejecutarse en CPU sin GPU.
- GPU recomendadas: no disponibles; la evaluacion publicada se realizo en CPU Apple Silicon con 6 hilos.
- Cabe en GPU consumer: si, dado el tamano de 733 MiB en `int8`, aunque no se documentan pruebas en GPU concretas.
- Opciones de despliegue: ONNX Runtime mediante el runner `ondevice.onnx.run` de Haas-ASR (dependencias `onnxruntime`, `numpy`, `soundfile`); existe variante compatible con `sherpa-onnx` (KoeBoard, 459 MB) en `jojonki/Haas-ja-v1.5-jojonki-onnx-quantized`.
- Latencia y throughput: 43 ms de mediana en offline/`intended` y 44 ms con Focus, medidos en Apple Silicon CPU con 6 hilos; el streaming usa 0,8 s de latencia algoritmica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / streaming | Rendimiento (susurro `test`) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Haas-ja-v1.5-jojonki-ONNX (este) | 629,0 M (base) | Streaming 0,8 s | 3,40 % error, 32/50 exactas | Apache 2.0 | Hugging Face, ONNX `int8` 733 MiB |
| third-intelligence/Haas-ja-v1.5-ONNX (oficial) | 629,0 M (base) | Streaming 0,8 s | 6,88 % error, 19/50 exactas | Apache 2.0 | Hugging Face, ONNX `int8` |
| jojonki/Haas-ja-v1.5-jojonki-onnx-quantized | 629,0 M (base) | Compatible sherpa-onnx | no disponible | Apache 2.0 | Hugging Face, 459 MB |
| third-intelligence/Haas-ja-v1.5 (PyTorch) | 629,0 M | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de otros ASR japoneses en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo personal: fine-tuned para la voz, forma de hablar y microfono (Ulanzi VibeKey AU05) de un unico hablante; no garantiza mejoras con otras voces o entornos.
- Para ASR japones de proposito general debe usarse `third-intelligence/Haas-ja-v1.5-ONNX`.
- Sesgos conocidos: no disponibles; el entrenamiento con 1.498 audios de un solo hablante implica un sesgo fuerte hacia ese hablante y dominio.
- Riesgo de alucinacion: no disponible; en ASR, la tasa de error de lectura y las sustituciones de palabras son el riesgo principal, con 1,29 % a 3,40 % segun condicion.
- Limitaciones de idioma: solo japones; no soporta otros idiomas.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribucion y sin garantia.
- Caveats para produccion: el modo streaming tiene 0,8 s de latencia algoritmica; el modelo no incluye deteccion de actividad de voz ni diarizacion; la cuantizacion `int8` puede degradar ligeramente la precision frente a `bf16`; el repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/jojonki/Haas-ja-v1.5-jojonki-ONNX
- Modelo base: https://huggingface.co/third-intelligence/Haas-ja-v1.5
- Variante oficial ONNX: https://huggingface.co/third-intelligence/Haas-ja-v1.5-ONNX
- Variante sherpa-onnx: https://huggingface.co/jojonki/Haas-ja-v1.5-jojonki-onnx-quantized
- Repositorio Haas-ASR (runner ONNX): https://github.com/third-intelligence/Haas-ASR/tree/main/ondevice/onnx
- Dataset utilizado: https://huggingface.co/datasets/jojonki/lnlp-speech-ja
- Aplicacion KoeBoard: https://github.com/jojonki/KoeBoard
