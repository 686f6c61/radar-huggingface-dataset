# BitesBytesLab/Kokoro-82M-v1.1-zh-CoreML

## Resumen

Kokoro-82M-v1.1-zh-CoreML es una conversión a Core ML del modelo de síntesis de voz Kokoro-82M v1.1-zh de hexgrad, realizada por BitesBytesLab y optimizada para ejecutarse en el Neural Engine (ANE) de los chips de Apple (Apple Silicon, iPhone y macOS). El modelo original cuenta con 81,81 millones de parámetros y genera audio TTS a 24 kHz en mandarín e inglés con las 103 voces oficiales.

La relevancia de esta conversión radica en que permite inferencia completamente local, sin dependencias de servidores ni red, con una huella de 142,96 MiB para los modelos y 168,63 MiB para el paquete completo con las voces en `float16_le`. Según el autor, la inferencia verificada en un iPhone 17 Pro (A19 Pro, iOS 27.2.1) alcanza 51,2 ms de latencia para enunciados cortos y entre 28 y 34 veces tiempo real en ANE, con 204 MB de RAM en un único bucket y una relación señal-ruido de 38-42 dB frente a la referencia en PyTorch FP32.

La ficha se centra en esta conversión Core ML, cuyo pipeline es `text-to-speech` y cuya librería es `coreml`, con una licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kokoro-82M: encoder ALBERT + `TextEncoder` convolucional, BiLSTM de duración/prosodia (F0, energía) y decoder ISTFTNet con vocoder plegado en el tiempo; convertido a Core ML `MLProgram` con MultiFunction |
| Parametros totales | 81,81 M (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; el encoder admite buckets dinámicos `t144`, `t256`, `t504` y decodificación hasta `f720`) |
| Tipos de cuantizacion | FP16 (ALBERT, decoder y vocoder residentes en ANE) y W8A32 (pesos INT8, cómputo FP32) para los módulos BiLSTM en CPU; voces en `float16_le` |
| Idiomas soportados | `zh` (mandarín) y `en` (inglés, incluidos acentos en-us y en-gb); soporte de code-switching zh+en |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML `.mlmodelc` precompilado (5 artefactos) + `config.json` y `source_module.json` |
| Frecuencia de muestreo de audio | 24 kHz, PCM mono 16 bits |
| Voces | 103 voces oficiales |
| Unidades de cómputo | `.cpuAndNeuralEngine` (ALBERT y decoder/vocoder) y `.cpuOnly` (RNN de duración y prosodia) |

## Arquitectura y entrenamiento

La conversión parte de hexgrad/Kokoro-82M-v1.1-zh y se separa en cinco módulos especializados: `KokoroAlbert` (19,79 MiB, FP16, MultiFunction en tres buckets `t144`, `t256`, `t504`, con 98,19 % de residencia en ANE), `KokoroDurationRNN` (9,08 MiB, W8A32 en CPU, rango dinámico 1..512), `KokoroProsody` (8,22 MiB, W8A32 en CPU, rango dinámico 1..1024, predicción de F0 y energía), `KokoroDecoderPre` (64,56 MiB, FP16, cinco buckets `f80`..`f720`, 100 % en ANE, decoder AdaIN ResBlk de 4 etapas) y `KokoroGeneratorFold` (41,31 MiB, FP16, cinco buckets, 100 % en ANE, vocoder ISTFTNet 2D plegado en el tiempo con `W0=16 → W1=160 → W2=960` y seno aproximado de grado 5 `ane_sin2` con corrección de componente continua).

Los módulos BiLSTM se mantienen en CPU con cuantización W8A32 porque, según el autor, evitan pérdidas de precisión y garantizan 0 NaN/Inf. Los módulos de encoder y decoder usan MultiFunction para compartir pesos entre buckets de longitud, lo que reduce el tamaño total del paquete. El `config.json` incluye el vocabulario fonético oficial de 178 símbolos de la versión `v1.1-zh`.

No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset ni si hubo RLHF/DPO); esta ficha se limita a los datos de conversión y despliegue.

## Capacidades

- Generación de voz en mandarín (`zh`) e inglés (`en-us`, `en-gb`) a 24 kHz.
- Soporte de texto code-switched zh+en en una misma locución, como muestran los demos.
- 103 voces oficiales en `float16_le` (incluye voces femeninas y masculinas en ambos idiomas).
- Predicción de duración, F0 (pitch) y energía (N) para prosodia natural.
- Ejecución completamente local en ANE/CPU, sin acceso a red.
- Soporte de inferencia con GPU opcional (burst) para mayor aceleración según el autor (58× tiempo real).
- Compatibilidad con iOS 18+ y macOS 15+ mediante `MLProgram` y MultiFunction.

## Casos de uso

- Léxicos y narración en apps iOS: leer noticias, artículos o libros en mandarín o inglés con voces naturales 24 kHz sin depender de servicios online, gracias a las 103 voces y a la ejecución local en ANE.
- Asistentes de voz embebidos: generar respuestas habladas para Siri-like apps o apps de accesibilidad en respuesta a consultas, con latencia de 51 ms para enunciados cortos y 204 MB de RAM, lo que permite integrarlo en el flujo de conversación.
- Automatización del hogar: avisos y confirmaciones por voz para dispositivos Apple, sin enviar texto a la nube; la predicción de prosodia y las velocidades 28-34× tiempo real permiten reproducir mensajes largos rápidamente.
- Aprendizaje de idiomas: práctica de pronunciación mandarín/inglés con distintas voces y acentos (en-us y en-gb), generando clips bajo demanda en el dispositivo.
- Accesibilidad en macOS/iOS: lectura de pantalla para usuarios con discapacidad visual, con soporte de code-switching zh+en para textos mixtos.
- Prototipado de productos de audio: iterar diseños de voz y evaluar calidad (SNR 38-42 dB respecto a FP32) localmente antes de escalar a servidor, sin coste de infraestructura.
- Lectura por lotes en pipelines de contenido: convertir guiones o artículos a audio en local para podcasts o audiolibros, aprovechando la velocidad en tiempo real (hasta 58× con GPU burst).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo es un TTS. Sí se reportan métricas de inferencia y calidad de la conversión:

| Metrica | Valor |
|---|---|
| Latencia (enunciado corto `f80`, iPhone 17 Pro A19 Pro) | 51,2 ms |
| Velocidad en tiempo real (ANE) | 28-34× |
| Velocidad en tiempo real (GPU burst opcional) | 58× |
| Consumo de RAM (bucket único) | 204 MB |
| SNR frente a PyTorch FP32 | 38,0-42,0 dB (mandarín) |
| Residencia en ANE (ALBERT) | 98,19 % (488/497 ops) |
| Residencia en ANE (Decoder) | 100 % (297/297 ops) |
| Residencia en ANE (Generator) | 100 % (2.368-2.429 ops) |
| NaN/Inf | 0 |

## Requisitos de hardware

- Huella en disco: 142,96 MiB de modelos; 168,63 MiB con las 103 voces en `float16_le`.
- RAM en inferencia: 204 MB en un único bucket.
- Chips objetivo: Apple Silicon (ANE en iOS 18+, macOS 15+); verificado en iPhone 17 Pro A19 Pro (iOS 27.2.1).
- GPU dedicada: no aplica; el modelo está optimizado para NPU/ANE de Apple.
- Opciones de despliegue: Core ML Runtime en iOS/macOS; sin soporte documentado para vLLM, llama.cpp ni Ollama (son entornos orientados a texto).
- Latencia: 51,2 ms en `f80` y 28-34× tiempo real en ANE; 58× tiempo real con GPU burst.
- Voces: 103 paquetes `float16_le` que se cargan bajo demanda.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Despliegue | Disponibilidad | Rendimiento reportado |
|---|---|---|---|---|---|---|
| Kokoro-82M-v1.1-zh-CoreML (este) | 81,81 M | zh, en | Apache 2.0 | Core ML (ANE/iOS/macOS) | Hugging Face (90 descargas) | 51,2 ms latencia; 28-34× RT en ANE; 38-42 dB SNR vs FP32 |
| hexgrad/Kokoro-82M-v1.1-zh (base) | 81,81 M | zh, en | Apache 2.0 | PyTorch (CPU/GPU) | Hugging Face (modelo base oficial) | no disponible en la información proporcionada |
| Otros TTS locales de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Hereda la licencia Apache 2.0 del modelo base, sin restricciones declaradas de uso comercial en la información disponible.
- Se trata de una cuantización/conversión a Core ML: la salida puede diferir ligeramente de la referencia en PyTorch FP32 (SNR 38-42 dB), aunque el autor reporta 0 NaN/Inf.
- Restricción de plataforma: solo ejecuta en dispositivos Apple con iOS 18+ / macOS 15+ y Core ML; no hay despliegue documentado en Linux, Windows ni CUDA.
- El paquete de voces son 103 archivos `float16_le` cargados bajo demanda; es necesario gestionar su almacenamiento en el dispositivo.
- No se detallan los datos de entrenamiento del modelo base ni posibles sesgos lingüísticos más allá de zh y en; el code-switching está limitado a esos dos idiomas.
- Riesgo de alucinación o artefactos en texto fuera de distribución (símbolos raros, entidades desconocidas) no está cuantificado en la información disponible.
- Es un modelo de síntesis de voz (pipeline `text-to-speech`), no un modelo de lenguaje: no admite tool calling, agentes ni razonamiento multi-paso.
- El vocabulario fonético es de 178 símbolos; caracteres no contemplados en el vocabulario pueden requerir normalización previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BitesBytesLab/Kokoro-82M-v1.1-zh-CoreML
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M-v1.1-zh
- Demos de audio (rutas dentro del repo):
  - https://huggingface.co/bitsbyteslab/Kokoro-82M-v1.1-zh-CoreML/resolve/main/demos/01_zh_f_short_zf_001_coreml_ane.wav
  - https://huggingface.co/bitsbyteslab/Kokoro-82M-v1.1-zh-CoreML/resolve/main/demos/02_zh_m_med_zm_010_coreml_ane.wav
  - https://huggingface.co/bitsbyteslab/Kokoro-82M-v1.1-zh-CoreML/resolve/main/demos/03_zh_en_mixed_zf_002_coreml_ane.wav
  - https://huggingface.co/bitsbyteslab/Kokoro-82M-v1.1-zh-CoreML/resolve/main/demos/04_en_af_maple_coreml_ane.wav
  - https://huggingface.co/bitsbyteslab/Kokoro-82M-v1.1-zh-CoreML/resolve/main/demos/05_zh_f_long_narration_zf_001_coreml_ane.wav
  - https://huggingface.co/bitsbyteslab/Kokoro-82M-v1.1-zh-CoreML/resolve/main/demos/06_zh_m_long_narration_zm_010_coreml_ane.wav
  - https://huggingface.co/bitsbyteslab/Kokoro-82M-v1.1-zh-CoreML/resolve/main/demos/07_en_us_af_sol_coreml_ane.wav
  - https://huggingface.co/bitsbyteslab/Kokoro-82M-v1.1-zh-CoreML/resolve/main/demos/08_en_gb_bf_vale_coreml_ane.wav
  - https://huggingface.co/bitsbyteslab/Kokoro-82M-v1.1-zh-CoreML/resolve/main/demos/09_en_us_long_narration_af_maple_coreml_ane.wav
  - https://huggingface.co/bitsbyteslab/Kokoro-82M-v1.1-zh-CoreML/resolve/main/demos/10_iphone17pro_zh_long_ane.wav
  - https://huggingface.co/bitsbyteslab/Kokoro-82M-v1.1-zh-CoreML/resolve/main/demos/11_iphone17pro_zh_tiny_ane.wav
- Papers, blogs o repos adicionales: no disponibles en la información proporcionada.
