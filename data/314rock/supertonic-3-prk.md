# 314rock/supertonic-3-prk

## Resumen

Supertonic 3 PRK es un conjunto de exportaciones cuantizadas del modelo de síntesis de voz Supertonic 3 de Supertone Inc., empaquetadas en el formato propietario PRK v1 (`.prk`) por el desarrollador independiente 314rock. El objetivo es ejecutar un TTS multilingüe de calidad en CPU local y en navegador mediante WebAssembly, sin dependencias de Python ni de ONNX Runtime, usando el motor de inferencia P-Run escrito en Rust y compilado a WASM.

El modelo base Supertonic 3 cubre 31 idiomas, 10 voces predefinidas (F1–F5 y M1–M5) y genera audio a 44,1 kHz. Esta distribución ofrece cinco perfiles cuantizados (Small, Compact y otros tres no detallados en la información disponible) en un único fichero que embebe las diez voces. El perfil recomendado, Compact, ocupa 78,11 MiB, un 79,5 % menos que el ONNX FP32 original (380,19 MiB) y un 56,3 % menos que la cuantización INT8 de la comunidad (178,82 MiB).

La relevancia actual radica en la combinación de tamaño reducido, latencia baja en CPU (RTF de 0,058–0,075 con cuatro hilos en textos medios y largos) y ejecución nativa en navegador con WebAssembly SIMD128 y hasta cuatro hilos de memoria compartida. Esto habilita TTS offline en dispositivos móviles y entornos sin GPU ni backend de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Supertonic 3 de Supertone; exportación PRK v1 para P-Run) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto textual) |
| Tipos de cuantizacion | Float, W4A8 Asim y W4A8 Sim (perfiles Small y Compact); W4A8 Sim en build WASM |
| Idiomas soportados | 31: ar, bg, cs, da, de, el, en, es, et, fi, fr, hi, hr, hu, id, it, ja, ko, lt, lv, nl, pl, pt, ro, ru, sk, sl, sv, tr, uk, vi |
| Licencia | bigscience-openrail-m |
| Formato de pesos | PRK v1 (`.prk`), con pesos empaquetados para el motor P-Run (Rust/WASM); no safetensors ni GGUF |
| Frecuencia de muestreo de audio | 44,1 kHz |
| Voces incluidas | 10 (F1–F5, M1–M5) embebidas en un unico fichero |
| Tamano del perfil Compact | 78,11 MiB (81.901.696 bytes) |
| Tamano del perfil Small | 70,70 MiB (74.139.520 bytes) |
| Pico de RAM (Compact, 4 hilos) | 131,03 MiB |
| Carga en frio | ~25 ms (CLI), 26,0 ms medido en benchmark |
| Paso de denoising | 5 u 8 pasos configurables |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Supertonic 3 más allá de que es un sistema de text-to-speech con 31 idiomas y 10 voces. Lo que sí se describe con precisión es el proceso de exportación: los pesos originales en ONNX FP32 se convierten a formato PRK v1 con cuantización W4A8 (pesos a 4 bits, activaciones a 8 bits) en variantes asimétrica y simétrica, además de un modo Float. Los cinco perfiles exportados se verifican como bit-exactos (`diff_bits = 0`, `max_abs = 0.0`) contra los tensores originales, sin regresión de velocidad ni de RAM.

El motor P-Run es una implementación de inferencia neuronal en Rust y WebAssembly, sin dependencias de Python ni de ONNX Runtime. Para el navegador se compila a módulos WASM de 414,6 KiB (solo Supertonic) o 615,0 KiB (universal), con soporte de SIMD128, Relaxed SIMD y 1–4 hilos con memoria compartida. No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni si el modelo base usó RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) multilingüe en 31 idiomas, con diez voces predefinidas (F1–F5, M1–M5).
- Generación de audio a 44,1 kHz con control del número de pasos de denoising (5 u 8).
- Control de velocidad del habla (parámetro `speed`, por ejemplo 1,05 en los benchmarks).
- Control de semilla (`seed`) para reproducibilidad de la síntesis.
- Ejecución offline en CPU sin GPU ni backend de servidor.
- Ejecución nativa en navegador vía WebAssembly con SIMD128, Relaxed SIMD y hasta 4 hilos.
- Salida en streaming con medición de TTFA (tiempo hasta el primer audio) en el build WASM pre-release.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso.

## Casos de uso

- Lectura por voz en aplicaciones web offline: el módulo WASM de 414,6 KiB permite integrar TTS en una página sin llamadas a servidor, con TTFA de 669–991 ms en Safari sobre MacBook Pro M1 con cuatro hilos.
- Asistentes de voz en dispositivos móviles: en iPhone Safari, el perfil Compact con 8 pasos sintetiza un texto corto en 2.648 ms con cuatro hilos (RTF 0,674), lo que hace viable la síntesis local sin conexión.
- Accesibilidad y lectura de pantalla: la ventana de RAM de 131 MiB en CPU y la carga en frío de ~25 ms permiten integrar el motor en aplicaciones de escritorio ligeras que leen contenido dinámico en cualquiera de los 31 idiomas.
- Servicios de audiolibro o pódcast automatizado en servidor CPU: con RTF de 0,058 en textos medios (cuatro hilos), un solo núcleo físico puede generar audio más rápido que tiempo real para narración en lote.
- Traducción y doblaje multilingüe: las diez voces y los 31 idiomas permiten generar la misma locución en varios idiomas manteniendo un conjunto de voces coherente, útil en pipelines de localización de vídeo.
- Kioscos y sistemas embebidos sin GPU: el tamaño de 70–78 MiB y la ausencia de dependencias de Python/ONNX Runtime facilitan el despliegue en dispositivos con recursos limitados mediante el binario CLI de P-Run.
- Prototipado e investigación en TTS: los perfiles Float y W4A8 permiten comparar calidad y latencia en el mismo motor, con verificación bit-exacta frente a los tensores originales.

## Benchmarks y rendimiento

Resultados del autor en AMD Ryzen 9 5950X, Windows 11, solo CPU, 8 pasos de denoising, voz M1, velocidad 1,05, semilla 42, mediana de 5 ejecuciones tras 2 de calentamiento. Textos corto (3,93 s), medio (8,88 s) y largo (17,98 s). Valores en milisegundos / RTF.

| Configuracion | Tamano | RAM pico | Corto (1 hilo) | Medio (1 hilo) | Largo (1 hilo) | Corto (4 hilos) | Medio (4 hilos) | Largo (4 hilos) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Supertonic 3 FP32 ONNX | 380,19 MiB | 594,07 MiB | 1.384,3 / 0,352 | 2.777,5 / 0,313 | 5.799,4 / 0,323 | 838,0 / 0,213 | 1.457,7 / 0,164 | 2.851,7 / 0,159 |
| INT8 ONNX (robbiemed) | 178,82 MiB | 394,27 MiB | 1.118,7 / 0,285 | 2.149,1 / 0,242 | 4.430,3 / 0,246 | 563,3 / 0,143 | 866,2 / 0,097 | 1.519,7 / 0,085 |
| P-Run Compact (W4A8 Asim) | 78,11 MiB | 130,75 MiB | 771,8 / 0,196 | 1.636,4 / 0,184 | 3.601,9 / 0,200 | 256,1 / 0,065 | 513,3 / 0,058 | 1.356,6 / 0,075 |
| P-Run Small (W4A8 Asim) | 70,70 MiB | 123,33 MiB | 767,6 / 0,195 | 1.630,1 / 0,183 | 3.625,0 / 0,202 | 248,3 / 0,063 | 520,0 / 0,059 | 1.339,6 / 0,074 |

Ganancias relativas declaradas: hasta 3,37× más rápido que FP32 ONNX y hasta 2,27× más rápido que INT8 ONNX con cuatro hilos; 79,5–81,4 % menos tamaño en disco y 78–79 % menos RAM pico que FP32 ONNX.

WebAssembly en Safari (perfil Compact, W4A8 Sim, SIMD128, build multi-hilo pre-release):

| Dispositivo | Pasos | Corto 1 hilo → 4 hilos | Aceleracion | RTF 4 hilos | TTFA streaming 1 hilo → 4 hilos |
|---|---:|---:|---:|---:|---:|
| iPhone Safari | 5 | 2.317 → 1.796 ms | 1,29× | 0,457 | 1.237 → 730 ms |
| iPhone Safari | 8 | 3.336 → 2.648 ms | 1,26× | 0,674 | 1.722 → 1.111 ms |
| MacBook Pro M1 (8 GB) Safari | 5 | 3.990 → 1.625 ms | 2,45× | 0,414 | 1.649 → 669 ms |
| MacBook Pro M1 (8 GB) Safari | 8 | 5.906 → 2.380 ms | 2,48× | 0,606 | 2.440 → 991 ms |

No se han publicado resultados de benchmarks de calidad de audio (MOS, WER) en la información disponible.

## Requisitos de hardware

- RAM pico en CPU: 123,33 MiB (Small) y 131,03 MiB (Compact) con cuatro hilos; 130,75 MiB (Compact) con un hilo.
- Disco: 70,70 MiB (Small) y 78,11 MiB (Compact); el repositorio completo ocupa 0,8 GB.
- GPU: no requiere GPU; el motor está optimizado para CPU y WebAssembly.
- Cabe en cualquier GPU de consumo, pero no es el objetivo del despliegue; tampoco se documenta aceleración GPU.
- CPU de referencia de los benchmarks: AMD Ryzen 9 5950X. En navegador: iPhone (Safari) y MacBook Pro M1 de 8 GB.
- Despliegue: binario CLI de P-Run (Rust) y módulo WebAssembly (414,6 KiB solo Supertonic o 615,0 KiB universal). No se soportan vLLM, llama.cpp, Ollama ni TGI, al ser un modelo TTS en formato PRK.
- Latencia: carga en frío de ~25–26 ms; RTF de 0,058–0,075 en CPU de cuatro hilos para textos medios y largos; RTF de 0,414–0,674 en Safari M1 con cuatro hilos.
- Memoria lineal WASM: 91,9–107,6 MiB en el build pre-release multi-hilo.

## Comparativa con modelos similares

| Modelo | Formato / tamano | RAM pico | RTF (4 hilos, medio) | Licencia | Despliegue |
|---|---|---:|---:|---|---|
| Supertonic 3 PRK Compact (este) | PRK v1, 78,11 MiB | 131,03 MiB | 0,058 | bigscience-openrail-m | P-Run CLI, WASM |
| Supertonic 3 FP32 ONNX (base) | ONNX, 380,19 MiB | 597,58 MiB | 0,164 | bigscience-openrail-m | ONNX Runtime |
| Supertonic 3 INT8 ONNX (robbiemed) | ONNX, 178,82 MiB | 397,55 MiB | 0,097 | no disponible | ONNX Runtime |

No se dispone de información sobre otros modelos TTS comparables (por ejemplo, alternativas de la misma categoría en otros formatos) en la documentación proporcionada.

## Limitaciones y advertencias

- Solo se documentan cinco perfiles PRK; la información disponible detalla únicamente Small y Compact, y el listado de checksums aparece truncado.
- Formato propietario PRK v1: solo es utilizable con el motor P-Run; no hay conversión documentada a safetensors, GGUF ni ONNX.
- El build WebAssembly multi-hilo se etiqueta como pre-release; la estabilidad en producción no está garantizada.
- El soporte de hilos compartidos en WASM depende del navegador y del dispositivo; las cifras de Safari en iPhone y M1 no son extrapolables a otros entornos.
- No se publican métricas de calidad de audio (MOS, inteligibilidad, WER) ni evaluaciones de sesgo o alucinación acústica.
- La licencia bigscience-openrail-m incluye cláusulas de uso restringido; conviene revisar las condiciones antes de un uso comercial.
- El modelo base es de Supertone Inc.; esta distribución es una cuantización de terceros (314rock) sin afiliación declarada con el autor original.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del artefacto.
- El rendimiento depende en gran medida del número de hilos y del paso de denoising; con 5 pasos la calidad puede diferir de la configuración de 8 pasos usada en los benchmarks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/314rock/supertonic-3-prk
- Modelo base: https://huggingface.co/Supertone/supertonic-3
- Repositorio P-Run: https://github.com/314rock/P-Run
- Demo en navegador: https://314rock.github.io/P-Run/
- Pesos PRK de HolosTTS: https://huggingface.co/314rock/holostts-prk
- Benchmarks de P-Run: https://github.com/314rock/P-Run/blob/main/benchmarks/README.md
- Cuantización INT8 de la comunidad: https://huggingface.co/robbiemed/supertonic-3-int8
