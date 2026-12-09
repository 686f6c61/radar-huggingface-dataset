# gnumanth/ninada

## Resumen

Ninada (निनाद) v5.1.2 es una suite de síntesis de voz neuronal (text-to-speech) desarrollada por gnumanth, orientada a la síntesis en navegador y en múltiples runtimes. El modelo cubre 12 idiomas (sánscrito clásico, inglés indio y diez lenguas índicas) con 24 voces especializadas (12 masculinas y 12 femeninas), distribuidas en 48 modelos ONNX. Su propuesta diferencial es una arquitectura de enrutamiento dual por capacidad: un nivel "Studio" de alta calidad y un nivel "Mobile" destilado para ejecución en CPU de dispositivos móviles.

Técnicamente se apoya en VITS como generador acústico y dos vocoders alternativos: HiFi-GAN v1 para el nivel Studio y un iSTFTNet `c8c8_384` destilado para el nivel Mobile. La síntesis opera a 24 kHz de banda completa, con streaming en tiempo real mediante AudioWorklet y soporte de WebGPU y WASM SIMD. El modelo tiene 81,9 millones de parámetros y un repositorio de 9 GB que incluye los 48 checkpoints ONNX.

Es relevante porque demuestra TTS neuronal de calidad de estudio ejecutándose íntegramente en el navegador, sin backend, con latencias de primer fragmento de ~43 ms en escritorio y RTF de 0,66x en un Pixel 10 Pro XL. Está publicado bajo licencia CC-BY-4.0, lo que facilita su adopción comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (generador acústico) + HiFi-GAN v1 (Studio) / iSTFTNet c8c8_384 (Mobile) |
| Parametros totales | 81.947.110 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos ONNX, sin variantes cuantizadas documentadas) |
| Idiomas soportados | sa, en, hi, kn, mr, bn, ta, te, ml, gu, pa, or (12 idiomas) |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX (safetensors en el repo; inferencia vía ONNX) |

## Arquitectura y entrenamiento

El sistema combina un generador acústico VITS con dos vocoders según el nivel. El nivel Studio emplea HiFi-GAN v1 a 24 kHz sin destilar (pérdida de destilación 0,00 dB), con un peso de 27,93 MiB por especialista. El nivel Mobile usa un `ISTFTWaveformDecoder` (iSTFTNet) destilado de 21,68 MiB, con upsampling `[8, 8]`, canales `384 -> 192 -> 96`, `n_fft = 16`, `hop = 4` y `total_hop = 256` muestras; consume 10,91 GMAC/s, con 4,1x menos MACs de vocoder que el nivel Studio.

Los datos de entrenamiento provienen de dos corpus: `ai4bharat/Rasa` (CC-BY-4.0) para los once idiomas índicos y sánscrito, y `SPRINGLab/IndicTTS-English` (CC-BY-4.0) para el inglés indio. El inglés se reentrenó de extremo a extremo sobre narraciones de estudio a 48 kHz remuestreadas a 24 kHz (spec_flatness 0,0005 masculino / 0,0260 femenino). El vocoder Mobile se entrenó con 30.000 pasos adversariales combinando discriminadores Multi-Period, Multi-Scale y Multi-Resolution STFT y Sub-Band, con 100 % de tasa de sonoridad en las 24 voces. No se documenta el uso de RLHF ni DPO, algo esperable en un modelo TTS.

## Capacidades

- Síntesis de voz neuronal a 24 kHz de banda completa en 12 idiomas: sánscrito, inglés indio, hindi, kannada, marathi, bengalí, tamil, telugu, malayalam, gujarati, punyabí y odia.
- 24 voces especializadas (12 masculinas y 12 femeninas), una por idioma y género.
- Streaming TTS en tiempo real con AudioWorklet, sin backend, ejecutable en navegador.
- Enrutamiento dual automático por capacidad: nivel Studio en escritorio, WebGPU y runtimes multinúcleo; nivel Mobile en navegadores móviles y CPU de baja memoria.
- Soporte de WebGPU y WASM SIMD (verificado con 6 hilos SIMD en Chrome).
- SDK de streaming en JavaScript y Python.
- Continuidad de streaming con 0 underruns del AudioWorklet, 0 ms de solapamiento y 35 ms de respiración natural entre frases.
- No soporta tool calling, agentes ni razonamiento multi-paso (es un modelo TTS puro).

## Casos de uso

- Lectura por voz en aplicaciones web sin backend: el modelo corre íntegramente en el navegador vía AudioWorklet y WASM, eliminando costes de servidor y latencia de red para la síntesis.
- Accesibilidad para personas con discapacidad visual en lenguas índicas: el nivel Mobile permite narrar contenido en hindi, tamil o bengalí en dispositivos de gama media con RTF de 0,66x.
- Asistentes de voz embebidos en aplicaciones móviles: el nivel Mobile de 21,68 MiB y 519 ms de primer fragmento encaja en presupuestos de memoria y latencia de navegadores móviles.
- Localización de contenido educativo en sánscrito y lenguas índicas: 24 voces permiten generar narraciones para cursos, con calidad de estudio en escritorio.
- Generación de audiolibros y podcasts: el nivel Studio con HiFi-GAN v1 ofrece calidad de estudio a 24 kHz y baja latencia de primer fragmento (~43 ms) para producción por lotes.
- Sistemas de anuncios y navegación por voz en tiempo real: el streaming continuo con 0 underruns y respiración natural entre frases es adecuado para interfaces conversacionales de baja latencia.
- Prototipado rápido de interfaces de voz en investigación: los SDK de JavaScript y Python y los manifiestos de audio permiten evaluar calidad (MCD, WER) sin infraestructura dedicada.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| TTFA (Studio, WebGPU) | ~43 ms |
| RTF WebGPU (Studio) | 0,04x |
| RTF WASM móvil (Pixel 10 Pro XL, Chrome 156, 6 hilos SIMD) | 0,66x - 0,68x |
| Primer fragmento móvil (compute) | 519 ms |
| Inicio audible móvil (incluye latencia de salida Android) | 861 ms |
| Underruns de AudioWorklet en streaming | 0 |
| SNR de streaming multi-fragmento vs síntesis monolítica | 56 - 61 dB |
| WER inglés (Whisper-small.en) | 1,56 % masculino / 4,23 % femenino |
| MCD móvil (0-8 kHz) | 0,996 dB (punyabí M) a 2,092 dB (odia F) |
| Error HF 8-12 kHz | 0,846 dB (bengalí M) a 5,178 dB (inglés M) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) por tratarse de un modelo TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; cada especialista Studio ocupa 27,93 MiB y cada especialista Mobile 21,68 MiB en memoria de pesos.
- GPU recomendadas: cualquier GPU con soporte WebGPU para el nivel Studio (RTX 4090, A100, H100 no son necesarias; el modelo está pensado para ejecución en cliente).
- Cabe en GPU de consumo: sí, holgadamente; también en CPU y en navegadores móviles con WASM SIMD.
- Opciones de despliegue: ONNX Runtime (incluido onnxruntime-web con WebGPU y WASM), SDK de JavaScript y Python del repositorio de GitHub, y ejecución en navegador vía AudioWorklet.
- Latencia y throughput: TTFA ~43 ms y RTF 0,04x en WebGPU de escritorio; RTF 0,66x-0,68x en Pixel 10 Pro XL con WASM SIMD.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Despliegue |
|---|---|---|---|---|---|
| Ninada v5.1.2 | 81,9 M | 12 (índicas + sánscrito + inglés indio) | no aplica | CC-BY-4.0 | ONNX, navegador, WebGPU/WASM |
| Piper TTS | no disponible | múltiples | no aplica | MIT (mayoría de voces) | ONNX, CPU, embebido |
| Coqui XTTS v2 | no disponible | 17 | no aplica | Coqui Public Model License (no comercial) | Python, GPU/CPU |
| Kokoro TTS | 82 M | inglés y otros | no aplica | Apache 2.0 | ONNX, PyTorch |

La comparativa con Piper y Kokoro es la más directa por tamaño y enfoque de despliegue en cliente; Ninada se diferencia por la cobertura de lenguas índicas y el enrutamiento dual Studio/Mobile. No se dispone de datos comparativos de benchmarks entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo TTS puro: no razona, no genera texto libre ni soporta tool calling; no debe evaluarse con benchmarks de LLM.
- Cobertura limitada a 12 idiomas; no hay soporte documentado para otras lenguas fuera de las índicas y el inglés indio.
- Riesgo de alucinación acústica: como todo TTS neuronal, puede producir artefactos en entradas fuera de distribución, aunque la tasa de sonoridad reportada es del 100 %.
- El nivel Mobile presenta mayor error en alta frecuencia (hasta 5,178 dB en inglés masculino y 2,682 dB en odia femenino) y MCD de hasta 2,092 dB en odia femenino; la calidad es inferior al nivel Studio.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero conviene verificar las licencias de los corpus de entrenamiento (ambos CC-BY-4.0) y de las voces derivadas.
- El rendimiento móvil está verificado en un único dispositivo (Pixel 10 Pro XL con Chrome 156); el comportamiento en otros navegadores y hardware no está documentado.
- No se documentan variantes cuantizadas ni requisitos de memoria más allá del tamaño de los pesos ONNX.

## Enlaces

- Hugging Face: https://huggingface.co/gnumanth/ninada
- Web Studio: https://hemanth.github.io/ninada/
- Repositorio GitHub y SDKs: https://github.com/hemanth/ninada
- Manifiestos de audio de estudio: https://huggingface.co/datasets/gnumanth/ninada-sanskrit-indic
- Dataset ai4bharat/Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
- Dataset SPRINGLab/IndicTTS-English: https://huggingface.co/datasets/SPRINGLab/IndicTTS-English
- Paper referenciado (arXiv:2611.10035): https://arxiv.org/abs/2611.10035
