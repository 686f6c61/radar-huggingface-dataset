# 1bit-MONSTER/Qwen3.8-27B-Q4_0-H32-GGUF

## Resumen

Qwen3.8-27B-Q4_0-H32-GGUF es una cuantizacion experimental del modelo Qwen3.8-27B de Alibaba Qwen, publicada por el usuario independiente 1bit-MONSTER. Se trata de un GGUF Q4_0 cuyos pesos de matmul han sido rotados mediante una transformada de Walsh-Hadamard de 32 puntos, disenado especificamente para la ruta de prompt-processing del motor propietario "1bit engine" sobre hardware AMD Strix Halo (Ryzen AI Max+ 395, Radeon 8060S). El objetivo era ejecutar multiplicaciones 4-bit x 4-bit (W4A4) en las unidades matriciales de la GPU integrada, manteniendo las activaciones cercanas al modelo completo gracias a la rotacion.

El modelo es relevante ahora como caso de estudio negativo: el propio autor advierte en la model card que el motor 1bit ha abandonado este formato. La version actual de `1bit serve` rechaza explicitamente los ficheros H32 (marcados con `onebit.hadamard_q4_0 = 32`), y la ruta ROCm ligera que lo ejecutaba, junto con el script `tools/hadamard_q4_0.py` que lo generaba, han sido eliminados. Un build estandar de llama.cpp carga el fichero pero produce resultados incorrectos: se midio un KLD medio de 11,57 y un 0,000 % de coincidencia en top-1 frente a BF16.

El repositorio se conserva unicamente como registro historico. Para ejecutar Qwen3.8-27B en produccion, el autor recomienda GGUF estandar como Unsloth UD-Q4_K_XL o UD-Q4_K_M, que superan el umbral de calidad del 95 % de coincidencia top-1 frente a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.8-27B), pesos de matmul rotados con Walsh-Hadamard de 32 puntos |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 con rotacion Hadamard (W4A4); requiere el formato H32 del motor 1bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_0-H32) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-27B, un transformer denso de 27.320 millones de parametros desarrollado por Alibaba Qwen. Esta publicacion no entrena ni afina el modelo: es una cuantizacion post-entrenamiento. El proceso de generacion consistio en aplicar una rotacion Walsh-Hadamard de 32 puntos a los 456 pesos de matmul del GGUF Q8_0 original, aplicar la misma rotacion a la imatrix (`imatrix_unsloth.gguf`) y ejecutar `llama-quantize --allow-requantize` con la clave `onebit.hadamard_q4_0=int:32` para producir el fichero Q4_0 final.

La innovacion tecnica reside en la rotacion Hadamard: al rotar los pesos, las activaciones de 4 bits se mantienen mas proximas a las del modelo completo, lo que permite operaciones W4A4 con menor degradacion que un Q4_0 convencional sin rotacion. Los datos de entrenamiento del modelo base no se detallan en la informacion disponible. No se menciona RLHF, DPO ni decodificacion especulativa propia; de hecho, la ruta de este fichero no realiza speculative decoding (MTP desactivado).

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Hereda las capacidades del modelo base Qwen3.8-27B, aunque la cuantizacion degrada la fidelidad: 89,3 % de coincidencia top-1 frente a BF16, por debajo del umbral de calidad del 95 % que el propio autor considera aceptable.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para este fichero cuantizado.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta relleno).
- Capacidades especiales (vision, audio, thinking mode): no disponibles.
- Estado operativo: ninguna version actual del motor 1bit ejecuta este fichero correctamente.

## Casos de uso

- Archivo y reproducibilidad de investigacion: conservar el fichero como referencia del formato H32 y de las mediciones KLD asociadas, util para estudiar el impacto de la rotacion Hadamard en cuantizaciones W4A4.
- Analisis de degradacion por cuantizacion: comparar las metricas de este fichero (PPL 6,096, KLD 0,055, 89,3 % top-1) con Q4_0 exacto int8 y Q4_0 sin rotacion para entender el equilibrio entre velocidad de prefill y fidelidad.
- Benchmarking de hardware Strix Halo: usar los datos historicos de pp512 (509 tok/s) como referencia de lo que lograba la ruta ROCm W4A4 en el Ryzen AI Max+ 395.
- Evaluacion de motores de inferencia: emplear el fichero para verificar que builds de llama.cpp o del motor 1bit detectan y rechazan correctamente formatos obsoletos.
- Docencia sobre formatos GGUF: ilustrar como una clave de metadatos (`onebit.hadamard_q4_0`) puede invalidar un fichero en motores que no soportan la transformacion.
- Migracion a alternativas: utilizar la tabla comparativa de la model card para justificar el cambio a Unsloth UD-Q4_K_XL (95,784 % top-1) o UD-Q4_K_M (95,980 % top-1) en despliegues reales.

## Benchmarks y rendimiento

Mediciones realizadas en Strix Halo el 2026-09-28, KLD frente a BF16 sobre wikitext-2 (40 x 512 posiciones), pp512 con llama-bench (ub 512):

| Variante Qwen3.8-27B | pp512 | PPL | KLD medio | Mismo token top-1 |
|---|---|---|---|---|
| Q4_0, int8 exacto | ~400 | 6,021 | 0,029 | 91,9 % |
| Q4_0, W4A4 sin rotacion | 461-488 | 6,241 | 0,084 | 87,4 % |
| Este fichero, W4A4 | 509 | 6,096 | 0,055 | 89,3 % |

Rendimiento historico con `1bit serve` (ruta HRX, 2026-09-28, no reproducible en el motor actual):

| Ruta | Prueba | Resultado | MTP / drafter |
|---|---|---|---|
| `1bit serve --device hrx`, este fichero | prefill, prompt de 1.838 tokens | 440-470 tok/s | off (sin drafter) |
| `1bit serve --device hrx`, este fichero | decode | ~11 tok/s | off (sin drafter) |

Referencia de calidad de alternativas estandar sobre la misma base (16 x 512 posiciones, `base-bf16.kld`):

| Fichero | Mismo top-1 vs BF16 | Tamano |
|---|---|---|
| Unsloth UD-Q4_K_XL | 95,784 % (KLD 0,006792) | 16,35 GiB |
| Unsloth UD-Q4_K_M | 95,980 % (KLD 0,009719) | 15,43 GiB |

Nota del autor: el sha256 del fichero de referencia BF16 no se registro, y las filas de 40 x 512 no son directamente comparables con la referencia actual de 16 x 512.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 15,9 GB; en inferencia W4A4 se necesita espacio adicional para activaciones y cache KV, no cuantificado en la informacion disponible.
- GPU objetivo original: AMD Ryzen AI Max+ 395 con Radeon 8060S (Strix Halo, gfx1151), usando las unidades matriciales en modo W4A4 bajo ROCm.
- GPU recomendadas: exclusivamente hardware Strix Halo con la ruta ROCm ligera del motor 1bit, ya eliminada. En cualquier otra GPU el fichero no produce resultados validos.
- Cabe en GPU consumer: si, en el sentido de que el fichero de 15,9 GB entra en memoria unificada de Strix Halo; no es utilizable en GPUs NVIDIA consumer con llama.cpp estandar porque los resultados son incorrectos.
- Opciones de despliegue: ninguna operativa. `1bit serve` actual rechaza el fichero por nombre; llama.cpp sin la ruta especifica lo carga pero calcula basura (KLD 11,57, 0,000 % top-1). Alternativa recomendada: Unsloth UD-Q4_K_XL con `1bit serve -m Qwen3.8-27B-UD-Q4_K_XL.gguf --device hrx`, o la ruta Vulkan con drafter DFlash2 (45,7 tok/s en codigo con drafter activado).
- Latencia y throughput: datos historicos de 440-470 tok/s en prefill y ~11 tok/s en decode sin drafter; no reproducibles en el motor actual.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este fichero (Q4_0-H32) | 27,3 B | no disponible | 89,3 % top-1 (KLD 0,055) | Apache 2.0 | Solo historica; ningun motor actual lo ejecuta |
| Unsloth UD-Q4_K_XL | 27,3 B | no disponible | 95,784 % top-1 (KLD 0,006792) | Apache 2.0 | Disponible en unsloth/Qwen3.8-27B-GGUF; 16,35 GiB |
| Unsloth UD-Q4_K_M | 27,3 B | no disponible | 95,980 % top-1 (KLD 0,009719) | Apache 2.0 | Disponible en unsloth/Qwen3.8-27B-GGUF; 15,43 GiB |
| 1bit-MONSTER Qwen3.8-27B-GGUF-loom | 27,3 B | no disponible | gates 7/7 en Strix Halo | Apache 2.0 | Disponible; paquete Loom para el motor 1bit |

## Limitaciones y advertencias

- Formato abandonado: el motor 1bit ha eliminado la ruta ROCm W4A4 y el script generador; `1bit serve` rechaza el fichero en todos los dispositivos.
- Resultados invalidos en llama.cpp estandar: carga el fichero pero computa basura (KLD medio 11,57, 0,000 % de coincidencia top-1 frente a BF16 medido el 2026-11-29).
- Calidad por debajo del umbral del autor: 89,3 % de coincidencia top-1 frente al 95 % que el propio publicador exige para uso practico.
- Sin decodificacion especulativa: la ruta de este fichero no soporta MTP ni drafter, lo que limita el decode a ~11 tok/s.
- Referencia de medicion incompleta: no se registro el sha256 del fichero BF16 de referencia y las filas de 40 x 512 no son comparables con la referencia actual de 16 x 512.
- Riesgo de alucinacion y sesgos: no documentados especificamente para esta cuantizacion; hereda los del modelo base Qwen3.8-27B, no detallados en la informacion disponible.
- Idiomas soportados: no disponibles; el campo de idiomas del repo esta vacio.
- Licencia Apache 2.0 permite uso comercial, pero la inviabilidad tecnica del fichero hace irrelevante esa permisividad en la practica.
- No usar en produccion: el autor indica explicitamente que "nothing current runs this file; it is kept for the record".

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen3.8-27B-Q4_0-H32-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Coleccion Qwen3.8 variants de 1bit-MONSTER: https://huggingface.co/collections/1bit-MONSTER/qwen38-variants-1bit-monster-6b0efbb746440fc0c454e3f1
- Repositorio del motor 1bit: https://github.com/1bit-MONSTER/engine
- Documentacion de serve del motor: https://github.com/1bit-MONSTER/engine/blob/main/docs/serve.md
- Alternativa recomendada Unsloth: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Paquete Loom del mismo modelo: https://huggingface.co/1bit-MONSTER/Qwen3.8-27B-GGUF-loom
- Ficha de referencia Q4_K_M-MTP-Q6K: https://huggingface.co/1bit-MONSTER/Qwen3.8-27B-Q4_K_M-MTP-Q6K-GGUF
- Pagina de familias de 1bit-MONSTER: https://huggingface.co/1bit-MONSTER#families
