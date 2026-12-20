# Aitherium/AitherBits-4B-v2-PTQ1_0

## Resumen

AitherBits-4B-v2-PTQ1_0 es un checkpoint cuantizado a ternario del modelo Qwen/Qwen3.5-4B, desarrollado por Aitherium. Se trata de un modelo denso híbrido de 4.205.751.296 parámetros (aproximadamente 4,2B) que combina 24 capas Gated DeltaNet con 8 capas de atención completa con compuerta, y que prescinde por completo de la tabla de embeddings por capa (zero PLE). El modelo se distribuye en formato GGUF con cuantización ternaria de 1,75 bits (tipo PTQ1_0, tipo GGUF 143), con rotación de activaciones Walsh-Hadamard por bloques de 512 y escalas por bloque entrenadas.

La propuesta principal de este modelo es la inferencia en entornos de recursos muy limitados: navegadores sin WebGPU, teléfonos, dispositivos con poca RAM y GPUs Vulkan sin CUDA. El repositorio ocupa 2,6 GB y el checkpoint GGUF pesa 2,39 GiB (2.571.373.856 bytes), lo que permite ejecutarlo íntegramente en memoria de navegador o en GPUs de gama baja. Aitherium lo posiciona como su checkpoint universal de borde dentro de una familia de modelos por niveles que va desde 4B hasta 552B.

El modelo se obtuvo mediante entrenamiento consciente de cuantización (QAT) con forward-KL sobre el modelo base, con pesos de atención, DeltaNet y embeddings atados de 248.320 filas mantenidos en Q8_0. Incluye soporte nativo para WebGPU, Vulkan 1.1+ sin SDK y WASM SIMD128, con resultados publicados de rendimiento y paridad de tokens greedy frente a implementaciones nativas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida densa: 24 capas Gated DeltaNet + 8 capas de atención completa con compuerta |
| Parámetros totales | 4.205.751.296 (aproximadamente 4,2B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Ternaria PTQ1_0 (1,75 bits, trits base 3, bloques de 512 con rotación Walsh-Hadamard); atención, DeltaNet y embeddings en Q8_0 |
| Idiomas soportados | Inglés (en) |
| Licencia | orrl-1.0 (license: other) |
| Formato de pesos | GGUF (tipo 143) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B (licencia Apache-2.0) y emplea una arquitectura híbrida densa en la que 24 de las 32 capas son Gated DeltaNet y 8 son capas de atención completa con compuerta. No incluye tabla de embeddings por capa (zero PLE), lo que elimina la necesidad de descargas externas de embeddings en tiempo de inferencia. Los embeddings atados tienen 248.320 filas y se mantienen en Q8_0, igual que las capas de atención y DeltaNet.

La cuantización se realizó mediante Quantization-Aware Training (QAT) con forward-KL en un proceso de clean-room. Los pesos ternarios usan representación base 3 de 1,75 bits por peso, con rotación de activaciones Walsh-Hadamard por bloques de 512 y escalas por bloque entrenadas. El autor menciona también el uso de imatrix (etiqueta presente en el repositorio). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen3.5-4B.
- Ejecución en navegador mediante WebGPU, con división del LM head de 682 MiB en 6 fragmentos de 113,7 MiB para respetar el límite de binding de 128 MiB de WebGPU.
- Ejecución en navegadores solo-CPU mediante WASM SIMD128 (awzeal.wasm), con streaming desde Origin Private File System (OPFS) y 222,10 MiB de memoria lineal WASM.
- Ejecución nativa en GPU Vulkan 1.1+ sin SDK (AMD, Intel, Apple MoltenVK, NVIDIA, Mesa llvmpipe) mediante libawzeal_vulkan.so en C puro, con shim ROCm HIP para AMD.
- Paridad de tokens greedy del 100% entre implementaciones (WebGPU, Vulkan, WASM y AVX2 nativo).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Asistentes conversacionales en navegador sin WebGPU: el modelo se ejecuta íntegramente en WASM SIMD128 con 222,10 MiB de memoria lineal y arranque en caliente de 148,1 ms, lo que permite ofrecer un chatbot local en equipos sin GPU dedicada.
- Aplicaciones web con WebGPU en portátiles: con 51,02 tok/s de decodificación en un RTX 5070 Laptop y buffers residentes de 2,587 GiB, es adecuado para asistentes integrados en aplicaciones de escritorio o web que requieran baja latencia sin servidor.
- Despliegue en GPUs AMD, Intel o Apple sin CUDA: mediante Vulkan 1.1+ nativo (6,36 tok/s en NVIDIA GB10 con Vulkan 1.4) y el shim ROCm HIP, cubre entornos donde CUDA no está disponible.
- Inferencia en dispositivos móviles y de poca RAM: el peso de 2,39 GiB y la ausencia de PLE lo hacen viable en teléfonos y equipos con 4-6 GB de memoria.
- Procesamiento de texto en el borde con privacidad: al ejecutarse localmente en navegador o dispositivo, los datos no salen del cliente, lo que sirve para resúmenes, clasificación o generación de borradores en aplicaciones sensibles.
- Prototipado y pruebas de cuantización ternaria: investigadores que estudien QAT ternario, rotación Walsh-Hadamard o formatos GGUF PTQ1_0 pueden usar este checkpoint como referencia reproducible con paridad de tokens documentada.
- Integración en pipelines de CI/CD para pruebas de inferencia local: el modelo permite validar flujos de generación en entornos sin GPU y comparar resultados entre backends (WASM, Vulkan, WebGPU) gracias a la paridad greedy del 100%.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento publicados son métricas de inferencia:

| Métrica | Valor | Entorno |
|---|---|---|
| Decodificación B=1 (WebGPU) | 51,02 tok/s (mediana) | RTX 5070 Laptop GPU |
| Prefill (WebGPU) | 301,2–353,5 tok/s | RTX 5070 Laptop GPU |
| Buffers residentes WebGPU | 2,587 GiB | RTX 5070 Laptop GPU |
| Decodificación B=1 (Vulkan v2) | 6,36 tok/s | NVIDIA GB10, Vulkan 1.4 |
| Prefill (Vulkan v2) | 5,7–6,0 tok/s | NVIDIA GB10, Vulkan 1.4 |
| Memoria lineal WASM | 222,10 MiB | Navegador solo-CPU |
| RSS completo en Chromium | 500,69 MiB | Navegador solo-CPU |
| Arranque en caliente WASM | 148,1 ms | Navegador solo-CPU |
| Tamaño WASM (brotli) | 31,2 KB (102.302 B en bruto) | Navegador solo-CPU |
| Paridad greedy WASM vs AVX2 | 30/30 (100%) | Navegador solo-CPU |
| Paridad greedy Vulkan vs CPU | 100% byte-idéntica | NVIDIA GB10 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,4 GiB para el checkpoint completo en PTQ1_0; 2,587 GiB de buffers residentes en WebGPU.
- GPU recomendadas: RTX 5070 Laptop (51,02 tok/s en WebGPU), NVIDIA GB10 (6,36 tok/s en Vulkan 1.4); compatible con AMD, Intel, Apple MoltenVK y Mesa llvmpipe mediante Vulkan 1.1+.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 3 GB de VRAM o mediante Vulkan en GPUs integradas y de gama baja.
- Opciones de despliegue: awzeal-core v1.5.0 con Vulkan v2 (make cpu vulkan, make hip para ROCm), awzeal.wasm para navegador solo-CPU, WebGPU en navegador, y formatos GGUF compatibles con llama.cpp y Ollama (no verificado explícitamente en la información).
- Latencia y throughput: 51,02 tok/s de decodificación y 180,7 ms de TTFT no disponible para este modelo (el dato de TTFT corresponde a otro modelo de la familia); prefill de 301,2–353,5 tok/s en WebGPU; 6,36 tok/s en Vulkan sobre GB10; arranque WASM de 148,1 ms.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AitherBits-4B-v2-PTQ1_0 | 4,2B | No disponible | Ternaria PTQ1_0 (1,75 bits) + Q8_0 | orrl-1.0 | Hugging Face (GGUF) |
| Qwen/Qwen3.5-4B (base) | 4,2B | No disponible | BF16/FP16 original | Apache-2.0 | Hugging Face |
| AitherBits-4B-v3-Omni | 4B (base 1,40 GiB) | No disponible | PTQ2_A32 + LoRA Omni | No disponible | Hugging Face |
| AitherZeal-35B-v2-PTQ1_0-MoTE | 35B (MoE) | 1M | PTQ1_0 ternaria | No disponible | Hugging Face |

El modelo base Qwen3.5-4B ofrece la misma arquitectura sin cuantizar y con licencia Apache-2.0, pero requiere bastante más memoria. AitherBits-4B-v3-Omni añade voz y visión con un peso base menor (1,40 GiB) y cuantización PTQ2_A32. AitherZeal-35B es el siguiente nivel de la familia, con contexto de 1M y arquitectura MoE, pero con un peso de 8,81 GiB en GPU.

## Limitaciones y advertencias

- Solo soporta inglés; no se documenta multilingüismo.
- La cuantización ternaria de 1,75 bits introduce pérdida de precisión frente al modelo base; no hay benchmarks publicados que cuantifiquen la degradación.
- Riesgo de alucinación inherente a modelos de 4B, agravado por la cuantización agresiva.
- La licencia orrl-1.0 es "other" y no se detallan en la información disponible las restricciones para uso comercial; es necesario revisar el archivo LICENSE del repositorio.
- La longitud de contexto no está documentada, lo que impide planificar aplicaciones con ventanas largas.
- No se documentan capacidades de tool calling, agentes, visión ni audio en este checkpoint concreto.
- El rendimiento en Vulkan (6,36 tok/s) es bajo para aplicaciones interactivas exigentes; el uso en WebGPU o WASM es más adecuado para latencia.
- El modelo depende de implementaciones específicas de Aitherium (awzeal-core, awzeal.wasm) para las métricas publicadas; la compatibilidad con otros runners GGUF no está verificada en la información disponible.
- Los datos de fecha de creación (2026-12-06) y actualización (2026-12-19) corresponden a los metadatos del Hub.

## Enlaces

- Hugging Face: https://huggingface.co/Aitherium/AitherBits-4B-v2-PTQ1_0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- awzeal-core v1.5.0: https://github.com/Aitherium/awzeal-core/releases/tag/v1.5.0
- AitherZeal-35B-v2-PTQ1_0-MoTE: https://huggingface.co/Aitherium/AitherZeal-35B-v2-PTQ1_0-MoTE
- AitherApex-552B-PTQ1_0-Full384: https://huggingface.co/Aitherium/AitherApex-552B-PTQ1_0-Full384
- AitherBits-4B-v3-Omni: https://huggingface.co/Aitherium/AitherBits-4B-v3-Omni
- Aither Model Forge: https://app.aitherium.com/forge/models
- Aitherium pool: https://aitherium.com/pool
