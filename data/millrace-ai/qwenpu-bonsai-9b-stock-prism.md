# millrace-ai/qwenpu-bonsai-9b-stock-prism

## Resumen

qwenpu-bonsai-9b-stock-prism es un checkpoint de investigación publicado por millrace-ai (proyecto independiente de Tim Osterhus) que injerta el circuito RV32 y vectorial de QwenPU —un procesador virtual que ejecuta código real dentro del propio archivo del modelo— en el bloque MTP de Bonsai 2 9B cuantizado en PQ2_0. Sobre el GGUF original de Bonsai 2 9B, este checkpoint añade el circuito compilado en la arquitectura `qwen35`, conservando los 427 tensores de lenguaje originales y las señales Hadamard del modelo base.

El objetivo es demostrar que el modelo puede ejecutar código real sobre un procesador embebido en su fichero usando tan solo 8 GiB de VRAM, frente a los 40 GiB requeridos por la versión original completa de QwenPU. El hito publicado es la validación completa de la historia de tres tokens de `stories260K` en una GTX 1080 con Windows y Prism b12128 sin modificar, con coincidencia exacta de 37.080 retiradas arquitectónicas y 726 operaciones VMAT frente a la referencia independiente.

Los pesos combinados suman 13.538.207.234 elementos en 445 tensores (incluyendo el relleno neutro y el circuito compilado), mientras que el modelo de lenguaje base declara 8.953.803.264 elementos y una longitud de contexto de 262.144 tokens en la cabecera GGUF. El repo ocupa 4,5 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (`qwen35`) con 32 bloques de lenguaje + 1 bloque MTP que aloja el circuito RV32/vectorial de QwenPU |
| Parametros totales | 13.538.207.234 elementos en 445 tensores (combinado, incluye relleno y circuito compilado); 8.953.803.264 en el GGUF base de lenguaje |
| Parametros activos | No disponible |
| Longitud de contexto | 262.144 tokens (declarados en la cabecera GGUF) |
| Tipos de cuantizacion | PQ2_0 (cuantizacion ternaria empaquetada del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (4.500.267.552 bytes; SHA-256 `01ea2741eae025dd7f5c2731d23091c989fa69f056c2c7f52cea08b2b275a688`) |

## Arquitectura y entrenamiento

El checkpoint parte de prism-ml/Ternary-Bonsai-2-9B-gguf, un transformer de 32 bloques con anchura oculta de 4.096 y 20.480 filas FFN por bloque, cuantizado en PQ2_0 (ternario empaquetado con señales Hadamard). Sobre esa base se incorpora un bloque MTP adicional que contiene el circuito RV32 y las extensiones vectoriales de QwenPU, consumiendo 4.052 de las 4.096 líneas residuales disponibles y 19.952 de las 20.480 filas FFN. Se preservan todos los extensores de los 427 tensores de lenguaje originales y las señales Hadamard, con relleno neutro donde la forma compartida lo exige.

No se dispone de datos de entrenamiento del modelo base en la información proporcionada (no se indica número de tokens, composición del dataset ni si hubo fases de RLHF o DPO). La innovación técnica del checkpoint es puramente arquitectónica en inferencia: el bloque MTP actúa como procesador y el runtime de Prism b12128 le retransmite las acciones y peticiones de caché seleccionadas por el modelo a través de sus APIs estándar de MTP. La validación es específica de Prism b12128 y requiere soporte de PQ2_0 y de las APIs de feedback/caché de MTP para portar el checkpoint. En el guest se ejecutan los pesos de `stories260K` de Andrej Karpathy exportados mediante QwenPU.

## Capacidades

- Generación de texto de base con el modelo Bonsai 2 9B cuantizado.
- Ejecución de código real sobre un procesador RV32 virtual dentro del propio bloque MTP del GGUF.
- Operaciones vectoriales (VMAT) verificadas frente a referencia CPU.
- Mantenimiento de estado recurrente, caché KV y logits alineados con el GGUF 9B original al aparcar la posición de texto.
- Handoffs de historia coincidente entre el guest y el host (siete fixtures validados).
- Compatibilidad con endpoints (tag `endpoints_compatible`) y uso conversacional (tag `conversational`).
- Tool calling / function calling y modo de razonamiento: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación en inferencia embebida: validar hasta dónde puede llegar un modelo cuantizado ejecutando un procesador virtual en sus propios pesos, con la traza de 37.080 retiradas y 726 VMAT como referencia reproducible.
- Reproducción de resultados en hardware doméstico: recrear la validación de tres tokens de `stories260K` en una GTX 1080 con 8 GiB y Prism b12128 sin modificar, mediante `Run.ps1` y la captura acotada.
- Auditoría de cuantización PQ2_0: usar las mutaciones de coeficiente y los fixtures de handoff para comprobar que la cuantización no altera el estado recurrente ni el primer fetch.
- Prototipado de procesadores virtuales en modelos: servir de plantilla para portar otros circuitos (nuevos ISA, máquinas pequeñas) al bloque MTP de un transformer y medir costes de memoria.
- Ingeniería de runtimes (llama.cpp/Prism): validar APIs de MTP, caché y feedback contra un estado conocido y reproducible antes de aplicarlas a modelos conversacionales.
- Benchmarking de latencia de decodificación: usar los 6.365.239 decodes a 174,0 decodes/s y el pico de 4,94 GiB de VRAM dedicada como referencia de rendimiento del bucle guest.
- Docencia sobre arquitecturas híbridas: ilustrar cómo un transformer comparte espacio tensorial con circuitos no neuronales conservando las formas del bloque original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son los de la validación del guest y del circuito:

| Metrica | Ejecucion completa de tres tokens | Ventana acotada de historia |
|---|---:|---:|
| GPU | GTX 1080 8 GiB (Windows, Prism b12128) | GTX 1080 (misma configuracion) |
| Retiradas arquitectonicas | 37.080 | 2.578 |
| Operaciones VMAT | 726 | 8 |
| Decodes del modelo guest | 6.365.239 | 102.398 |
| Velocidad de decode | 174,0 decodes/s | 625,74 s para 102.398 decodes |
| VRAM dedicada pico | 4,94 GiB | 5.059 MiB (F16 cells 65.536) |
| VRAM compartida GPU pico | 86 MiB | 86 MiB |
| VRAM total dispositivo | 6,27 GiB | 5,69 GiB |
| RAM del proceso pico | 4,64 GiB | No disponible |
| Tiempo total captura | 10 h 10 m 31 s | No disponible |

El estado final de logits, caché KV y estado recurrente coincide con el 9B empaquetado original, y los hashes de traza normalizada y de vector final coinciden con otras tres ejecuciones completas en Windows b12128 en cuatro hosts distintos.

## Requisitos de hardware

- VRAM para inferencia: el repo pesa 4,5 GB en disco; la ejecución verificada alcanza 4,94 GiB de VRAM dedicada y 6,27 GiB de dispositivo total, dentro de 8 GiB.
- GPU recomendadas: GTX 1080 8 GiB (verificación principal); el modelo base puro se podría cargar en GPU con ~5 GB libres; la cartilla original de QwenPU requería 40 GiB para modelo+procesador y 24 GiB para el demo solo-procesador.
- Cabida en consumer GPU: sí, en cualquier tarjeta de 8 GiB o más con soporte CUDA 12.4 y el runtime Prism b12128; no se han probado más modelos.
- Despliegue: exclusivamente con las builds oficiales de Prism b12128 para Windows CUDA 12.4 (`llama-prism-b12128-d7b2896-bin-win-cuda-12.4-x64.zip` y `cudart-llama-bin-win-cuda-12.4-x64.zip`); no se ha documentado función con vLLM, llama.cpp genérico, Ollama ni TGI.
- Latencia/throughput: 174 decodes/s en guest; ventana de 102.398 decodes en 625,74 s; la captura completa de tres tokens tarda ~10 h por el setup del guest.
- RAM del proceso: 4,64 GiB en la verificación completa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| millrace-ai/qwenpu-bonsai-9b-stock-prism | 13.538.207.234 elementos GGUF (8,95 M base) | 262.144 tokens | No disponible | Apache 2.0 | Hub HF, 512 descargas |
| prism-ml/Ternary-Bonsai-2-9B-gguf (modelo base) | 8.953.803.264 elementos | No disponible | No disponible | No disponible | Hub HF |
| QwenPU original (modelo + procesador) | No disponible | No disponible | No disponible | No disponible | GitHub (divagr18/QwenPU) |

No se dispone de benchmarks comparativos publicados en la información suministrada; las alternativas de la misma tarea (ejecutar un procesador dentro de un transformer cuantizado) no tienen equivalentes comerciales conocidos.

## Limitaciones y advertencias

- Runtime ligado a Prism b12128: portar el checkpoint exige soporte de PQ2_0 y de las APIs de feedback y caché de MTP, por lo que no funciona en builds de llama.cpp genéricas, vLLM, Ollama o TGI.
- Validación limitada a Windows y CUDA 12.4; no hay pruebas documentadas en Linux, macOS ni ROCm.
- No es un modelo conversacional afinado: el hito validado es un guest que imprime `Once upon a` y se detiene de forma limpia, no una evaluación de calidad de lenguaje.
- Riesgo de alucinación y sesgos: no se han evaluado en la información disponible; el modelo base Bonsai 2 9B no incluye ficha de sesgos ni de idiomas soportados, por lo que se desconoce su cobertura lingüística real.
- Contexto declarado en la cabecera GGUF (262.144 tokens) pero sin pruebas de inferencia a esa longitud; solo se han validado historias de tres tokens.
- La captura completa de tres tokens tarda ~10 h (incluye setup y ejecución del guest); el uso en producción como servicio conversacional no está demostrado.
- Tamaño de metadatos del Hub inflado: 13,5 M elementos incluyen relleno neutro y el circuito, no son parámetros de lenguaje en sentido estricto.
- El componente guest usa pesos de `stories260K` y el código de QwenPU de Divyansh Agrawal; revisar los avisos incluidos en el repo (bundled notices) por si imponen términos adicionales no reflejados en el tag Apache 2.0.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/millrace-ai/qwenpu-bonsai-9b-stock-prism
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf
- GGUF base fijado: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf/blob/82265ccc78ddaac4700286a35e9badcc32376dd9/Ternary-Bonsai-2-9B-PQ2_0.gguf
- Preprint v1 y artefactos de reproducción: https://research.millrace.ai/bonsai-qwenpu/
- QwenPU (Divyansh Agrawal): https://github.com/divagr18/QwenPU
- Repositorio de resultados y evidencias: https://github.com/tim-osterhus/qwenpu-bonsai
- Evidencia de cuatro hosts: https://github.com/tim-osterhus/qwenpu-bonsai/blob/d1bdc3f10e405494ee59f0f05262d2f476ac1204/results/forward/standard-layer/evidence-snapshot.json
- Build Prism b12128 (Windows CUDA 12.4): https://github.com/PrismML-Eng/llama.cpp/releases/download/prism-b12128-d7b2896/llama-prism-b12128-d7b2896-bin-win-cuda-12.4-x64.zip
- Runtime CUDA: https://github.com/PrismML-Eng/llama.cpp/releases/download/prism-b12128-d7b2896/cudart-llama-bin-win-cuda-12.4-x64.zip
- Fichero de pesos: https://huggingface.co/millrace-ai/qwenpu-bonsai-9b-stock-prism/resolve/main/Bonsai-2-9B-PQ2_0-QwenPU-Stock-Prism.gguf
- Autor del proyecto: https://timosterhus.com/
