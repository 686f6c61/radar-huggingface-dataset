# litert-community/DAC-16kHz-LiteRT

## Resumen

DAC-16kHz-LiteRT es la version compilada para LiteRT (el antiguo TensorFlow Lite, ahora con soporte GPU via ML Drift) de Descript Audio Codec a 16 kHz, un codec de audio neuronal con arquitectura convolucional y cuantizacion residual vectorial (RVQ). Lo mantiene la organizacion comunitaria litert-community y deriva del modelo original descript/dac_16khz de Descript.

Su relevancia radica en que lleva un codec neuronal de un modelo de investigacion a inferencia en dispositivo (on-device) con aceleracion GPU real: el encoder y el decoder convolucionales se ejecutan en el delegado GPU de LiteRT en un Pixel 8a con Tensor G3 sin fallback a CPU, mientras que el RVQ (que usa operaciones rechazadas por Mali) se ejecuta en CPU. Ofrece una compresion de 43:1 (1 segundo de audio a 12 codebooks de 50 tokens) y funciona mas rapido que el tiempo real.

El paquete pesa unos 0,1 GB en el repositorio, incluye tres artefactos (encoder TFLite fp16 de 43 MB, decoder TFLite fp16 de 105 MB y pesos RVQ binarios de 1,2 MB) y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codec de audio neuronal convolucional (encoder/decoder) con cuantizacion residual vectorial (RVQ, 12 codebooks) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (secuencias de audio de 1 s = 16.000 muestras a 16 kHz; salida en frames de 50 tokens) |
| Tipos de cuantizacion | FP16 en los grafos TFLite (encoder y decoder); pesos RVQ en float32 little-endian |
| Idiomas soportados | No disponible (el modelo opera sobre senal de audio, no sobre texto) |
| Licencia | MIT |
| Formato de pesos | TFLite (.tflite) para encoder y decoder; .bin (float32 LE) para RVQ |

## Arquitectura y entrenamiento

DAC es un codec neuronal de audio con un encoder convolucional que transforma la forma de onda en un latente continuo (en esta version, `audio[1,1,16000]` a `latent[1,1024,50]`) y un decoder convolucional que reconstruye el audio. El latente se cuantiza mediante RVQ con 12 codebooks, produciendo una representacion discreta de `codes[12,50]` por segundo de audio, lo que equivale a una compresion de 43:1.

La adaptacion a LiteRT introduce dos cambios tecnicos relevantes. Primero, las `ConvTranspose1d` del decoder se reescriben a una forma de "zero-stuff" limpia para GPU, porque la convolucion transpuesta con stride impar 5 del DAC original falla la legalizacion del convertidor y la operacion `TRANSPOSE_CONV` es rechazada por Mali. Segundo, el RVQ usa `EMBEDDING_LOOKUP` con indices int64, tambien rechazados por Mali, por lo que se ejecuta en CPU mientras los grafos convolucionales en coma flotante permanecen integramente en GPU. Los datos de entrenamiento (tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada; el modelo es una conversion cuantizada de descript/dac_16khz y no un entrenamiento nuevo.

## Capacidades

- Codificacion y decodificacion de audio a 16 kHz sobre forma de onda mono (entrada `audio[1,1,16000]`).
- Compresion de audio neuronal con ratio 43:1 (1 segundo se representa con 12 codebooks de 50 tokens).
- Ejecucion on-device con aceleracion GPU en LiteRT CompiledModel (ML Drift); encoder y decoder completos en el delegado GPU, RVQ en CPU.
- Inferencia mas rapida que el tiempo real en Pixel 8a con Tensor G3.
- Reconstruccion fiel: correlacion 1.0 frente a PyTorch DAC segun la model card.
- Sin soporte de texto, vision, tool calling ni agentes: es un modelo de audio-a-audio.
- No se declaran capacidades multilingues ni de otro tipo.

## Casos de uso

- Transmision de voz en aplicaciones moviles: comprimir audio de 16 kHz a 12x50 codigos por segundo (43:1) permite enviar conversaciones por redes de baja anchura de banda con inferencia local en GPU, sin depender de infraestructura en la nube.
- Almacenamiento local de notas de voz en Android: el paquete de ~0,1 GB y la ejecucion GPU en Pixel 8a hacen viable codificar grabaciones en el dispositivo antes de persistirlas, reduciendo el espacio ocupado.
- Pipelines de voz en asistentes on-device: DAC puede actuar como capa de compresion entre la captura de microfono y un sistema ASR o TTS, siempre que se integre en un flujo de audio-a-audio en LiteRT.
- Prototipado de codecs neuronales en movil: el sample de Android y los scripts de conversion del repositorio LiteRT-Models permiten validar reconstruccion (corr 1.0) y rendimiento real en hardware como Tensor G3.
- Investigacion en representaciones discretas de audio: las 12x50 salidas RVQ sirven como tokens discretos para modelos de audio generativo o de prediccion de audio sobre Android.
- Evaluacion comparativa de delegados GPU: al ejecutarse 367/367 nodos del encoder y 398/398 del decoder en `LITERT_CL` sin fallback, es un ejemplo de referencia para medir legalizacion y rendimiento de grafos convolucionales en Mali.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento declarados son operativos: 367/367 nodos del encoder y 398/398 del decoder en el delegado GPU de LiteRT en Pixel 8a, mas rapido que tiempo real, y correlacion 1.0 de reconstruccion frente a PyTorch DAC.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma explicita; los artefactos suman aproximadamente 150 MB (43 MB encoder + 105 MB decoder + 1,2 MB RVQ) mas memoria de trabajo en GPU/CPU.
- GPU verificada: Pixel 8a con Tensor G3, usando el delegado GPU de LiteRT (`LITERT_CL`, 1 particion, sin fallback a CPU).
- GPU recomendadas: no disponible; el diseno apunta a GPUs moviles (Mali en Android, por la mencion a `TRANSPOSE_CONV` rechazado por Mali y a `EMBEDDING_LOOKUP` no soportado en Mali).
- Cabe en consumer GPU: no disponible como dato declarado; el modelo esta orientado a moviles, no a GPUs de escritorio.
- Opciones de despliegue: LiteRT (CompiledModel) con delegado GPU; se incluye sample de Android y scripts de conversion/validacion en https://github.com/john-rocky/LiteRT-Models/tree/main/dac.
- Latencia y throughput: mas rapido que tiempo real en Pixel 8a; cifras concretas no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos alternativos comparables (otros codecs neuronales compilados para LiteRT o codecs de audio neuronales de tamano similar) con los que construir una comparativa fiable.

## Limitaciones y advertencias

- Es un modelo de audio-a-audio, no un modelo de lenguaje: no soporta texto, tool calling, agentes ni vision.
- No hay informacion sobre idiomas, sesgos ni calidad subjetiva de reconstruccion mas alla de la correlacion 1.0 declarada.
- El RVQ se ejecuta en CPU porque usa operaciones rechazadas por Mali (`EMBEDDING_LOOKUP` con int64); el rendimiento dependera de la implementacion CPU del dispositivo.
- El decoder usa una reescritura "zero-stuff" del `ConvTranspose1d` para compatibilidad GPU; cualquier diferencia con el DAC original debe validarse con las pruebas de reconstruccion.
- Solo se ha verificado en Pixel 8a (Tensor G3); el comportamiento en otros SoCs no esta documentado.
- Requiere integrar tres artefactos y un pipeline especifico (encoder GPU, RVQ CPU, decoder GPU); no es un modelo de un solo archivo.
- Licencia MIT del DAC original: uso comercial permitido, pero conviene revisar la licencia del modelo base descript/dac_16khz y los terminos de LiteRT.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/DAC-16kHz-LiteRT
- Modelo base: https://huggingface.co/descript/dac_16khz
- Repositorio Descript Audio Codec: https://github.com/descriptinc/descript-audio-codec
- Sample Android y scripts de conversion/validacion: https://github.com/john-rocky/LiteRT-Models/tree/main/dac
