# 314rock/holostts-prk

## Resumen

HolosTTS PRK v1 es un conjunto de pesos cuantizados del modelo de síntesis de voz neuronal en ucraniano `patriotyk/HolosTTS`, redistribuidos por el usuario 314rock en el formato propietario PRK v1 (`.prk`) para su motor de inferencia P-Run, escrito en Rust y compilable a WebAssembly. El modelo original es un TTS neuronal a 24 kHz con 27 voces de hablante embebidas y conversión grafema-fonema `ipa-uk` implementada en Rust puro. La contribución de esta ficha no es un modelo nuevo, sino una reempaquetado cuantizado (W4A8) orientado a inferencia local en CPU y en navegador sin dependencias de Python, espeak ni ONNX Runtime.

El problema que resuelve es el despliegue ligero: frente a los pesos oficiales ONNX FP32 (512,91 MiB) e INT8 (308,15 MiB), los perfiles PRK reducen el tamaño hasta 93,60-143,98 MiB manteniendo las 27 voces en un único fichero, con carga en frío de 29,8-47,0 ms y RTF de 0,069-0,075 en 8 hilos (13,4-14,5× tiempo real). La relevancia actual radica en que permite TTS ucraniano offline en navegador vía WebAssembly con 2,70× tiempo real en 4 hilos y un binario WASM específico de solo 290 KiB.

La arquitectura subyacente del modelo base no se detalla en la información proporcionada; se sabe que opera a 24 kHz y que emplea un vocoder con pesos sensibles a la cuantización, preservados mediante cuantización mixta selectiva. El contexto es de tipo TTS (texto a audio), no de lenguaje, por lo que no aplican parámetros de ventana de contexto textual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal (detalles del modelo base no disponibles); G2P `ipa-uk` en Rust puro |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | W4A8 / W8A7 (cuantización mixta selectiva, perfiles Quality/Balanced/Compact/Small/Nano) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | MIT |
| Formato de pesos | PRK v1 (`.prk`); modelo base en ONNX FP32/INT8 |
| Frecuencia de muestreo | 24 kHz |
| Voces embebidas | 27 hablantes |
| Tamano del repo | 0,7 GB |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base `patriotyk/HolosTTS` (número de capas, tipo de decoder, vocoder, etc.). Se conoce que se trata de un sistema TTS neuronal a 24 kHz con 27 voces de hablante embebidas y un front-end de conversión grafema-fonema `ipa-uk` implementado en Rust puro, lo que elimina la dependencia de espeak en producción. No se dispone de datos sobre el corpus de entrenamiento, número de horas de audio, composición del dataset ni si se aplicaron técnicas de RLHF o ajuste fino preferencial.

La innovación técnica de esta redistribución es la cuantización mixta selectiva: en lugar de cuantizar uniformemente a INT8 (como el ONNX oficial), se preservan en mayor precisión las capas sensibles del vocoder y de prosodia. Esto se traduce en métricas acústicas notablemente mejores que el INT8 oficial: LogMel RMSE de 1,53-1,99 dB frente a 2,84 dB, MCD de 4,92-6,80 dB frente a 7,91 dB y F0 RMSE de 0,91 Hz frente a 6,96 Hz (7,6× más preciso en tono). El motor P-Run implementa decodificación por ventanas solapadas con stitch overlap-add (>267 dB de SNR) para streaming.

## Capacidades

- Síntesis de voz en ucraniano a 24 kHz con 27 voces de hablante seleccionables.
- Conversión grafema-fonema integrada (`ipa-uk`) en Rust puro, sin espeak ni Python.
- Inferencia en CPU nativa (hasta 14,50× tiempo real en 8 hilos) y en WebAssembly en navegador (2,70× tiempo real en 4 hilos).
- Streaming con TTFA de 210 ms en CPU (8 hilos, Compact) y 995 ms en WASM (4 hilos).
- Carga en frío de 29,8-47,0 ms según perfil.
- Soporte de backend entero W4A8/W8A7 con SIMD128 y relaxed-SIMD.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo TTS).
- Capacidad multilingüe limitada al ucraniano.

## Casos de uso

- Lectura por voz de artículos y documentos en ucraniano dentro de aplicaciones de escritorio: el modelo cabe en 116-144 MiB y sintetiza a 14,5× tiempo real en CPU de 8 hilos, lo que permite generar audio de forma interactiva sin GPU.
- Asistentes de voz offline en dispositivos de bajos recursos: el perfil Nano (93,60 MiB, 198,5 MiB de RAM pico) es viable en placas tipo Raspberry Pi o portátiles modestos sin conexión.
- Accesibilidad web: integración vía WebAssembly (binario Holos-only de 290 KiB) para leer contenido en navegador sin servidor, con TTFA de 995 ms en 4 hilos.
- Audiolibros y podcasts automatizados en ucraniano: las 27 voces embebidas permiten alternar narradores en un mismo pipeline por lotes.
- Sistemas de megafonía y anuncios en transporte público: la carga en frío de 38,4 ms y el bajo consumo de RAM facilitan arranques rápidos en equipos embebidos.
- Prototipado de interfaces conversacionales en ucraniano: el streaming con ventanas solapadas permite empezar a reproducir audio antes de completar la síntesis, reduciendo la latencia percibida.

## Benchmarks y rendimiento

Medido en AMD Ryzen 9 5950X, Windows 11, solo CPU, 3 frases ucranianas (20,60 s de audio total, `Speaker_84`), ONNX Runtime 1.32.0.

| Configuracion | Tamano | Carga en frio (8t) | RTF 1t (×RT) | RTF 4t (×RT) | RTF 8t (×RT) | RAM pico (8t) | LogMel RMSE | MCD | F0 RMSE |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ONNX FP32 oficial | 512,91 MiB | 657,8 ms | 0,345 (2,90×) | 0,157 (6,36×) | 0,105 (9,53×) | 771,3 MiB | referencia | referencia | referencia |
| ONNX INT8 oficial | 308,15 MiB | 778,4 ms | 0,249 (4,02×) | 0,115 (8,71×) | 0,079 (12,59×) | 545,3 MiB | 2,84 dB | 7,91 dB | 6,96 Hz |
| P-Run Quality | 143,98 MiB | 47,0 ms | 0,244 (4,10×) | 0,111 (9,04×) | 0,075 (13,39×) | 248,7 MiB | 1,53 dB | 4,92 dB | 0,91 Hz |
| P-Run Balanced | 121,13 MiB | 39,9 ms | 0,237 (4,23×) | 0,110 (9,09×) | 0,073 (13,66×) | 224,6 MiB | 1,81 dB | 5,89 dB | 0,91 Hz |
| P-Run Compact | 116,20 MiB | 38,4 ms | 0,219 (4,56×) | 0,101 (9,86×) | 0,069 (14,50×) | 220,7 MiB | 1,99 dB | 6,80 dB | 0,91 Hz |
| P-Run Nano | 93,60 MiB | 29,8 ms | 0,238 (4,20×) | 0,110 (9,13×) | 0,073 (13,76×) | 198,5 MiB | 4,69 dB | 14,29 dB | 9,32 Hz |

Rendimiento WebAssembly (Node.js 22 / V8, `holostts-compact.prk`, enunciado de 5,47 s, mediana de 3 ejecuciones):

| Binario WASM | Hilos | Carga | Sintesis por lotes | RTF (×RT) | TTFA streaming | Memoria lineal |
|---|---:|---:|---:|---:|---:|---:|
| `p-run-relaxed-simd.wasm` | 1 | 17,9 ms | 4.827 ms | 0,882 (1,13×) | 1.673 ms | 184,9 MiB |
| `p-run-relaxed-simd-threads.wasm` | 4 | 14,3 ms | 2.029 ms | 0,371 (2,70×) | 995 ms | 200,6 MiB |

## Requisitos de hardware

- RAM pico en CPU: 198,5-248,7 MiB según perfil (8 hilos); 236,5 MiB en streaming Compact.
- VRAM: no aplica; inferencia solo en CPU (no se documenta backend GPU).
- CPU recomendada: AMD Ryzen 9 5950X como referencia; cualquier x86-64 con AVX2 y 4-8 hilos funciona. Se reportan mejoras con SIMD128 y relaxed-SIMD.
- Cabe en cualquier equipo de consumo: el perfil Nano ocupa 93,60 MiB en disco y 198,5 MiB de RAM pico.
- Despliegue: motor P-Run (Rust), binario nativo o WASM (`p-run-relaxed-simd.wasm`, `p-run-relaxed-simd-threads.wasm`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a TTS).
- Latencia: TTFA de 210 ms en CPU (8 hilos, streaming Compact) y 995 ms en WASM (4 hilos).
- Throughput: RTF 0,069 (14,50× tiempo real) en CPU 8 hilos con Compact; 0,371 (2,70×) en WASM 4 hilos.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Voces | Idioma | Licencia | Inferencia |
|---|---|---:|---:|---|---|---|
| HolosTTS PRK v1 (este) | TTS cuantizado W4A8 | 93,60-143,98 MiB | 27 | ucraniano | MIT | CPU / WASM (Rust) |
| HolosTTS ONNX FP32 | TTS ONNX | 512,91 MiB | 27 | ucraniano | MIT | CPU (ONNX Runtime) |
| HolosTTS ONNX INT8 | TTS ONNX cuantizado | 308,15 MiB | 27 | ucraniano | MIT | CPU (ONNX Runtime) |
| Supertonic 3 PRK | TTS cuantizado | no disponible | no disponible | no disponible | no disponible | CPU / WASM (P-Run) |

La comparativa directa con otros modelos TTS ucranianos (por ejemplo, variantes de Coqui o Piper) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta ucraniano; no hay capacidades multilingües.
- El modelo base no documenta sesgos; al ser TTS, el riesgo principal es la calidad prosódica en textos fuera de dominio y la pronunciación de neologismos o nombres propios.
- El perfil Nano degrada notablemente la calidad acústica (LogMel RMSE 4,69 dB, MCD 14,29 dB, F0 RMSE 9,32 Hz), por lo que no es recomendable para producción salvo en restricciones extremas de memoria.
- El formato PRK v1 es propietario y solo lo consume el motor P-Run; no es portable a otros runtimes sin conversión.
- Dependencia del ecosistema P-Run (versión `v0.1.0-alpha` en los benchmarks), lo que implica madurez limitada y posible inestabilidad de API.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que sugiere validación comunitaria escasa.
- Licencia MIT permite uso comercial, pero conviene verificar la licencia del modelo base `patriotyk/HolosTTS` de forma independiente.
- No se dispone de información sobre el corpus de entrenamiento, lo que impide evaluar cobertura dialectal o sesgos de hablante.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/314rock/holostts-prk
- Modelo base: https://huggingface.co/patriotyk/HolosTTS
- Repositorio P-Run: https://github.com/314rock/P-Run
- Demo en navegador: https://314rock.github.io/P-Run/
- Pesos Supertonic 3 PRK: https://huggingface.co/314rock/supertonic-3-prk
