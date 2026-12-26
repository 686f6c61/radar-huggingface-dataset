# HCHs/Muse-Glimmer-1.5-30B-INT4-FFN-1.58bit-Hybrid-GGUF

## Resumen
Muse-Glimmer-1.5-30B-INT4-FFN-1.58bit-Hybrid-GGUF es una cuantizacion hibrida de Muse Glimmer 1.5 30B INT4 (modelo base de meta-models), creada por el usuario HCHs y publicada en Hugging Face el 23 de diciembre de 2026. El modelo combina pesos ternarios en {-1, 0, +1} para las matrices gate_proj y up_proj de las 52 capas del FFN, junto con pesos Q4_1 para down_proj, atencion, embeddings, LM head y vision. Esta pensado para ejecutarse con un fork especifico de llama.cpp (rama muse-glimmer-ffn-1.58bit) que anade el tipo de tensor GGML_TYPE_TQ1_58 y FP4 en KV cache.

La relevancia de esta variante radica en que reduce el tamano total del modelo de 29.776.640.000 parametros originales a ficheros de entre 11,6 GB (texto) y 13,3 GB (vision-lenguaje), manteniendo una calidad razonable: el PPL en WikiText-2 es de 8,35 frente a los 6,305 del Q4_K oficial (una brecha del 30,7% reducida respecto a la version v2). El modelo soporta pipeline image-text-to-text y llama-server, lo que permite desplegar tanto chat textual como vision-lenguaje en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (según metadatos de transformers en el modelo base; no se detalla en la model card) |
| Parametros totales | 29.776.640.000 (metadatos Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; los ejemplos usan -c 4096 y -c 512 (posible ventana superior) |
| Tipos de cuantizacion | Híbrida: TQ1_58 ternario (1,65625 bits/peso) en gate_proj y up_proj (104 matrices); Q4_1 (5 bits/peso) en down_proj (52 matrices), atencion, embeddings, LM head y vision; KV cache FP4 opcional; repacks TQ1_0 para llama.cpp upstream |
| Idiomas soportados | no disponibles (la model card menciona datos de entrenamiento en coreano e inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (LLAMA_FTYPE_MOSTLY_TQ1_58_HYBRID, tipo 145) |

## Arquitectura y entrenamiento
El modelo base Muse-Glimmer-1.5-30B-INT4 tiene aproximadamente 29,7 mil millones de parametros. La cuantizacion se aplica a las 52 capas del FFN: gate_proj y up_proj contienen 13.822.328.832 pesos ternarios agrupados en bloques de 256 con escala FP16 (53 bytes por bloque, base-3), mientras que down_proj conserva 6.911.164.416 pesos en Q4_1 (grupo 32, 5 bits/peso). La conversion de down_proj se hace a partir del formato INT4 de origen (fractional_q4 con grupo 256) para mantener la fidelidad de los valores originales. Ademas se conserva ffn_norm.weight en FP16.

El proceso de cuantizacion emplea QAT v4 capa por capa: comienza con una solucion de minimos cuadrados ternarios ponderada por imatrix, seguida de 120 pasos de QAT por capa con cosine LR, split gradient clipping, --trit-ste --trit-lr 1e-2, perdida residual MSE post-FFN-norm (--post-norm-loss), suavizado de entradas AWQ/SmoothQuant por capa (--auto-smooth-in), minibatches de 2.048 tokens, checkpointing por mejor validacion y 20 pasos de pulido con trits congelados. El conjunto de ajuste incluye 16.384 tokens de entrenamiento y 2.048 de validacion en multiples dominios: WikiText-2, plantilla de chat de Muse Glimmer, codigo y razonamiento en coreano e ingles (--parse-special). La tasa media de cambio de trits es del 3,91% y down_proj permanece fijo. El fork de llama.cpp (hanchangha1127/llama.cpp, rama muse-glimmer-ffn-1.58bit, licencia MIT) anade GGML_TYPE_TQ1_58, GGML_TYPE_FP4 (KV cache E2M1, 4,25 bits/peso, nativo en CPU, CUDA/HIP y Vulkan), MMQ Stream-K para RDNA3.5, fusión de Q/gate en atencion, fusión MMQ de FFN en base-81, shaders Vulkan para TQ1_58 y FP4, y fusión de logit softcap.

## Capacidades
- Generacion de texto y chat conversacional con salida en formato de canal (`to=self`, `to=user`) validada en llama-server /v1/chat/completions.
- Capacidad de vision-lenguaje en la variante VL (pipeline image-text-to-text), con integracion de pesos de vision en Q4_1.
- Razonamiento multi-dominio (la cuantizacion se ajusto con datos de razonamiento en coreano e ingles).
- Generacion de codigo (incluido en el conjunto de ajuste QAT).
- Soporte multilingue parcial (coreano e ingles documentados en el dataset de cuantizacion; no se detalla la lista completa de idiomas).
- Compatible con servidor OpenAI-compatible via llama-server.
- Ejecucion en CPU, CUDA/HIP y Vulkan gracias al fork.
- KV cache en FP4 (E2M1) para reducir memoria, opcional.

## Casos de uso
- Atencion al cliente automatizada: se puede desplegar con llama-server y exponer /v1/chat/completions como API compatible con OpenAI; el modelo mantiene transiciones limpias de canal (`to=self` a `to=user`) en modo chat greedy, lo que evita bucles conversacionales.
- Asistentes con vision en hardware de consumo: la variante VL (13,3 GB) permite describir imagenes con llama-mtmd-cli y el mismo fichero como mmproj, adecuada para prototipos de analisis de imagenes en equipos con GPU RDNA3.5 o tarjetas con 16 GB de VRAM.
- Generacion de codigo en local: el modelo fue ajustado con datos de codigo durante QAT v4, por lo que puede integrarse en editores o pipelines locales de asistencia a programacion sin depender de APIs externas.
- Investigacion sobre cuantizacion ternaria: este repositorio es un caso de estudio reproducible (incluye quantization_report.json, docs/muse-glimmer-tq1_58.md y scripts) para comparar QAT v4 frente a v2 y frente a Q4_K oficial en PPL y KLD.
- Evaluacion de latencia y calidad en RDNA3.5: las mejoras del fork (Stream-K MMQ, Q4_1 MMVQ, fusion de Q/gate y MMQ base-81) permiten validar el impacto real de la cuantizacion en GPU integrada Radeon 8060S.
- Despliegue en servidores con poca memoria: el fichero de texto (11,6 GB) con KV cache FP4 y FlashAttention reduce el uso de memoria respecto a un Q4_K de 30B, permitiendo servir el modelo en maquinas con 16-24 GB de VRAM.
- Pipelines CI/CD de pruebas de modelos: los repacks TQ1_0 en compat/ permiten ejecutar el mismo modelo en llama.cpp upstream para verificar consistencia entre forks.

## Benchmarks y rendimiento
WikiText-2 test, 32 chunks x 512 tokens, Radeon 8060S (gfx1151), FlashAttention activado. KLD medido frente a los logits del GGUF Q4_K oficial en los mismos chunks.

| Modelo | Layout FFN | KV | PPL | KLD vs oficial |
|---|---|---|---|---|
| Q4_K oficial | Q4_K | FP4 | 6,305 +/- 0,180 | 0 |
| Q4_K oficial | Q4_K | F16 | 6,241 +/- 0,178 | - |
| Hybrid QAT v4 (este repo) | gate/up ternario QAT v4, down Q4_1 | FP4 | 8,35 +/- 0,24 | 0,382 |
| Pure QAT v4 | todo ternario QAT v4 | FP4 | 13,14 +/- 0,39 | 0,904 |

## Requisitos de hardware
- VRAM estimada: ~11,6 GB en disco para el GGUF de texto (11.649.811.616 bytes) y ~13,3 GB para la variante VL (13.314.105.344 bytes); la RAM/VRAM necesaria en inferencia es algo superior por la KV cache (FP4 opcional).
- GPU recomendadas: el entorno de pruebas documentado es una Radeon 8060S (gfx1151) con llama.cpp-HIP; el fork incluye binarios precompilados para Windows gfx1151. Tambien soporta CUDA/HIP y Vulkan.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas de VRAM (por ejemplo RTX 4080/4090 con 16-24 GB) usando el GGUF hibrido y KV FP4; para la variante VL hace falta ~13,3 GB solo de pesos.
- Opciones de despliegue: llama.cpp rama `muse-glimmer-ffn-1.58bit` (llama-completion, llama-server, llama-mtmd-cli), repacks TQ1_0 para llama.cpp upstream; no se menciona soporte de vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (WikiText-2 PPL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-INT4-FFN-1.58bit-Hybrid (este repo) | ~29,78B (metadatos) | no disponible | 8,35 +/- 0,24 (FP4 KV) | apache-2.0 | Hugging Face GGUF + fork llama.cpp |
| Muse-Glimmer-1.5-30B-INT4 oficial (Q4_K) | 29,776,640,000 | no disponible | 6,305 +/- 0,180 (FP4 KV) / 6,241 +/- 0,178 (F16 KV) | apache-2.0 | GGUF oficial |
| HCHs/Muse-Glimmer-1.5-30B-INT4-FFN-1.58bit-GGUF (variante todo ternario) | ~29,78B | no disponible | 13,14 +/- 0,39 (Pure QAT v4) | apache-2.0 | Hugging Face GGUF |

## Limitaciones y advertencias
- La cuantizacion ternaria degrada la calidad: el PPL sube de 6,305 a 8,35 y el KLD frente al Q4_K oficial es de 0,382, por lo que no es equivalente al modelo original en tareas sensibles.
- Requiere un fork especifico de llama.cpp (`muse-glimmer-ffn-1.58bit`); fuera de el no funcionaran los tensores TQ1_58 (tipo GGML 144). Para llama.cpp upstream existen repacks TQ1_0 en `compat/`, pero no se describe el coste de calidad de esos repacks.
- La model card no detalla la lista completa de idiomas soportados; solo se documentan datos de ajuste en coreano e ingles.
- Riesgo de alucinacion: no se documenta en la model card; al tratarse de un modelo cuantizado, la alucinacion puede ser mayor que en el original.
- El contexto maximo no se especifica; los ejemplos usan 512, 1024 y 4096 tokens.
- La cuantizacion se midio solo en Radeon 8060S (gfx1151); el comportamiento en otras GPU no esta documentado en la informacion disponible.
- La licencia apache-2.0 cubre los pesos del cuantizador, pero conviene verificar los terminos del modelo base meta-models/Muse-Glimmer-1.5-30B-INT4 y el fichero USAGE_POLICY.md del repositorio.
- El repositorio pesa 150,1 GB porque incluye tanto los GGUF principales como los repacks compat/; hay que descargar solo los ficheros necesarios.

## Enlaces
- https://huggingface.co/HCHs/Muse-Glimmer-1.5-30B-INT4-FFN-1.58bit-Hybrid-GGUF
- https://huggingface.co/HCHs/Muse-Glimmer-1.5-30B-INT4-FFN-1.58bit-GGUF (variante todo ternario)
- https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4 (modelo base)
- https://github.com/hanchangha1127/llama.cpp (rama `muse-glimmer-ffn-1.58bit`, MIT)
- https://github.com/hanchangha1127/llama.cpp/releases (binarios precompilados para Windows gfx1151)
