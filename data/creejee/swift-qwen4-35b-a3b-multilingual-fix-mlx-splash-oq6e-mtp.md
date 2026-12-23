# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp

## Resumen

Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp es un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) publicado por el usuario CreeJee, resultado de fusionar varios modelos y LoRA sobre la familia Qwen4-35B-A3B. Se distribuye en formato MLX, pensado para ejecución en Apple Silicon, y combina una cuantización mixta de 6 bits en los expertos enrutados (MoE) y en la tabla N-gram PLE, con un tronco (trunk) y una cabeza de salida (`lm_head`) en 8 bits.

El modelo integra dos correcciones multilingües mediante LoRA fusionados sobre pesos BF16: una sobre el tronco (Baguvics, rango 16) y otra sobre `lm_head` (LPFchan v3.2, rango 37), orientadas a corregir fugas de idioma y mejorar el multilingüismo, con especial atención al coreano. Además, hereda los pesos de razonamiento de ukisai/Swift-Qwen4-35B-A3B y soporta decodificación especulativa mediante un borrador MTP (multi-token prediction) nativo.

Su relevancia radica en que permite ejecutar un MoE de 35B parámetros totales con 3B activos en equipos Apple Silicon de 64 GB mediante offload de la tabla N-gram a SSD, manteniendo el tronco de atención en BF16 y ofreciendo rendimientos medidos de hasta ~247 tok/s en pruebas de razonamiento matemático.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con DeltaNet, Hyper-Connections, Shared Expert, Sparse Indexer y MTP nativo |
| Parametros totales | 35B (según nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (según nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: 6 bits en expertos MoE enrutados y PLE N-gram (group_size=32); 8 bits en tronco y `lm_head` (group_size=64, affine); BF16 en escalas y sesgos |
| Idiomas soportados | no disponible (etiquetas indican coreano y corrección multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 10 shards, ~45.37 GiB) |

## Arquitectura y entrenamiento

El modelo parte de una arquitectura MoE de la familia Qwen4 con 35B parámetros totales y 3B activos, e incorpora componentes específicos: capas de atención DeltaNet (con proyecciones `in_proj_qkv`, `in_proj_z`, `out_proj`, `in_proj_a`, `in_proj_b`), Hyper-Connections, Shared Expert, Sparse Indexer y un borrador MTP (multi-token prediction) nativo para decodificación especulativa. La tabla N-gram PLE ocupa aproximadamente 16.7 GiB y puede descargarse a SSD en equipos de 64 GB.

El proceso de construcción es una fusión híbrida: se parte del esqueleto cuantizado `mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp`, se trasplantan 191 tensores (190 proyecciones de atención/DeltaNet del tronco y `lm_head`) en BF16 sin cuantizar desde `ukisai/Swift-Qwen4-35B-A3B`, y se fusionan en float32 dos LoRA multilingües: Baguvics (r=16, alpha=16, escala 1.0) sobre el tronco y LPFchan v3.2 (r=37, alpha=37, escala 0.80) sobre `lm_head`. La fidelidad de la fusión se midió con similitud coseno media de 0.999946 en los pesos del tronco y 0.998790 en filas de `lm_head`. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en las etapas originales de los modelos base.

## Capacidades

- Generación de texto conversacional con modo de razonamiento (etiquetas think) y modo no-thinking.
- Razonamiento matemático y demostraciones (verificado en prueba de demostración matemática en coreano).
- Soporte de tool calling / function calling con múltiples herramientas en una misma llamada (verificado con `search_code` y `read_file`).
- Capacidades de agente y razonamiento multi-paso.
- Capacidades multimodales de entrada imagen-texto (pipeline `image-text-to-text`).
- Multilingüismo con correcciones específicas para fugas de idioma y énfasis en coreano.
- Decodificación especulativa mediante borrador MTP nativo.
- Compatibilidad con el runtime oMLX y el motor Splash (con DFlash2).

## Casos de uso

- Asistente de razonamiento matemático en coreano o multilingüe: el modelo produce demostraciones largas (más de 1.600 caracteres de razonamiento) con throughput medido de ~247 tok/s en Apple M5 Max, adecuado para tutoría y verificación de pasos.
- Agente de búsqueda y lectura de código: soporta tool calling con múltiples herramientas (`search_code`, `read_file`) en una sola llamada, integrándose en flujos de asistencia sobre repositorios.
- Generación de contenido técnico en coreano: verificado con artículos de blog de ~5.000 caracteres generados a ~121 tok/s, útil para redacción técnica multilingüe.
- Automatización de atención al cliente multilingüe: las correcciones LoRA sobre tronco y `lm_head` reducen fugas de idioma, permitiendo conversaciones multi-turno consistentes en el idioma del usuario.
- Procesamiento de documentos con imagen y texto: el pipeline `image-text-to-text` permite extracción y razonamiento sobre capturas, diagramas o documentos escaneados.
- Despliegue local en Apple Silicon: con offload de la tabla N-gram a SSD, el modelo cabe en ~28.7 GiB de memoria residente en Macs de 64 GB, habilitando asistencia privada sin conexión.
- Pipelines de agentes con decodificación especulativa: el borrador MTP nativo acelera la generación en tareas de razonamiento extenso, útil en entornos interactivos con latencia crítica.

## Benchmarks y rendimiento

Resultados medidos en Apple M5 Max 64GB con oMLX 0.8.6rc1, Splash 1.7.6 + DFlash2, con `qwen4_ple_ssd_offload=true` y muestreo anti-bucle (temperature=0.75, top_p=0.90, top_k=20, repetition_penalty=1.05, presence_penalty=0.7):

| Caso de prueba | Finalizacion | Tokens | Throughput | Han / U+FFFD finales |
|---|---|---|---|---|
| Demostración matemática en coreano (seed=42, max_tokens=4096) | stop | 1.691 (think=1.647 caracteres) | 246,79 tok/s | 0 / 0 |
| Llamada multi-herramienta (búsqueda + lectura de código, seed=45) | tool_calls | 197 (`search_code`, `read_file`) | 120,01 tok/s | 0 / 0 |
| Blog en coreano con Gated DeltaNet (seed=101, max_tokens=8192) | stop | 4.126 (contenido=4.958 caracteres) | 121,04 tok/s | 0 / 0 |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Almacenamiento: ~45,4 GiB en disco (10 shards safetensors, cuantización mixta 6/8 bits).
- Memoria residente: ~28,7 GiB con offload de la tabla N-gram PLE a SSD activado (`qwen4_ple_ssd_offload=true`); sin offload, la tabla añade ~16,7 GiB adicionales.
- Plataforma: MLX, orientado a Apple Silicon; verificado en Apple M5 Max con 64 GB de RAM unificada.
- GPU recomendadas: no disponible para CUDA; el formato MLX no es directamente ejecutable en GPUs NVIDIA.
- Cabe en equipos Apple Silicon de 64 GB con offload; en menos memoria requeriría variantes de menor precisión (existe versión 4 bits con ~20,9 GiB residentes).
- Opciones de despliegue: runtime oMLX (requiere `trust_remote_code: true`), con motor Splash y DFlash2; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput estimado: 246,79 tok/s en razonamiento matemático, 120,01 tok/s en tool calling y 121,04 tok/s en generación de texto largo.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Almacenamiento | Memoria residente | Licencia | Plataforma |
|---|---|---|---|---|---|---|
| Este repo (oQ6e-mtp) | 35B totales / 3B activos | 6 bits MoE + 8 bits tronco | ~45,4 GiB | ~28,7 GiB (con offload) | Apache 2.0 | MLX / Apple Silicon |
| Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-4bit | 35B totales / 3B activos | 4 bits MoE + 8 bits tronco | ~33,0 GiB | ~20,9 GiB (con offload) | Apache 2.0 | MLX / Apple Silicon |
| Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp | 35B totales / 3B activos | 8 bits MoE + 8 bits tronco | ~57,8 GiB | ~36,3 GiB (con offload) | Apache 2.0 | MLX / Apple Silicon |
| mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp | 35B totales / 3B activos | 6 bits MoE + 8 bits tronco | no disponible | no disponible | no disponible | MLX / Apple Silicon |

La variante 4 bits sacrifica precisión en los expertos MoE para reducir el almacenamiento en ~12,4 GiB y la memoria residente en ~7,8 GiB; la variante oQ8e-mtp duplica la precisión de los expertos a costa de ~12,4 GiB más de almacenamiento y ~7,6 GiB más de memoria residente.

## Limitaciones y advertencias

- El recuento de parámetros (35B totales / 3B activos) proviene del nombre del modelo y no está verificado; no debe inferirse VRAM ni tamaño de pesos a partir de él.
- El modelo está empaquetado exclusivamente en formato MLX, por lo que no es ejecutable directamente en GPUs NVIDIA ni en runtimes CUDA estándar.
- Requiere `trust_remote_code: true` en oMLX; sin esta opción la carga puede fallar.
- En equipos de 64 GB es necesario activar el offload de la tabla N-gram a SSD; sin él, el consumo de memoria supera el disponible.
- Riesgo de bucles de repetición: la model card recomienda parámetros de muestreo anti-bucle específicos (repetition_penalty 1.05, presence_penalty 0.7–1.5 según modo).
- La licencia Apache 2.0 permite uso comercial, pero las condiciones de los modelos base y LoRA fusionados (ukisai, Baguvics, LPFchan, mlx-community) no se detallan en la información disponible.
- Los benchmarks publicados son pruebas internas del autor en una única configuración de hardware (Apple M5 Max), no evaluaciones estandarizadas reproducibles.
- La longitud de contexto y la lista completa de idiomas soportados no están disponibles.
- La corrección multilingüe se centra en coreano y fugas de idioma; el rendimiento en otros idiomas no está verificado.
- Riesgo de alucinación no cuantificado; no se han publicado evaluaciones de fidelidad factual.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp
- Variante 4 bits: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-4bit
- Variante oQ8e-mtp: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp
- Esqueleto base: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp
- Pesos de razonamiento Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- LoRA de corrección del tronco: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA de corrección de `lm_head`: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
