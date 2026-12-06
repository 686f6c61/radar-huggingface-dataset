# Aitherium/AitherZeal-35B-v2-PTQ1_0-MoTE

## Resumen

AitherZeal-35B v2 (variante PTQ1_0-MoTE) es un modelo de lenguaje multimodal de tipo Mixture-of-Ternary-Experts (MoTE) publicado por Aitherium, derivado del modelo base Qwen/Qwen4-35B-A3B mediante un proceso de destilación por secuencias en dos etapas (SFT) y un entrenamiento con reconocimiento de cuantización (QAT) de tipo ternario. El modelo se distribuye en formato GGUF y está diseñado para ejecutarse en estaciones de trabajo y sistemas de memoria unificada, con un peso de GPU de 8,81 GiB y una representación total de 21,93 GiB que incluye embeddings por capa en RAM de host.

La propuesta principal es ofrecer un modelo de 35B de parámetros totales con aproximadamente 3B activos por token, cuantizado a 1,75 bits por peso en los expertos enrutados, manteniendo capacidades de visión nativa mediante proyectores ViT y decodificación especulativa a través de una cabeza MTP (Multi-Token Prediction) de una capa. El autor declara paridad lossless en decodificación greedy y velocidades de hasta 179 tok/s en una RTX 5090.

El modelo es relevante para el ecosistema de IA local porque combina cuantización extrema sub-2-bit con arquitectura MoE y multimodalidad, apuntando a despliegues en hardware de consumo y memoria unificada. La licencia es Apache-2.0, heredada del modelo base, y el idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Ternary-Experts (MoTE) derivada de transformer MoE; pesos enrutados en PTQ1_0 (ternario, 1,75 bpw) |
| Parametros totales | 35B declarados (nombre); el campo safetensors del repo indica 1.140.912.384 (dato inconsistente con el nombre) |
| Parametros activos | Aproximadamente 3B (denominacion A3B del modelo base) |
| Longitud de contexto | Hasta 16K verificado en paridad lossless; contexto largo mencionado en tags (valor maximo no disponible) |
| Tipos de cuantizacion | PTQ1_0 (tipo GGUF 143, ternario, 1,75 bpw); PLE en Q5_0; mmproj en Q8_0 y F16; MTP en PTQ1_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (pesos principales, MTP y proyectores mmproj) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos, y se somete a dos etapas: primero una destilación por secuencias a nivel de SFT y después un entrenamiento con reconocimiento de cuantización (QAT) con profesor congelado y divergencia KL simétrica, usando dropout estocástico de router con probabilidad 0,08. La exportación se realiza a escala entrenada en el tipo PTQ1_0 (tipo GGUF 143), con rotación Walsh-Hadamard por bloques de 512 y expertos enrutados a 1,75 bits por peso.

La cuantización ternaria reduce drásticamente el peso de los expertos, mientras que los embeddings por capa (PLE) se mantienen en Q5_0 en RAM de host (13,11 GiB), lo que permite que los pesos de GPU ocupen solo 8,81 GiB. El modelo incluye además una cabeza de predicción multi-token (MTP) de una capa tipo Eagle, de 252,58 MiB, que actúa como borrador para decodificación especulativa y reutiliza el embedding de tokens y la matriz de salida Q6_K del modelo base. Los proyectores de visión (mmproj) son ViT nativos de 27 capas con merger espacial 2x2, disponibles en Q8_0 y F16.

## Capacidades

- Generación de texto y razonamiento en inglés, con arquitectura MoE de activación dispersa.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante proyectores ViT nativos.
- Decodificación especulativa con cabeza MTP para acelerar la generación.
- Soporte de contexto largo (verificado hasta 16K en paridad lossless; tags indican long-context).
- Capacidades agénticas y multi-paso: el autor reporta 250/345 (73,2%) en la suite determinista AitherBench de 345 tareas.
- Edición de JSON y código (el autor reporta 179,33 tok/s en ediciones JSON/código con MTP).
- OCR de planos de ingeniería y medidores (el autor reporta 4/4 en pruebas de OCR de píxeles).
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a inglés según la model card.

## Casos de uso

- Asistente de código en local: el modelo puede integrarse en editores o pipelines de CI/CD para generar y editar código, apoyándose en la cabeza MTP para acelerar la decodificación especulativa en tareas de edición de JSON y código.
- Procesamiento de documentos técnicos con imágenes: gracias a los proyectores ViT y al OCR reportado, puede extraer información de planos de ingeniería, medidores y diagramas con texto.
- Agentes autónomos multi-paso: la puntuación reportada en AitherBench (250/345) sugiere uso en flujos agénticos deterministas sobre hardware de consumo.
- Despliegue en estaciones de trabajo con memoria unificada: el peso de GPU de 8,81 GiB y los PLE en RAM de host permiten ejecutar un modelo de 35B en equipos con VRAM moderada.
- Generación de texto en inglés a alta velocidad: con la cabeza MTP se reportan hasta 179 tok/s en RTX 5090, adecuado para aplicaciones interactivas de baja latencia.
- Prototipado de investigación en cuantización extrema: el artefacto sirve para estudiar el comportamiento de modelos MoE ternarios con QAT y decodificación especulativa en entornos locales.
- Visión por computador embebida en flujos de texto: clasificación y descripción de imágenes en pipelines image-text-to-text con encode de visión de aproximadamente 118-127 ms en caliente.

## Benchmarks y rendimiento

| Benchmark / metrica | Resultado | Contexto |
|---|---|---|
| AitherBench (345 tareas deterministas) | 250/345 (73,2%) | Suite propia del autor |
| Decodificación MTP en código (RTX 5090) | 168,17 tok/s | Generación fresca de código |
| Decodificación MTP en JSON/código (RTX 5090) | 179,33 tok/s | Edición de JSON y código |
| Paridad lossless greedy MTP | 18/18 (4.590/4.590 tokens, 0 diffs) | Hasta 16K de contexto |
| Encode de visión en caliente | 118,14–126,82 ms | Proyectores mmproj |
| Decode multimodal | 57,11–57,66 tok/s (132,93 tok/s E2E) | RTX 5090 |
| OCR de planos y medidores | 4/4 (100%) | Prueba de píxeles del autor |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 8,81 GiB para pesos de GPU del modelo principal, más 580,7 MiB (Q8_0) o 855,9 MiB (F16) para el proyector de visión, más 0,2467 GiB para la cabeza MTP.
- RAM de host: 13,11 GiB adicionales para los embeddings por capa (PLE) en Q5_0.
- GPU recomendadas: RTX 5090 (mediciones del autor); cualquier GPU con al menos 10-12 GiB de VRAM para el conjunto principal más visión.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GiB o más de VRAM, considerando el conjunto completo.
- Opciones de despliegue: llama.cpp y entornos compatibles con GGUF; el autor menciona despliegue en WebGPU y WASM para variantes derivadas, no confirmado para este artefacto concreto.
- Latencia y throughput: 168-179 tok/s con MTP en RTX 5090; encode de visión de 118-127 ms; decode multimodal de 57 tok/s (132,93 tok/s E2E).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AitherZeal-35B v2 PTQ1_0-MoTE | 35B (aprox. 3B activos) | 16K verificado | Ternaria 1,75 bpw | Apache-2.0 | Hugging Face, GitHub, espejos del autor |
| Qwen/Qwen4-35B-A3B (base) | 35B (aprox. 3B activos) | no disponible | Completa (BF16/FP16) | Apache-2.0 | Hugging Face |
| Aitherium/AitherZeal-35B-v2-LB2-v2 | 35B (aprox. 3B activos) | no disponible | Sub-1-bit (0,787 bpp) | Apache-2.0 | Hugging Face |
| Aitherium/AitherBits-4B-v2-PTQ1_0 | 4B | no disponible | Ternaria | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El campo de parámetros totales del repo safetensors (1.140.912.384) no coincide con el nombre del modelo (35B); conviene verificar el artefacto antes de usarlo en producción.
- Idioma limitado a inglés según la model card; no se declara soporte multilingüe.
- La cuantización ternaria a 1,75 bpw puede degradar la calidad frente al modelo base en tareas sensibles; el autor solo reporta paridad lossless en decodificación greedy, no en calidad semántica.
- Los benchmarks reportados (AitherBench, OCR) son propios del autor y no han sido verificados de forma independiente.
- Riesgo de alucinación inherente a modelos de lenguaje; no se documentan mitigaciones específicas.
- El contexto máximo no está especificado con precisión; la verificación lossless solo cubre hasta 16K.
- Uso comercial permitido por Apache-2.0, pero sujeto a las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la evidencia de uso en la comunidad.
- La dependencia de PLE en RAM de host (13,11 GiB) condiciona el despliegue a equipos con memoria suficiente.

## Enlaces

- Hugging Face: https://huggingface.co/Aitherium/AitherZeal-35B-v2-PTQ1_0-MoTE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante sub-1-bit: https://huggingface.co/Aitherium/AitherZeal-35B-v2-LB2-v2
- Variante ternaria 4B: https://huggingface.co/Aitherium/AitherBits-4B-v2-PTQ1_0
- Portal de artefactos: https://artifacts.aitherium.com
- Manifiesto: https://artifact.aitherium.com/manifest.json
- Demo en navegador: https://aitherium.com/os
- Demo en navegador (app): https://app.aitherium.com
- Demo agéntica: https://live.agentvs.ai
- Pesos WebGPU sub-1-bit: https://weights.aitherium.com/AitherZeal-35B-v2-LB2-v2.gguf
- Pesos WebGPU ternarios 4B: https://weights.aitherium.com/AitherBits-4B-v2-Qwen35-PTQ1_0.gguf
- Streamer PLE: https://ple.a30.services
- GitHub releases: https://github.com/Aitherium/aitherkvcache
- Release flagship: https://github.com/Aitherium/aitherkvcache/releases/tag/aitherzeal-35b-v2-ptq1-mote
- Release 128E laptop: https://github.com/Aitherium/aitherkvcache/releases/tag/aitherzeal-35b-v2-128e-ptq1-mote
- Release proyectores de visión: https://github.com/Aitherium/aitherkvcache/releases/tag/aitherzeal-35b-v2-mmproj
- Blog capstone: https://blog.aitherium.com/blog/aitherzeal-35b-v2-and-aitherbits-4b-capstone-release
- Blog WebGPU: https://blog.aitherium.com/blog/running-35b-moe-in-browser-webgpu-awzeal-vs-prismml-bonsai
- Blog awzeal.wasm: https://blog.aitherium.com/blog/awzeal-wasm-4b-ternary-in-31kb-wasm-simd128
