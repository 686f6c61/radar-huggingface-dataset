# HCHs/Muse-Glimmer-1.5-30B-INT4-FFN-1.58bit-GGUF

## Resumen

Muse-Glimmer-1.5-30B-INT4-FFN-1.58bit-GGUF es una cuantizacion experimental post-entrenamiento de tipo ternario (1,58 bits) publicada por el usuario HCHs sobre el modelo base meta-models/Muse-Glimmer-1.5-30B-INT4. Concretamente, las 156 matrices de las proyecciones SwiGLU de la red feed-forward (52 capas x `mlp.gate_proj`, `mlp.up_proj` y `mlp.down_proj`) se comprimen a pesos en {-1, 0, +1} empaquetados en base 3, mientras que la atencion, los embeddings, la LM head y los pesos de vision conservan la cuantizacion INT4 original (Q4_1 en GGUF).

El modelo resuelve un problema de eficiencia de memoria en inferencia local: el GGUF textual ocupa 8,76 GB y la variante con vision integrada 10,43 GB, frente a los 173,3 GB del repositorio completo (que incluye los repacks de compatibilidad). Es relevante por su tecnica de cuantizacion: las escalas FP16 de las 156 matrices FFN (80.990.208 elementos) y las normas F32 (1.391.104 elementos) se optimizan mediante destilacion de logits (KLD) contra el modelo oficial Q4_K, manteniendo los trits congelados.

Se publica bajo licencia Apache-2.0 y requiere un fork especifico de llama.cpp que anade el tipo `GGML_TYPE_TQ1_58` y el KV cache FP4. Es una build puramente ternaria; el autor recomienda la variante Hybrid para chat y servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (LLM con FFN SwiGLU, 52 capas) + torre de vision; cuantizacion ternaria en FFN, resto INT4 |
| Parametros totales | 29.776.640.000 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TQ1_58 (ternario 1,58 bit en FFN, tipo GGML 144), Q4_1 (atencion, embeddings, LM head y vision), KV cache FP4 o F16, repack TQ1_0 para llama.cpp upstream |
| Idiomas soportados | no disponible (la model card menciona respuestas de razonamiento en coreano e ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (v5) |

## Arquitectura y entrenamiento

El modelo parte de Muse-Glimmer-1.5-30B-INT4, un transformer de 52 capas con FFN SwiGLU de tres proyecciones por capa. La cuantizacion ternaria cubre unicamente las 156 matrices FFN: 20.733.493.248 pesos en valores -1, 0 y +1, con grupo de 256 pesos y escala FP16. Cada bloque empaquetado ocupa 53 bytes (51 bytes de entero base-3 little-endian mas 2 bytes de escala FP16), lo que equivale a 1,59375 bits de payload y 1,65625 bits totales por peso. El resto de componentes (atencion, embeddings, LM head y vision) mantiene Q4_1.

El entrenamiento es una cuantizacion post-entrenamiento con QAT (quantization-aware training). La version v4 arranco con inicializacion ternaria por minimos cuadrados ponderada por imatrix y 120 pasos por capa de QAT local, usando opciones como `--trit-ste`, `--trit-lr 1e-2`, `--post-norm-loss`, `--train-norms`, `--auto-smooth-in`, `--split-grad-clip`, `--batch-size 2048`, `--best-val-every 15` y `--polish-steps 20` sobre 16.384 tokens de entrenamiento y 2.048 de validacion multidominio. Sobre esos checkpoints, `scripts/muse-glimmer/qat_e2e_kld.py` congela los trits (empaquetados en 2 bits en GPU) y los pesos Q4_1, y optimiza conjuntamente las 80.990.208 escalas FP16 de FFN y 1.391.104 elementos F32 de normas (`attn_norm`, `post_attention_norm`, `ffn_norm`, `post_ffw_norm`, `output_norm`) durante una epoca (65.536 tokens unicos, 64 pasos) contra los logits Top-64 mas cola residual del modelo oficial Q4_K, con anclaje de region de confianza hacia v4. Entre v4 y v5 todos los trits son bit-identicos: solo cambian escalas y normas, sin coste adicional de inferencia.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento textual, con respuestas de razonamiento mas precisas en coreano e ingles segun la model card.
- Capacidades de vision integradas en la variante `-VL.gguf` (pipeline image-text-to-text).
- Soporte de entrada de imagenes y texto para tareas vision-lenguaje.
- Inferencia CPU y GPU (CUDA/HIP, Vulkan, nativa en CPU) mediante el fork de llama.cpp.
- Optimizacion de KV cache con FP4 (E2M1 con escala FP16 por cada 64 valores, 4,25 bits por peso).
- No se documentan tool calling, function calling, agentes ni thinking mode en la informacion disponible.

## Casos de uso

- Asistente conversacional local en equipos sin GPU de gran VRAM: la build textual de 8,76 GB permite cargar un modelo de ~30B en memoria comprimida y ejecutar chat en CPU o GPU consumer, aunque el autor recomienda la variante Hybrid para chat.
- Analisis de imagenes en local con la variante VL (10,43 GB): descripcion de imagenes, extraccion de texto o preguntas sobre capturas y documentos escaneados sin depender de APIs externas.
- Investigacion en cuantizacion ternaria: la publicacion incluye `quantization_report.json`, scripts y documentacion (`docs/muse-glimmer-tq1_58.md`) que permiten reproducir el pipeline QAT y comparar PPL/KLD frente a otros esquemas.
- Prototipado de pipelines multimodales en entornos aislados: la licencia Apache-2.0 y el formato GGUF con llama.cpp permiten integrar el modelo en herramientas de linea de comandos o scripts sin dependencias de nube.
- Servidores de prueba con llama.cpp y repacks TQ1_0: la carpeta `compat/` ofrece versiones compatibles con llama.cpp upstream para validar resultados sin aplicar el fork.
- Evaluacion comparativa de cuantizaciones ternarias: el modelo sirve como referencia para medir el impacto de mantener `down_proj` ternario (esta build) frente a Q4_1 (build Hybrid) sobre WikiText-2.

## Benchmarks y rendimiento

Resultados de la model card: WikiText-2 test, 32 chunks de 512 tokens, Radeon 8060S (gfx1151), FlashAttention activo. KLD medida contra los logits del GGUF oficial Q4_K.

| Modelo | Layout FFN | KV | PPL | KLD vs oficial |
|---|---|---:|---:|---:|
| Oficial Q4_K | Q4_K | FP4 | 6,305 +/- 0,180 | 0 |
| Oficial Q4_K | Q4_K | F16 | 6,241 +/- 0,178 | - |
| Pure QAT v5 (este repo) | todo ternario v5 | FP4 | 9,69 +/- 0,29 | 0,546 |
| Pure QAT v4 | todo ternario v4 | FP4 | 13,14 +/- 0,39 | 0,904 |
| Hybrid QAT v5 | gate/up ternario, down Q4_1 | FP4 | 7,86 +/- 0,23 | 0,310 |
| Hybrid QAT v4 | gate/up ternario, down Q4_1 | FP4 | 8,35 +/- 0,24 | 0,382 |
| All-FFN Q4_1 | Q4_1 | FP4 | 6,305 +/- 0,180 | - |

Mejoras v4 a v5 en esta build: PPL 13,14 a 9,69 (-26,3 %), KLD 0,904 a 0,546 (-39,6 %) y top-1 64,82 % a 72,68 %. El autor indica que se cierra el 50,5 % de la brecha de PPL restante frente al Q4_K oficial sin bytes extra ni sobrecoste de inferencia. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 8,8 GB para la build textual y 10,4 GB para la VL, mas el KV cache (FP4 o F16) y los buffers de contexto.
- GPU recomendadas: cualquier GPU con al menos ~12 GB de VRAM; las pruebas se realizaron en una Radeon 8060S (gfx1151) integrada, lo que indica compatibilidad con hardware consumer modesto.
- Cabe en GPU consumer como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090; tambien en CPU con llama.cpp.
- Opciones de despliegue: fork `hanchangha1127/llama.cpp` rama `muse-glimmer-ffn-1.58bit` (imprescindible para TQ1_58 y FP4 KV); los repacks `compat/*TQ1_0.gguf` permiten usar llama.cpp upstream. No consta soporte en vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible (la model card solo menciona que el esquema ternario no anade sobrecoste de inferencia y que el KV FP4 es nativo en CPU, CUDA/HIP y Vulkan).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL (WikiText-2) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Este modelo (Pure QAT v5) | 29,78B | no disponible | 9,69 | Apache-2.0 | GGUF + fork llama.cpp |
| Muse-Glimmer-1.5-30B-INT4 Fixn Hybrid QAT v5 | ~29,78B | no disponible | 7,86 | Apache-2.0 | GGUF + fork llama.cpp |
| Base oficial Muse-Glimmer-1.5-30B-INT4 (Q4_K) | ~29,78B | no disponible | 6,305 | Apache-2.0 | GGUF oficial |

La comparativa mas directa es entre la build pura ternaria de este repositorio y la Hybrid del mismo autor: la Hybrid mantiene `down_proj` en Q4_1 y reduce la PPL de 9,69 a 7,86. Frente al base Q4_K, esta build pierde aproximadamente 3,4 puntos de PPL a cambio de comprimir las proyecciones FFN a 1,58 bits.

## Limitaciones y advertencias

- La PPL sube de 6,305 (Q4_K oficial) a 9,69, una degradacion notable que puede afectar tareas sensibles al detalle.
- Requiere un fork concreto de llama.cpp; el uso con herramientas estandar exige los repacks TQ1_0 incluidos en la carpeta `compat/`.
- La variante pura ternaria fue la que presento bucles de repeticion en prompts de codigo con la version v4; el autor afirma que v5 los resuelve, pero conviene validar en cada caso.
- El propio autor recomienda la build Hybrid para chat y servidor.
- No se documentan los idiomas soportados; la unica referencia es una mejora en coreano e ingles.
- No consta la longitud de contexto del modelo base.
- Riesgo de alucinacion inherente a un modelo generativo cuantizado; la cuantizacion agresiva puede aumentar errores.
- La licencia Apache-2.0 permite uso comercial, pero el repositorio incluye un `USAGE_POLICY.md` cuyas condiciones no estan detalladas en la informacion disponible.
- El repo ocupa 173,3 GB por los repacks y artefactos auxiliares; el uso en produccion debe limitarse a los GGUF relevantes.

## Enlaces

- [Hugging Face: HCHs/Muse-Glimmer-1.5-30B-INT4-FFN-1.58bit-GGUF](https://huggingface.co/HCHs/Muse-Glimmer-1.5-30B-INT4-FFN-1.58bit-GGUF)
- [Variante Hybrid: HCHs/Muse-Glimmer-1.5-30B-INT4-FFN-1.58bit-Hybrid-GGUF](https://huggingface.co/HCHs/Muse-Glimmer-1.5-30B-INT4-FFN-1.58bit-Hybrid-GGUF)
- [Modelo base: meta-models/Muse-Glimmer-1.5-30B-INT4](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4)
- [Fork de llama.cpp: hanchangha1127/llama.cpp (rama muse-glimmer-ffn-1.58bit)](https://github.com/hanchangha1127/llama.cpp)
