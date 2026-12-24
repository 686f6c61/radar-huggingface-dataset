# mlboydaisuke/DAC-16kHz-LiteRT

## Resumen

DAC-16kHz-LiteRT es una exportación del codec de audio neuronal DAC (Descript Audio Codec) a formato LiteRT/TFLite para ejecución en dispositivo (on-device), desarrollada por el usuario mlboydaisuke. No es un modelo de lenguaje, sino un códec de audio de dos etapas —encoder convolucional y decodificador convolucional— con cuantización vectorial residual (RVQ) intermedia, orientado a tareas de audio-to-audio: comprimir audio a 16 kHz en una representación discreta de tokens y reconstruirlo con alta fidelidad.

El modelo logra una compresión de 43:1 (1 segundo de audio se convierte en 12×50 códigos) y ejecuta el encoder/decodificador en la GPU mediante el delegado GPU de LiteRT (CompiledModel, ML Drift), mientras el RVQ se ejecuta en CPU. En un Pixel 8a (Tensor G3) funciona más rápido que en tiempo real, y la reconstrucción mantiene una correlación de 1,0 frente a DAC en PyTorch.

Es relevante porque demuestra la viabilidad de llevar códecs neuronales de audio a móviles con aceleración GPU heterogénea, un paso clave para aplicaciones on-device de transmisión, almacenamiento y procesamiento de voz sin nube. Los pesos ocupan aproximadamente 0,1 GB en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional encoder/decoder con cuantización vectorial residual (RVQ, 12 codebooks); exportada a LiteRT/TFLite |
| Parametros totales | No disponible (repo de ~0,1 GB; encoder 43 MB fp16, decoder 105 MB fp16, RVQ 1,2 MB fp32) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (modelo de audio; ventana de entrada de 16 000 muestras = 1 segundo a 16 kHz) |
| Tipos de cuantizacion | fp16 (encoder y decoder), float32 LE (pesos RVQ) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | TFLite/LiteRT (`.tflite`) y binario RVQ (`.bin`) |

## Arquitectura y entrenamiento

DAC es un codec de audio neuronal de tipo autoencoder convolucional. En esta exportación, el encoder convierte `audio[1,1,16000]` en `latent[1,1024,50]`, luego el cuantizador RVQ (12 codebooks) transforma el latente en `codes[12,50]`, y el decodificador reconstruye audio a partir del latente cuantizado. El pipeline completo es: encoder en GPU → RVQ.encode en CPU → códigos → RVQ.decode en CPU → decoder en GPU.

La innovación técnica principal está en la adaptación para GPU móvil. Las `ConvTranspose1d` del decodificador se reescriben en una forma "zero-stuff" aceptable para GPU (la convolución transpuesta de stride-5 del DAC original no pasa la legalización del conversor, y `TRANSPOSE_CONV` es rechazado por Mali). El RVQ, que usa `EMBEDDING_LOOKUP` con índices int64 (también rechazados por Mali), se deriva a CPU para mantener el grafo convolucional float completamente en GPU. En el Pixel 8a se verificó que encoder (367/367 nodos) y decoder (398/398 nodos) se ejecutan en el delegado GPU LiteRT (`LITERT_CL`, 1 partición, sin fallback a CPU).

No se proporcionan detalles de entrenamiento en la información disponible; el modelo deriva del trabajo de descript-audio-codec, no de un entrenamiento propio de esta exportación.

## Capacidades

- Compresión de audio a 16 kHz con ratio 43:1 (1 s → 12×50 códigos).
- Reconstrucción de audio (audio-to-audio) con alta fidelidad (correlación 1,0 frente a PyTorch DAC).
- Ejecución en dispositivo (on-device) con aceleración GPU móvil vía LiteRT CompiledModel.
- Ejecución más rápida que en tiempo real en Pixel 8a (Tensor G3).
- Inferencia heterogénea CPU/GPU coordinada (GPU para convoluciones, CPU para RVQ).
- No dispone de generación de texto, razonamiento, visión ni tool calling: es un códec de audio.

## Casos de uso

- Compresión de voz en móvil para almacenamiento local: el modelo transforma audio de 16 kHz en códigos discretos con ratio 43:1, permitiendo reducir espacio de grabaciones de voz en el dispositivo sin enviar datos a la nube.
- Transmisión de audio de baja tasa en aplicaciones móviles: con 12×50 códigos por segundo, el modelo reduce el ancho de banda frente a PCM y permite transmisión en tiempo real en conexiones limitadas.
- Preprocesamiento de voz on-device para asistentes: el códec comprime y reconstruye audio sobre la GPU del teléfono, liberando CPU y evitando latencia de red.
- Aplicaciones offline sin conectividad: gracias a que funciona en LiteRT/TFLite en Pixel 8a más rápido que en tiempo real, puede usarse en escenarios sin red donde se requiera comprimir o procesar audio localmente.
- Investigación en síntesis y modelado de audio sobre representaciones discretas: los tokens RVQ (12 codebooks) sirven como entrada a modelos de lenguaje de audio o modelos generativos de codec discreto.
- Aplicaciones de privacidad y cumplimiento: todo el pipeline se ejecuta en el dispositivo, útil para procesar voz sensible sin salida a servicios externos.

## Benchmarks y rendimiento

| Metric | Valor | Condiciones |
|---|---|---|
| Correlación de reconstrucción | 1,0 | vs. PyTorch DAC |
| Nodos en delegado GPU | Encoder 367/367, decoder 398/398 | Pixel 8a, Tensor G3, `LITERT_CL`, sin fallback CPU |
| Velocidad | Más rápido que tiempo real | Pixel 8a (Tensor G3) |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible; el modelo es de audio y no de lenguaje.

## Requisitos de hardware

- Tamaño de pesos: ~0,1 GB en el repositorio (encoder fp16 43 MB, decoder fp16 105 MB, RVQ 1,2 MB).
- VRAM/VRAM equivalente: no disponible; orientado a GPU móvil (Mali en Tensor G3).
- Hardware verificado: Pixel 8a con Tensor G3 mediante el delegado LiteRT GPU (`LITERT_CL`).
- Uso en GPU de escritorio/servidor: no disponible; la exportación está orientada a LiteRT en dispositivo, no a vLLM, llama.cpp, Ollama ni TGI.
- Opciones de despliegue: LiteRT/TFLite (CompiledModel GPU); scripts de conversión y validación disponibles en john-rocky/LiteRT-Models.
- Latencia y throughput: no disponibles como cifras; se reporta "más rápido que tiempo real" en Pixel 8a.

## Comparativa con modelos similares

| Modelo | Tipo | Relación de compresión | Ejecución | Licencia |
|---|---|---|---|---|
| DAC-16kHz-LiteRT | Códec de audio convolucional + RVQ (12 codebooks) | 43:1 (1 s → 12×50 códigos) | On-device LiteRT GPU/CPU | MIT |
| DAC original (descript-audio-codec) | Códec de audio convolucional + RVQ | Similar (DAC de referencia) | PyTorch (GPU/CPU) | MIT |
| Códecs neuronales alternativos (p. ej. EnCodec, SoundStream) | Códecs convolucionales + RVQ | No disponible en esta ficha | Variable | Variable |

No se dispone de datos comparativos cuantitativos en la información proporcionada para establecer rendimiento frente a alternativas.

## Limitaciones y advertencias

- Modelo de audio, no de lenguaje: no soporta texto, razonamiento, código, visión ni tool calling.
- Frecuencia de muestreo fija de 16 kHz y ventana de 1 segundo (16 000 muestras); comportamiento fuera de esa configuración no disponible.
- En Android, ciertas operaciones (RVQ con `EMBEDDING_LOOKUP`/int64 y `TRANSPOSE_CONV`) requieren CPU o reescritura; el rendimiento y la compatibilidad dependen del delegado GPU y del SoC (verificado solo en Pixel 8a / Tensor G3).
- No se especifican idiomas soportados ni sesgos conocidos en la información disponible.
- Licencia MIT para el código DAC de Descript; conviene revisar términos del repo y de los scripts de exportación.
- No se han publicado benchmarks formales de calidad perceptual (p. ej. PESQ/STOI); la validación reportada es correlación 1,0 frente a PyTorch DAC.
- Uso en producción: validar en los dispositivos objetivo, ya que el soporte de delegados GPU LiteRT en Mali varía entre versiones de Android y firmware.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/DAC-16kHz-LiteRT
- Repo de código y scripts de conversión/validación: https://github.com/john-rocky/LiteRT-Models/tree/main/dac
- Repo original de DAC (Descript): https://github.com/descriptinc/descript-audio-codec
- Solicitudes de exportación on-device: https://github.com/john-rocky/on-device-requests
