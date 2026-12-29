# 1bit-MONSTER/Qwen3.8-27B-Q4_0-H32-GGUF

## Resumen
Qwen3.8-27B-Q4_0-H32-GGUF es una cuantizacion experimental del modelo Qwen/Qwen3.8-27B publicada por el usuario 1bit-MONSTER. Se trata de un archivo GGUF en formato Q4_0 cuyos 456 pesos de matriz se han rotado mediante una transformada de Walsh-Hadamard de 32 puntos (H32), con el objetivo de habilitar una ruta W4A4 (pesos de 4 bits por activaciones de 4 bits) en las unidades matriciales de GPUs AMD Strix Halo (Ryzen AI Max+ 395, Radeon 8060S).

El modelo base tiene 27.320.697.856 parametros (unos 27,3B) y esta pensado para generacion de texto conversacional. La propuesta resulta de interes tecnico para quienes investigan cuantizacion extrema y aceleracion en hardware de consumo AMD, pero el propio autor advierte de que el formato fue abandonado por el motor para el que se creo: `1bit serve` rechaza estos archivos y llama.cpp sin esa ruta calcula resultados incorrectos. La ficha, por tanto, documenta una pieza historica mas que un artefacto recomendable para produccion.

El repositorio ocupa 15,9 GB y se distribuye bajo licencia Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.8-27B); no disponible el detalle interno del repositorio |
| Parametros totales | 27.320.697.856 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no se especifica en la informacion del repositorio) |
| Tipos de cuantizacion | Q4_0 con rotacion Walsh-Hadamard de 32 puntos (H32); ruta W4A4, pesos y activaciones de 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tamano del repo: 15,9 GB) |

## Arquitectura y entrenamiento
El archivo deriva de Qwen/Qwen3.8-27B y no incluye entrenamiento adicional: es una cuantizacion post-entrenamiento. El proceso, documentado en la model card, consiste en aplicar una transformada de Walsh-Hadamard de 32 puntos a los 456 pesos de matriz del modelo y a la matriz de importancia (`imatrix_unsloth.gguf`), y a continuacion cuantizar a Q4_0 con `llama-quantize --allow-requantize --override-kv onebit.hadamard_q4_0=int:32`.

La rotacion Hadamard se usa para repartir la energia de las activaciones y mantenerlas cerca del modelo original cuando se operan en 4 bits, permitiendo matmul W4A4 en las unidades matriciales de la GPU AMD Strix Halo. La ruta solo funciono correctamente en una compilacion ROCm ligera del motor 1bit que ya ha sido eliminada, junto con el script generador (`tools/hadamard_q4_0.py`). No hay informacion sobre datos de entrenamiento, RLHF o DPO del modelo base en el material disponible.

## Capacidades
- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Ejecucion en una ruta W4A4 concreta (antiguamente soportada por el motor 1bit en ROCm para Strix Halo).
- Compatibilidad de endpoints declarada mediante el tag `endpoints_compatible`.
- Soporte de tool calling, agentes, razonamiento multi-paso, matematicas, codigo, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Nota: cualquier capacidad heredada del base Qwen3.8-27B queda condicionada a que el archivo se cargue en una implementacion compatible; el autor indica que el motor actual lo rechaza y llama.cpp estandar produce resultados basura.

## Casos de uso
- Investigacion sobre cuantizacion W4A4: sirve como artefacto de referencia para reproducir o estudiar el efecto de la rotacion Hadamard de 32 puntos en la fidelidad frente a BF16 (89,3 % same top-1, KLD medio 0,055).
- Analisis forense de formatos GGUF: permite examinar el metadato `onebit.hadamard_q4_0 = 32` y entender como un motor valida y rechaza formatos retirados.
- Documentacion de regresiones de compatibilidad: util para equipos que mantienen forks de llama.cpp, dado que el autor midio KLD 11,57 y 0,000 % same top-1 con un build CPU sin la ruta correspondiente.
- Estudio de throughput en Strix Halo: los datos historicos (440-470 tok/s en prefill de 1.838 tokens y unos 11 tok/s en decodificacion sin drafter) sirven de punto de partida para comparar rutas de aceleracion en gfx1151.
- Reproduccion academica de benchmarks: la model card detalla el metodo (`llama-perplexity --kl-divergence`, wikitext-2, 40 x 512) y las salvedades de la referencia BF16.
- No se recomienda como modelo de produccion para atencion al cliente, generacion de codigo, agentes u otras tareas conversacionales: para esos casos el autor remite a Unsloth `UD-Q4_K_XL` o `UD-Q4_K_M` con el motor 1bit en ruta HRX.

## Benchmarks y rendimiento
Datos medidos en Strix Halo el 2026-09-28, KLD frente a BF16 sobre wikitext-2 (40 x 512) y pp512 con `llama-bench` (ub 512):

| Qwen3.8-27B | pp512 | PPL | Mean KLD | Same top token |
|---|---|---|---|---|
| Q4_0, exact int8 | ~400 | 6,021 | 0,029 | 91,9 % |
| Q4_0, W4A4 sin rotacion | 461-488 | 6,241 | 0,084 | 87,4 % |
| Este archivo, W4A4 | 509 | 6,096 | 0,055 | 89,3 % |

Rendimiento historico con `1bit serve --device hrx` en Strix Halo gfx1151 (no reproducible con el motor actual):

| Ruta | Prueba | Resultado | MTP / drafter |
|---|---|---|---|
| `1bit serve --device hrx`, este archivo | Prefill, prompt de 1.838 tokens | 440-470 tok/s | Desactivado |
| `1bit serve --device hrx`, este archivo | Decodificacion | ~11 tok/s | Desactivado |

Referencia alternativa citada por el autor (mismo modelo, otros GGUF):

| Archivo | Same top-1 vs BF16 | Tamano |
|---|---|---|
| Unsloth `UD-Q4_K_XL` | 95,784 % (KLD 0,006792) | 16,35 GiB |
| Unsloth `UD-Q4_K_M` | 95,980 % (KLD 0,009719) | 15,43 GiB |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks estandar de calidad conversacional en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: el repo ocupa 15,9 GB en Q4_0, por lo que la inferencia requiere en torno a esa cifra mas la sobrecarga de contexto y KV cache (no se detalla en la informacion).
- GPU objetivo original: AMD Strix Halo (Ryzen AI Max+ 395 / Radeon 8060S, gfx1151) con ROCm y la ruta W4A4 de la compilacion ligera del motor 1bit, hoy eliminada.
- GPU recomendadas: no disponible fuera de Strix Halo; el autor no documenta otras plataformas.
- Cabe en GPU de consumo: si, en Strix Halo con memoria unificada; no hay datos para GPUs de consumo NVIDIA o AMD discretas. El autor menciona como alternativa la ruta Vulkan del motor 1bit para ejecutar los GGUF de Unsloth con el drafter DFlash2 (45,7 tok/s en codigo con drafter activado).
- Opciones de despliegue: ninguno funcional en la actualidad. `1bit serve` rechaza el archivo por el metadato `onebit.hadamard_q4_0 = 32`; llama.cpp estandar lo carga pero calcula basura (KLD medio 11,57, 0,000 % same top-1, build CPU `f50b2dac6`, 2026-11-29, wikitext-2 40 x 512).
- Latencia y throughput estimados: historicos de 440-470 tok/s en prefill y ~11 tok/s en decodificacion sin drafter en Strix Halo; no reproducibles hoy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Same top-1 vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Q4_0-H32-GGUF (este) | 27,32B | no disponible | 89,3 % (40 x 512) | Apache 2.0 | Publicado, pero no ejecutable en motores actuales |
| Unsloth `UD-Q4_K_XL` (Qwen3.8-27B-GGUF) | ~27B (base) | no disponible | 95,784 % (16 x 512) | Apache 2.0 (base) | Disponible; recomendado por el autor |
| Unsloth `UD-Q4_K_M` (Qwen3.8-27B-GGUF) | ~27B (base) | no disponible | 95,980 % (16 x 512) | Apache 2.0 (base) | Disponible |
| 1bit-MONSTER/Qwen3.8-27B-GGUF-loom | ~27B (base) | no disponible | no disponible (7/7 gates de correccion en Strix Halo) | Apache 2.0 (base) | Disponible para ruta Loom |

Advertencia de comparabilidad: los valores 40 x 512 de este archivo no son directamente comparables con la referencia `base-bf16.kld` de 16 x 512 que usan las tarjetas de la familia MTP, segun indica el propio autor.

## Limitaciones y advertencias
- Formato abandonado: `1bit serve` rechaza explicitamente estos archivos y la ruta ROCm W4A4 que los ejecutaba, junto con el script `tools/hadamard_q4_0.py`, ha sido eliminada.
- Incompatibilidad con llama.cpp estandar: carga el archivo pero produce salida incorrecta (KLD medio 11,57 y 0,000 % same top-1 frente a BF16), porque las activaciones no se rotan.
- Calidad por debajo del umbral propio del autor: 89,3 % same top-1 frente al 95 % exigido para este tipo de publicaciones; la fidelidad es inferior a las cuantizaciones Unsloth UD-Q4_K_XL y UD-Q4_K_M.
- Trazabilidad parcial: la referencia BF16 usada en las mediciones no tiene sha256 registrado (`reference-unrecorded`).
- Decodificacion lenta: ~11 tok/s sin drafter, lo que lo hace inadecuado para cargas de generacion iterativa.
- Sin drafter disponible: la ruta no realiza decodificacion especulativa ni aplica MTP.
- Idiomas, contexto y sesgos: no disponibles en la informacion proporcionada.
- Licencia: Apache 2.0 permite uso comercial, pero la utilidad practica del archivo es nula mientras ningun motor actual lo ejecute correctamente.
- Para produccion, el autor redirige a los GGUF estandar de Unsloth o al paquete Loom del mismo modelo.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen3.8-27B-Q4_0-H32-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Documentacion del motor sobre serve: https://github.com/1bit-MONSTER/engine/blob/main/docs/serve.md
- GGUF recomendado (Unsloth): https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Paquete Loom: https://huggingface.co/1bit-MONSTER/Qwen3.8-27B-GGUF-loom
- Tarjeta de referencia Q4_K_M-MTP-Q6K: https://huggingface.co/1bit-MONSTER/Qwen3.8-27B-Q4_K_M-MTP-Q6K-GGUF
- Coleccion de variantes Qwen3.8: https://huggingface.co/collections/1bit-MONSTER/qwen38-variants-1bit-monster-6b0efbb746440fc0c454e3f1
- Perfil del autor: https://huggingface.co/1bit-MONSTER
