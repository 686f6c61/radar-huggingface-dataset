# Aitherium/AitherBits-4B-v2-PTQ1_0

## Resumen

AitherBits-4B v2 PTQ1_0 es una cuantización ternaria (1,75 bits por peso) del modelo denso Qwen3.5-4B, desarrollada por Aitherium con el objetivo de hacer viable la inferencia de un modelo de 4B parámetros directamente en navegador mediante WebGPU y en CPU pura con WASM SIMD128. El checkpoint resultante ocupa 2,395 GiB en disco y se distribuye como un único fichero GGUF autocontenido (tipo 143, `TYPE_PTQ1_0`), sin tabla de embeddings externa (zero PLE), lo que elimina cualquier descarga adicional en tiempo de ejecución.

La relevancia del modelo reside en su enfoque de despliegue: Aitherium lo presenta como checkpoint universal on-device, con cifras declaradas de 51,02 tok/s de decodificación en WebGPU sobre una RTX 5070 Laptop GPU, 1,74 tok/s de decodificación en Vulkan nativo sobre NVIDIA GB10 y ejecución en navegadores sin WebGPU usando solo 222,10 MiB de memoria lineal WASM. Se apoya en el motor propio `awzeal-core v1.5.0`, con backend CUDA, Vulkan 1.1+ sin SDK y un shim HIP para AMD ROCm.

La arquitectura subyacente es híbrida: 32 capas, de las cuales 24 son Gated DeltaNet y 8 son capas de atención completa con GQA. La cuantización se obtiene mediante entrenamiento consciente de cuantización (QAT) con forward-KL, rotación Walsh-Hadamard de activaciones en bloques de 512 y escalas por bloque entrenadas. La licencia es Apache-2.0 y el modelo base es Qwen/Qwen3.5-4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 32 capas (24 Gated DeltaNet + 8 gated full-attention con GQA), sin tabla Per-Layer Embedding |
| Parametros totales | 4.205.751.296 (4,2B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (la model card menciona `ctx=2048` para el cálculo de memoria WASM, no como límite máximo) |
| Tipos de cuantizacion | `PTQ1_0` (ternario, 1,75 bits, trits base-3, bloques de 512 con rotación Walsh-Hadamard); atención, DeltaNet y embeddings en `Q8_0` |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tipo 143, fichero único de 2.571.373.856 B / 2,395 GiB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer híbrido de 32 capas que combina 24 capas Gated DeltaNet (atención lineal con estado recurrente) con 8 capas de atención completa agrupada. Aitherium aplica una cuantización ternaria post-entrenamiento con QAT: los pesos MLP se comprimen a trits base-3 de 1,75 bits en bloques de 512, con rotación Walsh-Hadamard sobre las activaciones para reducir outliers y escalas por bloque entrenadas. Las capas de atención, las DeltaNet y la matriz de embeddings ligada de 248.320 filas se mantienen en Q8_0 para preservar calidad. El proceso se describe como destilación forward-KL desde el modelo original, es decir, el estudiante cuantizado se entrena para igualar la distribución de salida del profesor.

La innovación principal no está en el entrenamiento sino en el empaquetado: el checkpoint es autocontenido (0 bytes de PLE), lo que permite servirlo como un único fichero de 2,39 GiB con soporte de HTTP 206 Range y CORS desde Cloudflare R2. El motor `awzeal-core` incluye un runtime WASM freestanding de 31,2 KB (comprimido con brotli, 102.302 B en crudo) compilado con `-nostdlib` y SIMD128, que lee el GGUF directamente desde el Origin Private File System del navegador. La model card declara paridad byte a byte de tokens greedy entre WASM y AVX2 nativo (30/30) y entre Vulkan y CPU (24/24).

## Capacidades

- Generación de texto conversacional en inglés, con pipeline `text-generation`.
- Razonamiento multi-turno dentro de la ventana de contexto soportada.
- Inferencia en navegador mediante WebGPU, con reparto del LM head de 682 MiB en 6 fragmentos de 113,7 MiB para respetar el límite de binding de 128 MiB de WebGPU.
- Inferencia en navegador sin WebGPU mediante WASM SIMD128, con arranque en caliente declarado de 148,1 ms.
- Ejecución nativa en GPU Vulkan 1.1+ (AMD, Intel, Apple MoltenVK, NVIDIA, Mesa llvmpipe) sin SDK de Vulkan ni CUDA.
- Backend CUDA y shim HIP para AMD ROCm a través de `awzeal-core`.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Asistente conversacional embebido en aplicación web: el modelo se carga desde OPFS y se ejecuta en el propio navegador del usuario, de modo que las conversaciones no salen del dispositivo; adecuado para productos con requisitos de privacidad estrictos y usuarios sin GPU dedicada, gracias al fallback WASM.
- Demostraciones y prototipos sin instalación: con 2,39 GiB de descarga única y arranque en caliente de 148 ms en WASM, sirve para publicar una demo funcional de un LLM en una landing page sin backend de inferencia.
- Procesamiento de texto en portátiles con GPU integrada o discreta de gama media: el reparto del LM head en fragmentos de menos de 128 MiB y el uso de Vulkan 1.1+ permiten aprovechar GPUs AMD, Intel o Apple sin instalar toolkits propietarios.
- Despliegue en hardware con memoria limitada: 2.587 GiB de buffers residentes en WebGPU o 222,10 MiB de memoria lineal WASM con contexto de 2048 tokens lo hacen apto para dispositivos con 4-8 GB de RAM.
- Evaluación y experimentación con cuantización ternaria: investigadores pueden comparar la calidad del checkpoint PTQ1_0 frente al Qwen3.5-4B original usando la paridad de tokens greedy declarada como referencia de fidelidad.
- Inferencia local en entornos sin CUDA: sobre NVIDIA GB10 con Vulkan 1.4 el modelo declara 6,0 tok/s de prefill y 1,74 tok/s de decodificación, suficiente para tareas de generación por lotes no interactivas.
- Integración en pipelines de CI o servidores sin GPU: el binario `libawzeal_vulkan.so` en C puro y el runtime WASM permiten ejecutar el modelo en máquinas virtuales estándar sin drivers especializados.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros). Los únicos datos numéricos son métricas de rendimiento de inferencia:

| Metrica | Entorno | Valor declarado |
|---|---|---|
| Decodificacion B=1 | WebGPU, RTX 5070 Laptop GPU | 51,02 tok/s (mediana) |
| Prefill | WebGPU, RTX 5070 Laptop GPU | 301,2–353,5 tok/s |
| Memoria residente | WebGPU | 2,587 GiB |
| Prefill | Vulkan 1.4, NVIDIA GB10 | 6,0 tok/s (4,6× vs CPU de 12 hilos) |
| Decodificacion B=1 | Vulkan 1.4, NVIDIA GB10 | 1,74 tok/s (1,44× vs CPU) |
| Arranque en caliente | WASM SIMD128 en Chromium | 148,1 ms |
| Memoria lineal WASM | ctx=2048 | 222,10 MiB (500,69 MiB RSS total) |
| Paridad greedy | Vulkan vs CPU | 24/24 (100%) byte-identical |
| Paridad greedy | WASM vs AVX2 nativo | 30/30 (100%) |

No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,587 GiB de buffers en WebGPU; en Vulkan nativo el fichero completo es de 2,395 GiB, por lo que se necesita al menos 3 GB de memoria de GPU para mantener pesos y estado.
- GPU recomendadas: RTX 5070 Laptop GPU (verificada en WebGPU), NVIDIA GB10 (verificada en Vulkan 1.4), GPUs AMD, Intel y Apple compatibles con Vulkan 1.1+ o MoltenVK; Mesa llvmpipe como fallback software.
- Cabe en GPU de consumo: sí, con 4 GB o más de VRAM; también funciona sin GPU mediante WASM SIMD128 en CPU.
- Opciones de despliegue: motor propio `awzeal-core v1.5.0` (CUDA, Vulkan sin SDK, HIP), runtime `awzeal.wasm` para navegador, servidores estáticos con soporte de HTTP Range y CORS (Cloudflare R2 en el caso del autor). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: los indicados en la tabla anterior; en CPU pura el rendimiento es bajo (1,74 tok/s de decodificación en GB10 vía Vulkan frente a CPU, lo que implica cifras inferiores en CPU sola).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| AitherBits-4B-v2-PTQ1_0 | 4,2B denso | No disponible | Ternaria 1,75 bits + Q8_0 | Apache-2.0 | Navegador WebGPU/WASM, on-device |
| Qwen/Qwen3.5-4B | 4,2B denso | No disponible | BF16/FP16 (original) | Apache-2.0 | Modelo base de referencia |
| AitherZeal-35B-v2-LB2-v2 (mismo autor) | 35B MoE | No disponible | Sub-1-bit, 5,207 GiB | No disponible | Navegador WebGPU con PLE cacheado |
| AitherZeal-35B-v2-PTQ1_0-MoTE (mismo autor) | 35B MoE (256 expertos) | No disponible | 1,75 bpw, 8,81 GiB | No disponible | Servidor/estación, visión y MTP |

La comparación con alternativas de otros autores no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo se declara soporte de inglés; no hay evidencia de calidad multilingüe.
- La cuantización ternaria de 1,75 bits introduce pérdida de calidad frente al Qwen3.5-4B original; no se publican métricas de degradación (perplejidad, benchmarks) que permitan cuantificarla.
- La paridad de tokens greedy declarada (24/24 y 30/30) demuestra consistencia entre backends del mismo motor, no fidelidad respecto al modelo de referencia.
- La longitud máxima de contexto no está documentada; el valor `ctx=2048` de la model card corresponde a un cálculo de memoria, no a un límite declarado.
- No se documentan capacidades de tool calling, agentes, visión ni audio, lo que limita su uso en pipelines agénticos.
- El despliegue depende del motor propietario `awzeal-core`; no hay integración documentada con ecosistemas estándar como llama.cpp, vLLM u Ollama, lo que incrementa el riesgo de dependencia de proveedor.
- Las cifras de rendimiento son mediciones del autor en hardware concreto y no han sido replicadas de forma independiente.
- Riesgo de alucinación inherente a un modelo de 4B: no se documentan evaluaciones de factualidad ni de seguridad.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones de los artefactos auxiliares (motor, servicio PLE, mirrors) antes de un uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aitherium/AitherBits-4B-v2-PTQ1_0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Descarga directa (Cloudflare R2): https://weights.aitherium.com/AitherBits-4B-v2-Qwen35-PTQ1_0.gguf
- Portal de artefactos: https://artifacts.aitherium.com
- Manifiesto: https://artifact.aitherium.com/manifest.json
- Demo en navegador: https://aitherium.com/os
- Demo alternativa: https://app.aitherium.com
- Demo alternativa: https://live.agentvs.ai
- Motor de inferencia: https://github.com/Aitherium/awzeal-core
- Release del motor v1.5.0: https://github.com/Aitherium/awzeal-core/releases/tag/v1.5.0
- Receipts de rendimiento: https://awzeal.a30.run
- Mirror GitHub: https://github.com/Aitherium/aitherkvcache
- Release del checkpoint: https://github.com/Aitherium/aitherkvcache/releases/tag/aitherbits-4b-v2-ptq1
- Blog tecnico (WASM): https://blog.aitherium.com/blog/awzeal-wasm-4b-ternary-in-31kb-wasm-simd128
- Blog tecnico (familia): https://blog.aitherium.com/blog/aitherzeal-35b-v2-and-aitherbits-4b-capstone-release
- Blog tecnico (35B en navegador): https://blog.aitherium.com/blog/running-35b-moe-in-browser-webgpu-awzeal-vs-prismml-bonsai
- Checkpoint companion 35B MoTE: https://huggingface.co/Aitherium/AitherZeal-35B-v2-PTQ1_0-MoTE
- Checkpoint companion 35B LB2: https://huggingface.co/Aitherium/AitherZeal-35B-v2-LB2-v2
- Servicio PLE edge: https://ple.a30.services
