# 314rock/supertonic-3-prk

## Resumen

Supertonic 3 PRK es una exportación cuantizada de Supertonic 3, un modelo de síntesis de voz (text-to-speech) desarrollado por Supertone Inc. Esta versión concreta, publicada por el usuario 314rock bajo el identificador `314rock/supertonic-3-prk`, empaqueta los pesos en el formato PRK v1 (`.prk`) para su uso con P-Run, un motor de inferencia neuronal ligero escrito en Rust y WebAssembly, sin dependencias de Python ni de ONNX Runtime.

El modelo cubre 31 idiomas, dispone de 10 voces predefinidas (`F1`–`F5` y `M1`–`M5`) y genera audio a 44,1 kHz. Se ofrecen cinco perfiles de exportación cuantizada en W4A8 (asimétrico y simétrico) más modo Float, con tamaños que van de 70,70 MiB a 81,90 MiB, frente a los 380,19 MiB del ONNX FP32 original o los 178,82 MiB del ONNX INT8 de la comunidad.

Su relevancia radica en la eficiencia: reduce el tamaño en disco entre un 79,5 % y un 81,4 % respecto al FP32 ONNX y entre un 56,3 % y un 60,5 % respecto al INT8 ONNX, con una reducción de RAM pico del 78–79 % frente al FP32, y además puede ejecutarse en navegador mediante WebAssembly con un módulo de 414,6 KiB (Supertonic-only) o 615,0 KiB (Universal). El perfil recomendado es Compact (`supertonic-3-compact.prk`, 78,11 MiB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de síntesis de voz del que no se detalla la arquitectura interna en la información disponible) |
| Parametros totales | no disponible (el tamaño de los ficheros exportados es de 70,70–81,90 MiB, sin desglose de parámetros) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A8 asimétrico (Asym), W4A8 simétrico (Sym), Float |
| Idiomas soportados | 31: ar, bg, cs, da, de, el, en, es, et, fi, fr, hi, hr, hu, id, it, ja, ko, lt, lv, nl, pl, pt, ro, ru, sk, sl, sv, tr, uk, vi |
| Licencia | bigscience-openrail-m |
| Formato de pesos | PRK v1 (`.prk`); modelo base en ONNX (FP32 e INT8) |
| Frecuencia de muestreo | 44,1 kHz |
| Voces | 10 predefinidas: F1–F5 (femeninas) y M1–M5 (masculinas) |
| Tamaño del repositorio | 0,8 GB |
| Motor de inferencia | P-Run (Rust + WebAssembly) |

## Arquitectura y entrenamiento

Los detalles internos de la arquitectura de Supertonic 3 (número de bloques, tipo de red, esquema de decodificación) no se especifican en la información disponible. Se trata de un modelo de text-to-speech que opera con un proceso de denoising iterativo configurable: los benchmarks de la model card emplean 8 pasos de denoising, con parámetros de velocidad (`speed 1.05`) y semilla (`seed 42`) para la comparación con el modelo base.

Lo que sí está documentado es la transformación de los pesos: se exportan cinco perfiles PRK v1 con cuantización W4A8 (pesos de 4 bits, activaciones de 8 bits), en variantes asimétrica y simétrica, y un modo Float. Los perfiles están verificados como bit-exactos (`diff_bits = 0`, `max_abs = 0.0`) frente a los tensores originales evaluados, sin regresión en velocidad ni en consumo de RAM. El motor P-Run v0.1.0-alpha incorpora SIMD128, Relaxed SIMD y multihilo de 1 a 4 hilos con memoria compartida en WebAssembly. El repo dispone de cinco perfiles: Small (`supertonic-3-small.prk`, 70,70 MiB), Compact (`supertonic-3-compact.prk`, 78,11 MiB, recomendado) y los tres restantes que no se detallan en la información extraída.

## Capacidades

- Síntesis de voz multilingüe en 31 idiomas.
- 10 voces predefinidas: `F1`–`F5` y `M1`–`M5`.
- Generación de audio a 44,1 kHz.
- Control de velocidad de locución (parámetro `speed`, ejemplo documentado: 1.05).
- Control de pasos de denoising (5 y 8 pasos en los benchmarks de navegador).
- Control por semilla (`seed`) para reproducibilidad.
- Streaming de audio, con TTFA (tiempo hasta el primer audio) documentado.
- Inferencia offline en CPU sin dependencias de Python ni de ONNX Runtime.
- Ejecución en navegador mediante WebAssembly (SIMD128, Relaxed SIMD, 1–4 hilos).
- Multihilo en CPU: hasta 2,48× de aceleración en Safari con Apple Silicon.
- Sin capacidad de tool calling, visión o razonamiento multi-paso (es un modelo TTS específico).

## Casos de uso

- **Lectura de artículos y páginas web offline**: el modelo puede convertir texto a voz en el propio navegador mediante WebAssembly (módulo de 414,6 KiB) sin conexión a internet, algo útil para lectores de pantalla o aplicaciones de accesibilidad que requieran funcionar en local.
- **Síntesis de voz en dispositivos móviles con recursos limitados**: con un consumo pico de 123–131 MiB de RAM en CPU y un RTF de 0,414–0,674 en Safari de iPhone, cabría integrar TTS en una app móvil sin sacrificar memoria del dispositivo.
- **Generación de audiolibros y contenido en múltiples idiomas**: los 31 idiomas soportados y 10 voces permiten narrar un mismo texto en distintas lenguas y con diferentes timbres usando una sola descarga de 70–78 MiB.
- **Asistentes de voz para aplicaciones de escritorio sin GPU**: el RTF de 0,058–0,075 con 4 hilos en un Ryzen 9 5950X (CPU pura) permite responder con audio en tiempo real en un portátil sin tarjeta gráfica.
- **Narración para vídeo y pódcast**: el control de `speed` y la selección de voz permiten ajustar la duración y el tono de la locución para contenido preproducido; la generación se ejecuta íntegramente en local.
- **Privacidad en transcripción de aplicaciones de accesibilidad**: el modelo no requiere red ni servicio en la nube, por lo que puede integrarse en herramientas de lectura de pantalla que manejen textos sensibles en el dispositivo.
- **TTS embebido en pipelines de Rust**: al estar el motor P-Run escrito en Rust, puede llamarse desde un binario sin entorno Python, lo cual encaja en sistemas embebidos o de despliegue minimalista.

## Benchmarks y rendimiento

Los datos disponibles son latencia y consumo de recursos, no benchmarks de calidad de voz.

**CPU monohilo (AMD Ryzen 9 5950X, Windows 11, 8 pasos de denoising, voz M1, speed 1.05, seed 42, mediana de 5 ejecuciones):**

| Configuración | Tamaño | RAM pico | Texto corto (ms / RTF) | Texto medio (ms / RTF) | Texto largo (ms / RTF) |
|---|---:|---:|---:|---:|---:|
| Supertonic 3 FP32 ONNX | 380,19 MiB | 594,07 MiB | 1.384,3 / 0,352 | 2.777,5 / 0,313 | 5.799,4 / 0,323 |
| `robbiemed` INT8 ONNX | 178,82 MiB | 394,27 MiB | 1.118,7 / 0,285 | 2.149,1 / 0,242 | 4.430,3 / 0,246 |
| P-Run Compact (W4A8 Asym) | 78,11 MiB | 130,75 MiB | 771,8 / 0,196 | 1.636,4 / 0,184 | 3.601,9 / 0,200 |
| P-Run Small (W4A8 Asym) | 70,70 MiB | 123,33 MiB | 767,6 / 0,195 | 1.630,1 / 0,183 | 3.625,0 / 0,202 |

**CPU cuatro hilos:**

| Configuración | Tamaño | RAM pico | Texto corto (ms / RTF) | Texto medio (ms / RTF) | Texto largo (ms / RTF) |
|---|---:|---:|---:|---:|---:|
| Supertonic 3 FP32 ONNX | 380,19 MiB | 597,58 MiB | 838,0 / 0,213 | 1.457,7 / 0,164 | 2.851,7 / 0,159 |
| `robbiemed` INT8 ONNX | 178,82 MiB | 397,55 MiB | 563,3 / 0,143 | 866,2 / 0,097 | 1.519,7 / 0,085 |
| P-Run Compact (W4A8 Asym) | 78,11 MiB | 131,03 MiB | 256,1 / 0,065 | 513,3 / 0,058 | 1.356,6 / 0,075 |
| P-Run Small (W4A8 Asym) | 70,70 MiB | 123,69 MiB | 248,3 / 0,063 | 520,0 / 0,059 | 1.339,6 / 0,074 |

**Ganancias relativas (Compact y Small frente a FP32 e INT8 ONNX):**

| Hilos | Perfil | Velocidad vs FP32 | Velocidad vs INT8 | Tamaño/RAM ahorrados vs FP32 | Tamaño/RAM ahorrados vs INT8 |
|---:|---|---:|---:|---:|---:|
| 1 | Compact | 1,79× / 1,70× / 1,61× | 1,45× / 1,31× / 1,23× | −79,5 % / −78,0 % | −56,3 % / −66,8 % |
| 1 | Small | 1,80× / 1,70× / 1,60× | 1,46× / 1,32× / 1,22× | −81,4 % / −79,2 % | −60,5 % / −68,7 % |
| 4 | Compact | 3,27× / 2,84× / 2,10× | 2,20× / 1,69× / 1,12× | −79,5 % / −78,1 % | −56,3 % / −67,0 % |
| 4 | Small | 3,37× / 2,80× / 2,13× | 2,27× / 1,67× / 1,13× | −81,4 % / −79,3 % | −60,5 % / −68,9 % |

**WebAssembly en Safari (Compact, W4A8 Sym, 5 y 8 pasos, memoria lineal WASM de 91,9–107,6 MiB):**

| Dispositivo | Pasos | Corto 1t → 4t | Aceleración | RTF 4t | TTFA en streaming (1t → 4t) |
|---|---:|---:|---:|---:|---:|
| iPhone Safari | 5 | 2.317 → 1.796 ms | 1,29× | 0,457 | 1.237 → 730 ms |
| iPhone Safari | 8 | 3.336 → 2.648 ms | 1,26× | 0,674 | 1.722 → 1.111 ms |
| MacBook Pro (M1, 8 GB) · Safari | 5 | 3.990 → 1.625 ms | 2,45× | 0,414 | 1.649 → 669 ms |
| MacBook Pro (M1, 8 GB) · Safari | 8 | 5.906 → 2.380 ms | 2,48× | 0,606 | 2.440 → 991 ms |

Además, la carga en frío se documenta en ~25–26 ms y el RSS pico del CLI en 94,60 MiB (Compact W4A8, 4 hilos, corto). No hay métricas de calidad subjetiva de voz (MOS, WER) en la información disponible.

## Requisitos de hardware

- **VRAM**: no se requiere GPU; todos los benchmarks son en CPU o WebAssembly. La inferencia es puramente CPU con 123–131 MiB de RAM pico en los perfiles Compact y Small.
- **GPU recomendadas**: no aplica / no disponible; el motor P-Run no documenta uso de GPU en la información disponible.
- **CPU**: los benchmarks emplean un AMD Ryzen 9 5950X (8 pasos, 4 hilos, RTF 0,058–0,075) y de forma más modesta un iPhone y un MacBook Pro M1 de 8 GB (RTF 0,414–0,674 en Safari WASM).
- **Útil en hardware de consumo**: sí, funciona en CPU de escritorio y en dispositivos Apple con 8 GB de RAM, y en un iPhone mediante Safari con WASM.
- **Opciones de despliegue**:
  - P-Run CLI en Rust (`p-run v0.1.0-alpha`), binario sin dependencias.
  - WebAssembly en navegador (414,6 KiB módulo Supertonic-only; 615,0 KiB módulo Universal) con SIMD128, Relaxed SIMD y 1–4 hilos con memoria compartida.
  - Formato PRK v1 (`.prk`), no GGUF ni safetensors.
- **Latencia y throughput estimados**:
  - CPU 4 hilos: RTF 0,058 (Compact, texto medio), 256,1 ms para 3,93 s de audio.
  - CPU 1 hilo: RTF 0,183–0,202.
  - Navegador: TTFA de 669–730 ms en MacBook Pro M1 (5 pasos, 4 hilos) y de 1.111–730 ms en iPhone.
- **Memoria lineal WASM**: 91,9–107,6 MiB.

## Comparativa con modelos similares

La información disponible proporciona comparaciones frente a otras exportaciones del mismo modelo base, pero no frente a otros modelos TTS distintos de Supertonic 3.

| Versión | Tamaño | RAM pico (4 hilos, corto) | RTF (4 hilos, corto) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Supertonic 3 FP32 ONNX (base) | 380,19 MiB | 597,58 MiB | 0,213 | no disponible en la información extraída | ONNX Runtime |
| `robbiemed/supertonic-3-int8` | 178,82 MiB | 397,55 MiB | 0,143 | no disponible en la información extraída | Hugging Face (ONNX Runtime) |
| `314rock/supertonic-3-prk` (Compact) | 78,11 MiB | 131,03 MiB | 0,065 | bigscience-openrail-m | Hugging Face + P-Run + WASM en navegador |

Frente a otros modelos TTS de la misma categoría (por ejemplo, familia Piper, Coqui TTS o F5-TTS): no disponible en la información suministrada, ya que la ficha solo documenta las comparaciones frente a las exportaciones de Supertonic 3.

## Limitaciones y advertencias

- No se han documentado métricas objetivas de calidad de voz (MOS, WER, similitud de hablante) en la información disponible; los benchmarks cubren exclusivamente latencia, tamaño y memoria.
- La cuantización W4A8 introduce pérdida potencial de calidad en la síntesis frente al FP32; no hay datos comparativos de calidad en la información suministrada.
- La información extraída se corta tras los tres perfiles detallados; no se detallan los dos perfiles PRK restantes ni sus checksums completos.
- El modelo corresponde a la versión v1 del formato PRK y requiere P-Run v0.1.0-alpha (o compatible); no es utilizable con ONNX Runtime, llama.cpp, vLLM ni Ollama.
- No dispone de tool calling, visión, agentes ni razonamiento multi-paso; sus usos se limitan a TTS.
- La licencia `bigscience-openrail-m` incluye cláusulas de uso aceptable que conviene revisar antes de un despliegue comercial, especialmente por la cláusula de uso responsable.
- El idioma y la expresión dependen del idioma del texto de entrada; el soporte de 31 idiomas no garantiza igual calidad en todos ellos (no se documentan métricas por idioma).
- El número de pasos de denoising afecta a la latencia (los benchmarks usan 5 y 8 pasos); reducir pasos puede degradar la calidad.
- El rendimiento documentado se ha medido en un AMD Ryzen 9 5950X y en dispositivos Apple; en CPUs más antiguas o de gama baja el RTF y el TTFA diferirán.
- La fecha de creación del repositorio es el 1/12/2026, con una descarga y cero likes en el momento de redactar la ficha, por lo que la validación comunitaria es mínima.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/314rock/supertonic-3-prk)
- [Repositorio P-Run en GitHub](https://github.com/314rock/P-Run)
- [Demo en navegador](https://314rock.github.io/P-Run/)
- [Pesos PRK de HolosTTS](https://huggingface.co/314rock/holostts-prk)
- [Benchmarks de P-Run](https://github.com/314rock/P-Run/blob/main/benchmarks/README.md)
- Modelo base: Supertone/supertonic-3 (no se facilita el enlace directo en la información extraída)
