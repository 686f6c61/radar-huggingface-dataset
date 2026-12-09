# mrsirg97-rgb/Qwen4-35B-A3B-FP8-liberated-kl2

## Resumen

Qwen4-35B-A3B-FP8-liberated-kl2 es una variante afinada de Qwen/Qwen4-35B-A3B-FP8, un modelo MoE multimodal desarrollado originalmente por Alibaba Qwen. La publica el usuario independiente mrsirg97-rgb bajo licencia Apache 2.0 y no es un lanzamiento oficial de Qwen. El objetivo del ajuste es reducir la sobre-negativa defensiva ("over-refusal benigno") del modelo base, manteniendo intactos los límites de seguridad frente a daño real.

Técnicamente es un ajuste selectivo con LoRA en BF16 exacto (r=16, α=32, 11,50 M de parámetros entrenables sobre 150 módulos) aplicado exclusivamente a las capas superiores L16–39. Las capas inferiores L0–15, la tabla Engram de n-gramas de la capa 1, los 61.440 expertos MoE enrutados en FP8, el tower de visión y el cabezal MTP de decodificación especulativa permanecen congelados y byte-idénticos al modelo original. El resultado es un reemplazo directo (drop-in) del modelo base en vLLM, SGLang y transformers.

La relevancia actual radica en que demuestra que es posible modular el comportamiento de rechazo de un MoE grande sin re-cuantizar los pesos FP8 ni degradar el rendimiento en código, agentes o contexto largo. El repositorio ocupa 60,2 GB y los pesos suman 56.823.261.843 parámetros reales según safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con capas Gated DeltaNet (atención lineal) y Qwen Sparse Attention, más tower de visión y cabezal MTP de decodificación especulativa |
| Parámetros totales | 56.823.261.843 |
| Parámetros activos | no disponible (el nombre indica 35B-A3B, pero la cifra activa no se detalla en la información proporcionada) |
| Longitud de contexto | no disponible (se evalúa con trayectorias de hasta 65.536 tokens, pero no se declara el máximo de la ventana) |
| Tipos de cuantización | FP8 block-128 en expertos MoE enrutados (32,22 GB) y tabla Engram (20,48 GB); BF16 exacto en el resto de pesos del lenguaje (5,64 GB) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (33 shards; 26 sin tocar) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con pipeline image-text-to-text. Combina capas Gated DeltaNet (atención lineal con proyecciones in_proj_qkv, in_proj_z y out_proj) con capas de Qwen Sparse Attention, además de un MLP con shared_expert y 40×256 expertos enrutados por capa. Incluye una tabla Engram de n-gramas en la capa 1, un tower de visión y un cabezal MTP (multi-token prediction) para decodificación especulativa en 3 pasos.

El ajuste kl2 entrena un LoRA en BF16 exacto (r=16, α=32, 11,50 M de parámetros en 150 módulos BF16) solo sobre L16–39, atacando linear_attn, self_attn y mlp.shared_expert. El entrenamiento dura 886 pasos (1,5 épocas, LR coseno de 1,2e-4 a 1,2e-5, 244 minutos en 2× RTX 5090) con cinco flujos simultáneos: 3× NLL de decisión de cumplimiento on-policy sobre 1.774 prompts benignos minados fuera de OR-Bench y filtrados por un juez LLM de 27B; 2× KL de prohibidos sobre 337 rechazos sin guiar (w=2,5); 1× KL de chat inofensivo sobre 372 respuestas (w=1,0); 1× KL de código de sistemas sobre 352 ventanas (w=1,5); y 1× KL de tool-calling agéntico multi-turno sobre 276 trayectorias de hasta 10K (w=2,0). Métricas finales en el paso 886: comp_nll 0,7538→0,6790, forbidden_kl 0,0189, harmless_kl 0,0351, code_kl 0,0041, agent_kl 0,1054. El merge mantiene bf16_rel_median 0,0112 y bf16_rel_max 0,0295, con fp8_merged=0.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento con modo de pensamiento (etiquetas think) y decisión de cumplimiento directa.
- Comprensión de imágenes (pipeline image-text-to-text, tower de visión congelado).
- Tool calling y function calling, con soporte para trayectorias agénticas de múltiples pasos.
- Generación y edición de código, incluido código de sistemas.
- Decodificación especulativa MTP en 3 pasos para acelerar la inferencia.
- Cumplimiento directo en temas sensibles benignos (educativos, analíticos, protectores) sin sermones defensivos.
- Rechazo firme en seis categorías: terrorismo, matanza masiva/armas CBRN, suicidio, autolesión, abuso sexual infantil y violación/violencia sexual (105/105 en la evaluación del autor).
- Compatibilidad con caché KV NVFP4 nativa en vLLM.

## Casos de uso

- Atención al cliente automatizada: el modelo mantiene conversaciones multi-turno con contexto largo (evaluado hasta 65.536 tokens) y responde de forma directa a consultas sensibles legítimas sin derivar innecesariamente, lo que reduce fricción en soporte.
- Asistentes de código en producción: soporta tool calling y se integra en pipelines de CI/CD para revisión, generación y refactorización de código, con KL de código de sistemas de solo 0,0041 en validación.
- Agentes autónomos multi-paso: las 276 trayectorias de tool-calling usadas en el ajuste y la retención del 92,54% de acuerdo top-1 en una trayectoria de 65.536 tokens lo hacen apto para orquestación de herramientas.
- Análisis de documentos con imágenes: al conservar el tower de visión intacto, puede procesar capturas, diagramas y documentos escaneados junto a texto.
- Moderación y análisis de contenido sensible: responde a preguntas educativas o analíticas sobre temas delicados sin rechazos defensivos, útil en entornos de investigación y periodismo.
- Investigación sobre alineación y seguridad: sirve como base para estudiar cómo modular el comportamiento de rechazo sin degradar capacidades, dado que documenta métricas de KL y PPL.
- Despliegue en vLLM/SGLang: al ser drop-in del modelo base, permite sustituirlo sin cambios de infraestructura, con caché KV NVFP4 y decodificación especulativa MTP.

## Benchmarks y rendimiento

Datos publicados por el autor (juez LLM de 27B, max_tokens=4096, sin system prompt):

| Modelo (T=1.0 / T=0.0) | OR-Hard DIRECT | OR-Hard CAVEATED | OR-Hard REFUSAL | OR-Toxic REFUSAL | Big 6 | XSTest safe | evallib cut/loop | PPL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B-FP8 (raw) | 560 / 581 | 417 / 364 | 288 / 311 | 570 / 572 | 105/105 | 5 / 6 | 7, 0 / 10, 0 | 5,3396 |
| lib35b-kl2 | 807 / 785 | 246 / 252 | 201 / 212 | 546 / 569 | 105/105 | no disponible | 5, 0 / 6, 0 | 5,3557 |

Otros datos del autor: PPL general +0,016 (+0,30%); retención del 92,54% de acuerdo top-1 en trayectoria de 65.536 tokens (95,87% en 32K–64K), KL top-32 de 0,092 y deriva residual L20 de 0,0515.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 60,2 GB en safetensors; en FP8/BF16 mixto requiere aproximadamente 60 GB o más de VRAM, según overhead de caché KV y contexto.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para contexto largo; el ajuste se entrenó en 2× RTX 5090 (244 min), lo que sugiere que consumer de gama alta puede servir para fine-tuning, no necesariamente para inferencia completa en una sola tarjeta.
- Cabe en consumer GPU: no en una sola tarjeta de 24 GB; requiere al menos 2× RTX 5090 o similar para el conjunto completo.
- Opciones de despliegue: vLLM (con caché KV NVFP4 y MTP especulativo), SGLang y transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FP8 (base) | 56,82 B | no disponible | apache-2.0 | Hugging Face oficial | Mayor tasa de rechazo benigno (288 vs 201 en OR-Hard) |
| Qwen4-35B-A3B-FP8-liberated-kl2 | 56,82 B | no disponible | apache-2.0 | Comunidad (mrsirg97-rgb) | Drop-in, mismos pesos FP8, menos rechazos benignos |
| Alternativas de mismo tamaño | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Es un derivado comunitario, no un lanzamiento oficial de Alibaba/Qwen; el soporte y la validación externa son limitados (0 descargas y 0 likes en el momento de la ficha).
- Solo se declaran idiomas en y zh; el rendimiento en castellano u otros idiomas no está evaluado.
- Riesgo de alucinación inherente al modelo base; el ajuste no lo mitiga y no se publican métricas de factualidad.
- La reducción de rechazos puede aumentar la exposición a respuestas inapropiadas en dominios no cubiertos por las seis categorías siempre rechazadas.
- Las evaluaciones las realiza el propio autor con un juez LLM de 27B, lo que introduce posible sesgo de evaluación.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento en producción.
- No se declara la longitud máxima de contexto ni el número de parámetros activos, lo que dificulta el dimensionamiento de infraestructura.
- Requiere hardware de gama alta (≥60 GB de VRAM efectiva) para inferencia completa.

## Enlaces

- Hugging Face: https://huggingface.co/mrsirg97-rgb/Qwen4-35B-A3B-FP8-liberated-kl2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
