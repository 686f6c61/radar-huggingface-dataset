# fyychs/parakeet-tdt-0.6b-v3-nbits-sherpa-onnx

## Resumen

Parakeet TDT 0.6B v3 nbits sherpa-onnx es una exportación cuantizada en bloques del encoder del modelo de reconocimiento automático del habla (ASR) nvidia/parakeet-tdt-0.6b-v3, publicada por el usuario fyychs. El modelo base lo desarrolla NVIDIA y emplea una arquitectura FastConformer con decodificación TDT (Token-and-Duration Transducer). Esta variante redistribuye únicamente el encoder en formato ONNX con cuantización de bloques de 32 (`MatMulNBits` simétrico) a 8 y 4 bits, manteniendo convoluciones e interfaces en fp32 para poder sustituir al encoder fp32 o int8 en sherpa-onnx sin cambios en el pipeline.

El interés de esta publicación radica en resolver un problema práctico: el encoder int8 dinámico del export oficial de sherpa-onnx pierde gran parte del habla lejana (acuerdo del 28 % y 7 % frente al 72 % y 65 % del fp32 en una prueba con audio de aula), mientras que el fp16 no ahorra memoria en el proveedor CPU de onnxruntime y no carga en dispositivos con 4 GB de RAM. La cuantización en bloques de 32 reduce el tamaño del encoder a 0,95 GB (8 bits) o 0,68 GB (4 bits) manteniendo la precisión del fp32, lo que permite ejecutar ASR multilingüe en CPU de portátiles, tablets y móviles.

El modelo cubre 25 idiomas europeos (incluido el español) y se distribuye bajo licencia CC BY 4.0, con el decoder, joiner y tokens tomados del export int8 de csukuangfj.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer + TDT (Token-and-Duration Transducer) |
| Parámetros totales | 0,6 B (modelo base) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8 bits y 4 bits en bloques de 32 (`MatMulNBits` simétrico, 217 de 289 MatMuls); convoluciones y entradas/salidas en fp32 |
| Idiomas soportados | 25: bg, cs, da, de, el, en, es, et, fi, fr, hr, hu, it, lt, lv, mt, nl, pl, pt, ro, ru, sk, sl, sv, uk |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (encoder.onnx en q8/q4; decoder.int8.onnx, joiner.int8.onnx y tokens.txt del export int8) |

## Arquitectura y entrenamiento

El modelo base es Parakeet TDT 0.6B v3 de NVIDIA, un sistema ASR end-to-end de tipo transducer con encoder FastConformer y decodificación TDT, que predice simultáneamente tokens y duraciones para emitir transcripciones sin necesidad de modelos de lenguaje externos ni alineamientos forzados. Esta publicación no reentrena el modelo: parte del export fp32 para sherpa-onnx de csukuangfj y aplica `MatMulNBitsQuantizer` de onnxruntime 1.32 con `bits=8` o `bits=4`, `block_size=32`, `is_symmetric=True` y `op_types_to_quantize=("MatMul",)`. Solo se cuantizan los MatMul con pesos constantes; el resto de operaciones permanece en fp32.

La innovación técnica relevante es la cuantización en bloques pequeños frente a la cuantización dinámica por tensor del export int8. Al mantener una escala por cada bloque de 32 pesos, se preserva la precisión en habla lejana y con ruido, algo que el int8 dinámico no consigue. El operador `MatMulNBits` requiere onnxruntime con soporte para él; sherpa-onnx 2.0.1 incluye onnxruntime 1.28.2 con soporte en Linux, Android e iOS. No se dispone de información sobre el dataset de entrenamiento, número de tokens, composición ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Reconocimiento automático del habla (ASR) en 25 idiomas europeos, incluido español, con un único modelo multilingüe.
- Transcripción de audio en tiempo real o por lotes en CPU, con factores de tiempo real entre 0,06 y 0,23 en los dispositivos medidos.
- Robusto en habla lejana y grabaciones de aula o sala con micrófono de móvil, según las pruebas del autor.
- Compatible con VAD externo (Silero VAD) para segmentar dictado por regiones.
- Integración directa en sherpa-onnx sustituyendo el encoder fp32 o int8 sin modificar decoder, joiner ni tokens.
- Ejecución en dispositivos móviles y tablets (Android, iOS) y en CPU x86.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento; es un modelo exclusivamente ASR.

## Casos de uso

- Transcripción de clases y conferencias: el modelo mantiene precisión en habla lejana captada con el micrófono de un móvil desde una butaca, con acuerdo del 72-73 % frente a otras transcripciones de referencia y un factor de tiempo real de 0,06-0,08 en CPU x86, lo que permite transcribir una clase de dos horas en menos de diez minutos.
- Aplicaciones de notas por dictado en tablets y móviles: el encoder de 4 bits ocupa 0,68 GB y el proceso completo ronda 0,95-1,8 GB de pico, por lo que cabe en un iPad Air 4 de 4 GB o en un Pixel 9 Pro Fold donde el fp32 no carga.
- Subtitulado y transcripción offline en portátiles: con 4 hilos en un Ryzen AI 9 HX 370 el factor de tiempo real es 0,23 con 1,2 GB de pico, adecuado para procesar grabaciones sin GPU.
- Asistentes de voz multilingües en producción: al cubrir 25 idiomas con un solo modelo y licencia CC BY 4.0, se puede desplegar un único pipeline ASR para usuarios de distintos países sin seleccionar modelo por idioma.
- Análisis de llamadas y atención al cliente: la cuantización en bloques preserva la precisión en audio telefónico o de sala mejor que el int8 dinámico, que degrada el acuerdo al 7-28 % en habla lejana.
- Integración en pipelines de sherpa-onnx existentes: basta sustituir `encoder.onnx` por la versión q4 o q8 manteniendo `decoder.int8.onnx`, `joiner.int8.onnx` y `tokens.txt`, sin recompilar la aplicación.
- Procesamiento embebido en Android e iOS: sherpa-onnx 2.0.1 con onnxruntime 1.28.2 soporta `MatMulNBits` en ambas plataformas, con factores de tiempo real de 0,16-0,67 según dispositivo.

## Benchmarks y rendimiento

Prueba del autor con una clase universitaria en alemán grabada con móvil desde una butaca (sherpa-onnx 2.0.1 en CPU x86, 4 hilos, Silero VAD con umbral 0,2, acuerdo de palabras con doce transcripciones de referencia):

| Encoder | Acuerdo A / B | Tamaño de fichero | Memoria pico | Factor de tiempo real |
|---|---|---|---|---|
| fp32 (export sherpa-onnx) | 72 / 65 | 2,5 GB | 3,0 GB | 0,07 |
| fp16 | 73 / 65 | 1,3 GB | 4,2 GB | 0,06 |
| 8 bits, bloques de 32 (este repo) | 73 / 65 | 0,95 GB | 1,5 GB | 0,08 |
| 4 bits, bloques de 32 (este repo) | 72 / 65 | 0,68 GB | 1,4 GB | 0,06 |
| int8 (export sherpa-onnx) | 28 / 7 | 0,65 GB | 1,3 GB | 0,05 |

Prueba en dispositivos con un clip alemán de 119 segundos de FLEURS (`bench/fleurs-de-120s.wav`), sherpa-onnx 2.0.1 en CPU:

| Dispositivo | int8 (export sherpa) | 4 bits | 8 bits | fp32 |
|---|---|---|---|---|
| iPad Air 4 (A14, 4 GB, 3 hilos) | 0,07 · 0,9 GB | 0,16 · 0,95 GB | 0,18 · 1,3 GB | no cabe |
| Xiaomi Pad 6 Max 14 (Snapdragon 8+ Gen 1, 4 hilos) | 0,12 · 1,3 GB | 0,18 · 1,8 GB | 0,20 · 1,9 GB | 0,19 · 3,2 GB |
| Portátil Ryzen AI 9 HX 370 (x86, 4 hilos) | 0,19 · 1,2 GB | 0,23 · 1,2 GB | 0,35 · 1,5 GB | 0,22 · 3,0 GB |
| Pixel 9 Pro Fold (Tensor G4, 4 hilos) | 0,31 · 1,6 GB | 0,67 · 1,8 GB | 0,95 · 2,4 GB | 0,64 · 3,6 GB |

Palabras erróneas en el clip: int8 3,5-4,5 %, 4 bits 1,5-3 %, 8 bits y fp32 2,5-3,5 %. El Pixel aplica throttling térmico durante ejecuciones consecutivas; las cifras de Android se muestrean cada medio segundo y pueden perder picos cortos.

No se publican resultados de benchmarks estándar (WER por idioma, MMLU, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: encoder de 0,95 GB (8 bits) o 0,68 GB (4 bits), más decoder y joiner int8 y tokens. Memoria pico del proceso medida entre 0,95 GB y 2,4 GB según dispositivo y cuantización.
- Cabe en GPUs de consumo y en CPU: no requiere GPU; está pensado para CPU con onnxruntime. No se proporcionan requisitos de VRAM en GPU.
- Dispositivos verificados: iPad Air 4 (A14, 4 GB), Xiaomi Pad 6 Max 14 (Snapdragon 8+ Gen 1), Pixel 9 Pro Fold (Tensor G4), portátil con Ryzen AI 9 HX 370.
- Opciones de despliegue: sherpa-onnx 2.0.1 o superior (incluye onnxruntime 1.28.2 con `MatMulNBits` en Linux, Android e iOS). No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: factor de tiempo real de 0,06-0,08 en CPU x86 con 4 hilos; 0,16-0,67 en dispositivos móviles con la versión de 4 bits; 0,18-0,95 con 8 bits. El 4 bits es más rápido que el 8 bits en todos los dispositivos medidos porque los kernels CPU de onnxruntime están optimizados para `MatMulNBits` de 4 bits.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (acuerdo en prueba del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (encoder 4 bits, bloques de 32) | 0,6 B | no disponible | 72 / 65; 1,5-3 % palabras erróneas | CC BY 4.0 | ONNX para sherpa-onnx |
| Este repo (encoder 8 bits, bloques de 32) | 0,6 B | no disponible | 73 / 65; 2,5-3,5 % palabras erróneas | CC BY 4.0 | ONNX para sherpa-onnx |
| Export int8 sherpa-onnx (csukuangfj) | 0,6 B | no disponible | 28 / 7; 3,5-4,5 % palabras erróneas | CC BY 4.0 | ONNX para sherpa-onnx |
| Export fp32 sherpa-onnx (csukuangfj) | 0,6 B | no disponible | 72 / 65; 2,5-3,5 % palabras erróneas | CC BY 4.0 | ONNX para sherpa-onnx |
| Export fp16 sherpa-onnx (fyychs) | 0,6 B | no disponible | 73 / 65; 2,5-3,5 % palabras erróneas | CC BY 4.0 | ONNX para sherpa-onnx |

No se dispone de comparativas con otros modelos ASR de tamaño similar (por ejemplo Whisper) en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo exclusivamente ASR: no genera texto libre, no hace razonamiento ni tool calling.
- La cuantización en bloques de 32 solo afecta a los 217 MatMul con pesos constantes; el resto de operaciones permanece en fp32, por lo que el ahorro de memoria es menor que una cuantización total.
- Requiere onnxruntime con soporte para `MatMulNBits`; versiones de sherpa-onnx anteriores a 2.0.1 o con onnxruntime sin ese operador no podrán cargar el encoder.
- El encoder de 4 bits puede ser ligeramente menos preciso que el fp32 en algunos dominios (1,5-3 % de palabras erróneas frente a 2,5-3,5 % en la prueba del autor, sin diferencia significativa), pero no hay evaluación independiente por idioma.
- El modelo base está entrenado para 25 idiomas europeos; no se documenta cobertura de otros idiomas ni de acentos fuera de ese conjunto.
- Licencia CC BY 4.0: permite uso comercial con atribución a NVIDIA (modelo base), al proyecto k2-fsa (export sherpa-onnx) y al autor de esta cuantización.
- Los datos de rendimiento provienen de pruebas del autor con un único clip de FLEURS y una grabación de aula; no hay benchmarks estandarizados publicados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria adicional.
- Las mediciones en Android pueden subestimar picos de memoria por el muestreo cada medio segundo y verse afectadas por throttling térmico.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fyychs/parakeet-tdt-0.6b-v3-nbits-sherpa-onnx
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Export fp32 para sherpa-onnx: https://huggingface.co/csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3
- Export int8 para sherpa-onnx: https://huggingface.co/csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8
- Export fp16 para sherpa-onnx: https://huggingface.co/fyychs/parakeet-tdt-0.6b-v3-fp16-sherpa-onnx
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
