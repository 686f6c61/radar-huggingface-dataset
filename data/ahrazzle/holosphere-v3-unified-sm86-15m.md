# ahrazzle/holosphere-v3-unified-sm86-15m

## Resumen

HoloSphere-V3 Unified 15M es un modelo de lenguaje de 15,23 millones de parámetros desarrollado por ahrazzle (Moissanite Labs / Foundation-0) y publicado en Hugging Face bajo licencia Apache 2.0. Se presenta como una arquitectura experimental de tipo byte-level con "zero-input-embedding": en lugar de una tabla de embeddings de entrada, inyecta los bytes mediante una transformada de Walsh-Hadamard enmascarada con `bent4` (Maiorana-McFarland) y una convolución causal de bytes de 2.048 parámetros. El modelo opera de forma nativa con una longitud de contexto de 8.192 tokens.

La propuesta técnica se centra en tres ideas: pesos cuantizados desde el paso 0 con un esquema denominado `A_16 Block-H4` (código de Hamming extendido `[16, 11, 4]`, 4,50 bits por peso), recurrencia de estado de tipo Woodbury con memoria `O(1)` en lugar de caché KV clásica, y kernels CUDA para Ampere `sm_86` con recuperación de fallos en vivo (corrección SEC y rollback DED). El autor reporta 51 teoremas formalizados en Lean 4 y una compresión de caché de 215,58x frente a una caché KV RoPE equivalente.

Es relevante ahora como artefacto de investigación sobre alternativas a la atención cuadrática y a los embeddings densos en modelos pequeños, no como modelo de producción generalista. Su tamaño (15M), su vocabulario (V=260) y su soporte limitado a inglés y código lo sitúan en el terreno de la experimentación arquitectónica y la validación de kernels, más que en el de asistentes desplegables.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | HoloSphereV3ForCausalLM (transformer causal con inyección de bytes sin embeddings, holonomía Cayley SU(2) y estado Woodbury O(1)) |
| Parámetros totales | 15.234.817 (según model card); 1.528.256 en el recuento de safetensors del repositorio |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (T=8192 nativo) |
| Tipos de cuantización | Pesos `A_16 Block-H4` `[16, 11, 4]` a 4,50 bpw (cuantización de entrenamiento desde el paso 0); no se documentan otros formatos |
| Idiomas soportados | Inglés y código |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch); tamaño del repo 0.0 GB según Hugging Face |

Otros datos declarados: `D=512`, `H=16`, `L=6`, `d_ff=800`, `V=260`, `C=32`; huella del artefacto 8.963.044 bytes; SHA-256 de `model.safetensors` `aebf0f8f3465ab5e20e0370eabbb9e2e65da2a6bcdc36b54fbd1b3d3744d9323`; 51/51 teoremas en Lean 4.36.0. Existe una discrepancia entre el recuento de parámetros de la model card (15,23M) y el recuento real de safetensors (1,53M) que conviene verificar antes de cualquier uso.

## Arquitectura y entrenamiento

La arquitectura es un transformer causal de 6 capas con dimensión oculta 512 y 16 cabezas, pero sustituye la tabla de embeddings de entrada por una inyección analítica de bytes: una transformada de Walsh-Hadamard de 256 puntos enmascarada con `bent4` más una convolución depthwise causal de bytes de 2.048 parámetros (4*D). La atención se formula mediante holonomía Cayley `SU(2)` libre de trigonometría y una recurrencia de estado Woodbury `Chunk32` en FP32 (`S_fast`), lo que da memoria de estado constante `O(1)` en lugar de una caché KV que crece con la longitud. El vocabulario es de 260 tokens y la cabeza de salida puede atarse a una `FWHT_256 x bent4` de 0 bytes.

El entrenamiento parte del paso 0 con pesos ya cuantizados mediante `SiliquantA16BlockH4STE` (escala ortonormal exacta `H_4/2`) y `A16Int8ErrorFeedbackAdamW` (retroalimentación de error con `beta_ef = 0.99` e histéresis de `0.1*s`), exportando según el autor 0 errores de síndrome de Hamming y 0,0 deriva de dequantización. Los ablations reportados usan 3 semillas (42, 137, 2026) con 80 pasos (1,31M tokens por ejecución) y una ejecución convergida de 600 pasos con `B=4, T=8192` sobre un corpus multidisciplinar disjunto de 21,33 MB (19,66M tokens). No se detalla la composición exacta del dataset ni si hubo RLHF o DPO; por el tipo de modelo y las métricas (BPB) parece un entrenamiento de modelado de lenguaje puro sobre bytes.

## Capacidades

- Generación de texto autorregresiva a nivel de byte, con contexto nativo de 8.192 tokens.
- Modelado de código, dado que el vocabulario byte-level cubre cualquier secuencia UTF-8 y la model card declara el idioma `code`.
- Memoria de estado constante: la recurrencia Woodbury mantiene un estado de tamaño fijo independientemente de la longitud de la secuencia.
- Recuperación de fallos en hardware: corrección de errores SEC en línea (16/16 inyecciones) y rollback DED con digest de 16 bytes, verificado con 64/64 tokens recuperados exactos.
- Inferencia en GPU Ampere `sm_86` mediante kernels CUDA propios (sin spill), con paridad de logits declarada de `max |delta_logit| = 2.861e-06`.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Investigación en arquitecturas sin embeddings: sirve como banco de pruebas reproducible para comparar inyección de bytes frente a embeddings densos en un régimen de 15M de parámetros, con métricas BPB publicadas por el autor.
- Validación de kernels CUDA en Ampere: los kernels `sm_86` con recuperación de fallos permiten probar mecanismos de tolerancia a errores (SEC/DED) en inferencia real sobre una RTX 3080, con latencias declaradas de ~469 us/token.
- Estudio de cuantización desde el paso 0: el esquema `A_16 Block-H4` a 4,50 bpw y el feedback de error AdamW son un caso práctico para investigar entrenamiento con pesos cuantizados y su impacto en la convergencia.
- Experimentos de contexto largo con memoria acotada: la recurrencia `O(1)` permite estudiar degradación de perplejidad a 8.192 tokens sin el coste de memoria de una caché KV, útil en entornos con VRAM limitada.
- Modelado de secuencias de bytes binarios o texto no tokenizable: al operar sobre bytes, puede aplicarse a dominios con alfabetos raros o datos crudos donde un tokenizador estándar sería contraproducente.
- Docencia y divulgación: por su tamaño reducido y su documentación formal (teoremas en Lean 4), es adecuado para explicar atención lineal, holonomía y compresión de estado en cursos avanzados.
- Pruebas de robustez ante fallos de hardware: el mecanismo de rollback de 16 bytes puede integrarse en pipelines de investigación sobre fiabilidad de inferencia en GPUs de consumo.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (BPB, menor es mejor):

| Arm (15M, paridad de parámetros) | BPB T512 | BPB T2048 | BPB T8192 | VRAM pico (MiB) | Train tok/s |
|---|---:|---:|---:|---:|---:|
| Row0_RoPE_nGPT (ablation multi-semilla) | 4,6139 | 4,4715 | 4,3187 | 1249,41 | 40.266,6 |
| Row3_HoloSphereV3_UnifiedCellOp (ablation multi-semilla) | 4,5002 | 4,3833 | 4,3037 | 1472,43 | 7.851,0 |
| Row0_RoPE_nGPT (convergido, 19,66M tokens) | 3,7362 | 3,6543 | 3,5933 | 2302,11 | 39.260,5 |
| Row3_HoloSphereV3_UnifiedCellOp (convergido) | 2,9011 | 2,9422 | 2,5832 | 2895,78 | 15.813,6 |

Rendimiento de inferencia declarado: 469,407 us/token (2.130,35 tok/s) con `lm_head` entrenada y 467,616 us/token (2.138,5 tok/s) con cabeza atada `FWHT_256 x bent4`; prefill de 74.163,44 tok/s (`B=1, T=8192`) en la variante convergida; kernels de microbenchmark de 20,51 us/token (CellOp, T=8192) y 21,52 us/token (E2E, T=16384). Prueba de escalado a 50M con `D=768, H=24, L=10, B=2`: 2.545,38 MiB asignados y 3.650,7 tok/s. No se reportan MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM de inferencia: el modelo de 15M cabe holgadamente en cualquier GPU de consumo; las pruebas del autor se ejecutan en una RTX 3080 Laptop de 8 GiB con picos de 1,47-2,90 GiB en entrenamiento según configuración.
- GPU recomendadas: Ampere `sm_86` (RTX 3080/3090, A10, A40) por los kernels CUDA específicos; no se garantiza funcionamiento en otras arquitecturas sin recompilar.
- Cabe en GPU de consumo: sí, en RTX 3060/3070/3080/4060/4070/4080/4090 y en GPUs con 4 GiB o más, siempre que se disponga de los kernels `sm_86`.
- Opciones de despliegue: PyTorch con los kernels de `Moissanite-Labs/silikernels`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y el formato cuantizado propietario dificulta su uso en esos motores.
- Latencia y throughput: ~469 us/token en decodificación (≈2.130 tok/s) y prefill de ~74.163 tok/s con `B=1, T=8192` en RTX 3080 Laptop, según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HoloSphere-V3 Unified 15M | 15,23M (card) / 1,53M (safetensors) | 8.192 | Byte-level sin embeddings, estado O(1) | Apache 2.0 | Hugging Face, kernels propios |
| Row0_RoPE_nGPT (ablation del autor) | ~15,28M no-emb | 8.192 | Transformer con RoPE y embeddings densos | no disponible | Solo como referencia en la model card |
| Modelos byte-level pequeños tipo ByT5-small | ~300M | 1.024 | Encoder-decoder byte-level | Apache 2.0 | Hugging Face, ecosistema estándar |
| GPT-2 small | 124M | 1.024 | Transformer decoder con embeddings | MIT | Hugging Face, amplio soporte |

La comparación directa con modelos de la misma categoría es limitada: el autor solo ofrece comparación interna contra su propia línea base RoPE-nGPT. Frente a ByT5-small o GPT-2 small, HoloSphere-V3 es mucho más pequeño y con contexto mayor, pero carece de ecosistema de despliegue y de evaluaciones en benchmarks estándar, por lo que la comparación de rendimiento en tareas reales no está disponible.

## Limitaciones y advertencias

- Discrepancia de parámetros: la model card declara 15.234.817 parámetros, pero el recuento real de safetensors es 1.528.256; hay que verificar qué artefacto se está cargando antes de usarlo.
- Vocabulario de 260 tokens y modelado a nivel de byte: la calidad lingüística en textos largos no está validada fuera de las métricas BPB del autor.
- Solo inglés y código: no hay soporte declarado de castellano ni de otros idiomas.
- Riesgo de alucinación alto por tamaño y por ausencia de ajuste instructivo documentado; no es un modelo para respuestas factuales.
- Sin soporte documentado de tool calling, agentes, RLHF o DPO; no debe asumirse comportamiento de asistente.
- Dependencia de kernels CUDA propios para `sm_86`: en otras GPU (Hopper, AMD, CPU) el rendimiento y la corrección de los mecanismos SEC/DED no están garantizados.
- Formato de pesos cuantizado propietario (`A_16 Block-H4`): la integración con vLLM, llama.cpp u Ollama no está soportada, lo que limita el despliegue en producción.
- Resultados de benchmarks limitados a BPB y a comparaciones internas del autor; no hay MMLU, HumanEval ni GSM8K que permitan comparar con el estado del arte.
- Licencia Apache 2.0 permite uso comercial, pero la falta de validación externa y de mantenimiento del ecosistema desaconseja su uso en producción sin auditoría propia.
- El repositorio tiene 0,0 GB de tamaño reportado y 287 descargas, con 0 likes: señal de proyecto de investigación con poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/holosphere-v3-unified-sm86-15m
- Colección Aletheia Frontier Architectures: https://huggingface.co/collections/ahrazzle/aletheia-frontier-architectures-geometric-models-6b0780934b8ce0469f85e9b2
- Repositorio GitHub HoloSphere: https://github.com/Moissanite-Labs/holosphere
- Kernels Silikernels: https://github.com/Moissanite-Labs/silikernels
- Perfil del autor: https://huggingface.co/ahrazzle
