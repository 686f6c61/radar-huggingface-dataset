# EARAI/qwen4-metal-repack

## Resumen

EARAI/qwen4-metal-repack no es un modelo de pesos, sino un repositorio de herramientas y parches que permiten ejecutar el modelo Qwen4-35B-A3B (en su variante no censurada de AtomicChat, cuantizada a IQ2_XXS) en un Mac Apple Silicon de 16 GiB de RAM con Metal y una ventana de contexto de 64K. El problema que resuelve es un fallo de memoria de llama.cpp: al mapear el GGUF en Metal como un único rango de punteros, la tabla PLE (per_layer_token_embd.weight, ~10,7 GiB) queda dentro del working set de la GPU y provoca el error "Insufficient Memory".

El repositorio incluye dos piezas: un repacker en Python (`gguf_repack.py`) que mueve el tensor PLE al final del archivo GGUF para sacarlo del rango mapeado por Metal, y un parche para llama.cpp (`llama-qwen4-ple-direct.patch`) que añade el modo `--lazy-mode on-direct` para leer las filas PLE con `pread()` y `F_NOCACHE`, evitando que la tabla contamine la caché de páginas de macOS. Con ambas piezas, el autor reporta 64K de contexto funcional, ~11,0-11,7 GiB de memoria Metal pico y velocidades de 12-17 tok/s en generación sobre un M5 de 16 GiB.

Es relevante porque demuestra una técnica de ingeniería de sistemas (reordenación de tensores GGUF y lectura directa de tensores perezosos) que permite ejecutar modelos MoE grandes en hardware consumer con memoria unificada limitada, un escenario cada vez más común en inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según el nombre del modelo base: 35B-A3B, 35B totales / 3B activos); detalles de capas no disponibles |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | 3B (según nomenclatura del modelo base) |
| Longitud de contexto | 64K (65536 tokens, verificado con needle-in-haystack en el repo) |
| Tipos de cuantizacion | IQ2_XXS (GGUF, ~22 GB el archivo original) |
| Idiomas soportados | en |
| Licencia | MIT (el repositorio de herramientas); el modelo base tiene su propia licencia que debe aceptarse en AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF |
| Formato de pesos | GGUF (el repo no contiene pesos; contiene scripts y parches) |

## Arquitectura y entrenamiento

Este repositorio no entrena ni define la arquitectura del modelo: distribuye un repacker GGUF y un parche para llama.cpp. El modelo subyacente es Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos, en su variante "Uncensored" publicada por AtomicChat. La innovación técnica del repositorio está en el plano del runtime: el tensor `per_layer_token_embd.weight` (PLE, ~10,73 GiB en IQ2_XXS) se almacena en quinta posición del GGUF, dentro del rango que llama.cpp mapea como un único buffer Metal (`llama_model_loader::get_mapping_range`), lo que hace que cuente contra `recommendedMaxWorkingSetSize` (~12,1 GiB en un Mac de 16 GiB) aunque se lea de forma perezosa.

El repacker reescribe el GGUF colocando el tensor PLE al final del archivo, corrige los offsets de la información de tensores y copia cada payload byte a byte (verificado con sha256 por payload y del archivo completo). El parche añade `--lazy-mode on-direct`, que lee las filas PLE con `pread()` explícito y `F_NOCACHE` en lugar de demand-paging vía mmap, de modo que la tabla no crece en la caché de páginas (sin esto, la caché crecía ~10 GiB al leer 16 filas aleatorias de 72 bytes por token). El issue upstream en llama.cpp (#29465) fue cerrado como stale sin corregirse.

## Capacidades

- Generación de texto y razonamiento en inglés (el modelo base es Qwen4-35B-A3B; el repo solo facilita su ejecución).
- Modo de razonamiento configurable mediante `--reasoning-budget` y `--reasoning-effort` (parámetros de llama.cpp usados en el ejemplo de ejecución).
- Ejecución local en Apple Silicon con Metal, contexto de 64K y cuantización IQ2_XXS.
- Soporte de decodificación con Flash Attention y cachés K/V cuantizadas a q8_0 (según los flags del ejemplo: `--flash-attn on --cache-type-k q8_0 --cache-type-v q8_0`).
- Offloading selectivo de expertos MoE a CPU mediante `-ot` y `--ngl` para ajustar el working set de Metal.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni multilingüismo más allá del inglés.

## Casos de uso

- Inferencia local de un MoE de 35B en un Mac de 16 GiB: aplicando el repack y el parche, se puede servir el modelo con llama-server a 64K de contexto manteniendo el working set de Metal por debajo de ~12,1 GiB, algo inviable con llama.cpp stock por el error de memoria.
- Desarrollo y pruebas de aplicaciones de chat en local: con 12-17 tok/s de generación y 20-31 tok/s de prompt eval, es viable para prototipado interactivo y evaluación de prompts en inglés sin depender de la nube.
- Investigación sobre optimización de memoria en inferencia: el parche y el repacker sirven como referencia reproducible para estudiar el impacto del layout de tensores GGUF en el mapeo Metal y en la caché de páginas de macOS.
- Servidores de inferencia personales en Apple Silicon: el ejemplo con `--parallel 1 -c 65536` y `--host 127.0.0.1 --port 8080` permite exponer una API compatible con llama-server para uso individual.
- Evaluación de modelos no censurados: el modelo base (Qwen4-35B-A3B-Uncensored) se puede ejecutar localmente para comparar comportamientos frente a variantes alineadas, con la ventaja de que los datos no salen de la máquina.
- Integración en pipelines de CI para verificar regresiones de llama.cpp: los self-tests de sha256 del repacker y el script de verificación (`--verify`) permiten comprobar que el repack no altera los pesos antes de desplegar.
- Ajuste automático de parámetros de offloading: el flujo con `llama-fit-params --fit-target 4096` sirve para calcular la lista `-ot` y `--ngl` óptima para cada configuración de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El repositorio sí reporta mediciones de rendimiento del runtime en un Mac M5 de 16 GiB:

| Metrica | Valor medido |
|---|---|
| Contexto aceptado | 65536 tokens (needle-in-haystack pasa) |
| Memoria Metal pico | ~11,0-11,7 GiB (límite 12,1 GiB), ~2 GiB de margen |
| Prompt eval | ~20-31 tok/s (con `--batch-size 512 --ubatch-size 128`) |
| Generación | ~12-17 tok/s |
| Swap adicional | ~1,5-3 GiB sobre la línea base tras cargar y durante el chat |
| Caché de páginas (PLE) | La tabla PLE nunca entra en la caché de páginas con `--lazy-mode on-direct` |

## Requisitos de hardware

- RAM: mínimo 16 GiB en Apple Silicon (la tabla PLE ocupa ~10,7 GiB; el autor indica que otros tamaños pueden comportarse de forma distinta).
- Disco: ~25 GB libres (GGUF original de ~22 GB más la copia repackeada).
- GPU: Apple Silicon con Metal (desarrollado en M5 de 16 GiB); no se documentan requisitos para NVIDIA/AMD.
- Toolchain: Command Line Tools o Xcode para compilar llama.cpp con `-DGGML_METAL=ON -DCMAKE_OSX_ARCHITECTURES=arm64`.
- Despliegue: llama.cpp (commit 5c28615 como referencia del parche) con `llama-server`; no se mencionan vLLM, Ollama ni TGI.
- Ajuste de memoria: `--ngl 42` y lista `-ot` generada con `llama-fit-params -c 65536 -ctk q8_0 -ctv q8_0 --fit-target 4096`; `--fit-target 4096` reserva 4 GiB para buffers de cómputo.
- Latencia/throughput: 20-31 tok/s en prompt eval y 12-17 tok/s en generación en el M5 de 16 GiB.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparativas con otros modelos ni datos de rendimiento de calidad que permitan contrastar con alternativas de la misma categoría.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es necesario descargar el GGUF original de AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF (~22 GB) y aceptar su licencia allí; la licencia MIT del repo aplica solo a las herramientas.
- Solo se ha validado en macOS Apple Silicon (M5, 16 GiB); el comportamiento en otros tamaños de memoria o en otras plataformas no está documentado.
- El parche está escrito contra el commit 5c28615 de llama.cpp; versiones posteriores pueden requerir adaptación.
- El issue upstream (#29465) fue cerrado como stale sin corregirse, por lo que la solución depende de mantener el parche local.
- El modelo base está etiquetado como "Uncensored": puede producir contenido sin los filtros habituales, con los riesgos asociados en producción.
- Idioma limitado a inglés según los metadatos.
- La cuantización IQ2_XXS (~22 GB para 35B) implica pérdida de calidad frente a cuantizaciones mayores; no hay benchmarks de calidad publicados en la información disponible.
- El rendimiento depende del ajuste de `-ot`, `--ngl` y `--fit-target`; una configuración incorrecta puede volver a provocar el error de memoria de Metal.
- No se documentan capacidades de tool calling, agentes ni visión en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/EARAI/qwen4-metal-repack
- Modelo base (GGUF): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Issue upstream en llama.cpp: https://github.com/ggml-org/llama.cpp/issues/29465
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
