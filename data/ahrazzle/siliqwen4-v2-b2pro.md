# ahrazzle/siliqwen4-v2-b2pro

## Resumen

SiliQwen4-v2-b2pro (nombre interno `Qwen4-35B-A3B-SLQW-v5-8GB-B2-Pro-mlabs`) es una version cuantizada y reempaquetada del modelo MoE `Qwen/Qwen4-35B-A3B` de Qwen, publicada por el usuario ahrazzle. Su objetivo es comprimir un modelo de mezcla de expertos de gran tamano (256 expertos, top-8 activos por token) en un unico archivo binario `.slqw v5` de 14,6105 GiB para ejecutarlo dentro de un presupuesto de 8 GiB de VRAM y 31 GiB de RAM de host.

La arquitectura subyacente es un transformer MoE con 40 capas, dimension oculta de 2048 y vocabulario de 248.320 tokens. El empaquetado emplea codecs de reticulado (D4 y E8), cuantizacion MXFP8 para la tabla de embeddings y mantiene algunos tensores en FP32/INT64 sin comprimir. Se eliminaron 364 tensores del modelo original correspondientes a vision y MTP, por lo que el modelo es exclusivamente de generacion de texto.

Es relevante como experimento de compresion agresiva (tasas de 1,5625 a 4,125 bits por peso) orientada a hardware de consumo, pero debe tratarse con cautela: el propio autor indica que el runtime CUDA necesario, el ajuste real en 8 GiB, la velocidad y la precision end-to-end no estan verificados en hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 40 capas, hidden 2048, vocab 248.320 |
| Parametros totales | 35B (segun nombre del modelo base `Qwen4-35B-A3B`; no se detalla desglose) |
| Parametros activos | A3B (aproximadamente 3B activos por token, segun nomenclatura del modelo base) |
| Longitud de contexto | 32.768 tokens (no verificado) |
| Tipos de cuantizacion | Codecs propietarios `.slqw v5`: `D4_SHIFT256_H64` (2,125 bpw), `E8_H64` (4,125 bpw), `D4_4D4STAR_H64` (1,5625 bpw), `MXFP8_G32` (8,25 bpw), `FP32_RAW`, `INT64_RAW` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | Archivo binario `.slqw v5` (15.687.935.296 bytes, 14,6105 GiB) |

Datos adicionales del archivo: SHA-256 `077a4097771946291ca4b302064dc0557d40c4cf3626b0faf898c1468614dd8b`; 21.502 tensores empaquetados y 364 eliminados; histograma de codecs: `D4_SHIFT256_H64` 20.808, `E8_H64` 445, `FP32_RAW` 245, `INT64_RAW` 3, `MXFP8_G32` 1.

## Arquitectura y entrenamiento

El modelo deriva del checkpoint `Qwen/Qwen4-35B-A3B` (commit fijado `849378c8db0d4537b7c6731738147378729d8920`). La arquitectura es un transformer de mezcla de expertos con 256 expertos por capa y enrutamiento top-8: solo 8 expertos se activan por token, de modo que la mayor parte de los pesos comprimidos permanece inactiva durante la inferencia. El empaquetado conserva todos los expertos pero cada token toca solo una fraccion pequena.

La compresion se realiza mediante codecs de reticulado: `D4_SHIFT256_H64` y `E8_H64` redondean grupos de valores a redes D4 y E8 respectivamente, almacenando el indice del punto de red y un byte de escala. La tabla de embeddings usa `MXFP8_G32` (punto flotante de 8 bits con una escala compartida por cada 32 valores) y el LM head usa `E8_H64`. Unos pocos tensores sensibles se mantienen exactos en `FP32_RAW` e `INT64_RAW`. Se eliminaron los 364 tensores de vision y MTP del modelo original.

El runtime planificado (no verificado en hardware) incluye permutacion paginada de embeddings PLE por niveles con una puerta estadistica (R^2_adj >= 0,30), cache KV en NVFP4 e indexado disperso Block-4 QSA para reducir el trabajo de atencion en prompts largos. El autor indica que estos kernels CUDA permanecen sin verificar a la espera de la evaluacion en GPU (Stage-3). El empaquetado se ejecuto en una GPU en la nube y las comprobaciones de SQNR de dequantizacion zero-shot se realizaron en CPU.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto autoregresiva en un unico turno o en conversaciones multi-turno.
- Razonamiento y generacion de codigo, heredados del modelo base Qwen4-35B-A3B (no se documentan capacidades especificas verificadas en esta version cuantizada).
- Capacidad multilingue: no disponible (los idiomas del modelo base no estan documentados en la informacion proporcionada).
- Soporte de tool calling y function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Modo thinking: no disponible (no documentado).
- Vision, audio y video: no soportados; los 364 tensores de vision y MTP fueron eliminados del empaquetado.

## Casos de uso

- Inferencia de un MoE de 35B en GPU de consumo con 8 GiB de VRAM: el empaquetado esta disenado para caber en un presupuesto de 8 GiB de VRAM y 31 GiB de RAM de host, lo que permitiria probar modelos de gran tamano en equipos como RTX 3060 Ti, RTX 4060 o RTX 2070. Requiere un runtime CUDA compatible con `.slqw` que aun no esta verificado en hardware.
- Investigacion sobre cuantizacion por reticulados: el archivo y los receipts de SQNR (`stage2_sqnr_receipt.json`) sirven como caso de estudio reproducible de compresion D4/E8 con tasas de 1,5625 a 4,125 bpw.
- Experimentos de evaluacion de degradacion por compresion: el autor reporta un SQNR minimo de 9,9335 dB en dequantizacion zero-shot, lo que permite medir el impacto en perplejidad y precision frente al modelo original.
- Generacion de texto offline en entornos con RAM de host abundante (31 GiB) y GPU modesta, siempre que se disponga del runtime adecuado y se acepte la perdida de precision.
- Prototipado de pipelines de generacion de texto con contexto de hasta 32.768 tokens (no verificado), aprovechando el cache KV NVFP4 planificado para reducir el consumo de memoria en contextos largos.
- Comparacion de estrategias de empaquetado MoE: el archivo conserva los 256 expertos con enrutamiento top-8, lo que permite estudiar el comportamiento de la activacion dispersa bajo compresion agresiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato cuantitativo de calidad es el SQNR de dequantizacion zero-shot: minimo 9,9335 dB y media de solo cuantizados 17,3383 dB. El autor indica explicitamente que la perplejidad, la precision, la velocidad y el comportamiento real en 8 GiB de GPU estan sin verificar. Tampoco se registraron datos de velocidad ni de energia (telemetria NVML ausente).

## Requisitos de hardware

- VRAM estimada: 8 GiB de VRAM como objetivo de diseno, con 31 GiB de RAM de host (no verificado en hardware).
- GPU recomendadas: el autor menciona hardware Ampere de 8 GiB como objetivo de evaluacion (Stage-3); no se especifican modelos concretos.
- GPU de consumo: el objetivo declarado es 8 GiB de VRAM, compatible en teoria con RTX 3060 Ti, RTX 4060, RTX 2070 o similares, aunque no hay verificacion.
- Opciones de despliegue: requiere un runtime CUDA que entienda el formato `.slqw v5`; la libreria declarada es `custom-cuda`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no registrados.
- Perfil de energia: no registrado (telemetria NVML ausente; estado `UNCONTROLLED_LAPTOP_NOT_CLAIMED`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| SiliQwen4-v2-b2pro | 35B totales / ~3B activos | 32.768 (no verificado) | `.slqw v5` (14,6 GiB) | Apache 2.0 | Publicado, runtime no verificado |
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | No disponible | safetensors | Apache 2.0 | Publicado, referencia upstream |
| Modelos cuantizados GGUF de MoE similares | Variable | Variable | GGUF | Segun modelo | No disponible en la informacion proporcionada |

El modelo base `Qwen4-35B-A3B` es la referencia directa: misma arquitectura y licencia, pero sin compresion y en formato safetensors estandar. No se dispone de datos de benchmarks para establecer comparaciones de rendimiento con alternativas.

## Limitaciones y advertencias

- Precision degradada: el SQNR minimo de dequantizacion zero-shot es de 9,9335 dB, lo que indica perdida de precision significativa en algunos tensores.
- Sin verificacion en hardware: el ajuste real en 8 GiB de VRAM, la velocidad, el comportamiento del cache KV y la precision end-to-end no estan verificados; los kernels CUDA planificados (PLE paginado, cache KV NVFP4, indexado disperso Block-4 QSA) no estan probados.
- Dependencia de runtime propietario: solo funciona con un runtime CUDA que entienda el formato `.slqw v5`; no hay soporte documentado en herramientas estandar como vLLM, llama.cpp, Ollama o TGI.
- Sin capacidades multimodales: los 364 tensores de vision y MTP fueron eliminados; no procesa imagenes, video ni audio.
- Idiomas no documentados: no se especifica que idiomas soporta el modelo.
- Riesgo de alucinacion: no cuantificado; al tratarse de un modelo de generacion de texto sin evaluacion publicada, el riesgo es desconocido.
- Sesgos: no documentados en la informacion disponible.
- Licencia: Apache 2.0, permisiva para uso comercial, pero el autor no ofrece garantias sobre el funcionamiento del runtime.
- Contexto de 32.768 tokens marcado como no verificado; el comportamiento real con contextos largos es incierto.
- El modelo tiene 185 descargas y 0 likes en el momento de la consulta, sin evaluacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/siliqwen4-v2-b2pro
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/849378c8db0d4537b7c6731738147378729d8920/LICENSE
