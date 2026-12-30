# HCHs/Muse-Glimmer-1.5-30B-INT4-FFN-1.58bit-GGUF

## Resumen

Muse-Glimmer-1.5-30B-INT4-FFN-1.58bit-GGUF es una cuantizacion experimental de tipo ternario (1.58 bits) de las proyecciones FFN SwiGLU del modelo multimodal Muse Glimmer 1.5 30B INT4, publicada por el usuario HCHs. Se trata de un trabajo de cuantizacion post-entrenamiento asistida por cuantizacion (QAT v6) que reduce las 156 matrices FFN (52 capas x gate_proj, up_proj y down_proj) a pesos ternarios en {-1, 0, +1} empaquetados en base 3, mientras mantiene la atencion, los embeddings, la cabeza LM y los pesos de vision en GGUF Q4_1.

El problema que resuelve es el de reducir drasticamente el peso en disco y la memoria de inferencia de un modelo de 29.776.640.000 parametros hasta unos 8,76 GB (version solo texto) o 10,43 GB (version vision-lenguaje integrada) frente a los 38,5 GB del repositorio completo, con un coste de calidad medido y documentado. Es relevante porque demuestra que un LLM de 30B puede ejecutarse en GPU de consumo mediante un formato de pesos ternarios propietario (GGML_TYPE_TQ1_58, ID 144) que requiere un fork especifico de llama.cpp.

La ficha corresponde a un artefacto de cuantizacion, no a un modelo entrenado desde cero: hereda arquitectura, tamano y capacidades del modelo base meta-models/Muse-Glimmer-1.5-30B-INT4. Los datos de entrenamiento del modelo base, los idiomas soportados y los benchmarks estandar no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con FFN SwiGLU de 52 capas; FFN cuantizada a ternario 1.58 bits, resto en Q4_1 |
| Parametros totales | 29.776.640.000 (según metadatos del Hub) |
| Parametros activos | No es un modelo MoE; no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | TQ1_58 (ternario, 1,59375 bits/weight de carga util y 1,65625 bits/weight totales), Q4_1 (atencion, embeddings, LM head y vision), FP4 (KV cache E2M1 con escala FP16 cada 64 valores, 4,25 bits/weight), F16 (normas y escalas) |
| Idiomas soportados | No disponible (la model card menciona sondas greedy en ingles y coreano) |
| Licencia | Apache-2.0 (el fork de llama.cpp es MIT) |
| Formato de pesos | GGUF (TQ1_58, ID 144) y repacks de compatibilidad TQ1_0 |

## Arquitectura y entrenamiento

El modelo base es un transformer de 29.776.640.000 parametros con FFN SwiGLU en 52 capas y capacidades de vision-lenguaje (pipeline image-text-to-text). Esta publicacion no entrena el modelo desde cero: parte de los checkpoints del modelo base INT4 y aplica una cuantizacion ternaria especifica sobre las 156 matrices FFN (20.733.493.248 pesos en total), con valores -1, 0 y +1, tamano de grupo de 256 pesos, escala FP16 y bloque empaquetado de 53 bytes (51 bytes de entero base 3 en little-endian mas 2 bytes de escala FP16).

El proceso QAT v6 (distilacion KLD de logits de extremo a extremo) parte de los checkpoints v5 y congela todos los trits ternarios (empaquetados en 2 bits en GPU), optimizando conjuntamente 80.990.208 grupos de escalas FP16 de la FFN, 1.391.104 elementos de normas F32 (attn_norm, post_attention_norm, ffn_norm, post_ffw_norm, output_norm) y 261 tensores Q4_1 (d, m) de atencion y output.weight. Se utilizan 160 chunks de profesor no vistos (81.920 tokens nuevos), grad_accum=4, 40 pasos de optimizador y warmup=5, contra logits Top-64 mas cola residual del modelo Q4_K oficial, con decaimiento de pesos ancla desacoplado y lm_head troceado para mantener la VRAM temporal por debajo de 0,5 GiB. La version v5 se entreno desde v4 con pesos Q4_1 y escalas/normas de FFN congelados sobre 65.536 tokens unicos y 64 pasos.

Existe tambien una build hibrida (gate_proj y up_proj ternarios, down_proj en Q4_1) publicada en un repositorio separado, orientada a calidad y recomendada por el autor para chat y uso en servidor. El runtime requiere el fork hanchangha1127/llama.cpp, rama muse-glimmer-ffn-1.58bit, que anade GGML_TYPE_TQ1_58, GGML_TYPE_FP4, MMQ Stream-K para RDNA3.5 y MMVQ multi-warp de 2 filas.

## Capacidades

- Generacion de texto conversacional (tag conversational) sobre el modelo base Muse Glimmer 1.5 30B INT4.
- Procesamiento de imagen y texto (pipeline image-text-to-text) en la variante VL, con pesos de vision integrados en el GGUF.
- Razonamiento, codigo y matematicas: heredados del modelo base, sin datos especificos en la informacion disponible.
- Soporte multilingue: no disponible; la model card solo verifica sondas greedy en ingles y coreano.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales: KV cache en FP4 (E2M1 con escala FP16 por cada 64 valores) con delta de calidad pequeno (PPL 6,241 en F16 frente a 6,305 en FP4 para el Q4_K oficial).

## Casos de uso

- Inferencia local de un modelo de 30B en GPU de consumo: la build solo texto ocupa 8,76 GB, por lo que entra en tarjetas de 12 GB o 16 GB con cuantizaciones GGUF de llama.cpp, algo inviable con el modelo base completo de 38,5 GB.
- Despliegue multimodal en estaciones de trabajo: la variante VL (10,43 GB) permite tareas de pregunta-respuesta sobre imagenes sin servidor remoto, usando el fork de llama.cpp con soporte FP4 en CPU, CUDA/HIP y Vulkan.
- Investigacion sobre cuantizacion ternaria: el repositorio incluye quantization_report.json, scripts de QAT (qat_e2e_kld.py) y documentacion (docs/muse-glimmer-tq1_58.md), utiles para reproducir la metodologia de distilacion KLD con trits congelados.
- Evaluacion comparativa de calidad de cuantizacion: las metricas PPL y KLD sobre WikiText-2 (32 chunks de 512 tokens, Radeon 8060S, FlashAttention activado) permiten comparar formato ternario puro, hibrido y Q4_K oficial en el mismo hardware.
- Prototipado de asistentes conversacionales en entornos con restriccion de memoria: al mantener atencion y LM head en Q4_1, el modelo conserva el comportamiento conversacional del base con una penalizacion de calidad medida (KLD 0,505 frente al Q4_K oficial).
- Integracion en pipelines de inferencia con llama.cpp: los repacks TQ1_0 en compat/ permiten usar el modelo con llama.cpp upstream cuando no se necesita el formato TQ1_58 propietario.

## Benchmarks y rendimiento

Evaluacion de calidad sobre WikiText-2 test, 32 chunks x 512 tokens, Radeon 8060S (gfx1151), FlashAttention activado. KLD medido contra los logits del GGUF Q4_K oficial en los mismos chunks.

| Modelo | Layout FFN | KV | PPL | KLD vs oficial |
|---|---|---:|---:|---:|
| Official Q4_K | Q4_K | FP4 | 6,305 +/- 0,180 | 0 |
| Official Q4_K | Q4_K | F16 | 6,241 +/- 0,178 | - |
| Pure QAT v6 (este repo) | todo ternario QAT v6 | FP4 | 9,27 +/- 0,28 | 0,505 |
| Pure QAT v5 | todo ternario QAT v5 | FP4 | 9,69 +/- 0,29 | 0,546 |
| Pure QAT v4 | todo ternario QAT v4 | FP4 | 13,14 +/- 0,39 | 0,904 |
| Hybrid QAT v6 | gate/up ternario QAT v6, down Q4_1 | FP4 | 7,68 +/- 0,22 | 0,287 |
| Hybrid QAT v5 | gate/up ternario QAT v5, down Q4_1 | FP4 | 7,86 +/- 0,23 | 0,310 |
| Hybrid QAT v4 | gate/up ternario QAT v4, down Q4_1 | FP4 | 8,35 +/- 0,24 | 0,382 |
| All-FFN Q4_1 | Q4_1 | FP4 | 6,305 +/- 0,180 | - |

Mejoras de QAT v6 sobre v5: PPL 9,69 a 9,27 (-4,3%), KLD 0,546 a 0,505 (-7,5%), top-1 coincidente 72,68% a 73,52%. Cierra aproximadamente un 12,2% de la brecha de PPL restante respecto al Q4_K oficial sin bytes adicionales ni sobrecoste de inferencia. En la variante hibrida, top-1 coincidente 78,68% a 79,65%. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8,76 GB de pesos en la variante solo texto y 10,43 GB en la variante VL, mas KV cache FP4 (4,25 bits/weight) y memoria de activaciones.
- GPU recomendadas: no hay recomendacion explicita; el autor midio en una Radeon 8060S (gfx1151) con FlashAttention y MMQ Stream-K para RDNA3.5.
- GPU de consumo: cabe en tarjetas de 12 GB o 16 GB (variante solo texto) y de 16 GB o mas (variante VL); no cabe en GPUs de 8 GB.
- Despliegue: requiere el fork hanchangha1127/llama.cpp, rama muse-glimmer-ffn-1.58bit; para llama.cpp upstream existen repacks TQ1_0 en compat/. No consta soporte en vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles; tampoco hay datos de optimizaciones concretas mas alla de la mencion a MMQ Stream-K (RDNA3.5) y MMVQ multi-warp de 2 filas.
- El KV cache en FP4 es nativo en CPU, CUDA/HIP y Vulkan segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / bits | Contexto | PPL WikiText-2 (KV FP4) | Licencia | Disponibilidad |
|---|---|---:|---|---:|---|---|
| Muse-Glimmer-1.5-30B-INT4-FFN-1.58bit (este repo, puro v6) | 29,78 B | TQ1_58, 1,65625 bits/weight en FFN | no disponible | 9,27 +/- 0,28 | Apache-2.0 | GGUF, fork llama.cpp |
| Muse-Glimmer-1.5-30B-INT4-FFN-1.58bit Hybrid v6 | 29,78 B | gate/up TQ1_58, down Q4_1 | no disponible | 7,68 +/- 0,22 | Apache-2.0 | GGUF, fork llama.cpp |
| Muse-Glimmer 1.5 30B INT4 oficial (Q4_K) | 29,78 B | Q4_K | no disponible | 6,305 +/- 0,180 | Apache-2.0 | GGUF oficial |

No hay informacion disponible sobre modelos externos de la misma categoria para ampliar la comparativa.

## Limitaciones y advertencias

- Perdida de calidad medible: la PPL sube de 6,305 (Q4_K oficial) a 9,27 (ternario puro) y el KLD frente al oficial es de 0,505; el propio autor recomienda la variante hibrida para chat y servidor.
- Requiere un fork especifico de llama.cpp (rama muse-glimmer-ffn-1.58bit); el soporte en herramientas estandar es limitado y depende de los repacks TQ1_0 de compatibilidad.
- Modelo experimental de cuantizacion post-entrenamiento: no se han publicado evaluciones estandar (MMLU, HumanEval, GSM8K) ni datos de idiomas; solo sondas greedy en ingles y coreano.
- Sesgos conocidos: no disponibles; se heredan del modelo base meta-models/Muse-Glimmer-1.5-30B-INT4.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; debe asumirse el del modelo base, agravado por la degradacion de PPL.
- Longitud de contexto: no disponible, por lo que no puede validarse el comportamiento en ventanas largas.
- Licencia Apache-2.0 en el modelo; el fork de llama.cpp es MIT. El repositorio incluye un archivo USAGE_POLICY.md cuyo contenido no se detalla.
- El archivo principal de este repo no es TQ1_0: el formato TQ1_58 (ID 144) solo lo lee el fork; en llama.cpp upstream hay que usar los repacks de compat/.
- La KV cache FP4 anade un delta de calidad pequeno (PPL 6,241 a 6,305 en el Q4_K oficial).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HCHs/Muse-Glimmer-1.5-30B-INT4-FFN-1.58bit-GGUF
- Variante hibrida: https://huggingface.co/HCHs/Muse-Glimmer-1.5-30B-INT4-FFN-1.58bit-Hybrid-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Fork de llama.cpp: https://github.com/hanchangha1127/llama.cpp (rama muse-glimmer-ffn-1.58bit)
