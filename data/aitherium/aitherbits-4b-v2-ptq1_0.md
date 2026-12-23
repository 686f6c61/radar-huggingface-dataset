# Aitherium/AitherBits-4B-v2-PTQ1_0

## Resumen

AitherBits-4B v2 PTQ1_0 es una cuantización ternaria de 1,75 bits del modelo Qwen/Qwen3.5-4B, desarrollada por Aitherium. Se trata de un checkpoint denso híbrido de 4.205.751.296 parámetros que combina 24 capas Gated DeltaNet con 8 capas de atención completa con compuerta, y que elimina por completo la tabla de embeddings por capa (0 bytes PLE). El resultado es un GGUF autocontenido de 2,39 GiB (2.571.373.856 bytes) diseñado para ejecutarse en navegadores, dispositivos móviles y GPU Vulkan sin SDK propietario.

La relevancia de este modelo radica en su enfoque de despliegue en el borde: cuantización consciente del entrenamiento (QAT) ternaria con rotación de activaciones Walsh-Hadamard por bloques de 512 y escalas por bloque entrenadas, atención y DeltaNet en Q8_0, y embeddings atados de 248.320 filas. Aitherium publica mediciones concretas de rendimiento en WebGPU (51,02 tok/s en un RTX 5070 Laptop), en Vulkan nativo (6,36 tok/s en NVIDIA GB10) y en WASM SIMD128 para navegadores sin WebGPU (222,10 MiB de memoria lineal).

El modelo se distribuye bajo licencia ORRL-1.0, está etiquetado únicamente para inglés y su modelo base es Qwen/Qwen3.5-4B (Apache-2.0). Es la opción de "Tier 1" de la familia Aither, orientada a entornos con poca memoria y GPU no CUDA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido denso: 24 capas Gated DeltaNet + 8 capas de atención completa con compuerta |
| Parámetros totales | 4.205.751.296 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | PTQ1_0 (tipo GGUF 143, ternario base-3 de 1,75 bits con escalas por bloque); atención, DeltaNet y embeddings en Q8_0 |
| Idiomas soportados | Inglés (en) |
| Licencia | ORRL-1.0 (other) |
| Formato de pesos | GGUF (archivo `AitherBits-4B-v2-Qwen35-PTQ1_0.gguf`, 2,39 GiB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y aplica una cuantización ternaria mediante Quantization-Aware Training (QAT) con destilación forward-KL en entorno limpio ("clean-room"). La representación ternaria usa trits base-3 de 1,75 bits con rotación de activaciones Walsh-Hadamard en bloques de 512 y escalas por bloque entrenadas. Las capas de atención, las capas Gated DeltaNet y la matriz de embeddings atada (248.320 filas) se mantienen en Q8_0 para preservar calidad.

La arquitectura híbrida combina capas Gated DeltaNet (un mecanismo de estado recurrente lineal) con capas de atención completa con compuerta. Una característica destacada es la ausencia total de tabla de embeddings por capa (0 PLE bytes), lo que elimina búsquedas externas de embeddings y permite que el checkpoint sea completamente autocontenido. El modelo está optimizado para inferencia en WebGPU (con el LM head de 682 MiB dividido en 6 fragmentos de 113,7 MiB para respetar el límite de 128 MiB de binding de WebGPU), en Vulkan 1.1+ nativo mediante `awzeal-core` y en WASM SIMD128 (31,2 KB en brotli, 102.302 bytes sin comprimir).

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento y conversación multi-turno (etiqueta `conversational`).
- Ejecución en navegador mediante WebGPU y WASM SIMD128 con streaming desde Origin Private File System (OPFS).
- Inferencia en GPU Vulkan nativa (AMD, Intel, NVIDIA, Apple MoltenVK, Mesa llvmpipe) sin SDK de CUDA ni Vulkan.
- Soporte de ROCm HIP mediante shim (`make hip`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Paridad de tokens greedy del 100% entre WASM SIMD128 y AVX2 nativo, y entre Vulkan y CPU.
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Asistentes conversacionales en navegador sin instalación: el modelo se ejecuta en WebGPU a 51,02 tok/s (RTX 5070 Laptop) o en WASM SIMD128 con 222,10 MiB de memoria lineal, lo que permite integrar un chatbot completo en una página web sin backend.
- Aplicaciones web progresivas (PWA) offline: el streaming desde OPFS y el arranque en caliente de 148,1 ms con 31,2 KB de WASM hacen viable el uso sin conexión en dispositivos con poca RAM.
- Inferencia en GPU no CUDA: mediante `awzeal-core` y Vulkan 1.1+ se puede desplegar en GPU AMD, Intel o Apple MoltenVK sin instalar CUDA ni el SDK de Vulkan, con 6,36 tok/s en NVIDIA GB10.
- Prototipado en dispositivos móviles y de bajo consumo: el tamaño de 2,39 GiB y la ausencia de búsquedas externas de embeddings permiten cargar el modelo en equipos con 4-6 GB de RAM.
- Evaluación de cuantización ternaria en investigación: el checkpoint sirve como referencia reproducible de QAT ternario con rotación Walsh-Hadamard y escalas por bloque entrenadas, con paridad greedy verificada frente a CPU AVX2.
- Despliegue en entornos restringidos sin acceso a red: al ser autocontenido (0 PLE bytes), no requiere descargar tablas de embeddings adicionales en tiempo de ejecución.
- Integración en pipelines de generación de texto en inglés con endpoints compatibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento publicados son métricas de inferencia:

| Métrica | Valor | Entorno |
|---|---|---|
| Decode B=1 (WebGPU) | 51,02 tok/s (mediana) | RTX 5070 Laptop GPU |
| Prefill (WebGPU) | 301,2–353,5 tok/s | RTX 5070 Laptop GPU |
| Buffers residentes WebGPU | 2,587 GiB | RTX 5070 Laptop GPU |
| Decode B=1 (Vulkan) | 6,36 tok/s | NVIDIA GB10, Vulkan 1.4 |
| Prefill (Vulkan) | 5,7–6,0 tok/s | NVIDIA GB10, Vulkan 1.4 |
| Aceleración Vulkan vs CPU 12T | 5,26× (decode), 4,6× (prefill) | NVIDIA GB10 |
| Memoria lineal WASM | 222,10 MiB | Chromium, CPU-only |
| RSS completo Chromium | 500,69 MiB | Chromium, CPU-only |
| Arranque en caliente WASM | 148,1 ms | Chromium, CPU-only |
| Tamaño WASM | 31,2 KB brotli (102.302 B raw) | `awzeal.wasm` |
| Paridad greedy WASM vs AVX2 | 30/30 (100%) | CPU |
| Paridad greedy Vulkan vs CPU | 100% byte-idéntica | NVIDIA GB10 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,39 GiB para los pesos en PTQ1_0; 2,587 GiB de buffers residentes en WebGPU.
- GPU recomendadas: RTX 5070 Laptop GPU (51,02 tok/s en WebGPU); NVIDIA GB10 (6,36 tok/s en Vulkan); cualquier GPU con Vulkan 1.1+ (AMD, Intel, NVIDIA, Apple MoltenVK, Mesa llvmpipe).
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 3 GB de VRAM efectiva; también en CPU-only con 222,10 MiB de memoria lineal WASM.
- Opciones de despliegue: WebGPU en navegador; WASM SIMD128 (`awzeal.wasm`) en navegadores sin WebGPU; Vulkan nativo con `awzeal-core v1.5.0` (`make cpu vulkan`); ROCm HIP (`make hip`).
- Latencia y throughput: ver tabla de benchmarks; arranque en caliente WASM de 148,1 ms.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AitherBits-4B v2 PTQ1_0 | 4,21B (ternario 1,75 bits) | No disponible | 51,02 tok/s WebGPU; 6,36 tok/s Vulkan | ORRL-1.0 | GGUF, Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4,21B (BF16/FP16) | No disponible | No disponible | Apache-2.0 | Hugging Face |
| AitherBits-4B v3 Omni | No disponible | No disponible | 84,38 tok/s GPU | No disponible | GGUF, Hugging Face |
| AitherCore Anima 8B | 8B (PTQ2_A32) | No disponible | No disponible | No disponible | GGUF, Hugging Face |

La comparativa se limita a modelos de la propia familia Aither y al modelo base, ya que no se dispone de datos de benchmarks de calidad para comparar con alternativas ternarias de otros desarrolladores.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; al derivar de Qwen3.5-4B hereda los sesgos del modelo base.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad o tasas de alucinación para esta cuantización.
- Limitaciones de contexto e idioma: el modelo está etiquetado únicamente para inglés y no se especifica la longitud de contexto soportada.
- Restricciones de licencia: la licencia ORRL-1.0 es una licencia "other" distinta de Apache-2.0; es necesario revisar el archivo LICENSE antes de cualquier uso comercial.
- Caveats para producción: la cuantización ternaria de 1,75 bits puede degradar la calidad respecto al modelo base en tareas de razonamiento complejo; no se han publicado benchmarks que cuantifiquen esa pérdida.
- El rendimiento en Vulkan nativo (6,36 tok/s) es sustancialmente inferior al de WebGPU (51,02 tok/s), por lo que la elección de backend afecta de forma crítica a la latencia.
- El modelo no incluye visión, audio ni tool calling según la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aitherium/AitherBits-4B-v2-PTQ1_0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio `awzeal-core` (release v1.5.0): https://github.com/Aitherium/awzeal-core/releases/tag/v1.5.0
- AitherBits-4B v3 Omni: https://huggingface.co/Aitherium/AitherBits-4B-v3-Omni
- AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE: https://huggingface.co/Aitherium/AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE
- AitherCore Anima 14B: https://huggingface.co/Aitherium/AitherCore-14B-Hadamard-PTQ2_A32
- AitherCore Anima 8B: https://huggingface.co/Aitherium/AitherCore-8B-Hadamard-PTQ2_A32
- AitherCore Anima 3B: https://huggingface.co/Aitherium/AitherCore-3B-Hadamard-PTQ2_A32
- AitherApex-552B-PTQ1_0-Full384: https://huggingface.co/Aitherium/AitherApex-552B-PTQ1_0-Full384
- Aither-AudioProj-v3-WhisperSmall: https://huggingface.co/Aitherium/Aither-AudioProj-v3-WhisperSmall
- Aither Model Forge: https://app.aitherium.com/forge/models
- Blog de Aitherium (Anima): https://blog.aitherium.com/blog/sleep-wake-spine-consolidation-and-world-model-halting/
