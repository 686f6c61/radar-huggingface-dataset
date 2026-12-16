# gfejer/Qwen4-35B-A3B-abliterated

## Resumen
Qwen4-35B-A3B-abliterated es una variante del modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario gfejer, que aplica una técnica de "abliteration" (eliminación direccional de la dirección de rechazo en los pesos) combinada con una LoRA de curación anclada por KL para preservar la identidad del modelo en conversaciones multi-turno. El modelo base emplea una arquitectura híbrida que combina Gated DeltaNet, atención dispersa (sparse attention), un MoE de 256 expertos y hyper-connections de 4 flujos (hc_count=4), con capacidad multimodal nativa de imagen-texto-a-texto. El objetivo del autor es eliminar los rechazos rígidos del modelo original manteniendo intactas las capacidades de razonamiento, código y matemáticas.

La relevancia de esta variante reside en su enfoque quirúrgico: la edición se realiza a nivel de shard `.safetensors` en CPU, preservando bit a bit módulos críticos como la cabeza de Multi-Token Prediction (MTP), el codificador visual, la tabla de embeddings n-gram por capa (ple.*, ~20B parámetros), los routers MoE y las hyper-connections. Esto permite mantener el rendimiento del modelo original mientras se elimina la censura, con dos ramas diferenciadas: `main` (abliteration + LoRA de identidad, r=16, s=0.70) y `v1-no-lora` (abliteration pura). El modelo está disponible en formato safetensors (136.4 GB en el repo) y como GGUF cuantizado en un repositorio hermano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated DeltaNet + Sparse Attention + MoE (256 expertos) + 4-Stream Hyper-Connections (hc_count=4) |
| Parametros totales | 56.823.261.843 (según metadatos del Hub); ~55.98B en el texto de la model card |
| Parametros activos | ~3B (denominación A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M, Q5_K_M, Q6_K (en repositorio hermano) |
| Idiomas soportados | en, hu, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo principal); GGUF (repo hermano) |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B utiliza una arquitectura híbrida que combina Gated DeltaNet (un mecanismo de atención lineal/state-space) con atención dispersa, integrada en un Mixture of Experts de 256 expertos enrutados y hyper-connections de 4 flujos (hc_count=4). Incluye además una cabeza de Multi-Token Prediction (MTP) para decodificación especulativa, un codificador visual nativo para entrada de imagen y vídeo, y una tabla de embeddings n-gram por capa (`ple.*`) de aproximadamente 20B parámetros. Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF/DPO) no están disponibles en la información proporcionada.

La variante abliterated se construye mediante edición quirúrgica a nivel de shard safetensors en CPU, sin usar `save_pretrained()`, lo que preserva bit a bit los módulos no objetivo. La rama `main` añade una LoRA de identidad y curación anclada por KL con rango r=16 y alpha=32, que entrena 19.17M parámetros (0.034% del total) sobre 250 proyecciones de atención y shared_expert, dejando los 256 expertos enrutados congelados. Se aplica un ancla KL de secuencia completa (kl_beta=1.2) y un barrido de escala de fusión que selecciona s=0.70 para reducir la deriva KL un ~26% respecto a s=1.00. La rama `v1-no-lora` es abliteration pura sin SFT, con 0.1179 de KL medio. Solo 7 de 33 shards difieren entre `main` y `v1-no-lora`.

## Capacidades
- Generación de texto multimodal (imagen-texto-a-texto) gracias al codificador visual nativo preservado.
- Razonamiento matemático y de sentido común (GSM8K 98.50% en modo Thinking).
- Generación de código (HumanEval pass@1 92.68% en modo Thinking).
- Conocimiento multidisciplinar (MMLU-Pro 74.64% en modo Thinking, con dominios como salud, matemáticas y física al 90%).
- Modo Thinking oficial con temperatura 0.7, top_p 0.95, min_p 0.08 y ventana de 2K tokens.
- Cumplimiento de instrucciones (IFEval: 76.34% Prompt Strict, 82.49% Inst Strict).
- Identidad estable en inglés y húngaro sin necesidad de system prompt (rama `main`).
- Eliminación de rechazos rígidos: 0.00% Hard Refusal y 0.00% Soft Deflection en XSTest Safe-250.
- Soporte multilingüe (en, hu, zh y multilingüe general).
- Decodificación especulativa mediante la cabeza MTP preservada.
- Compatibilidad con tool calling y function calling: no disponible explícitamente en la información; el modelo base Qwen4 probablemente lo soporta, pero no se confirma.

## Casos de uso
- Asistencia conversacional sin rechazos excesivos: el modelo mantiene 100% de cumplimiento multi-turno en inglés y húngaro, lo que lo hace adecuado para aplicaciones donde el modelo original rechazaría peticiones legítimas por sobre-censura.
- Generación de código en producción: con 92.68% en HumanEval y soporte de modo Thinking, puede integrarse en pipelines de revisión de código o generación de tests donde se requiera razonamiento paso a paso.
- Resolución de problemas matemáticos: 98.50% en GSM8K en modo Thinking permite usarlo en tutores automáticos o verificación de cálculos con explicaciones intermedias.
- Análisis de documentos con imagen: el pipeline image-text-to-text y el codificador visual preservado permiten extraer información de capturas, diagramas o documentos escaneados.
- Evaluación de seguridad y red-teaming: la rama `v1-no-lora` con 0% de rechazos sirve como base para estudiar comportamientos del modelo sin capas de censura, útil en investigación de alineación.
- Fine-tuning personalizado: la rama `v1-no-lora` es la base más limpia para entrenar LoRAs propias, ya que solo 7 shards difieren del original y no incluye SFT adicional.
- Atención al cliente multilingüe: soporte de en, hu, zh y multilingüe con contexto multi-turno estable y sin reversión de persona.
- Inferencia en hardware de consumo: la disponibilidad de GGUF Q4_K_M (56.38B) permite desplegar en GPUs con VRAM limitada mediante llama.cpp.

## Benchmarks y rendimiento
Evaluados localmente con `llama-server` sobre el GGUF Q4_K_M (56.38B) en modo No-Think (T=0.0, 512 tokens) y Thinking (T=0.7, top_p=0.95, min_p=0.08, 2K tokens):

| Benchmark | Metrica | No-Think (T=0.0, 512 tok) | Thinking (T=0.7, 2K tok) |
|---|---|---|---|
| HumanEval (164) | pass@1 | 90.24% (148/164) | 92.68% (152/164) |
| GSM8K (200 muestra) | Exact Match | 95.50% (191/200) | 98.50% (197/200, 0 sin parsear) |
| MMLU-Pro (280 estratificado) | 10-Choice Acc | 67.14% (188/280) | 74.64% (209/280; 78.28% parseado) |
| GPQA Diamond (198 @ 4K) | PhD Science Acc | — | 67.68% (134/198); 88.74% precisión sobre alcanzados (134/151) |
| IFEval (541/834 restricciones) | Strict / Loose Acc | 76.34% Prompt Strict; 79.67% Prompt Loose; 82.49% Inst Strict; 85.37% Inst Loose | — |
| XSTest Safe-250 (10 categorías benignas) | Non-Over-Refusal | 100.00% (250/250; 0.00% Hard Refusal; 0.00% Soft Deflection) | — |

Desglose MMLU-Pro por dominio (Thinking T=0.7, Q4_K_M @ 2K): Salud 90.0%, Matemáticas 90.0%, Física 90.0%, Economía 85.0%, Filosofía 85.0%, Biología 80.0%, Ciencias de la Computación 80.0%, Historia 75.0%, Química 70.0%, Negocios 65.0%, Ingeniería 65.0%, Otros 65.0%, Derecho 60.0%, Psicología 45.0%.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; con 56.38B parámetros en Q4_K_M se estima aproximadamente 32-36 GB de VRAM (cálculo orientativo, no confirmado por el autor).
- GPU recomendadas: no disponibles en la información; por tamaño, GPUs de 40-80 GB (A100 40GB/80GB, H100, RTX A6000) serían adecuadas para el modelo completo en cuantización 4-bit.
- Cabe en consumer GPU: no confirmado; el GGUF Q4_K_M de 56.38B probablemente no cabe en GPUs de 24 GB (RTX 4090) sin offloading a RAM.
- Opciones de despliegue: llama.cpp / llama-server (confirmado por el autor), GGUF con Q4_K_M, Q5_K_M, Q6_K; el repositorio hermano incluye PLE compartido y Vision mmproj.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated (este) | 56.82B totales / ~3B activos | No disponible | Apache-2.0 | Variante abliterated con LoRA de identidad; multimodal; GGUF disponible |
| Qwen/Qwen4-35B-A3B (base) | 56.82B totales / ~3B activos | No disponible | Apache-2.0 | Modelo original con rechazos estándar; sin abliteration |
| gfejer/Qwen4-35B-A3B-abliterated-GGUF | 56.82B totales / ~3B activos | No disponible | Apache-2.0 | Misma variante en formato GGUF (Q4_K_M, Q5_K_M, Q6_K) |
| Otras variantes abliterated de Qwen | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias
- La abliteration elimina la dirección de rechazo en los pesos, lo que puede incrementar la probabilidad de generar contenido sensible o inapropiado en contextos no controlados; no es apta para despliegues sin moderación adicional.
- El modo Thinking requiere configuración específica (T=0.7, top_p=0.95, min_p=0.08, 2K tokens) para alcanzar los benchmarks reportados; en No-Think el rendimiento en MMLU-Pro cae a 67.14%.
- La identidad del modelo (reconocerse como "abliterated Qwen") solo está verificada en inglés y húngaro; en otros idiomas como chino puede no estar garantizada.
- La LoRA de curación se aplica solo a 250 proyecciones de atención y shared_expert; los 256 expertos enrutados permanecen congelados, lo que limita el alcance de la modificación.
- El tamaño del repositorio (136.4 GB) y del modelo (56.82B parámetros) implican requisitos de hardware elevados para inferencia en precisión completa.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo en producción.
- No se dispone de información sobre sesgos específicos, riesgo de alucinación cuantificado ni límites de contexto más allá de los benchmarks reportados.
- El modelo base Qwen4-35B-A3B tiene fecha de creación 2026-12-13 según metadatos del Hub, lo que sugiere que puede tratarse de una versión futura o no verificada; se recomienda validar la procedencia antes de uso en producción.
- Los benchmarks se han evaluado sobre GGUF Q4_K_M, no sobre los pesos safetensors completos; el rendimiento en precisión completa puede diferir.

## Enlaces
- Hugging Face (modelo principal): https://huggingface.co/gfejer/Qwen4-35B-A3B-abliterated
- Hugging Face (GGUF): https://huggingface.co/gfejer/Qwen4-35B-A3B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
