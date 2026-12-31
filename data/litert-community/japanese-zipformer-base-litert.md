# litert-community/japanese-zipformer-base-LiteRT

## Resumen

Japanese Zipformer Base LiteRT es una conversión a formato LiteRT (`.tflite`) del modelo de reconocimiento automático del habla en japonés `reazon-research/japanese-zipformer-base-k2-rs35kh-bpe`, publicada por la comunidad `litert-community`. El objetivo es ejecutar ASR japonés íntegramente en dispositivo (Android, navegador, Raspberry Pi) con un único grafo acelerado por GPU mediante el `CompiledModel` de LiteRT, eliminando cualquier dependencia de FFT o extracción de características mel/fbank en el dispositivo anfitrión.

El modelo procesa la forma de onda PCM bruta a 16 kHz directamente mediante un frontend convolucional 1D de estilo wav2vec2, seguido de un encoder Zipformer2 de 6 pilas multirrate y una cabeza CTC. Cuenta con 96,5 M de parámetros y un único archivo de pesos `ja_zipformer_ctc_fp16.tflite` de 197 MB, lo que permite empaquetarlo junto a una aplicación móvil o servirlo en un navegador mediante LiteRT.js con WebGPU.

Su relevancia radica en que demuestra que un pipeline ASR completo puede compilarse a un grafo GPU sin operaciones FFT, con una concordancia por frame del 98,5–100 % frente a la referencia en punto flotante, y latencias de decenas de milisegundos en hardware de consumo (61,2 ms p50 en un M4 Max con WebGPU).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer2 (6 pilas multirrate) con frontend convolucional 1D estilo wav2vec2 y cabeza CTC |
| Parametros totales | 96,5 M (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana fija de 16 s (256 000 muestras a 16 kHz, 799 frames de salida a 50 Hz) |
| Tipos de cuantizacion | fp16 (archivo `ja_zipformer_ctc_fp16.tflite`); cuantizaciones adicionales no disponibles |
| Idiomas soportados | japones (`ja`) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT / TFLite (`.tflite`); el modelo base en PyTorch usa safetensors |

## Arquitectura y entrenamiento

El modelo hereda de `reazon-research/japanese-zipformer-base-k2-rs35kh-bpe`, entrenado con el corpus ReazonSpeech y con un CER medio reportado de 11,46 %. El modelo base fue entrenado por Reazon Research con la librería k2/icefall usando Zipformer2, un encoder multirrate que procesa la señal a distintas resoluciones temporales mediante bloques de downsample/upsample concatenados, lo que reduce el coste computacional frente a un transformer homogéneo.

En esta conversión LiteRT se ha reescrito el grafo para que sea ejecutable por la ruta GPU de ML Drift sin operaciones FFT: la forma de onda a 16 kHz entra directamente en un frontend convolucional 1D (stride 320, salida a 50 Hz) con activación tanh-GELU y group-norm de 4 dimensiones; a continuación se aplican 6 pilas Zipformer2 con máscaras de sesgo aditivo a distintas frecuencias de frame (`[1,799]`, `[1,400]`, `[1,200]`, `[1,100]`) y, por último, una proyección lineal CTC sobre un vocabulario BPE de 3004 tokens. Las reescrituras (softplus Swoosh sin guardas, rel-shift con pad+reshape+slice, concatenación y repetición con softmax en pesos) son numéricamente exactas: el autor reporta una correlación de 1,000000 entre la versión TFLite y la PyTorch. La decodificación es greedy CTC más detokenización BPE; el id 0 es el blank CTC aunque en `vocab.json` figure etiquetado como `<unk>`.

## Capacidades

- Reconocimiento automático del habla en japonés a partir de audio PCM mono a 16 kHz.
- Decodificación greedy CTC con vocabulario BPE de 3004 tokens y detokenización integrada en el host.
- Ejecución completa en grafo GPU de LiteRT (`CompiledModel`, ML Drift), sin FFT ni extracción mel/fbank en el dispositivo.
- Procesamiento de ventanas fijas de 16 s con padding de 0,5 s a ambos lados según la convención del modelo base.
- Uso en Android mediante Kotlin (`CompiledModel` con acelerador GPU) y en navegador con LiteRT.js sobre WebGPU.
- Máscaras de atención aditivas para señalar frames válidos frente a padding, con vistas derivadas por submuestreo (`[::2]`, `[::4]`, `[::8]`).
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá de ASR.

## Casos de uso

- Dictado por voz en aplicaciones Android: el modelo se integra como un `CompiledModel` en la app y transcribe hasta 16 s de audio en GPU (129,4 ms de mediana en un Galaxy S26), sin viaje a servidor ni costes de API.
- Transcripción offline en navegador: mediante LiteRT.js con WebGPU (61,2 ms p50 en un M4 Max con Chromium 151) se puede ofrecer dictado o transcripción de notas de voz en una web sin backend.
- Asistentes de voz en dispositivos domésticos: sobre Raspberry Pi 5 con CPU/XNNPACK y 4 hilos se obtiene una latencia p50 de 2642 ms para una ventana de 16 s, adecuada para comandos o notas breves.
- Subtitulado de contenido pregrabado en japonés: dividiendo el audio en ventanas de 16 s con solapamiento y ejecutando el modelo en lote sobre GPU o CPU se pueden generar transcripciones con CER medio de referencia del 11,46 %.
- Procesamiento de audio en entornos sin conectividad: aplicaciones de campo, entrevistas o grabaciones de reuniones que deben transcribirse localmente y no pueden enviar datos a la nube.
- Transcripción de documentos históricos o legales leídos en voz alta (el ejemplo de la model card es el preámbulo de la Constitución de Japón): el modelo funciona sin LM adicional, con la salvedad de posibles confusiones entre kanji homófonos.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| CER medio | 11,46 % | Modelo base sobre ReazonSpeech |
| Concordancia por frame vs. referencia float | 98,5–100 % | Pixel 8a, GPU CompiledModel |
| Latencia p50 | 129,4 ms (min 126,0 ms) | Galaxy S26 (Snapdragon 8 Elite Gen 5, Adreno GPU) |
| Tiempo de carga | 3176 ms | Galaxy S26, LiteRT `CompiledModel` 2.2.0 |
| Latencia p50 | 2642 ms | Raspberry Pi 5, CPU/XNNPACK, 4 hilos, LiteRT 2.2.0.dev20260804 |
| Latencia p50 | 61,2 ms | Navegador Chromium 151 en M4 Max, LiteRT.js 2.5.3, WebGPU |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible; el único dato de calidad es el CER medio del modelo base.

## Requisitos de hardware

- VRAM estimada: el archivo fp16 ocupa 197 MB; en GPU hace falta margen adicional para buffers intermedios y de entrada/salida (la salida CTC es `[1,799,3004]`, unos 9,6 MB en fp32).
- GPU recomendadas: no se especifican modelos de escritorio; las mediciones oficiales usan GPU Adreno en Galaxy S26, WebGPU en Apple M4 Max y CPU 4 hilos en Raspberry Pi 5.
- Cabe en GPU de consumo: sí, en cualquier tarjeta con al menos 1–2 GB libres (RTX 3060, RTX 4090 y superiores); no hay cifras publicadas específicas para estas GPU.
- Opciones de despliegue: LiteRT `CompiledModel` (Android/Kotlin), LiteRT.js con WebGPU (navegador), intérprete Python `ai_edge_litert`, y CPU/XNNPACK para dispositivos sin GPU.
- Latencia y throughput estimados: 129,4 ms por ventana de 16 s en Galaxy S26 GPU; 61,2 ms en M4 Max WebGPU; 2642 ms en Raspberry Pi 5 CPU. No hay datos de throughput en lote.
- Nota sobre NPU: en Snapdragon (Hexagon v81) el grafo compila pero falla al ejecutarse (`LiteRtException: Failed to invoke the compiled model`), por lo que el acelerador NPU no está soportado de facto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| litert-community/japanese-zipformer-base-LiteRT | 96,5 M | 16 s fijos | ASR japonés, LiteRT GPU | Apache 2.0 | Hugging Face, `.tflite` de 197 MB |
| reazon-research/japanese-zipformer-base-k2-rs35kh-bpe | 96,5 M | 16 s (convención base) | ASR japonés, PyTorch | no disponible | Hugging Face, safetensors |
| litert-community/Zipformer-medium-CR-CTC-LiteRT | no disponible | no disponible | ASR inglés (LibriSpeech), LiteRT | no disponible | Hugging Face |
| Whisper (base/small) | 74 M – 244 M | 30 s | ASR multilingüe, transformer encoder-decoder | MIT | OpenAI, múltiples formatos |

La ventaja principal frente a Whisper en japonés es el tamaño compacto y la ejecución en grafo GPU sin FFT; Whisper cubre muchos más idiomas pero requiere extracción mel en el dispositivo.

## Limitaciones y advertencias

- Solo reconoce japonés; no existe soporte multilingüe.
- La ventana es fija de 16 s: audios más largos requieren troceado externo con solapamiento y gestión de fronteras.
- Decodificación greedy CTC sin modelo de lenguaje: el propio autor advierte de confusiones entre kanji homófonos (por ejemplo 選挙 → 占拠).
- El id 0 figura como `<unk>` en `vocab.json` pero actúa como blank CTC; un uso incorrecto del vocabulario provoca transcripciones erróneas.
- El acoplamiento a las máscaras aditivas exige construir correctamente los sesgos `[1,799]`, `[1,400]`, `[1,200]`, `[1,100]`; un padding mal calculado degrada la salida sin avisar.
- En NPU Hexagon el grafo compila pero falla al invocarse; solo la ruta GPU está validada.
- Riesgo de alucinación bajo: al ser CTC y sin LM generativo el modelo no inventa texto libremente, pero sí puede omitir o duplicar segmentos en pasajes muy ruidosos.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de cambios, pero conviene revisar la licencia del modelo base ReazonSpeech y de los datos de entrenamiento, que no figura en la información disponible.

## Enlaces

- [Hugging Face: litert-community/japanese-zipformer-base-LiteRT](https://huggingface.co/litert-community/japanese-zipformer-base-LiteRT)
- [Modelo base: reazon-research/japanese-zipformer-base-k2-rs35kh-bpe](https://huggingface.co/reazon-research/japanese-zipformer-base-k2-rs35kh-bpe)
- [Registro de mediciones edge-compat](https://github.com/john-rocky/edge-compat/blob/main/cards/japanese-zipformer-base/CARD.md)
- [Conversión relacionada: litert-community/Zipformer-medium-CR-CTC-LiteRT](https://huggingface.co/litert-community/Zipformer-medium-CR-CTC-LiteRT)
- [Audio de ejemplo: Preámbulo de la Constitución de Japón (Wikimedia Commons, CC0)](https://commons.wikimedia.org/wiki/File:%E6%97%A5%E6%9C%AC%E5%9B%BD%E6%86%B2%E6%B3%95%E5%89%8D%E6%96%87.ogg)
- [Paper referenciado (arXiv:2310.11230)](https://arxiv.org/abs/2310.11230)
