# Beling86/Hy4-Flash-3.03BPW

## Resumen

Hy4-Flash-3.03BPW es una cuantización mixta de precisión del modelo tencent/Hy4-flash realizada por el usuario Beling86 mediante AutoRound 0.16.1 (algoritmo SignRound) en formato `auto_round:auto_gptq`. El modelo original es un transformer de tipo Mixture-of-Experts (MoE) con arquitectura híbrida de atención (capas DSA globales y SWA locales) y módulos Engram (PLE) de gran tamaño, orientado a generación de texto y despliegue en vLLM.

La ficha destaca por su estrategia de cuantización granular por capas y componentes: los expertos enrutados se cuantizan a 2 y 3 bits según su sensibilidad, las capas de atención a 4 y 8 bits, y las tablas Engram se mantienen en FP8 E4M3 con escalas FP32. El resultado es un backbone de 54,9 GiB con 3,03 bits por peso de media sobre 155,6 B parámetros, más ~59,0 GiB adicionales de tablas Engram (63,4 B parámetros) que se descargan desde SSD/host. El modelo base fue publicado por Tencent y esta versión se distribuye sin codificador visual (`vit.*`) ni drafter MTP (`model.dfly_layers.*`), por lo que es estrictamente texto.

Su relevancia radica en hacer viable en hardware de consumo o servidores modestos un modelo MoE de gran escala con contexto y capacidades Engram, a cambio de una degradación medible y documentada frente al BF16 original (KL media de 0,549 en evaluación teacher-forced).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (12 capas DSA globales + 30 capas SWA locales con ventana 512) y módulos Engram (PLE) |
| Parametros totales | 155,6 B (backbone no-Engram) + 63,4 B (tablas Engram) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W2A16, W3A16, W4A16, W8A16 (grupos 64 y 128, simétricos), FP8 E4M3 con escala FP32 para Engram, BF16/FP32 para embeddings, lm_head, gates y normas; media de 3,03 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato de cuantización `auto_round:auto_gptq`) |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4-flash emplea una arquitectura MoE con 42 capas (L00–L41) en la que se distinguen dos tipos de atención: 12 capas DSA globales (con proyecciones `compressed_indexer.(query|token_key)_projection` cuantizadas a W8A16) y 30 capas SWA con ventana local de 512 tokens (cuantizadas a W4A16). Los expertos enrutados se reparten en cuatro grupos de sensibilidad: núcleo caliente (6 capas, W3A16 grupo 64), núcleo protegido (21 capas, W3A16 grupo 128), baja sensibilidad (6 capas, W2A16 grupo 64) y sensibilidad mínima (8 capas, W2A16 grupo 128). El MLP denso de L00, los expertos compartidos (`mlp.shared_experts`) y los cuellos de botella `mlp.routed_expert_(down|up)_proj` se mantienen en W8A16.

Los módulos Engram (PLE) en las capas L01, L11, L21 y L31 contienen 63,4 B parámetros en tablas `multi_head_embedding` almacenadas en FP8 E4M3 con escalas FP32 (~59,0 GiB) y se cargan por streaming desde SSD/host. Se conservan en BF16/FP32 `embed_tokens`, `lm_head`, `mlp.gate`, `engram_layer.(key_projs|value_proj)`, `hc_*`, normas y el indexer pequeño. El proceso de cuantización emplea AutoRound 0.16.1 (SignRound) y se distribuye en formato `auto_round:auto_gptq` compatible con vLLM. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que la model card de esta versión no los detalla.

## Capacidades

- Generación de texto en modo conversacional (el tag `conversational` está presente).
- Razonamiento y matemáticas, con degradación medida frente a BF16 (PPL 12,78 → 15,28 en dominio math).
- Generación de código, con la mejor fidelidad relativa de la cuantización (Top-1 agreement 89,6%, PPL 6,72 → 7,85).
- Capacidades Engram (PLE) por capas, con tablas de embedding externas cargadas desde SSD/host.
- Compatibilidad con vLLM y endpoints compatibles (`endpoints_compatible`).
- Sin capacidades de visión: el codificador visual (`vit.*`) ha sido eliminado.
- Sin drafter MTP (`model.dfly_layers.*` eliminado), por lo que no incluye decodificación especulativa integrada.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Servicio de chat conversacional en producción: el modelo puede gestionar conversaciones multi-turno con un backend vLLM, aprovechando que la cuantización mantiene PPL razonable en dominio chat (44,28 → 51,72) y que el formato `auto_gptq` es compatible con endpoints estándar.
- Generación de código asistida: es el dominio con mejor fidelidad de la cuantización (Top-1 agreement 89,6%, KL mediana 0,0003), adecuado para autocompletado, revisión y generación de fragmentos en pipelines de desarrollo.
- Razonamiento matemático y resolución de problemas: con PPL 12,78 → 15,28, puede emplearse en tareas de cálculo simbólico o paso a paso donde el presupuesto de VRAM sea limitado.
- Investigación sobre cuantización mixta: la model card documenta el layout de precisión por capa y las métricas de fidelidad, lo que la convierte en referencia para estudiar el impacto de W2/W3 en expertos MoE.
- Despliegue en servidores con VRAM limitada: el backbone de 54,9 GiB más las tablas Engram offloaded a SSD permiten servir un MoE de 155,6 B parámetros en GPUs de 80 GB o configuraciones multi-GPU modestas.
- Evaluación comparativa de fidelidad: útil para medir el coste real de cuantizar a 3,03 bits/peso frente al BF16 original en dominios concretos (chat, código, matemáticas, prosa).
- Prototipado de aplicaciones con endpoints compatibles: al estar etiquetado como `endpoints_compatible`, puede integrarse en infraestructuras que consuman APIs estilo OpenAI.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad frente al BF16 original (KL teacher-forced sobre ventanas held-out de 24 × 1024, con Engram activo en profesor y candidato):

| Dominio | Posiciones | KL media | KL mediana | KL P99 | Top-1 agreement | PPL bf16 → quant |
|---|---:|---:|---:|---:|---:|---:|
| all | 24552 | 0,549 | 0,048 | 7,78 | 80,0% | 22,09 → 26,54 |
| chat | 10230 | 0,721 | 0,117 | 10,23 | 74,9% | 44,28 → 51,72 |
| code | 5115 | 0,313 | 0,0003 | 5,60 | 89,6% | 6,72 → 7,85 |
| math | 5115 | 0,347 | 0,016 | 5,39 | 86,2% | 12,78 → 15,28 |
| prose | 4092 | 0,668 | 0,184 | 6,91 | 73,2% | 34,03 → 45,76 |

P99.9 KL: 15,27. Máximo KL: 28,65. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: backbone no-Engram de 54,9 GiB en pesos; las tablas Engram (~59,0 GiB) requieren offload a SSD/host con streaming, por lo que el pico de VRAM depende de la política de caché de vLLM.
- GPU recomendadas: configuraciones de 80 GB (A100 80GB, H100 80GB) para el backbone; multi-GPU para mayor margen de KV cache y caché Engram.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en GPUs de 48 GB sin offload agresivo; el tamaño del repo (124,0 GB) y el backbone de 54,9 GiB lo descartan para consumer.
- Opciones de despliegue: vLLM (formato `auto_round:auto_gptq`), endpoints compatibles; llama.cpp, Ollama y TGI no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-Flash-3.03BPW (esta ficha) | 155,6 B backbone + 63,4 B Engram | no disponible | W2/W3/W4/W8 + FP8 Engram, 3,03 bits/peso | no disponible | Hugging Face (Beling86) |
| tencent/Hy4-flash (base) | 155,6 B backbone + 63,4 B Engram | no disponible | BF16 | no disponible | Hugging Face (Tencent) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables en la documentación proporcionada; la comparación natural es con el modelo base tencent/Hy4-flash en BF16, del que esta versión reduce el tamaño a ~3,03 bits/peso a costa de un aumento de PPL de 22,09 a 26,54 en el conjunto global.

## Limitaciones y advertencias

- Degradación de calidad medible: PPL global de 22,09 a 26,54; en chat la PPL sube de 44,28 a 51,72 y la Top-1 agreement cae al 74,9%, con P99 KL de 10,23.
- Riesgo de alucinación incrementado por la cuantización agresiva (W2A16 en 14 capas de expertos), especialmente en prosa y chat.
- Sin codificador visual: no admite entradas de imagen.
- Sin drafter MTP: no hay decodificación especulativa integrada.
- Las tablas Engram (~59,0 GiB) requieren offload a SSD/host, lo que introduce latencia dependiente del ancho de banda de almacenamiento.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar la licencia del modelo base tencent/Hy4-flash.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingüe.
- Longitud de contexto no disponible: no se puede planificar el dimensionado de KV cache sin consultar la model card del modelo base.
- Repo de 124,0 GB: requiere almacenamiento considerable y descarga lenta.
- Recuento de parámetros no verificado por la plataforma; no inferir tamaño de pesos ni VRAM a partir de él.
- Solo 262 descargas y 0 likes: comunidad reducida, sin validación externa extensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Beling86/Hy4-Flash-3.03BPW
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
