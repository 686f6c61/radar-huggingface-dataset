# codepawl/Qwen4-35B-A3B-cinder

## Resumen

Qwen4-35B-A3B-cinder es una distribución de pesos cuantizados del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario codepawl bajo licencia Apache 2.0. No se trata de un modelo entrenado desde cero, sino de un empaquetado (prepack) optimizado para ejecutar el modelo en Macs con Apple Silicon y 24 GB de memoria unificada, empleando la herramienta propia `cinder`. El repositorio tiene 28,3 GB y el checkpoint safetensors declara 35.896.231.808 parámetros totales, coherente con una arquitectura MoE de 35B con aproximadamente 3B activos (sufijo A3B).

La relevancia de esta ficha reside en que demuestra una técnica de despliegue en el borde: cuantización mixta (4 bits en la mayoría de capas, 3 bits en expertos enrutados, 6 bits en hyper-connections, 8 bits en puertas de enrutamiento) combinada con offload de la tabla de embeddings n-gram por capa a NVMe, decodificación especulativa con un drafter DFlash2 y decodificación multi-token (MTP). Con ello consigue que un modelo de 35B quepa en 14,40 GiB de memoria GPU residente en un MacBook Air M5 de 24 GiB, con velocidades de decodificación medidas de entre 38,45 y 170,64 tok/s según el modo.

Es importante subrayar que la información disponible proviene exclusivamente de la model card y de los metadatos de Hugging Face; no hay papers, benchmarks estándar (MMLU, HumanEval, GSM8K) ni detalles del entrenamiento del modelo base. Cualquier dato no cubierto se marca como no disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con capas DeltaNet, QSA, hyper-connections y shared experts; incluye drafter DFlash2 para decodificación especulativa |
| Parámetros totales | 35.896.231.808 (≈35,9B) |
| Parámetros activos | no disponible (el sufijo A3B sugiere ~3B, sin confirmación numérica) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Mixta: 4 bits (DeltaNet, QSA, shared-expert, embedding, lm_head), 3 bits (expertos MoE enrutados), 6 bits grupo 64 (hyper-connections), 8 bits (puertas de enrutamiento); drafter en 4/8 bits |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors + `ple_store.bin` (tabla de embeddings n-gram offloaded) + carpeta `dflash2/` con pesos del drafter |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) que incorpora capas DeltaNet y QSA, además de hyper-connections y expertos compartidos. El prepack `cinder` no reentrena el modelo: reorganiza y cuantiza los pesos para reducir la huella de memoria. En concreto, la tabla de embeddings n-gram por capa (11,94 GiB) se descarga a un fichero `ple_store.bin` que `cinder` lee desde NVMe mediante seis hilos de núcleos de eficiencia (E-cores). Las capas restantes se empaquetan a 4 bits, salvo los expertos enrutados (3 bits), las hyper-connections (6 bits, group_size=64) y las puertas de enrutamiento (8 bits).

El sistema incorpora decodificación especulativa mediante un drafter DFlash2 cuantizado (273 MiB, 4/8 bits) derivado de RadixArk/Qwen4-35B-A3B-Dflash2, y decodificación multi-token (MTP) con tamaños de bloque S=2/3 y S=8. También se describe un modo de edición de código con "Suffix + DFlash2" que alcanza un 98,0 % de aceptación. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si el modelo base usó RLHF o DPO; esos datos no están en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Generación y edición de código: la model card reporta 10/12 tareas superadas en una evaluación de calidad de código (83,3 %) con "effort off" y 0 MiB de swap.
- Decodificación especulativa con drafter DFlash2 y decodificación multi-token (MTP) para acelerar la inferencia.
- Edición de código con relleno de sufijo (Suffix + DFlash2), con alta tasa de aceptación (98,0 %).
- Ejecución en Apple Silicon con memoria unificada de 24 GiB y offload a NVMe.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el modo "effort low" sugiere control de esfuerzo de razonamiento, sin más detalle.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible (no se mencionan etiquetas think en la model card).

## Casos de uso

- Desarrollo de código en un portátil Apple Silicon: el modelo permite autocompletar y editar código en un MacBook Air M5 de 24 GiB sin swap, con 58,40 tok/s en generación fresca (MTP S=2/3) y 170,64 tok/s en edición con sufijo, lo que lo hace viable para asistentes locales de programación.
- Edición de código en IDE con relleno de sufijo: el modo "Suffix + DFlash2" con 98,0 % de aceptación está pensado para reescribir fragmentos existentes manteniendo el contexto posterior, un escenario típico de autocompletado inline.
- Prototipado de agentes locales sin conexión: al ejecutarse íntegramente en el dispositivo con offload a NVMe, permite probar flujos de razonamiento y generación de código sin enviar datos a la nube.
- Evaluación de técnicas de cuantización mixta: investigadores pueden reproducir el prepack con `cinder` y medir el impacto de 3/4/6/8 bits y del offload de embeddings en calidad y latencia.
- Benchmarking de decodificación especulativa en el borde: el drafter DFlash2 y MTP permiten estudiar tasas de aceptación y ganancias de throughput en hardware de consumo (M5).
- Docencia y experimentación con modelos MoE de 35B: sirve para demostrar que un MoE grande puede ejecutarse en 14,40 GiB de memoria GPU residente con cuantización agresiva, sin necesidad de GPUs de datacenter.

## Benchmarks y rendimiento

Los únicos datos publicados son mediciones de rendimiento en vivo en un MacBook Air M5 de 24 GiB, no benchmarks estándar de calidad (MMLU, HumanEval, GSM8K no están disponibles).

| Métrica | Checkpoint original | Prepack `cinder` |
|---|---|---|
| Memoria GPU residente | 32,8 GiB (OOM / swap) | 14,40 GiB (pico 16,10 GiB, 0 MiB swap) |
| Decodificación base (S=1) | No residente | 38,45 tok/s (26,01 ms/tok) |
| Generación fresca de código (MTP S=2/3) | No conectado | 58,40 tok/s (69,7 % aceptación) |
| Generación fresca de código (DFlash2 S=8) | No conectado | 67,96 tok/s (54,4 % aceptación) |
| Edición de código (Suffix + DFlash2) | No conectado | 170,64 tok/s (98,0 % aceptación) |
| TTFT en caliente, coding 2K (`lz4`) | 9.981 ms en frío | 22,71 ms NVMe / 31,62 ms RAM |
| Evaluación de calidad de código (12 tareas) | No medida | 10/12 (83,3 %, effort off, 0 MiB swap) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 14,40 GiB residentes en GPU (pico 16,10 GiB) en el prepack; el checkpoint original requiere 32,8 GiB y provoca OOM/swap en 24 GiB.
- Hardware objetivo: Apple Silicon con 24 GiB de memoria unificada; las mediciones se hicieron en un MacBook Air M5 de 24 GiB.
- Almacenamiento: el repositorio ocupa 28,3 GB; se recomienda NVMe para el offload de `ple_store.bin` (11,94 GiB) y para reducir el TTFT (22,71 ms NVMe frente a 31,62 ms en RAM).
- GPU de consumo: no aplica directamente, ya que el formato es MLX para Apple Silicon; no hay datos de ejecución en RTX 4090, A100 o H100.
- Opciones de despliegue: `cinder` (repositorio github.com/codepawl/cinder) con `uv run cinder chat --effort low`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 38,45 tok/s en decodificación base, 58,40 tok/s con MTP S=2/3, 67,96 tok/s con DFlash2 S=8 y 170,64 tok/s en edición con sufijo; TTFT de 22,71 ms (NVMe) o 31,62 ms (RAM) en caliente para coding 2K.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estándar del modelo base ni de alternativas en la información proporcionada, por lo que la comparación se limita a características estructurales.

| Modelo | Parámetros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| Qwen4-35B-A3B-cinder | 35,9B (MoE, ~3B activos según nombre) | no disponible | apache-2.0 | MLX + safetensors, `cinder` en Apple Silicon |
| Qwen/Qwen4-35B-A3B (base) | 35,9B (MoE) | no disponible | no disponible | safetensors estándar |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible (drafter, 273 MiB cuantizado) | no disponible | no disponible | drafter de decodificación especulativa |

No se conocen en la información proporcionada otros modelos comparables de la misma categoría (MoE de ~35B con ~3B activos) con datos de rendimiento que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Modelo derivado: no es un modelo entrenado por el autor; la calidad depende íntegramente de Qwen/Qwen4-35B-A3B, del que no se documentan datos de entrenamiento ni sesgos.
- Cuantización agresiva: los expertos enrutados a 3 bits y la mayoría de capas a 4 bits pueden degradar la calidad frente al modelo original; la única medición publicada es 10/12 en 12 tareas de código, sin comparación con el checkpoint completo.
- Dependencia de hardware: el prepack está diseñado para Apple Silicon con MLX y 24 GiB; no hay garantías de funcionamiento en otras plataformas ni de que las velocidades se reproduzcan en otros chips.
- Offload a NVMe: el rendimiento depende de la velocidad del SSD y del uso de seis hilos de E-cores; en discos lentos el TTFT y el throughput pueden degradarse.
- Idiomas y contexto: no disponibles; no se puede confirmar el soporte multilingüe ni la ventana de contexto real.
- Tool calling, agentes y modo thinking: no documentados; no deben asumirse en producción sin verificación.
- Licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base y del drafter (RadixArk), cuyas licencias no se detallan en la información disponible.
- Madurez: repositorio con 0 descargas y 1 like en el momento de la consulta; creado y actualizado el mismo día (2026-12-07), sin señales de validación comunitaria.
- Riesgo de alucinación: no evaluado en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/codepawl/Qwen4-35B-A3B-cinder
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de `cinder`: https://github.com/codepawl/cinder
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
