# gnumanth/ninada

## Resumen
Ninada (निनाद) v5.1.2 es una suite de síntesis de voz neuronal (text-to-speech) de banda completa a 24.000 Hz desarrollada por el usuario gnumanth. Resuelve la síntesis de voz en navegador y en múltiples entornos de ejecución mediante un enrutamiento de pesos por capacidades en dos niveles: un nivel Studio (HiFi-GAN v1 sin destilar, 27,93 MiB) para escritorio y WebGPU, y un nivel Mobile (iSTFTNet destilado `c8c8_384`, 21,68 MiB) para navegadores móviles y CPU con poca memoria.

Cubre 12 idiomas —sánscrito clásico, inglés indio, hindi, kannada, marathi, bengalí, tamil, telugú, malayali, guyaratí, panyabí y odiya— con 12 voces masculinas y 12 femeninas especializadas (48 modelos ONNX en total). El repositorio pesa 9,0 GB y los metadatos del Hub indican 81.947.110 parámetros. Su relevancia actual reside en ofrecer TTS en tiempo real ejecutado íntegramente en el navegador (AudioWorklet + WebGPU / WASM SIMD) con latencias verificadas en hardware móvil real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VITS con vocoder HiFi-GAN v1 (nivel Studio) y iSTFTNet `c8c8_384` (nivel Mobile) |
| Parámetros totales | 81.947.110 (metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, sin ventana de contexto de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | sa, en, hi, kn, mr, bn, ta, te, ml, gu, pa, or |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX (safetensors también presente en los tags del repositorio) |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura VITS con dos niveles de vocoder. El nivel Studio emplea un generador HiFi-GAN v1 completo sin destilar a 24.000 Hz (0,00 dB de pérdida de destilación, ~43 ms de TTFA, RTF de 0,04x en WebGPU). El nivel Mobile usa un decodificador de onda iSTFTNet `ISTFTWaveformDecoder` destilado con sobremuestreo `[8, 8]`, canales 384 → 192 → 96, `n_fft = 16`, `hop = 4` y `total_hop = 256` muestras, con 10,91 GMAC/s (4,1x menos MAC en el vocoder).

El entrenamiento del nivel Mobile se realizó durante 30.000 pasos adversariales con discriminadores Multi-Period, Multi-Scale, Multi-Resolution STFT y Sub-Band. Los datos proceden de `ai4bharat/Rasa` (CC-BY-4.0) y `SPRINGLab/IndicTTS-English` (CC-BY-4.0). La versión v5.1.2 sustituyó los checkpoints de inglés congelados por especialistas de inglés indio a 24.000 Hz entrenados de extremo a extremo con narraciones de estudio de 48.000 Hz reducidas a 24.000 Hz (planitud espectral 0,0005 masculino / 0,0260 femenino). No se documenta el uso de RLHF o DPO.

## Capacidades
- Síntesis de voz neuronal a 24.000 Hz en 12 idiomas con voces masculinas y femeninas dedicadas (24 voces, 48 modelos ONNX).
- Streaming TTS en tiempo real con continuidad verificada: 0 underruns de AudioWorklet, 0 ms de solapamiento y 35 ms de respiración natural entre frases.
- Ejecución en navegador mediante ONNX Runtime Web con WebGPU y WASM SIMD (6 hilos en móvil).
- Enrutamiento automático por capacidades: carga el nivel Studio en escritorio/WebGPU y el nivel Mobile en navegadores móviles y CPU limitadas.
- SDKs de streaming en JavaScript y Python.
- Soporte de sánscrito clásico junto a inglés indio y lenguas índicas.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso
- Narración en sánscrito para contenidos educativos y litúrgicos: los especialistas `sa` ofrecen 100% de tasa sonora con MCD móvil de 1,407 dB (masculino) y 1,382 dB (femenino), adecuados para lectura de textos clásicos.
- Asistentes de voz en navegador móvil: el nivel Mobile ejecuta WASM SIMD con RTF de 0,66x-0,68x en Google Pixel 10 Pro XL, permitiendo respuestas habladas en tiempo real sin backend.
- Audiolibros y boletines en lenguas índicas: los 12 idiomas con voces masculina y femenina cubren hindi, tamil, telugú, bengalí, marathi, kannada, malayali, guyaratí, panyabí y odiya con calidad de estudio en escritorio.
- Atención al cliente en inglés indio: el especialista `en` entrenado con narraciones de estudio alcanza WER de 1,56% (masculino) y 4,23% (femenino) según Whisper-small.en.
- Integración en aplicaciones web sin servidor: el Web Studio con AudioWorklet y WebGPU permite síntesis local en el cliente, reduciendo costes de infraestructura y latencia de red.
- Locución de vídeos y contenido formativo multiidioma: 24 voces especializadas permiten generar pistas de voz consistentes por idioma y género mediante los SDKs de streaming.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible sobre métricas estándar (MMLU, HumanEval, GSM8K). Sí se reportan métricas específicas de TTS:

| Métrica | Valor |
|---|---|
| TTFA nivel Studio | ~43 ms |
| RTF WebGPU (Studio) | 0,04x |
| RTF WASM móvil (Mobile, Pixel 10 Pro XL) | 0,66x - 0,68x |
| Primer chunk de cómputo (móvil) | 519 ms (861 ms hasta inicio audible) |
| WER inglés indio (Whisper-small.en) | 1,56% masculino / 4,23% femenino |
| MCD destilación Mobile (inglés) | 1,342 dB masculino / 1,081 dB femenino |
| SNR streaming multi-chunk | 56 - 61 dB |
| Underruns de streaming | 0 |

## Requisitos de hardware
- VRAM estimada: cada especialista ONNX pesa 27,93 MiB (Studio) o 21,68 MiB (Mobile), por lo que la huella de memoria por voz es mínima; el repo completo ocupa 9,0 GB.
- GPU recomendadas: WebGPU en escritorio para el nivel Studio; no se especifican modelos concretos de GPU.
- Cabe en GPU de consumo: sí, cualquier GPU con soporte WebGPU o incluso CPU con WASM SIMD para el nivel Mobile.
- Opciones de despliegue: ONNX Runtime Web (WebGPU y WASM SIMD), SDKs de streaming en JavaScript y Python; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia y throughput: RTF de 0,04x en WebGPU (Studio) y 0,66x-0,68x en WASM móvil (Mobile), con 519 ms de primer chunk en Pixel 10 Pro XL.

## Comparativa con modelos similares
No se dispone de datos comparativos con otros modelos TTS en la información proporcionada.

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ninada v5.1.2 | 81.947.110 | no disponible | 12 | cc-by-4.0 | ONNX en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos específicos; las voces están limitadas a 12 idiomas y dos géneros por idioma.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero la calidad depende de la entrada y del especialista elegido; el MCD de destilación varía entre idiomas (por ejemplo, 2,092 dB en odiya femenino frente a 1,081 dB en inglés femenino).
- Limitaciones de idioma: solo cubre las 12 lenguas listadas; no hay soporte documentado para otras.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución; es obligatorio cumplir la atribución.
- Caveats para producción: el nivel Studio depende de WebGPU; en entornos sin WebGPU se recurre al nivel Mobile con mayor coste de cómputo relativo (RTF ~0,66x). La calidad del inglés masculino en alta frecuencia (8-12 kHz) muestra un error de 5,178 dB, notablemente superior al femenino (1,352 dB).

## Enlaces
- Hugging Face: https://huggingface.co/gnumanth/ninada
- Web Studio: https://hemanth.github.io/ninada/
- Repositorio GitHub y SDKs: https://github.com/hemanth/ninada
- Manifiestos del dataset: https://huggingface.co/datasets/gnumanth/ninada-sanskrit-indic
- Paper (arXiv): https://arxiv.org/abs/2611.10035
- Dataset ai4bharat/Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
- Dataset SPRINGLab/IndicTTS-English: https://huggingface.co/datasets/SPRINGLab/IndicTTS-English
