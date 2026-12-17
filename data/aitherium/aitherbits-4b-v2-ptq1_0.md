# Aitherium/AitherBits-4B-v2-PTQ1_0

## Resumen

AitherBits-4B-v2-PTQ1_0 es un checkpoint cuantizado en formato GGUF del modelo Qwen/Qwen3.5-4B, desarrollado por Aitherium como parte de su familia Aither Bits orientada a inferencia en dispositivo (edge) y en navegador. El modelo aplica una cuantizacion ternaria de 1,75 bits (tipo GGUF 143, etiqueta "PTQ1_0") mediante un proceso de entrenamiento consciente de cuantizacion (QAT) con rotacion de activaciones Walsh-Hadamard por bloques de 512 y escalas entrenadas por bloque.

El resultado es un checkpoint denso de 4.205.751.296 parametros con un peso de 2,39 GiB (2.571.373.856 bytes), sin tabla de embeddings por capa (0 bytes PLE), lo que lo hace autocontenido y apto para navegadores sin GPU dedicada, telefonos y GPUs Vulkan no CUDA. La arquitectura es hibrida: 24 capas Gated DeltaNet y 8 capas de atencion completa con compuerta, con embeddings atados de 248.320 filas en Q8_0.

Su relevancia actual radica en que demuestra inferencia local de un modelo de 4B en entornos muy restringidos: 51,02 tok/s en WebGPU, 6,36 tok/s en Vulkan 1.1+ sin SDK y ejecucion en navegadores solo-CPU mediante un runtime WASM SIMD128 de 31,2 KB que consume 222,10 MiB de memoria lineal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 24 capas Gated DeltaNet + 8 capas de atencion completa con compuerta (base Qwen3.5-4B) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria PTQ1_0 (tipo GGUF 143, 1,75 bits base-3, bloques de 512 con rotacion Walsh-Hadamard y escalas entrenadas por bloque); atencion, DeltaNet y embeddings en Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (AitherBits-4B-v2-Qwen35-PTQ1_0.gguf) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B (Apache-2.0) y conserva su arquitectura hibrida de 24 capas Gated DeltaNet mas 8 capas de atencion completa con compuerta. La cuantizacion se realiza mediante QAT con forward-KL limpio (clean-room) hacia el modelo original: los pesos se representan como trits base-3 de 1,75 bits en bloques de 512, con rotacion de activaciones Walsh-Hadamard y escalas por bloque entrenadas. Las matrices de atencion, DeltaNet y la tabla de embeddings atada de 248.320 filas se mantienen en Q8_0.

Una innovacion destacable es la ausencia total de tabla Per-Layer Embedding (0 bytes PLE), lo que elimina cualquier descarga externa de embeddings y permite que un unico fichero GGUF de 2,39 GiB sea completamente autocontenido. El LM head de 682 MiB se divide en 6 fragmentos de 113,7 MiB para respetar el limite de binding de 128 MiB de WebGPU. El autor menciona tambien el uso de imatrix en el proceso de cuantizacion.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline text-generation, etiqueta conversational).
- Razonamiento y generacion de codigo heredados del modelo base Qwen3.5-4B, sujetos a la degradacion propia de una cuantizacion ternaria de 1,75 bits.
- Ejecucion en navegador mediante WebGPU (con sharding del LM head) y en navegadores solo-CPU mediante WASM SIMD128 con streaming desde OPFS.
- Inferencia nativa en GPU Vulkan 1.1+ sin SDK (AMD, Intel, Apple MoltenVK, NVIDIA, Mesa llvmpipe) y shim ROCm HIP.
- Paridad de tokens greedy del 100% entre las rutas WebGPU/Vulkan/WASM y la referencia nativa AVX2 (30/30 en la prueba WASM y paridad byte a byte en Vulkan).
- Soporte de tool calling, agentes o modo de razonamiento: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Asistente conversacional en navegador sin instalacion: el modelo se carga en una pestana via WebGPU (2,587 GiB de buffers residentes) o via WASM SIMD128 en 222,10 MiB de memoria lineal, permitiendo chat local sin backend ni envio de datos a la nube.
- Aplicaciones de escritorio en equipos sin CUDA: con awzeal-core v1.5.0 y Vulkan v2 se obtienen 6,36 tok/s en decodificacion B=1 sobre NVIDIA GB10, adecuado para asistentes de texto en portatiles con GPU integrada AMD o Intel.
- Procesamiento de texto en movil o dispositivos de baja RAM: el checkpoint de 2,39 GiB con 0 bytes PLE cabe en telefonos y equipos con poca memoria, sirviendo para resumen, clasificacion o generacion de texto offline.
- Extension de navegador o PWA con IA local: el runtime WASM de 31,2 KB (brotli) con arranque en caliente de 148,1 ms permite inicializar el modelo rapidamente dentro de una extension sin WebGPU.
- Prototipado de pipelines de generacion de texto en entornos restringidos: util para validar prompts y flujos conversacionales antes de migrar a los modelos mayores de la familia Aither (AitherZeal-35B o AitherApex-552B).
- Servidores de bajo coste con GPU Vulkan: despliegue en maquinas con Mesa llvmpipe o GPUs AMD/Intel sin stack CUDA, usando el binario puro en C libawzeal_vulkan.so compilado con make cpu vulkan.
- Evaluacion de tecnicas de cuantizacion ternaria QAT: el checkpoint y sus scripts permiten reproducir la paridad greedy y medir el impacto de PTQ1_0 frente al modelo base Qwen3.5-4B.

## Benchmarks y rendimiento

| Metrica | Valor | Entorno |
|---|---|---|
| Decodificacion B=1 (WebGPU) | 51,02 tok/s (mediana) | RTX 5070 Laptop GPU, Chromium WebGPU |
| Prefill (WebGPU) | 301,2 - 353,5 tok/s | RTX 5070 Laptop GPU |
| Memoria residente WebGPU | 2,587 GiB | RTX 5070 Laptop GPU |
| Decodificacion B=1 (Vulkan v2) | 6,36 tok/s (5,26x vs CPU 12T) | NVIDIA GB10, Vulkan 1.4 |
| Prefill (Vulkan v2) | 5,7 - 6,0 tok/s (4,6x vs CPU) | NVIDIA GB10, Vulkan 1.4 |
| Memoria lineal WASM | 222,10 MiB (RSS Chromium 500,69 MiB) | Navegador solo-CPU, OPFS |
| Arranque en caliente WASM | 148,1 ms | awzeal.wasm, 31,2 KB brotli |
| Paridad greedy WASM vs AVX2 | 30/30 (100%) | Prueba comparativa |
| Paridad greedy Vulkan vs referencia | 100% byte-identica | Prueba comparativa |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/almacenamiento: el fichero GGUF ocupa 2,39 GiB (2.571.373.856 bytes); en WebGPU requiere 2,587 GiB de buffers residentes.
- GPU recomendadas: RTX 5070 Laptop GPU para WebGPU (51,02 tok/s); NVIDIA GB10 para Vulkan (6,36 tok/s); cualquier GPU con Vulkan 1.1+ (AMD, Intel, Apple MoltenVK, NVIDIA, Mesa llvmpipe).
- GPU de consumo: cabe en GPUs de consumo con 4 GB o mas de VRAM; el autor no detalla modelos concretos aparte del RTX 5070 Laptop.
- Despliegue: awzeal-core v1.5.0 (Vulkan nativo sin SDK, compilacion con make cpu vulkan), shim AMD ROCm HIP (make hip), awzeal.wasm para navegadores solo-CPU y ruta WebGPU en Chromium. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 148,1 ms de arranque en caliente en WASM; 51,02 tok/s en WebGPU; 6,36 tok/s en Vulkan B=1. No hay datos de latencia de primer token (TTFT) para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AitherBits-4B-v2-PTQ1_0 | 4,21B (denso, 1,75 bits) | no disponible | 51,02 tok/s WebGPU; 6,36 tok/s Vulkan; 222 MiB RAM en WASM | Apache-2.0 | Hugging Face (GGUF) |
| Qwen/Qwen3.5-4B (base) | 4B (precision original) | no disponible | Referencia de calidad; no apto para navegador por tamano | Apache-2.0 | Hugging Face |
| AitherZeal-35B-v2-PTQ1_0-MoTE | 35B MoE (8,81 GiB GPU) | 1M | 148-179 tok/s en RTX 5090; 73,8% en AitherBench 345 tareas | Apache-2.0 | Hugging Face |
| AitherZeal-35B-v2-LB2-v2 | 35B MoE sub-1-bit (5,21 GiB WebGPU) | no disponible | 20,88 tok/s en Chromium WebGPU | Apache-2.0 | Hugging Face |

La comparativa con modelos de terceros del mismo tamano (4B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion ternaria de 1,75 bits degrada la calidad respecto al modelo base Qwen3.5-4B; el autor no publica benchmarks de calidad que cuantifiquen esa perdida.
- Solo soporta ingles (etiqueta language: en); no hay soporte multilingue declarado.
- La longitud de contexto no esta especificada en la informacion disponible, por lo que no se puede garantizar el comportamiento en conversaciones largas.
- Riesgo de alucinacion inherente a modelos de 4B cuantizados a baja precision; no se documentan tasas de error.
- La licencia Apache-2.0 permite uso comercial, pero el modelo deriva de Qwen/Qwen3.5-4B y conviene verificar las condiciones del modelo base.
- El despliegue en navegador depende de WebGPU (Chromium) o del runtime WASM propietario awzeal.wasm; la ruta CPU-only exige streaming desde OPFS.
- El sharding del LM head en 6 fragmentos de 113,7 MiB es una restriccion tecnica de WebGPU (limite de 128 MiB por binding) que puede afectar a otros entornos.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Aitherium/AitherBits-4B-v2-PTQ1_0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Runtime awzeal-core v1.5.0: https://github.com/Aitherium/awzeal-core/releases/tag/v1.5.0
- AitherZeal-35B-v2-PTQ1_0-MoTE: https://huggingface.co/Aitherium/AitherZeal-35B-v2-PTQ1_0-MoTE
- AitherApex-552B-PTQ1_0-Full384: https://huggingface.co/Aitherium/AitherApex-552B-PTQ1_0-Full384
- AitherZeal-35B-v2.1-PTQ1_0-MoTE: https://huggingface.co/Aitherium/AitherZeal-35B-v2.1-PTQ1_0-MoTE
- AitherZeal-35B-Engineer-v1-Mixed: https://huggingface.co/Aitherium/AitherZeal-35B-Engineer-v1-Mixed
- AitherZeal-35B-v2-LB2-v2: https://huggingface.co/Aitherium/AitherZeal-35B-v2-LB2-v2
- Repositorio aitherkvcache: https://github.com/Aitherium/aitherkvcache/releases/tag/aitherzeal-35b-v2-128e-ptq1-mote
