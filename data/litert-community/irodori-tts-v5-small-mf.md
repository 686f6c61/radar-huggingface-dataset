# litert-community/Irodori-TTS-v5-Small-MF

## Resumen

Irodori-TTS-v5-Small-MF for LiteRT es la conversión a LiteRT (`.tflite`, pesos en fp16) del modelo de síntesis de voz japonés Aratako/Irodori-TTS-v5-Small-MF, publicada por la comunidad litert-community para ejecución en dispositivo. El modelo es una destilación MeanFlow de Irodori-TTS-v5-Small: genera habla en 4 pasos de muestreo por defecto, con una llamada al transformer de difusión por paso, y devuelve audio a 48 kHz.

La entrada es texto (admite etiquetas), opcionalmente acompañado de audio de referencia para clonación de voz y de una «Style caption» descriptiva. No acepta «Voice caption», porque la destilación MeanFlow se realizó sin ese condicionamiento. La relevancia de esta versión radica en que permite inferencia local en teléfonos Android (arm64-v8a, Android 8.0 / API 26 o superior) mediante la API `CompiledModel` de LiteRT 2.4.1, y también en CPU Linux x86-64 con un runner en Python, sin depender de infraestructura en la nube.

El repositorio ocupa aproximadamente 2,5 GB, está publicado bajo licencia MIT y solo declara soporte para japonés (`ja`). Es un modelo orientado a TTS y clonación de voz en dispositivo, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (destilación MeanFlow) junto con codificador de texto y códec de audio; grafos LiteRT |
| Parametros totales | no disponible (el repo ocupa 2,5 GB con pesos fp16 y grafos `.tflite`) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | Entrada de texto limitada a 256 tokens; «Style caption» limitada a 128 tokens; audio de referencia hasta 30 s por archivo y 30 s en total |
| Tipos de cuantizacion | Pesos en fp16 (conversión oficial a `.tflite`); otras cuantizaciones no disponibles en esta ficha |
| Idiomas soportados | Japones (`ja`) |
| Licencia | MIT |
| Formato de pesos | LiteRT `.tflite` (grafos), más `duration_layout.npz` y `tokenizer/` |

## Arquitectura y entrenamiento

El modelo sigue un esquema de difusión para TTS: un codificador de texto procesa la entrada (con etiquetas opcionales), un transformer de difusión genera la representación latente del audio y un códec la decodifica a 48 kHz. La variante «MF» corresponde a una destilación MeanFlow del modelo Irodori-TTS-v5-Small original, que reduce la inferencia a 4 pasos de muestreo por defecto (configurable con `--num-steps`), con una llamada al transformer de difusión por paso. La longitud de salida puede fijarse explícitamente entre 0,5 y 60 segundos (`--seconds`), lo que omite el predictor de duración, o dejarse al predictor.

No se dispone de datos proporcionados sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. La consecuencia práctica destacable de la destilación es que el modelo no acepta «Voice caption»: el condicionamiento de voz se consigue con audio de referencia (`--ref-wav`, clonación de voz) o sin condicionamiento de voz, mientras que el estilo de la locución se controla con la «Style caption».

## Capacidades

- Generación de voz en japonés a partir de texto, con salida a 48 kHz mono en float32 (WAV).
- Clonación de voz mediante audio de referencia (`--ref-wav`), con hasta 30 s por archivo y 30 s agregados entre varios archivos.
- Control de estilo global de la locución mediante «Style caption» (hasta 128 tokens).
- Uso de etiquetas en el texto de entrada, según la guía de inferencia del modelo original.
- Control de la longitud de salida (0,5 a 60 s) y del número de pasos de muestreo (4 por defecto).
- Reproducibilidad mediante semilla fija (`--seed`).
- Ejecución en dispositivo: app Android en Kotlin sobre LiteRT 2.4.1 (`CompiledModel`, arm64-v8a, Android 8.0 o superior) y runner en Python sobre `ai-edge-litert`.
- No incluye capacidades de visión, audio de entrada más allá de la referencia de voz, tool calling ni razonamiento agente.

## Casos de uso

- Síntesis de voz en aplicaciones Android sin conexión: la app Kotlin incluida en `android/` ejecuta los grafos en el dispositivo, por lo que un lector de pantalla o un asistente local puede generar voz japonesa sin enviar texto a un servidor.
- Audiolibros y narración de contenidos en japonés: con entradas de hasta 256 tokens y salidas de hasta 60 s, se pueden sintetizar párrafos de forma secuencial y controlar el estilo global con la «Style caption» (por ejemplo, tono de narración).
- Clonación de voz para accesibilidad: para usuarios que necesitan mantener su propia voz, `--ref-wav` permite condicionar la síntesis con hasta 30 s de grabaciones de referencia.
- Pruebas de integración continua de pipelines de audio: el runner de Python funciona en Linux x86-64 con un comando y semilla fija, lo que permite generar WAV deterministas y comparar la salida con la del modelo PyTorch original.
- Prototipado de asistentes de voz locales: permite validar la calidad y la latencia de un TTS japonés en un dispositivo móvil antes de invertir en infraestructura de servidor.
- Generación de avisos y mensajes cortos en japonés en dispositivos con memoria limitada: para peticiones de unos 4 a 5 s de audio, el consumo medido es de 5,8 a 7,1 GiB de memoria pico, lo que encaja en teléfonos de gama alta recientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay datos de MMLU, HumanEval, GSM8K ni métricas de calidad de voz como MOS).

Sí se han publicado medidas de ejecución en Galaxy S26 (SM-S942Q) con LiteRT 2.4.1, sobre una petición fija (128 frames, 5,12 s de audio, 4 pasos):

| Diffusion transformer en | Total | Carga de grafos | Transformer, 4 llamadas (mediana por llamada) | Decodificador, CPU | Memoria pico (VmHWM) |
|---|---:|---:|---:|---:|---:|
| GPU (modo `auto`) | 25,4 s | 18,6 s | 0,67 s (166 ms) | 4,6 s | 7,1 GiB |
| CPU, 4 hilos | 13,2 s | 6,1 s | 1,53 s (380 ms) | 4,5 s | 5,8 GiB |

En esa petición, ejecutar todo en CPU fue más rápido de extremo a extremo, porque cargar y compilar el transformer para GPU cuesta más que el tiempo que la GPU ahorra en sus 4 llamadas. En Linux x86-64 (WSL2, Intel Core Ultra 9 386H) el runner de Python generó 3,88 s de audio a 48 kHz con un pico de 6,0 GiB de memoria residente.

## Requisitos de hardware

- Memoria: el runner de Python alcanzó un pico de 6,0 GiB de memoria residente para peticiones de 3,9 a 4,6 s de audio; la app Android, de 5,8 a 7,1 GiB (VmHWM) para 4,2 a 5,1 s. Un teléfono con menos memoria libre puede cerrar la aplicación.
- GPU recomendadas: no hay datos publicados para GPU de servidor o de escritorio. En terminales móviles arm64-v8a se ha validado el Galaxy S26, con el transformer en GPU o en CPU.
- Cabe en GPU de consumo: no disponible; las pruebas publicadas son en CPU x86-64 y en móvil.
- Opciones de despliegue: LiteRT 2.4.1 con `ai-edge-litert` (Interpreter en CPU) en Python; app Android con la API `CompiledModel` (GPU para el transformer si pasa la comprobación frente a CPU al cargar, CPU para el resto de grafos).
- Latencia y throughput: 13,2 s totales con todo en CPU (4 hilos) y 25,4 s con el transformer en GPU en el escenario medido, incluyendo la carga de grafos en cada petición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Pasos | Licencia | Formato |
|---|---|---|---|---|---|
| Irodori-TTS-v5-Small-MF for LiteRT (este) | no disponible | Texto 256 tokens, caption 128 tokens | 4 (MeanFlow) | MIT | LiteRT `.tflite` fp16 |
| litert-community/Irodori-TTS-v5-Small | no disponible | no disponible | 40 | MIT (según repo de la comunidad) | LiteRT `.tflite` |
| Aratako/Irodori-TTS-v5-Small-MF | no disponible | no disponible | 4 (MeanFlow) | MIT | PyTorch |

La diferencia clave frente a la variante de 40 pasos es que esta versión destilada reduce el coste de muestreo, a cambio de no aceptar «Voice caption». No se dispone de datos de parámetros ni de calidad subjetiva para comparar cifras.

## Limitaciones y advertencias

- Solo japonés (`ja`); no hay soporte declarado para otros idiomas.
- El modelo no acepta «Voice caption»: si se pasa, el runner termina con un error explícito. Para condicionar la voz hay que usar `--ref-wav` o no condicionar.
- Límites estrictos de entrada: 256 tokens de texto y 128 tokens de «Style caption», sin truncado; si se exceden, el modelo devuelve error.
- Consumo de memoria elevado para un modelo «on-device»: 5,8 a 7,1 GiB en Android y 6,0 GiB en el runner de Python, segun las mediciones del repositorio.
- La app Android recarga y recompila los grafos en cada petición, lo que domina la latencia total en el modo GPU.
- Riesgo de artefactos, prosodia incorrecta o pronunciación errónea en nombres propios y jerga; no se publican métricas de calidad (MOS ni WER).
- Sesgos de género, edad o acento derivados de los datos de entrenamiento: no disponible información sobre la composición del corpus.
- La licencia MIT permite uso comercial, pero conviene revisar las condiciones del modelo base y de las voces de referencia empleadas, ya que la clonación tiene implicaciones legales y éticas.
- Riesgo de uso indebido de la clonación de voz (suplantación, deepfakes de audio): la licencia no impone restricciones técnicas de seguridad.

## Enlaces

- [Hugging Face: litert-community/Irodori-TTS-v5-Small-MF](https://huggingface.co/litert-community/Irodori-TTS-v5-Small-MF)
- [Modelo base en Hugging Face: Aratako/Irodori-TTS-v5-Small-MF](https://huggingface.co/Aratako/Irodori-TTS-v5-Small-MF)
- [Variante de 40 pasos con soporte de Voice caption](https://huggingface.co/litert-community/Irodori-TTS-v5-Small)
- [Repositorio GitHub de Irodori-TTS](https://github.com/Aratako/Irodori-TTS)
- [Guía de inferencia y control](https://github.com/Aratako/Irodori-TTS/blob/main/docs/inference.md)
- [Sección MeanFlow de la guía de inferencia](https://github.com/Aratako/Irodori-TTS/blob/main/docs/inference.md#meanflow-model)
