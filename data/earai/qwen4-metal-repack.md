# EARAI/qwen4-metal-repack

## Resumen

EARAI/qwen4-metal-repack no es un modelo de pesos, sino un repositorio de herramientas de ingeniería para hacer viable la ejecución de un modelo Qwen4 de 35B parámetros totales con arquitectura MoE (35B-A3B) en Macs Apple Silicon de 16 GB de RAM. El problema que resuelve es concreto: llama.cpp mapea el GGUF como un único rango de punteros que Metal contabiliza contra su working set de ~12,1 GiB, y la tabla PLE (per_layer_token_embd.weight, ~10,7 GiB en IQ2_XXS) quedaba dentro de ese rango, provocando el error kIOGPUCommandBufferCallbackErrorOutOfMemory. El repositorio aporta un repacker en Python que mueve esa tabla al final del fichero y un parche para llama.cpp que añade un modo de lectura directa con pread() y F_NOCACHE.

El modelo base es AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF, una variante sin censura de Qwen4 con 35B parámetros totales y 3B activos por token (MoE), cuantizada a IQ2_XXS (~22 GB el fichero). La relevancia actual es que demuestra que un MoE de 35B puede servirse con 64K de contexto en hardware consumer de gama alta (M5, 16 GiB) mediante offload selectivo de expertos a CPU, a costa de throughput moderado.

Este repositorio es material de referencia técnica para quien quiera reproducir el setup, no un artefacto de despliegue listo para usar. La licencia MIT aplica a las herramientas; los pesos del modelo base tienen su propia licencia que debe aceptarse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B); el repo contiene herramientas, no pesos |
| Parametros totales | 35B (modelo base) |
| Parametros activos | 3B (modelo base, MoE) |
| Longitud de contexto | 65.536 tokens (64K) verificado en el setup descrito |
| Tipos de cuantizacion | IQ2_XXS (fichero base ~22 GB); caché KV q8_0 en el ejemplo |
| Idiomas soportados | en (ingles, segun model card) |
| Licencia | MIT (herramientas); pesos del modelo base con licencia propia en AtomicChat |
| Formato de pesos | GGUF (repack produce un GGUF con layout modificado) |

## Arquitectura y entrenamiento

El repositorio no entrena ni modifica pesos: el repacker gguf_repack.py reescribe el GGUF moviendo el tensor per_layer_token_embd.weight (10,73 GiB, IQ2_XXS) al final del fichero, corrige los offsets de la información de tensores y copia cada payload byte a byte, con verificación sha256 por tensor y del fichero completo. El resultado es el mismo modelo con distinto layout de fichero, no una variante nueva.

El parche patches/llama-qwen4-ple-direct.patch añade --lazy-mode on-direct a llama.cpp: las filas PLE se leen con pread() explícito y F_NOCACHE para evitar que la tabla entre en la caché de páginas de macOS. Sin esto, incluso tras el repack, la caché crecía ~10 GiB al leer 16 filas aleatorias de 72 bytes por token. El parche está escrito contra el commit 5c28615 de llama.cpp. El bug de origen (mapeo de un único rango host-pointer que incluye tensores lazy intermedios) se reportó en el issue 29465 de ggml-org/llama.cpp, cerrado como stale sin corregir.

## Capacidades

- Ejecución local de un MoE de 35B con 3B activos en Apple Silicon de 16 GiB mediante Metal.
- Contexto de 64K verificado con needle-in-haystack.
- Offload selectivo de expertos MoE a CPU mediante listas -ot para mantener el working set de Metal bajo el límite.
- Lectura lazy de la tabla PLE sin contaminar la caché de páginas (--lazy-mode on-direct).
- Herramienta de repack GGUF con verificación de integridad (--verify) y self-tests integrados.
- Servidor compatible con llama-server (API OpenAI-like de llama.cpp).
- Modo de razonamiento configurable en el ejemplo (--reasoning-budget 512, --reasoning-effort low).
- No aporta capacidades nuevas de modelo: hereda las del Qwen4-35B-A3B base (generación de texto, razonamiento, código), no detalladas en la información disponible.

## Casos de uso

- Prototipado local en Mac: desarrolladores con un M5 de 16 GiB pueden levantar un MoE de 35B con 64K de contexto sin cloud, usando el repack y el parche para evitar el fallo de memoria de Metal.
- Evaluación de modelos sin censura: el modelo base AtomicChat permite probar comportamientos de un Qwen4 uncensored en local, útil para investigación de alineamiento y red-teaming controlado.
- Servicio de inferencia en estación de trabajo: llama-server expone una API compatible con OpenAI en 127.0.0.1:8080, válida para integrar en herramientas de desarrollo locales.
- Reproducción de benchmarks de memoria: el repo documenta mediciones (pico Metal ~11,0-11,7 GiB, swap +1,5-3 GiB) que sirven para validar configuraciones de offload en otros equipos Apple Silicon.
- Pipeline de procesamiento de documentos largos: con 64K de contexto verificado, se pueden resumir o extraer información de documentos extensos en local sin enviar datos a terceros.
- Base para ingeniería de llama.cpp: el repacker y el parche son punto de partida para corregir el mapeo de tensores lazy en otros GGUFs con tablas grandes intercaladas.
- Docencia y talleres: permite demostrar en un portátil cómo funciona el offload MoE, el mapeo Metal y la caché de páginas de macOS con un caso real reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Las únicas métricas son de rendimiento de inferencia en un M5 de 16 GiB:

| Metrica | Valor medido |
|---|---|
| Contexto aceptado | 65.536 tokens (needle-in-haystack OK) |
| Pico de memoria Metal | ~11,0-11,7 GiB (límite 12,1 GiB) |
| Headroom | ~2 GiB |
| Prompt eval | ~20-31 tok/s (batch 512, ubatch 128) |
| Generación | ~12-17 tok/s |
| Swap adicional | +1,5-3 GiB sobre baseline |
| Caché de páginas PLE | 0 (con --lazy-mode on-direct) |

## Requisitos de hardware

- macOS sobre Apple Silicon; desarrollado en M5 con 16 GiB de RAM. El tamaño de la tabla PLE (~10,7 GiB) hace recomendable un mínimo de 16 GiB.
- Espacio en disco: ~25 GB libres (original ~22 GB + copia repackeada).
- Toolchain C++ (Command Line Tools / Xcode) para compilar llama.cpp con -DGGML_METAL=ON y arquitectura arm64.
- Configuración de referencia: -ngl 42 con lista -ot que mantiene expertos MoE de los bloques 24-40 en CPU, --fit-target 4096, --flash-attn on, caché KV q8_0.
- Los parámetros de offload deben recalcularse por máquina con llama-fit-params.
- Despliegue: llama-server (llama.cpp). No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Throughput: ~12-17 tok/s de generación; prompt eval ~20-31 tok/s. Latencia no reportada de forma explícita.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos ni datos de calidad que permitan situar el Qwen4-35B-A3B frente a alternativas. Como referencia de categoría, el propio repo cita el modelo base AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF (mismos pesos, sin repack) y el repositorio upstream ggml-org/llama.cpp (sin el parche, aborta con error de memoria en el mismo hardware).

## Limitaciones y advertencias

- El repositorio no contiene pesos: sin descargar el GGUF original de AtomicChat y aceptar su licencia, las herramientas no sirven para inferir.
- El parche está escrito contra el commit 5c28615 de llama.cpp; puede no aplicar en versiones posteriores.
- El bug subyacente se cerró como stale en upstream, así que no hay corrección oficial: la solución es local y frágil ante cambios de llama.cpp.
- Throughput bajo (~12-17 tok/s de generación) y swap de 1,5-3 GiB: no apto para cargas concurrentes ni servicio de producción con SLA.
- Solo inglés declarado en la model card del base; comportamiento multilingüe no documentado.
- El modelo base es una variante uncensored: mayor riesgo de contenido dañino o alucinaciones sin filtro; requiere evaluación propia antes de cualquier uso.
- Las mediciones son de una única máquina (M5, 16 GiB) y el propio autor advierte que pueden variar.
- No hay datos de benchmarks de calidad ni de sesgos publicados en la información disponible.
- La licencia MIT cubre las herramientas, no los pesos; verificar términos del modelo base para uso comercial.

## Enlaces

- Repositorio: https://huggingface.co/EARAI/qwen4-metal-repack
- Modelo base: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Issue upstream: https://github.com/ggml-org/llama.cpp/issues/29465
- llama.cpp: https://github.com/ggml-org/llama.cpp
