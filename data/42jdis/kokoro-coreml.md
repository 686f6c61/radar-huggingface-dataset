# 42jdis/kokoro-coreml

## Resumen

`42jdis/kokoro-coreml` es una conversión a Core ML del modelo de síntesis de voz Kokoro-82M (originalmente de hexgrad), optimizada para ejecutarse en Apple Silicon repartiendo la carga entre CPU, GPU y Neural Engine (ANE). El objetivo es la inferencia en dispositivo (on-device) sin Python, sin servidor y sin claves de API, algo relevante para aplicaciones de iOS y macOS que necesitan TTS de baja latencia y bajo consumo de memoria.

Según la model card del autor, la pipeline logra entre 3,5 y 15,1 veces más velocidad que MLX (mlx-audio en Mac y kokoro-ios en iPhone) y reduce el uso pico de memoria entre un 47 % y un 95 %, manteniendo una tasa de al menos 57 veces más rápido que el tiempo real en todos los dispositivos medidos. El modelo base tiene 82 millones de parámetros, genera audio a 24 kHz y está limitado al idioma inglés.

La relevancia técnica reside en la estrategia de trocear la pipeline por etapas ("cut at its seams") y rediseñar las formas tensoriales para que cada bloque —incluido un vocoder que el ANE rechaza tal cual por una limitación de 16.384 muestras por eje— se ejecute en el motor más adecuado. Es un ejemplo de optimización de inferencia sobre hardware de consumo, no de un nuevo modelo entrenado desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de síntesis de voz basada en Kokoro-82M, convertida a Core ML y dividida en etapas (frontend BERT/LSTM, generador híbrido, vocoder) distribuidas entre ANE, GPU y CPU |
| Parametros totales | 82 millones (modelo base Kokoro-82M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de texto a voz; entrada en texto/fonemas, no ventana de contexto) |
| Tipos de cuantizacion | no disponible (tags de HF indican `base_model:quantized`, sin detalle de esquema) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (paquete `.mlpackage`/`.mlmodelc` incompatible con safetensors/GGUF) |

## Arquitectura y entrenamiento

La pipeline parte de Kokoro-82M, un modelo TTS compacto de hexgrad que convierte texto en fonemas mediante Misaki G2P (reimplementado en Swift) y a continuación ejecuta una etapa de duración, un front-end tipo BERT y un backend LSTM, seguidos de un generador acústico y un vocoder que produce audio a 24 kHz. La conversión a Core ML trocea la inferencia en etapas independientes: la parte BERT del cálculo de duración va al Neural Engine y la parte LSTM a la CPU; el vocoder, que originalmente excede el límite de 16.384 muestras por eje del ANE, se reescribe con un `reshape` que preserva la matemática para poder ejecutarlo allí.

El generador dispone de dos modos: uno completamente en ANE y otro híbrido (`KOKORO_HYBRID_GENERATOR`) que entra en juego a partir de 7 s de audio, intercambiando memoria por velocidad (hasta 2,5–3,2 veces más rápido, según la model card). No se documentan en la información disponible detalles sobre el dataset de entrenamiento original, número de tokens, uso de RLHF/DPO ni innovaciones de entrenamiento; el trabajo del autor es de rediseño de la pipeline de inferencia, no de entrenamiento.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés a 24 kHz de frecuencia de muestreo.
- Conversión grafema-fonema mediante Misaki G2P en Swift, sin dependencias de Python.
- Ejecución 100 % en dispositivo en Apple Silicon, sin servidor ni API.
- Distribución de cómputo entre Neural Engine, GPU y CPU según la etapa.
- Modo de generador conmutable para priorizar velocidad o memoria.
- Diseño específico para iOS/macOS y dispositivos con chip de la serie A/M.
- No se documentan capacidades de clonación de voz, control emocional, tool calling, agentes, visión ni audio bidireccional.

## Casos de uso

- Lectura de pantalla en apps de iOS/macOS: integrar el paquete Core ML en una app nativa para que el sistema lea notificaciones, artículos o mensajes sin salida a red, con latencias de 62–480 ms en iPhone y 54–309 ms en Mac para clips de 3 a 30 s.
- Asistentes de voz offline en dispositivos Apple: permite turnos de conversación en aplicaciones de accesibilidad o atención al cliente en local, aprovechando la ausencia de API y la estabilidad térmica (el estado térmico de iOS permanece en `nominal` tras 14 síntesis consecutivas de 30 s).
- Audiolibros y podcasts en Mac: sintetizar clips de hasta 30 s con picos de memoria de 375–434 MB en M1 Mini y M2 Ultra, válido para generar narraciones por lotes desde un entorno Swift sin servidor.
- Aplicaciones de accesibilidad para personas con discapacidad visual: la ejecución 100 % en dispositivo evita enviar contenido sensible a terceros y no depende de conectividad.
- Integración en motores de juego o apps interactivas en iPhone 12 Pro y superiores: con 480 ms para 30 s de audio y 831 MB de pico de memoria, se puede pregenerar voz para diálogos sin interrumpir el render.
- Edge computing en Mac mini/Studio como servicio local: usar la pipeline como microservicio Swift en un M1 Mini (375 MB y 309 ms para 30 s) para prototipos de TTS en redes internas sin GPU dedicada.
- Evaluación comparativa de inferencia: base para reproducir los benchmarks del autor frente a MLX (mlx-audio/kokoro-ios) en distintos chips y condiciones térmicas.

## Benchmarks y rendimiento

Los datos publicados en la model card son mediciones de latencia y memoria, no benchmarks de calidad lingüística (MMLU, WER, MOS, etc.). No se han publicado resultados de benchmarks de calidad en la información disponible.

Latencia mediana en caliente (end-to-end, IDs de tokens de entrada, audio 24 kHz de salida):

| Audio | M2 Ultra | M1 Mini | iPhone 15 Pro Max | iPhone 12 Pro |
|---|---:|---:|---:|---:|
| 3 s | 74 ms | 95 ms | 62 ms | 98 ms |
| 7 s | 54 ms | 99 ms | 103 ms | 145 ms |
| 10 s | 71 ms | 124 ms | 156 ms | 186 ms |
| 15 s | 89 ms | 169 ms | 224 ms | 261 ms |
| 30 s (27,4 s de entrada) | 159 ms | 309 ms | 319 ms | 480 ms |
| Frente a MLX | 3,5–4,8x | 8,1–9,8x | 8,9–15,1x | 9,3–15,2x |

Memoria pico por síntesis:

| Audio | M2 Ultra | M1 Mini | iPhone 15 Pro Max | iPhone 12 Pro |
|---|---:|---:|---:|---:|
| 3 s | 144 MB | 134 MB | 255 MB | 61 MB |
| 7 s | 235 MB | 177 MB | 551 MB | 282 MB |
| 10 s | 263 MB | 199 MB | 655 MB | 349 MB |
| 15 s | 275 MB | 247 MB | 869 MB | 500 MB |
| 30 s (27,4 s de entrada) | 434 MB | 375 MB | 1.338 MB | 831 MB |
| Frente a MLX | 47–70 % menos | 53–77 % menos | 58–79 % menos | 80–95 % menos |

Notas del autor: las filas de Mac son cotas superiores (no se alcanzó el umbral de host silencioso, carga en segundo plano 2–7); las ratios de A17 a partir de 10 s son cotas superiores porque MLX se calentó en ese teléfono; los números de iPhone corresponden a carga sostenida. En el modo totalmente ANE (`KOKORO_HYBRID_GENERATOR=0`) el pico a 30 s es de 780 MB en iPhone 15 Pro Max y 284 MB en iPhone 12 Pro, pero 2,5–3,2 veces más lento.

Estado térmico de iOS tras 14 síntesis seguidas: la pipeline terminó en `nominal` en ambos teléfonos; MLX terminó en `serious` (throttled) en iPhone 15 Pro Max a 30 s y fue matado por falta de memoria en iPhone 12 Pro.

## Requisitos de hardware

- Hardware objetivo: exclusivamente Apple Silicon (series A17, A14 y chips M1/M2 Ultra en las mediciones). El paquete Core ML no se ejecuta en GPUs NVIDIA ni en CPUs x86 convencionales.
- Memoria pico observada: 61–1.338 MB según dispositivo y duración del clip; el peor caso documentado es 1.338 MB en iPhone 15 Pro Max con 30 s de audio.
- En Mac: 134–434 MB de RSS pico; cabe con holgura en equipos M1 con 8 GB.
- En iPhone: 61–869 MB para clips de hasta 15 s; 831–1.338 MB para 30 s, dentro de los límites de apps actuales pero alto para modelos antiguos (en iPhone 12 Pro MLX agotaba memoria a 30 s; la pipeline Core ML no).
- Despliegue: integración nativa mediante Core ML en Swift (SDK del repositorio `github.com/mattmireles/kokoro-coreml`). No aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 54–159 ms (Mac), 62–480 ms (iPhone) para clips de 3–30 s, medidos en carga sostenida.
- Throughput: al menos 57 veces más rápido que el tiempo real en todos los dispositivos para 27,4 s de audio.

## Comparativa con modelos similares

| Aspecto | 42jdis/kokoro-coreml | hexgrad/Kokoro-82M (original) | MLX (mlx-audio 0.4.3 / kokoro-ios 1.0.8) |
|---|---|---|---|
| Parametros | 82 M | 82 M | 82 M (mismo modelo base) |
| Contexto | no disponible (TTS por clip) | no disponible | no disponible |
| Velocidad 30 s en iPhone 15 Pro Max | 319 ms | según backend | ~4.800 ms |
| Memoria pico 30 s (iPhone 15 Pro Max) | 1.338 MB | no disponible | no disponible / falla en iPhone 12 Pro |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 (código) |
| Disponibilidad | Core ML (Apple) | PyTorch/safetensors, GGUF por terceros | MLX (Apple) |

No se han identificado en la información proporcionada otros modelos TTS de 82 M convertidos a Core ML para comparar de forma cuantitativa.

## Limitaciones y advertencias

- Solo soporta inglés (`en`); no se documenta multilingüe ni clonación de voz.
- Es una conversión de inferencia: la calidad subjetiva (MOS, prosodia, naturalidad) no se mide en la documentación; hay que evaluarla por caso de uso.
- Riesgo de alucinación no aplica al texto pero sí a la pronunciación de nombres propios, siglas o extranjerismos no cubiertos por Misaki G2P.
- Restricción de plataforma severa: Core ML requerido; no portable a Windows/Linux/Android.
- Mediciones de Mac son cotas superiores por carga del host; mediciones de A17 a partir de 10 s también, por calentamiento de MLX. La latencia real de un solo request tras inactividad será mayor.
- El modo híbrido consume más memoria en iPhone (hasta 1.338 MB a 30 s); modo ANE puro reduce memoria a 780 MB pero es 2,5–3,2 veces más lento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta (creado el 27-12-2026): poca validación externa de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Kokoro-82M y del código Swift asociado antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/42jdis/kokoro-coreml
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Repositorio de código y SDK Swift: https://github.com/mattmireles/kokoro-coreml
- Paper de la pipeline: https://github.com/mattmireles/kokoro-coreml/blob/main/paper/main.pdf
- Notas de benchmark: https://github.com/mattmireles/kokoro-coreml/blob/main/README/Notes/paper-cs1-hybrid-rerun-2026-10-23.md
- mlx-audio (referencia comparativa): https://github.com/Blaizzy/mlx-audio
- kokoro-ios (referencia comparativa): https://github.com/mlalma/kokoro-ios
- Documentación de `ProcessInfo.thermalState`: https://developer.apple.com/documentation/foundation/processinfo/thermalstate
