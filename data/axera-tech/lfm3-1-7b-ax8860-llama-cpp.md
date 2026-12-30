# AXERA-TECH/LFM3-1.7B-AX8860-llama.cpp

## Resumen

AXERA-TECH/LFM3-1.7B-AX8860-llama.cpp es un paquete de despliegue publicado por AXERA-TECH que permite ejecutar el modelo LiquidAI LFM3-1.7B sobre las placas NPU AX8860 y AX8860P mediante llama.cpp con el backend ggml-axera. No es un modelo nuevo: es una adaptación de ingeniería que incluye tres GGUF cuantizados, binarios ARM64 de llama.cpp (build d1761cee3) y scripts de arranque y benchmarking, con ejecución íntegra en NPU y sin retorno a CPU.

El modelo subyacente, LFM3-1.7B, tiene 1.728.801.600 parámetros y una arquitectura híbrida de 24 capas: 13 capas ShortConv (l_cache=7), 6 capas de atención completa y 5 capas de atención de ventana deslizante de 256 tokens, con embeddings atados (tied embedding) y soporte multilingüe en ocho idiomas (en, zh, ar, fr, de, it, ja, ko).

La relevancia radica en la velocidad medida en hardware de borde: hasta 155,74 tok/s en decodificación con QAD-Q4_0 a 4 bits y 4 núcleos, y 213,0 tok/s de decodificación agregada con 8 peticiones concurrentes en un CMM de 3,45 GiB. Esto lo sitúa como una opción viable para asistencia conversacional multilingüe en dispositivo, con servicio compatible con la API de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 13 capas ShortConv (l_cache=7) + 6 capas de atención completa + 5 capas SWA de 256 tokens; tied embedding |
| Parametros totales | 1.728.801.600 |
| Parametros activos | No aplica (no es MoE; no disponible) |
| Longitud de contexto | Hasta 32.768 tokens en la configuración de servidor documentada (-c 32768) |
| Tipos de cuantizacion | Q8_0 (1,72 GiB), Q4_K_M (1,02 GiB), QAD-Q4_0 (0,98 GiB); en NPU: 8-bit MXFP8 por defecto, 4-bit NVFP4 con --axera-weight-bits 4 |
| Idiomas soportados | en, zh, ar, fr, de, it, ja, ko |
| Licencia | LFM Open License v1.0 (identificador Hub: other / lfm1.0) |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

LFM3-1.7B es un transformer híbrido de 24 capas desarrollado por LiquidAI. Combina capas recurrenciales de convolución corta (ShortConv con caché de 7 elementos), que procesan la secuencia con coste lineal, con 6 capas de atención completa y 5 capas de atención de ventana deslizante de 256 tokens (SWA-256). Los embeddings están atados, lo que reduce el número total de parámetros. Esta mezcla amortigua el coste del KV cache en ventanas largas frente a un transformer denso clásico, algo verificable en las cifras de servidor: con 32.768 tokens de contexto y 8 peticiones concurrentes, el CMM consume entre 3,35 y 5,07 GiB según cuantización.

El paquete de AXERA-TECH no contiene pesos propios: redistribuye los GGUF de LiquidAI/LFM3-1.7B-GGUF y añade el runtime. El backend ggml-axera compila en tiempo de ejecución el grafo de cálculo NPU y lo almacena en AXERA_CACHE_DIR, reutilizándolo posteriormente. Incluye una variante QAD-Q4_0 obtenida mediante destilación con conciencia de cuantización (quantization-aware distillation), que la model card presenta como la opción recomendada para el modo de 4 bits. No se dispone de información sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional multilingüe en ocho idiomas (inglés, chino, árabe, francés, alemán, italiano, japonés y coreano).
- Razonamiento de propósito general y generación de código a nivel de modelo de 1,7 mil millones de parámetros.
- Inferencia de más de un paso en un contexto de hasta 32.768 tokens.
- Servicio HTTP compatible con la API de OpenAI (llama-server), con 8 peticiones concurrentes verificadas con validación de consistencia 8/8 sin contaminación entre ranuras.
- Ejecución 100 % en NPU con planificación elástica de 1, 2 o 4 núcleos (AXERA_CORES).
- Herramientas de línea de comandos: descarga, servidor, evaluación de perfiles (llama-perplexity) y benchmarking (llama-bench).
- Consumo de memoria controlado: 3,35–5,07 GiB de CMM en 8 vías, más 1,78–2,29 GiB de RAM del sistema operativo.
- No se documenta soporte de tool calling, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Asistente conversacional multilingüe en dispositivo de borde: con ocho idiomas y un contexto de hasta 32.768 tokens, el modelo puede atender preguntas y seguimiento de conversación sin salida a la nube en placas AX8860P de 48 GiB de CMM.
- Atención al cliente con alta concurrencia: el servidor con -np 8 y 213,0 tok/s de decodificación agregada permite servir simultáneamente ocho conversaciones independientes con validación de aislamiento entre ranuras.
- Clasificación y extracción de texto en el borde: tareas cortas de resumen o etiquetado se benefician de los tiempos de prefill medidos (4.492 tok/s en 8×512 con QAD-Q4_0) y de un modelo de menos de 2 GiB.
- Generación asistida en aplicaciones de escritorio o industrial que ya integran llama.cpp: los GGUF son estándar y arrancan sin adaptación específica (Day-0), por lo que el paquete sirve tanto como runtime de referencia como guía de configuración.
- Prototipado de funcionalidades con requisitos de tiempo de arranque: la caché de grafos en AXERA_CACHE_DIR reduce el arranque a milisegundos en configuraciones repetidas.
- Escenarios de baja potencia o recursos compartidos: con AXERA_CORES=1 el modelo entrega 4.980 tok/s de prefill y 50,05 tok/s de decodificación, lo que permite coexistir con otras cargas NPU.

## Benchmarks y rendimiento

Los datos siguientes son mediciones del runtime en la placa AX8860P (4 núcleos NPU, 48 GiB de CMM, build d1761cee3), no evaluaciones de calidad del modelo en benchmarks académicos como MMLU o HumanEval. No se han publicado resultados de benchmarks estandarizados en la información disponible.

Rendimiento de una sola petición (`llama-bench -b 2048 -ub 2048 -fa 1`, 4 núcleos):

| Peso | Precisión NPU | pp512 (tok/s) | pp2048 (tok/s) | pp4096 (tok/s) | tg128 (tok/s) | KLD WikiText-2 | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 (1,72 GiB) | 8-bit MXFP8 | 6.196 | 10.642 | 7.465 | 102,09 | 0,0210 | 94,12 % |
| Q4_K_M (1,02 GiB) | 8-bit MXFP8 | — | — | — | 102,2 | 0,0184 | 93,73 % |
| Q4_K_M (1,02 GiB) | 4-bit NVFP4 | 8.977 | 13.771 | 8.894 | 145,05 | 0,0798 (autocomparado) | 87,55 % |
| QAD-Q4_0 (0,98 GiB) | 4-bit NVFP4 | 9.433 | 14.524 | 9.188 | 155,74 | 0,0624 (autocomparado) | 89,31 % |

Rendimiento con 8 peticiones concurrentes (`llama-server -np 8 -c 32768 -b 2048 -ub 2048`):

| Peso y precisión | CMM / RAM | Decode B=1 | Decode B=4 | Decode B=8 | Prefill 8×512 | Prefill 8×2048 |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 (8-bit) | 5,07 GiB / 1,78 GiB | 72,0 tok/s | 153,6 tok/s | 186,9 tok/s | 3.989 tok/s | 4.479 tok/s |
| Q4_K_M (4-bit) | 3,35 GiB / 1,92 GiB | 91,9 tok/s | 180,4 tok/s | 212,4 tok/s | 4.424 tok/s | 4.867 tok/s |
| QAD-Q4_0 (4-bit) | 3,45 GiB / 2,29 GiB | 94,8 tok/s | 180,8 tok/s | 213,0 tok/s | 4.492 tok/s | 5.017 tok/s |

## Requisitos de hardware

- Hardware objetivo: placa AX8860 o AX8860P con NPU (4 núcleos en la configuración medida, 48 GiB de CMM). Funciona con 1, 2 o 4 núcleos según AXERA_CORES.
- Memoria: 3,35–5,07 GiB de CMM en 8 peticiones concurrentes con 32.768 tokens de contexto; 1,78–2,29 GiB adicionales de RAM del sistema operativo.
- No es un paquete para GPU de consumo: los binarios eng/ están compilados para ARM64 en lugar de los backends CUDA, Metal o ROCm. Para RTX 4090, A100 o H100 no se proporcionan binaries en este repositorio; habría que usar la vía general de llama.cpp con los GGUF del modelo base LiquidAI/LFM3-1.7B-GGUF.
- Opciones de despliegue: llama.cpp con ggml-axera (binarios: llama-server, llama-cli, llama-completion, llama-mtmd-cli, llama-bench, llama-perplexity), más los scripts run.sh y bench.sh. No se documenta integración con vLLM, TGI, Ollama ni otras.
- Latencia y throughput: 102,09 tok/s de decodificación en Q8_0 y 155,74 tok/s en QAD-Q4_0 con una sola petición; 213,0 tok/s agregados con 8 peticiones. Prefill de hasta 14.524 tok/s (pp2048, una petición, QAD-Q4_0).

## Comparativa con modelos similares

No se dispone de comparativas publicadas frente a otros modelos de tamaño equivalente en la información proporcionada. La tabla siguiente recoge únicamente los datos verificables del artefacto y sus variantes de cuantización.

| Opción | Parámetros | Contexto | Decode (1 petición) | CMM 8 vías (32K) | Licencia |
|---|---|---:|---:|---:|---|
| Q8_0 (8-bit MXFP8) | 1.728.801.600 | 32.768 | 102,09 tok/s | 5,07 GiB | LFM Open License v1.0 |
| Q4_K_M (4-bit NVFP4) | 1.728.801.600 | 32.768 | 145,05 tok/s | 3,35 GiB | LFM Open License v1.0 |
| QAD-Q4_0 (4-bit NVFP4) | 1.728.801.600 | 32.768 | 155,74 tok/s | 3,45 GiB | LFM Open License v1.0 |

## Limitaciones y advertencias

- El repositorio no es un modelo propio: redistribuye pesos de LiquidAI/LFM3-1.7B-GGUF. Las mejoras de calidad del modelo base no forman parte de este trabajo.
- La licencia es LFM Open License v1.0, no una licencia permisiva estándar; hay que revisar el archivo LICENSE del repositorio antes de cualquier uso comercial, ya que la model card no detalla las condiciones de forma resumida.
- Los binarios solo funcionan en placas AX8860 y AX8860P con ARM64 y las bibliotecas de sistema (/opt/lib, /soc/lib). No hay soporte para GPU de consumo ni para x86.
- Los scripts descargados de Hugging Face no tienen permisos de ejecución: deben invocarse con `sh`.
- El modo de 4 bits NVFP4 degrada la calidad numérica: la model card informa de un Top-1 de 87,55 % (Q4_K_M) y 89,31 % (QAD-Q4_0) frente al 94,12 % de Q8_0, y esos valores son autocomparados.
- El contexto máximo gigantesco y la concurrencia elevada consumen memoria de forma no lineal; 32.768 tokens con 8 peticiones ya requieren hasta 5,07 GiB de CMM.
- No se documenta soporte de tool calling, visión, audio ni uso en modo agente; un modelo de 1,7 mil millones de parámetros requiere validación adicional en tareas de razonamiento complejo.
- No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, por lo que las cifras de KLD y Top-1 no son directamente comparables con otros lanzamientos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AXERA-TECH/LFM3-1.7B-AX8860-llama.cpp
- Modelo base (GGUF): https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- Licencia: archivo LICENSE dentro del repositorio
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
