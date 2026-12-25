# litert-community/Matcha-TTS

## Resumen

Matcha-TTS en LiteRT es una implementación on-device del conocido sistema de síntesis de voz Matcha-TTS, convertida a formato TFLite por la comunidad litert-community para su ejecución en Android y navegador mediante el runtime LiteRT (el nuevo nombre de TensorFlow Lite). El sistema original, desarrollado por Shivam Mehta, combina un modelo acústico de flow-matching condicional (CFM) con un vocoder HiFi-GAN en dominio temporal, eliminando por completo cualquier FFT o iSTFT de la ruta de síntesis. La versión LiteRT mantiene esa característica FFT-free y añade una pipeline de cuatro grafos `.tflite` en fp16 que pueden ejecutarse en GPU o CPU según el delegado disponible.

El modelo está orientado a síntesis de voz en inglés con la voz de LJSpeech a 22.05 kHz, y está pensado para ejecutarse en dispositivos con recursos limitados como un Raspberry Pi 5 o un Pixel 8a, así como en navegadores vía LiteRT.js con WebGPU. Su relevancia actual radica en que demuestra una pipeline TTS completa y en tiempo real sin dependencias de servidor, con latencias p50 medidas de 5.99 a 104 ms en WebGPU para los distintos componentes y un vocoder que domina el tiempo total de pared en CPU.

El repositorio ocupa 0.1 GB e incluye los pesos fp16, la tabla de embeddings de fonemas, un diccionario G2P de 275.000 entradas en IPA generado con espeak, y los ficheros de configuración y metadatos necesarios para la orquestación en host.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matcha-TTS (CFM acustico + HiFi-GAN vocoder en dominio temporal, FFT-free) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 fonemas / 512 tramas de mel (~5.9 s por ventana) |
| Tipos de cuantizacion | fp16 (pesos); el modelo no documenta otras cuantizaciones |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | TFLite (`.tflite`) + `emb.bin` (f32) + `g2p_dict.txt.gz` |

## Arquitectura y entrenamiento

Matcha-TTS original usa un modelo acústico basado en flow-matching condicional (CFM) que transforma ruido gaussiano en tramas de mel de 80 bandas, seguido de un vocoder HiFi-GAN que sintetiza la forma de onda directamente en dominio temporal sin pasar por el dominio de la frecuencia. Esta combinación elimina la necesidad de FFT/iSTFT, lo que reduce la complejidad y el consumo en dispositivos edge. La versión LiteRT fue convertida desde los checkpoints oficiales `matcha_ljspeech` y `hifigan_T2_v1` mediante `litert-torch`, reescrita para ser compatible con ML Drift GPU (correlación por grafo tflite-vs-torch de 1.000000 y correlación de forma de onda end-to-end ≥ 0.99) y exportada en fp16.

La pipeline se orquesta en el host y se compone de cuatro grafos: `matcha_textenc_fp16.tflite` (15 MB, GPU), `matcha_decoder_fp16.tflite` (23 MB, CPU), `matcha_vocoder_fp16.tflite` (29 MB, GPU) y `dp_g2p_matcha_fp16.tflite` (26 MB, CPU). El decoder CFM se ejecuta en CPU porque el delegado GPU de Mali ML Drift fusiona incorrectamente sus bloques transformer a magnitudes de activación altas (colapso a correlación 0.006 cuando el grafo aislado da 0.984). El texto se convierte a fonemas mediante un diccionario espeak-IPA de 275.000 entradas combinado con un G2P neuronal, y la duración y el bucle ODE de Euler se gestionan en el host. Las formas son fijas (256 fonemas, 512 tramas de mel) con una máscara float en runtime que anula las posiciones de padding.

## Capacidades

- Síntesis de voz en inglés a 22.05 kHz con la voz de LJSpeech.
- Pipeline completa de texto a fonemas (G2P) mediante diccionario espeak-IPA + modelo neuronal.
- Generación de mel-spectrogramas de 80 bandas mediante flow-matching condicional.
- Vocoder HiFi-GAN en dominio temporal sin FFT/iSTFT.
- Ejecución on-device en Android (LiteRT CompiledModel) y en navegador (LiteRT.js con WebGPU).
- Soporte de delegados GPU (text encoder y vocoder) y CPU (decoder CFM y G2P).
- Inferencia con formas fijas y máscara de padding para longitudes variables.
- No dispone de tool calling, function calling, capacidades multimodales ni modo de razonamiento.

## Casos de uso

- **Aplicaciones Android de accesibilidad**: lectura por voz de notificaciones, mensajes o contenido en pantalla sin depender de la nube, aprovechando que la pipeline corre íntegramente en LiteRT CompiledModel y el vocoder en GPU mantiene el proceso en tiempo real.
- **Asistentes de voz locales**: integración en apps de dictado o asistentes personales que requieren privacidad total, ya que ningún dato de texto sale del dispositivo.
- **Demos web sin instalación**: la pipeline puede ejecutarse en el navegador con LiteRT.js y WebGPU, útil para prototipos, documentación interactiva o formación de usuarios.
- **Dispositivos embebidos como Raspberry Pi 5**: generación de avisos por voz en kioscos, domótica o robots de bajo coste, con latencias p50 de 22 ms (G2P), 38.7 ms (text encoder), 69.7 ms (decoder) y 5.825 s (vocoder en CPU) medidas en dicha plataforma.
- **Aplicaciones sin conectividad**: dispositivos en entornos rurales, industriales o aeronáuticos donde no hay red y se necesita TTS en inglés para guiar al usuario.
- **Generación de audio para contenido educativo offline**: creación de lecturas guiadas o narraciones en aplicaciones descargables, con la ventaja de un modelo de 0.1 GB total.
- **Pipelines de accesibilidad para lectores de pantalla**: sustitución de motores TTS propietarios integrados en Android por uno de código abierto con licencia MIT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clásicos (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los datos de rendimiento medidos que sí se proporcionan son latencias p50 por componente en dos plataformas:

| Componente | Raspberry Pi 5 (CPU/XNNPACK, 4 hilos) | Chromium 151 en M4 Max (WebGPU) |
|---|---|---|
| `dp_g2p_matcha_fp16` | 22.0 ms | 136 ms |
| `matcha_textenc_fp16` | 38.7 ms | 5.99 ms |
| `matcha_decoder_fp16` | 69.7 ms | 9.55 ms |
| `matcha_vocoder_fp16` | 5.825 ms | 104 ms |

Nota: en el decodificador y el vocoder, la salida en WebGPU difiere de la salida CPU (diferencia relativa máxima de 6e+03 en el decoder y 0.22 en el vocoder). En el Pi 5, el vocoder en CPU domina claramente el tiempo total de pared.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explícita; el conjunto de pesos fp16 suma aproximadamente 93 MB (15 + 23 + 29 + 26 MB) más 0.1 MB de embeddings, por lo que cualquier GPU con unos pocos cientos de MB libres es suficiente.
- **GPU recomendadas**: Pixel 8a (delegado GPU para text encoder y vocoder, CPU para decoder), Apple M4 Max con WebGPU en navegador. No se mencionan A100, H100 ni RTX 4090 por tratarse de un modelo edge.
- **Consumer GPU**: sí cabe prácticamente en cualquier dispositivo con WebGPU o delegado LiteRT; el modelo está orientado a móviles y navegadores.
- **Opciones de despliegue**: LiteRT CompiledModel en Android (Kotlin, `com.google.ai.edge.litert:litert`), LiteRT.js en navegador (`@litertjs/core`), y conversión con `litert-torch`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo TTS.
- **Latencia y throughput**: latencias p50 por componente de 22–5.825 ms en Raspberry Pi 5 (CPU) y 5.99–136 ms en M4 Max (WebGPU), según la tabla anterior. El vocoder en CPU del Pi 5 es el cuello de botella principal.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / ventana | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Matcha-TTS LiteRT (este) | CFM + HiFi-GAN, on-device | 256 fonemas / 512 tramas (~5.9 s) | en | MIT | Hugging Face + LiteRT / LiteRT.js |
| Matcha-TTS original | CFM + HiFi-GAN (PyTorch) | no disponible | en | MIT | GitHub `shivammehta25/Matcha-TTS` |
| HiFi-GAN (vocoder) | Vocoder GAN | no aplica | no disponible | MIT (según repo original) | GitHub `jik876/hifi-gan` |
| TTS on-device alternativos (p. ej. Piper) | VITS / ONNX | no disponible | multi-idioma | MIT / otras | Hugging Face y repositorios comunitarios |

La comparativa con otros motores on-device es limitada porque la información disponible no detalla sus parámetros ni benchmarks comunes. El principal diferencial de esta versión es la ausencia de FFT en la ruta de síntesis y su integración con LiteRT/LiteRT.js.

## Limitaciones y advertencias

- Solo soporta inglés (`language: en`); no hay capacidades multilingües.
- Ventana máxima fija de 256 fonemas y 512 tramas de mel (aproximadamente 5.9 s por segmento); textos más largos requieren troceado en host.
- Riesgo de artefactos en la salida en WebGPU: el decoder y el vocoder presentan diferencias numéricas apreciables frente a CPU (rel diff 6e+03 y 0.22 respectivamente).
- El decoder CFM no funciona correctamente en el delegado GPU de Mali ML Drift por un bug de fusión de grafos; debe ejecutarse en CPU en Android con esa GPU.
- El vocoder en CPU es lento (5.825 s p50 en Raspberry Pi 5), lo que puede romper el requisito de tiempo real si no hay GPU disponible.
- No se documentan sesgos del modelo; al estar entrenado con LJSpeech (un único hablante en inglés), la voz y el estilo quedan limitados a ese corpus.
- La licencia MIT permite uso comercial, pero conviene verificar las licencias de los checkpoints originales (`matcha_ljspeech`, `hifigan_T2_v1`) y del diccionario espeak-IPA.
- Modelo de 0.1 GB sin benchmarks publicados de calidad (MOS, WER), por lo que la evaluación subjetiva de la voz queda pendiente.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Matcha-TTS
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/litert-community/matcha-tts-text-to-speech
- Demo en GitHub Pages: https://google-ai-edge.github.io/litert-samples/samples/web_demos/dist/matcha-tts/
- Repositorio original Matcha-TTS: https://github.com/shivammehta25/Matcha-TTS
- LiteRT (litert-torch): https://github.com/google-ai-edge/litert
- LiteRT.js: https://www.npmjs.com/package/@litertjs/core
- Registro edge-compat del pipeline: https://github.com/john-rocky/edge-compat/blob/main/cards/matcha-tts__dp_g2p_matcha_fp16/CARD.md
- Registro edge-compat del decoder: https://github.com/john-rocky/edge-compat/blob/main/cards/matcha-tts__matcha_decoder_fp16/CARD.md
- Registro edge-compat del text encoder: https://github.com/john-rocky/edge-compat/blob/main/cards/matcha-tts__matcha_textenc_fp16/CARD.md
- Registro edge-compat del vocoder: https://github.com/john-rocky/edge-compat/blob/main/cards/matcha-tts__matcha_vocoder_fp16/CARD.md
- Benchmark de runtimes en Android: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
