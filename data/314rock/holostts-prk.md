# 314rock/holostts-prk

## Resumen

HolosTTS PRK v1 es un conjunto de seis exportaciones cuantizadas en formato PRK (`.prk`) del modelo `patriotyk/HolosTTS`, un sistema de texto a voz neuronal en ucraniano a 24 kHz con 27 voces integradas y conversión grafema a fonema `ipa-uk` implementada en Rust puro. Lo publica el usuario 314rock y está diseñado para ejecutarse en CPU local y en navegador mediante WebAssembly con el runtime P-Run, sin dependencias de Python, espeak ni ONNX Runtime.

El problema que resuelve es el coste de despliegue del modelo original en formato ONNX: los pesos oficiales pesan 512,91 MiB en FP32 y 308,15 MiB en INT8, lo que dificulta la inferencia en dispositivos modestos o en el navegador. Las exportaciones PRK reducen el tamaño a entre 93,60 MiB (Nano) y 143,98 MiB (Quality), manteniendo las 27 voces en un único archivo y empleando cuantización mixta selectiva en los pesos sensibles del vocoder y la prosodia.

Su relevancia radica en que el perfil Compact alcanza 14,50× tiempo real en 8 hilos de CPU (RTF 0,069) con 220,7 MiB de RAM pico, y el build WebAssembly con hilos logra 2,70× tiempo real en navegador con 995 ms de TTFA en streaming. La licencia es MIT y el pipeline declarado es text-to-speech.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base HolosTTS con G2P `ipa-uk` en Rust; arquitectura interna no detallada) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo de TTS, no de lenguaje) |
| Tipos de cuantización | W4A8/W8A7 entero; cuantización mixta selectiva; seis perfiles: Quality, Balanced, Compact, Small, Nano y un sexto perfil no detallado |
| Idiomas soportados | ucraniano (`uk`) |
| Licencia | MIT |
| Formato de pesos | PRK v1 (`.prk`); modelo base disponible en ONNX FP32 e INT8 |
| Frecuencia de muestreo | 24 kHz |
| Voces integradas | 27 |
| Tamaño de archivo | 93,60 MiB (Nano) a 143,98 MiB (Quality); Compact 116,20 MiB |
| Runtime | P-Run (Rust, CPU nativa y WebAssembly) |

## Arquitectura y entrenamiento

La ficha disponible no detalla la arquitectura interna del modelo base `patriotyk/HolosTTS`: no se especifican capas, tipo de backbone ni composición del dataset de entrenamiento. Lo que sí se documenta es que se trata de un TTS neuronal en ucraniano que opera a 24 kHz, con 27 voces incrustadas y conversión grafema a fonema `ipa-uk` escrita en Rust puro, lo que elimina la necesidad de espeak o de bibliotecas fonéticas externas en tiempo de inferencia.

La innovación técnica destacable está en la cuantización: en lugar de aplicar una cuantización uniforme a todos los pesos, los perfiles PRK emplean precisión mixta selectiva que preserva los pesos sensibles del vocoder y de la prosodia. Según las métricas publicadas, los perfiles Quality, Balanced y Compact superan al ONNX INT8 oficial en LogMel RMSE (1,53–1,99 dB frente a 2,84 dB), MCD (4,92–6,80 dB frente a 7,91 dB) y F0 RMSE (0,91 Hz frente a 6,96 Hz). El perfil Nano sí degrada la calidad acústica (LogMel RMSE 4,69 dB, F0 RMSE 9,32 Hz) a cambio de reducir el tamaño a 93,60 MiB. Una variante All-Q4 fue evaluada y descartada por degradación audible.

## Capacidades

- Síntesis de voz en ucraniano a 24 kHz con 27 voces integradas en un solo archivo de pesos.
- Conversión grafema a fonema `ipa-uk` incluida en el modelo, sin dependencias externas de espeak.
- Inferencia en CPU nativa con P-Run y en navegador mediante WebAssembly (builds `simd128`, `relaxed-simd` y variantes con hilos).
- Decodificación en streaming con ventana solapada: 210 ms de TTFA en CPU (8 hilos, perfil Compact) con SNR de costura superior a 267 dB.
- Modo por lotes y modo streaming.
- Ejecución multi-hilo (rendimiento documentado para 1, 4 y 8 hilos).
- Inferencia offline sin Python, sin ONNX Runtime y sin acceso a red.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso; es exclusivamente un modelo de texto a voz.

## Casos de uso

- Lectores de pantalla y accesibilidad en navegador: con un binario WASM de 290,0 KiB (build Holos-only) o 615,0 KiB (Universal) y 200,6 MiB de memoria lineal, el modelo puede integrarse directamente en una web para leer contenido en ucraniano con voces seleccionables, sin backend.
- Asistentes de voz offline en dispositivos embebidos: el perfil Nano (93,60 MiB, 198,5 MiB de RAM pico en 8 hilos, 13,76× tiempo real) permite síntesis en tiempo real en hardware de gama baja sin GPU.
- Locución automatizada de contenidos en ucraniano: con 27 voces y streaming con TTFA de 210 ms, es adecuado para generar audiolibros, podcasts o avisos con cambios de hablante dentro de una misma pieza.
- Sistemas de atención al cliente telefónica o IVR: la latencia de 210 ms en streaming y el RTF de 0,069 en 8 hilos permiten respuestas habladas por debajo del umbral de percepción de retardo en una conversación.
- Aplicaciones de escritorio en Rust: al ser el runtime P-Run nativo en Rust y no requerir Python, el modelo se puede enlazar en una aplicación de escritorio o CLI para generar avisos hablados sin empaquetar intérpretes adicionales.
- Prototipado y demos en el navegador: el build WebAssembly con 4 hilos logra 2,70× tiempo real (2.029 ms para una locución de 5,47 s) con 14,3 ms de carga, lo que permite demos interactivas sin servidor.
- Generación por lotes de material formativo: el perfil Quality (143,98 MiB) ofrece la menor distorsión acústica (LogMel RMSE 1,53 dB, MCD 4,92 dB) y es adecuado cuando la fidelidad prima sobre el tamaño.

## Benchmarks y rendimiento

Las mediciones se realizaron en un AMD Ryzen 9 5950X con Windows 11, solo CPU, sobre tres frases de benchmark oficiales en ucraniano (20,60 s de audio total, voz `Speaker_84`), con ONNX Runtime 1.32.0 como referencia.

| Configuración | Tamaño | Carga en frío (8 hilos) | RTF 1 hilo | RTF 8 hilos | RAM pico (8 hilos) | LogMel RMSE | MCD | F0 RMSE |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| ONNX FP32 oficial | 512,91 MiB | 657,8 ms | 0,345 (2,90×) | 0,105 (9,53×) | 771,3 MiB | referencia | referencia | referencia |
| ONNX INT8 oficial | 308,15 MiB | 778,4 ms | 0,249 (4,02×) | 0,079 (12,59×) | 545,3 MiB | 2,84 dB | 7,91 dB | 6,96 Hz |
| P-Run Quality | 143,98 MiB | 47,0 ms | 0,244 (4,10×) | 0,075 (13,39×) | 248,7 MiB | 1,53 dB | 4,92 dB | 0,91 Hz |
| P-Run Balanced | 121,13 MiB | 39,9 ms | 0,237 (4,23×) | 0,073 (13,66×) | 224,6 MiB | 1,81 dB | 5,89 dB | 0,91 Hz |
| P-Run Compact | 116,20 MiB | 38,4 ms | 0,219 (4,56×) | 0,069 (14,50×) | 220,7 MiB | 1,99 dB | 6,80 dB | 0,91 Hz |
| P-Run Nano | 93,60 MiB | 29,8 ms | 0,238 (4,20×) | 0,073 (13,76×) | 198,5 MiB | 4,69 dB | 14,29 dB | 9,32 Hz |

Rendimiento WebAssembly (p-run v0.1.0-alpha, Node.js 22 / V8, `holostts-compact.prk`, locución de 5,47 s en ucraniano, backend entero W4A8/W8A7, mediana de 3 ejecuciones tras 1 de calentamiento):

| Binario WASM | Hilos | Carga | Síntesis por lotes | RTF | TTFA en streaming | Memoria lineal WASM |
|---|---:|---:|---:|---:|---:|---:|
| `p-run-relaxed-simd.wasm` | 1 | 17,9 ms | 4.827 ms | 0,882 (1,13×) | 1.673 ms | 184,9 MiB |
| `p-run-relaxed-simd-threads.wasm` | 4 | 14,3 ms | 2.029 ms | 0,371 (2,70×) | 995 ms | 200,6 MiB |

No se han publicado resultados de benchmarks de MMLU, HumanEval, GSM8K ni similares, dado que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es exclusivamente en CPU (nativa o WebAssembly). No se documenta soporte de GPU.
- RAM pico en CPU (8 hilos): 198,5 MiB con Nano, 220,7 MiB con Compact, 224,6 MiB con Balanced y 248,7 MiB con Quality; con streaming en Compact, 236,5 MiB.
- Memoria lineal en WebAssembly: 184,9 MiB con 1 hilo y 200,6 MiB con 4 hilos para el perfil Compact.
- CPU de referencia: AMD Ryzen 9 5950X. El rendimiento escala con el número de hilos (1, 4 y 8 documentados); Compact con 1 hilo rinde 4,56× tiempo real.
- GPU: no se requieren ni se documentan; no cabe hablar de RTX 4090, A100 o H100 en este contexto.
- Despliegue: runtime P-Run (Rust) en CPU nativa y en navegador vía WebAssembly (builds `simd128`, `relaxed-simd` y `relaxed-simd-threads`; build Holos-only de 290,0 KiB y Universal de 615,0 KiB). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: TTFA en streaming de 210 ms en CPU (8 hilos, Compact, `chunk_frames = 10`) y 995 ms en WebAssembly con 4 hilos.
- Carga en frío: 29,8–47,0 ms en CPU según perfil, frente a 657,8 ms (ONNX FP32) y 778,4 ms (ONNX INT8).

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto / voces | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HolosTTS PRK v1 (Compact) | 116,20 MiB | 24 kHz, 27 voces | 14,50× tiempo real (8 hilos CPU); 2,70× en WASM | MIT | Hugging Face (`314rock/holostts-prk`) |
| HolosTTS ONNX INT8 oficial | 308,15 MiB | 24 kHz, 27 voces | 12,59× tiempo real (8 hilos CPU) | MIT | Hugging Face (`patriotyk/HolosTTS`) |
| HolosTTS ONNX FP32 oficial | 512,91 MiB | 24 kHz, 27 voces | 9,53× tiempo real (8 hilos CPU) | MIT | Hugging Face (`patriotyk/HolosTTS`) |
| Supertonic 3 PRK | no disponible | no disponible | no disponible | no disponible | Hugging Face (`314rock/supertonic-3-prk`) |

La comparativa se limita a variantes del mismo modelo base y a la otra exportación PRK del mismo autor; no se dispone de datos de otros sistemas de TTS en ucraniano para contrastar.

## Limitaciones y advertencias

- Cobertura lingüística única: el modelo solo soporta ucraniano (`uk`); no hay datos de otros idiomas.
- Perfil Nano degradado: LogMel RMSE de 4,69 dB, MCD de 14,29 dB y F0 RMSE de 9,32 Hz, peores que el ONNX INT8 oficial; no es adecuado cuando importa la fidelidad acústica.
- Sin información de sesgos: la ficha no documenta sesgos de voz, género, edad ni acento en las 27 voces integradas.
- Sin modelo de lenguaje: no hay riesgo de alucinación textual, pero sí posibles artefactos de pronunciación en texto fuera de dominio (números, siglas, extranjerismos) que dependa del conversor `ipa-uk`.
- Licencia MIT: permite uso comercial y modificación, pero conviene conservar el aviso de copyright y verificar la licencia del modelo base `patriotyk/HolosTTS`.
- Dependencia de runtime propietario del ecosistema: los pesos `.prk` solo son consumibles por P-Run (versión alpha v0.1.0-alpha documentada); no hay soporte declarado en ONNX Runtime, llama.cpp ni otros motores.
- Métricas acústicas medidas sobre 497 fonemas y tres frases de benchmark; no constituyen una evaluación exhaustiva de calidad percibida en producción.
- El repositorio no detalla parámetros totales ni arquitectura interna, lo que limita el análisis de coste computacional teórico.

## Enlaces

- Hugging Face: https://huggingface.co/314rock/holostts-prk
- Modelo base: https://huggingface.co/patriotyk/HolosTTS
- Repositorio P-Run: https://github.com/314rock/P-Run
- Demo en navegador: https://314rock.github.io/P-Run/
- Pesos PRK de Supertonic 3: https://huggingface.co/314rock/supertonic-3-prk
