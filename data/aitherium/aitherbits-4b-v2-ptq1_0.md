# Aitherium/AitherBits-4B-v2-PTQ1_0

## Resumen

AitherBits-4B v2 es un checkpoint cuantizado en formato GGUF del modelo Qwen/Qwen3.5-4B, desarrollado por Aitherium. Se trata de una destilación ternary (base-3, 1.75 bits por peso) obtenida mediante un proceso de Quantization-Aware Training (QAT) con forward-KL, que comprime el modelo original de 4.205.751.296 parámetros hasta un artefacto autocontenido de 2,39 GiB. Su rasgo diferencial es que elimina por completo la tabla Per-Layer Embedding (PLE), lo que permite ejecutarlo íntegramente en el navegador sin descargas externas de embeddings.

La arquitectura subyacente es un transformer híbrido denso de 32 capas, con 24 capas Gated DeltaNet y 8 capas de atención completa con GQA. El modelo está pensado para despliegue on-device y en navegador, con dos rutas de ejecución: WebGPU (con buffers residentes de 2,587 GiB) y CPU pura mediante el runtime WASM SIMD128 `awzeal.wasm` de solo 31,2 KB comprimidos con brotli, que opera sobre el Origin Private File System (OPFS).

Su relevancia actual radica en que demuestra que un modelo de 4B puede servirse en una pestaña de navegador con requisitos de memoria muy contenidos (222,10 MiB de memoria lineal WASM con contexto de 2048 tokens) y velocidades de decodificación de 51,02 tok/s en WebGPU sobre una RTX 5070 Laptop. La licencia Apache-2.0 y el formato GGUF lo hacen directamente utilizable en pipelines existentes basados en llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido denso: 32 capas (24 Gated DeltaNet + 8 atención completa con GQA) |
| Parametros totales | 4.205.751.296 (modelo base); artefacto cuantizado de 2.395 GiB |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2048 tokens (configuración de referencia del runtime WASM); contexto nativo del base no disponible |
| Tipos de cuantizacion | PTQ1_0 (tipo GGUF 143, ternary 1.75 bits, trits base-3, bloques de 512 con rotación Walsh-Hadamard y escalas por bloque entrenadas); atención, DeltaNet y embeddings en Q8_0 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`AitherBits-4B-v2-Qwen35-PTQ1_0.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se destila mediante un proceso de Quantization-Aware Training ternary con forward-KL en régimen clean-room. La cuantización PTQ1_0 emplea representación ternary (trits base-3) a 1,75 bits por peso, con rotación de activaciones Walsh-Hadamard por bloques de 512 y escalas por bloque entrenadas. Las capas de atención, las capas DeltaNet y la tabla de embeddings atados de 248.320 filas se mantienen en Q8_0, lo que preserva la calidad en los componentes más sensibles.

La arquitectura híbrida combina 24 capas Gated DeltaNet (mecanismo de estado recurrente lineal) con 8 capas de atención completa con GQA, lo que reduce el coste de atención en contextos largos. Una innovación destacable es la eliminación total de la tabla Per-Layer Embedding (0 bytes de PLE), lo que hace el checkpoint autocontenido y apto para ejecución en navegador sin peticiones externas. El LM head de 682 MiB se divide en 6 fragmentos de 113,7 MiB para respetar el límite de binding de buffers de 128 MiB de WebGPU. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición del dataset de destilación.

## Capacidades

- Generación de texto conversacional en inglés, con paridad de tokens greedy verificada frente a ejecución nativa AVX2 (30/30 en pruebas del runtime).
- Razonamiento multi-paso y tool calling: el modelo card verifica llamadas a herramientas en el entorno `/os`.
- Ejecución en navegador con WebGPU y con CPU pura vía WASM SIMD128, incluyendo streaming desde OPFS.
- Capacidades multilingües limitadas al inglés según la metadata del modelo.
- Inferencia on-device sin conexión ni egreso de datos (zero-egress).
- Compatibilidad con endpoints y pipelines de text-generation estándar.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode) en la información disponible.

## Casos de uso

- Asistentes en navegador sin instalación: el modelo puede servirse directamente desde una pestaña con WebGPU o con el runtime WASM de 31,2 KB, lo que permite ofrecer un chatbot funcional sin backend ni registro de usuario.
- Aplicaciones de privacidad estricta: al ejecutarse íntegramente en el dispositivo (222,10 MiB de RAM WASM, sin peticiones externas de embeddings), es adecuado para procesar texto sensible que no debe salir del cliente.
- Herramientas ofimáticas y de productividad web: integración de generación de texto y resumen dentro de aplicaciones web existentes, aprovechando la carga en 148,1 ms en caliente y el streaming desde OPFS.
- Agentes ligeros con tool calling: el soporte verificado de llamadas a funciones permite construir asistentes que consulten APIs locales o servicios del navegador en flujos multi-paso.
- Demos y prototipos de IA on-device: su tamaño de 2,39 GiB y su licencia Apache-2.0 facilitan la distribución en entornos de demostración y ferias sin infraestructura de servidores.
- Educación e investigación en cuantización ternary: el checkpoint sirve como referencia reproducible para estudiar QAT ternary, rotación Hadamard y ejecución WASM SIMD128 con paridad frente a AVX2.
- Despliegue en portátiles con GPU modesta: con 2,587 GiB de buffers WebGPU y 51,02 tok/s en una RTX 5070 Laptop, es viable para aplicaciones de escritorio con aceleración gráfica limitada.

## Benchmarks y rendimiento

| Runtime | Hardware | Carga en caliente | Memoria | Prefill (B=1) | Decode (B=1) |
|---|---|---:|---:|---:|---:|
| Chromium WebGPU (BonsaiRuntime) | RTX 5070 Laptop GPU (12 GB) | 6.565,4 ms (2.673,3 ms globals) | 2,587 GiB WebGPU residente | 301,2–353,5 tok/s | 51,02 tok/s |
| awzeal.wasm SIMD128 (1T, 31,2 KB brotli) | Chromium headless, WebGPU desactivado, OPFS | 148,1 ms (119× vs wllama) | 222,10 MiB WASM lineal (ctx=2048); 500,69 MiB RSS Chromium | 4,02× más rápido que wllama | 1,28× más rápido que wllama |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los datos anteriores son exclusivamente de rendimiento de runtime.

## Requisitos de hardware

- VRAM estimada: 2,587 GiB de buffers WebGPU residentes en la ruta WebGPU; el artefacto en disco ocupa 2,395 GiB.
- GPU recomendadas: RTX 5070 Laptop (12 GB) verificada; cualquier GPU con soporte WebGPU y al menos 3 GB de VRAM libre debería ser suficiente, aunque no se han publicado pruebas en otras GPU.
- CPU: la ruta WASM SIMD128 requiere únicamente un navegador Chromium con soporte SIMD128 y OPFS; no necesita GPU.
- Memoria RAM: 222,10 MiB de memoria lineal WASM con contexto de 2048 tokens; 500,69 MiB de RSS completo en Chromium.
- Cabe en GPU de consumo: sí, con 3 GB o más de VRAM en la ruta WebGPU.
- Opciones de despliegue: runtime propio `BonsaiRuntime` (WebGPU) y `awzeal.wasm` (CPU); al ser GGUF, es compatible con llama.cpp y ecosistemas GGUF, aunque no se documentan pruebas en vLLM, TGI u Ollama.
- Latencia y throughput: 51,02 tok/s de decodificación en WebGPU; carga en caliente de 148,1 ms en WASM; prefill de 301,2–353,5 tok/s en WebGPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Enfoque |
|---|---|---|---|---|---|
| AitherBits-4B v2 (este) | 4,2B denso | 2048 (runtime WASM) | Ternary 1,75 bpw + Q8_0 | Apache-2.0 | Navegador (WebGPU y WASM) |
| Qwen3.5-4B (base) | 4,2B denso | No disponible | Original (BF16/FP16) | Apache-2.0 | Servidor/GPU |
| AitherZeal-35B-v2-LB2-v2 (misma familia) | 35B MoE | No disponible | Sub-1-bit (5,207 GiB) | No disponible en la información | Navegador WebGPU |
| wllama.wasm (runtime de referencia) | 1,7B (modelo probado) | No disponible | No disponible | No disponible | CPU WASM |

La comparación con wllama se basa en las métricas del propio modelo card: awzeal.wasm es 100,1× más pequeño en bruto, 119× más rápido en carga en caliente, 4,02× más rápido en prefill y 1,28× más rápido en decode sobre un modelo 2,4× mayor. No se dispone de comparativas de calidad frente a otros modelos de 4B en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés según la metadata; no se garantiza calidad en castellano ni en otros idiomas.
- El contexto de referencia del runtime WASM es de 2048 tokens, insuficiente para tareas de contexto largo.
- La cuantización ternary a 1,75 bits introduce pérdida de precisión frente al modelo base; no se han publicado evaluaciones de calidad que cuantifiquen esa degradación.
- Riesgo de alucinación inherente a modelos de 4B, agravado por la compresión agresiva.
- El modelo card incluye afirmaciones de rendimiento muy específicas (paridad greedy, métricas de memoria) que conviene verificar de forma independiente antes de usarlas en producción.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-4B debe cumplir también su propia licencia.
- El ecosistema de despliegue documentado se limita a los runtimes propios de Aitherium; la compatibilidad con llama.cpp, vLLM u Ollama no está verificada en la información disponible.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay evidencia de adopción ni de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Aitherium/AitherBits-4B-v2-PTQ1_0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Demo en navegador: https://aitherium.com/os
- Demo alternativa: https://app.aitherium.com
- Demo alternativa: https://live.agentvs.ai
- Portal de artefactos: https://artifacts.aitherium.com
- Manifiesto: https://artifact.aitherium.com/manifest.json
- Descarga directa R2: https://weights.aitherium.com/AitherBits-4B-v2-Qwen35-PTQ1_0.gguf
- Checkpoint companion 35B: https://huggingface.co/Aitherium/AitherZeal-35B-v2-PTQ1_0-MoTE
- Checkpoint companion 35B sub-1-bit: https://huggingface.co/Aitherium/AitherZeal-35B-v2-LB2-v2
- GitHub: https://github.com/Aitherium/aitherkvcache
- Release: https://github.com/Aitherium/aitherkvcache/releases/tag/aitherbits-4b-v2-ptq1
- Blog técnico sobre awzeal.wasm: https://blog.aitherium.com/blog/awzeal-wasm-4b-ternary-in-31kb-wasm-simd128
- Blog técnico sobre la familia: https://blog.aitherium.com/blog/aitherzeal-35b-v2-and-aitherbits-4b-capstone-release
- Blog técnico sobre 35B en navegador: https://blog.aitherium.com/blog/running-35b-moe-in-browser-webgpu-awzeal-vs-prismml-bonsai
