# Aitherium/AitherBits-4B-v2-PTQ1_0

## Resumen

AitherBits-4B-v2-PTQ1_0 es un checkpoint ternario de 4B parámetros derivado de Qwen/Qwen3.5-4B mediante entrenamiento consciente de cuantización (QAT) con destilación por divergencia KL forward, empaquetado en GGUF con tipo `PTQ1_0` (trits base 3 de 1,75 bits y rotación Walsh-Hadamard por bloques de 512). Lo desarrolla Aitherium y su objetivo es ejecutar un modelo de lenguaje de calidad razonable en navegadores (WebGPU o WASM SIMD128) y en dispositivos de borde con pocos recursos, sin descargas externas de embeddings (0 bytes de PLE).

El modelo pesa 2,39 GiB en disco (2,6 GB de repositorio) y conserva 4.205.751.296 parámetros en metadatos del Hub. Su arquitectura es híbrida: 24 capas Gated DeltaNet más 8 capas de atención completa con compuerta, con embeddings atados de 248.320 filas cuantizados en Q8_0. La relevancia actual radica en que combina una huella de memoria muy baja con ejecución verificada en WebGPU, Vulkan 1.1+ nativo y WASM de 31,2 KB, lo que permite inferencia local en entornos sin CUDA.

La licencia es `orrl-1.0`, una licencia propia de Aitherium que debe revisarse antes de cualquier uso comercial. El modelo está etiquetado solo para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida transformer: 24 capas Gated DeltaNet + 8 capas de atención completa con compuerta |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternaria `PTQ1_0` (GGUF tipo 143, trits base 3 de 1,75 bits, bloques de 512 con rotación Walsh-Hadamard y escalas por bloque entrenadas); atención, DeltaNet y embeddings atados en Q8_0 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `orrl-1.0` (licencia propia de Aitherium, `license: other`) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B (Apache-2.0) y se destila con QAT ternario mediante divergencia KL forward en un proceso de sala limpia, según la model card. La cuantización `PTQ1_0` representa los pesos con trits base 3 (1,75 bits efectivos), aplica rotación Walsh-Hadamard a bloques de 512 y entrena escalas por bloque. Las capas de atención, las Gated DeltaNet y la matriz de embeddings atada de 248.320 filas permanecen en Q8_0 para preservar calidad.

Una decisión de diseño clave es la eliminación completa de la tabla Per-Layer Embedding (0 bytes de PLE), lo que hace el checkpoint autocontenido y apto para navegadores y dispositivos con poca memoria. La cabecera LM ocupa 682 MiB y se divide en 6 fragmentos de 113,7 MiB para respetar el límite de binding de 128 MiB de WebGPU. No se detallan en la información disponible el número de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen3.5-4B.
- Ejecución en navegador con WebGPU a 51,02 tok/s en decodificación B=1 (RTX 5070 Laptop GPU) y prefill de 301,2 a 353,5 tok/s.
- Ejecución en navegador sin WebGPU mediante WASM SIMD128 (`awzeal.wasm`, 31,2 KB comprimido con brotli) leyendo desde Origin Private File System.
- Ejecución nativa en GPU Vulkan 1.1+ sin SDK de CUDA ni Vulkan, con paridad de tokens greedy del 100% frente a CPU AVX2.
- Soporte de decodificación greedy verificada byte a byte entre backends (WebGPU, Vulkan, WASM y AVX2).
- Compatibilidad declarada con endpoints (`endpoints_compatible`).
- No se declaran capacidades de visión, audio, tool calling ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Chat local en navegador sin instalación: el modelo se ejecuta con WebGPU a 51,02 tok/s y 2,587 GiB de buffers residentes, adecuado para asistentes web que no pueden depender de servidores.
- Asistentes en dispositivos de borde con poca RAM: el backend WASM consume 222,10 MiB de memoria lineal y 500,69 MiB de RSS en Chromium, lo que permite desplegarlo en móviles y equipos modestos.
- Aplicaciones de escritorio con GPU AMD, Intel o Apple: el backend Vulkan nativo funciona en AMD, Intel, Apple MoltenVK, NVIDIA y Mesa llvmpipe sin instalar SDK de CUDA, útil para herramientas de escritorio multiplataforma.
- Procesamiento de texto sin conexión en entornos air-gapped: el checkpoint es autocontenido (0 PLE) y no requiere descargas de embeddings, lo que simplifica la distribución en redes aisladas.
- Generación de texto en pipelines con requisitos de memoria estrictos: con 2,39 GiB de pesos, cabe en GPUs integradas y en servidores con presupuesto de VRAM reducido.
- Prototipado de aplicaciones web de IA generativa: el WASM de 31,2 KB con arranque en caliente de 148,1 ms facilita pruebas en navegador con baja latencia de carga.
- Evaluación comparativa de cuantización ternaria: útil como referencia reproducible para medir degradación de calidad frente a Qwen3.5-4B en formato completo.

## Benchmarks y rendimiento

No se han publicado resultados de calidad en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos publicados son de rendimiento de inferencia:

| Metrica | Valor | Entorno |
|---|---|---|
| Decodificacion B=1 (WebGPU) | 51,02 tok/s | RTX 5070 Laptop GPU |
| Prefill (WebGPU) | 301,2–353,5 tok/s | RTX 5070 Laptop GPU |
| Buffers residentes WebGPU | 2,587 GiB | RTX 5070 Laptop GPU |
| Decodificacion B=1 (Vulkan) | 6,36 tok/s | NVIDIA GB10, Vulkan 1.4, 12 hilos CPU (5,26× vs CPU) |
| Prefill (Vulkan) | 5,7–6,0 tok/s | NVIDIA GB10, 4,6× vs CPU |
| Memoria lineal WASM | 222,10 MiB (RSS 500,69 MiB) | Chromium |
| Arranque en caliente WASM | 148,1 ms | Chromium |
| Tamano WASM | 31,2 KB brotli (102.302 B sin comprimir) | `awzeal.wasm` |

## Requisitos de hardware

- VRAM/RAM para inferencia: los pesos ocupan 2,39 GiB (2.571.373.856 bytes) en `PTQ1_0`, con capas de atención, DeltaNet y embeddings en Q8_0.
- GPU recomendadas: funciona en cualquier GPU con Vulkan 1.1+ (NVIDIA, AMD, Intel, Apple MoltenVK y Mesa llvmpipe) y en WebGPU. Se ha verificado en RTX 5070 Laptop GPU y NVIDIA GB10.
- Cabe en GPU de consumo: sí, con 2,6 GB de repositorio y 2,587 GiB de buffers WebGPU, entra en GPUs de gama media y en iGPU Vulkan.
- Opciones de despliegue: `awzeal-core v1.5.0` (backend Vulkan nativo en C, cero SDK), `awzeal.wasm` para navegador con OPFS, WebGPU en navegador y shim HIP para AMD ROCm.
- Latencia y throughput: 51,02 tok/s en decodificación WebGPU B=1; 6,36 tok/s en Vulkan sobre GB10; arranque WASM de 148,1 ms.
- En modo CPU: el WASM emplea 222,10 MiB de memoria lineal; el backend Vulkan reporta 5,26× de mejora frente a 12 hilos de CPU en GB10.

## Comparativa con modelos similares

| Modelo | Parametros | Licencia | Formato | Ejecucion en navegador | Notas |
|---|---|---|---|---|---|
| AitherBits-4B-v2-PTQ1_0 | 4,2B | orrl-1.0 | GGUF `PTQ1_0` | WebGPU y WASM SIMD128 | Objetivo: borde y navegador, sin PLE |
| Qwen/Qwen3.5-4B | No disponible | Apache-2.0 | No disponible | No disponible | Modelo base; licencia permisiva y sin cuantización ternaria |
| AitherBits-4B-v3-Omni | 4B (clase) | No disponible | No disponible | No disponible | Variante posterior con voz y visión; 1,91 GiB y 84,38 tok/s en GPU según su card |

No se dispone de datos de calidad comparada (benchmarks) entre estas variantes.

## Limitaciones y advertencias

- Solo inglés: los tags y la model card indican `language: en`; no hay soporte multilingüe documentado.
- La cuantización ternaria de 1,75 bits introduce pérdida de calidad frente al modelo base; no hay benchmarks publicados que cuantifiquen esa degradación.
- Riesgo de alucinación propio de modelos de 4B, potencialmente amplificado por QAT y la reducción de precisión.
- Licencia `orrl-1.0` de tipo propietario (`other`): es obligatorio revisar los términos del archivo LICENSE antes de uso comercial o redistribución.
- Modelo base Qwen/Qwen3.5-4B bajo Apache-2.0: conviene comprobar cómo se aplica la licencia heredada sobre un derivado cuantizado.
- Longitud de contexto no publicada; no debe asumirse la del modelo base.
- Los runtimes dependen de software propio de Aitherium (`awzeal-core`, `awzeal.wasm`), lo que reduce la portabilidad frente a formatos GGUF estándar ejecutados en llama.cpp.
- Las cifras de rendimiento publicadas corresponden a configuraciones específicas (RTX 5070 Laptop, GB10, Chromium) y no garantizan extrapolación a otros equipos.
- El proyecto declara 0 descargas de embeddings externos, pero conviene verificar la integridad de los pesos al desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/Aitherium/AitherBits-4B-v2-PTQ1_0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- AitherBits-4B-v3-Omni: https://huggingface.co/Aitherium/AitherBits-4B-v3-Omni
- AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE: https://huggingface.co/Aitherium/AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE
- AitherZeal-35B-Engineer-v1-Mixed: https://huggingface.co/Aitherium/AitherZeal-35B-Engineer-v1-Mixed
- AitherCore Anima 14B: https://huggingface.co/Aitherium/AitherCore-14B-Hadamard-PTQ2_A32
- AitherCore Anima 8B: https://huggingface.co/Aitherium/AitherCore-8B-Hadamard-PTQ2_A32
- AitherCore Anima 3B: https://huggingface.co/Aitherium/AitherCore-3B-Hadamard-PTQ2_A32
- AitherApex-552B-PTQ1_0-Full384: https://huggingface.co/Aitherium/AitherApex-552B-PTQ1_0-Full384
- Aither-AudioProj-v3-WhisperSmall: https://huggingface.co/Aitherium/Aither-AudioProj-v3-WhisperSmall
- Repositorio awzeal-core (v1.5.0): https://github.com/Aitherium/awzeal-core/releases/tag/v1.5.0
- Aither Model Forge: https://app.aitherium.com/forge/models
- Receipts Omni: https://omni.a30.run/
- Blog Aitherium: https://blog.aitherium.com/blog/sleep-wake-spine-consolidation-and-world-model-halting/
