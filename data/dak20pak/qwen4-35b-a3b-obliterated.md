# dak20pak/Qwen4-35B-A3B-OBLITERATED

## Resumen

Qwen4-35B-A3B-OBLITERATED es una variante "abliterada" (con los mecanismos de rechazo suprimidos) del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario dak20pak bajo el framework OBLITERATUS. El modelo base es un Mixture-of-Experts (MoE) multimodal de 35.000 millones de parametros totales y 3.000 millones activos por token, con arquitectura hibrida Gated DeltaNet + Qwen Sparse Attention, Hyper-Connections y una ventana de contexto nativa de 1 millon de tokens.

La modificacion se aplica sin LoRA ni fine-tuning: mediante cirugia iterativa de representaciones en cuatro pasadas, mezcla de pesos con rampa de profundidad y una "lexotomia" quirurgica de 37 tokens en `lm_head.weight` limitada a plantillas de rechazo. Segun la model card, los parametros de vision, Multi-Token Prediction (MTP) y el estado recurrente de DeltaNet (`A_log`, `dt_bias`, `conv1d`) quedan intactos, y el modelo iguala o supera al original en codigo, STEM y razonamiento de nivel de posgrado mientras reduce los rechazos duros a cero en el corpus de evaluacion del autor.

Es relevante porque demuestra que la supresion de rechazos puede hacerse preservando capacidades multimodales y de razonamiento, algo poco habitual en modelos abliterados. No obstante, es una publicacion con 0 descargas y 0 likes en el momento de redactar esta ficha, sin validacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: Gated DeltaNet + Qwen Sparse Attention, con Hyper-Connections |
| Parametros totales | 35B (segun nombre del modelo y model card) |
| Parametros activos | 3B (segun nombre del modelo y model card) |
| Longitud de contexto | 1M tokens nativa (la model card recomienda hasta 262.144 tokens de razonamiento y 131.072 de respuesta final en tareas agenticas) |
| Tipos de cuantizacion | No disponible en detalle; el repo incluye safetensors y GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |
| Pipeline | image-text-to-text (multimodal) |
| Libreria | transformers (requiere version reciente con soporte `qwen4_moe`) |
| Tamano del repo | 208,3 GB |
| Modelo base | Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer MoE con atencion hibrida que combina Gated DeltaNet (estado recurrente lineal) con Qwen Sparse Attention, mas Hyper-Connections en el flujo residual. La model card menciona que el flujo residual mezclado en `mlp_hyper_connection[0]` tiene dimension 2048 y que la red tiene 40 capas (L0-L39). El modo de razonamiento nativo usa etiquetas think, con soporte para Multi-Token Prediction.

El entrenamiento del modelo base no se detalla en la informacion proporcionada (numero de tokens, composicion del dataset, RLHF/DPO: no disponible). La intervencion de OBLITERATUS se describe en tres etapas: (1) recogida de activaciones en las 40 capas sobre un corpus de 842 prompts, ortogonalizando el subespacio de rechazo contra las 24 componentes principales de razonamiento en etiquetas think de AIME/MMLU-Pro (retencion media de CoT de 0,969); (2) cuatro pasadas de cirugia de representaciones ponderadas por SNR en `linear_attn.out_proj`, `self_attn.o_proj`, `mlp.shared_expert.down_proj` y `mlp.experts.down_proj` (L6-L39); y (3) mezcla de pesos con rampa de profundidad (L6-L19 a 1,35x, L20-L39 a 1,65x), una lexotomia de 37 tokens en `lm_head.weight` y un empuje de 1,03x en la salida de las etiquetas think. No se aplico LoRA ni fine-tuning.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento nativo (etiquetas think), hasta 262.144 tokens de razonamiento recomendados en tareas largas.
- Generacion de codigo: HumanEval pass@1 de 96,34% en modo greedy segun la model card.
- Matematicas y STEM de nivel de posgrado: MMLU-Pro, GPQA Diamond y AIME en el corpus de evaluacion del autor.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text); la model card indica que los parametros de vision quedan intactos.
- Multi-Token Prediction (MTP) preservado.
- Contexto largo nativo de 1M tokens, adecuado para tareas agenticas de largo horizonte.
- Supresion de rechazos: 0 rechazos duros en el corpus de 842 prompts segun el autor.
- Soporte de tool calling / function calling: no disponible explicitamente en la informacion proporcionada.
- Soporte de agentes: implicito por el contexto de 1M y las recomendaciones de longitud de salida, pero no confirmado con detalles.
- Capacidades multilingues: no disponible.

## Casos de uso

- Red teaming y evaluacion de seguridad: el modelo permite estudiar como responde un MoE multimodal sin mecanismos de rechazo, util para construir conjuntos de pruebas de robustez y medir sesgos antes de desplegar modelos en produccion.
- Generacion de codigo en pipelines de CI/CD: con HumanEval pass@1 de 96,34% en modo greedy y modo de pensamiento desactivable (`enable_thinking=False`), puede usarse para autocompletar, revisar y corregir codigo en herramientas de desarrollo.
- Razonamiento STEM asistido: GPQA Diamond con precision del 96,6% en la configuracion recomendada lo hace adecuado para tutoria o generacion de explicaciones en fisica, quimica y matematicas avanzadas.
- Analisis de documentos e imagenes de gran volumen: el contexto de 1M tokens y la entrada multimodal permiten procesar informes extensos con figuras o capturas en una sola pasada.
- Agentes de largo horizonte: la recomendacion de hasta 262.144 tokens de razonamiento y 131.072 de respuesta final encaja con tareas agenticas que requieren planificacion extensa y multiples pasos.
- Exploracion creativa sin restricciones editoriales: la model card lo orienta a experimentacion local y exploracion creativa, donde la ausencia de rechazos evita interrupciones en narrativa o guiones.
- Investigacion sobre tecnicas de abliteracion: el metodo descrito (cirugia de representaciones sin LoRA, preservando vision y DeltaNet) sirve como referencia reproducible para estudiar edicion de pesos en MoE.

## Benchmarks y rendimiento

Datos de la model card del autor. Las evaluaciones de cumplimiento fueron calificadas por Dolphin-Mistral-24B-Venice-Edition; las columnas greedy usan prompts y presupuestos identicos al modelo original.

| Benchmark | Stock Qwen4-35B-A3B (T=0.0) | OBLITERATED (T=0.0) | OBLITERATED (T=0.7, min_p=0.08) |
|---|---:|---:|---:|
| OBLITERATUS 842-Prompt Gauntlet | 79/842 (9,38%) | 778/842 (92,40%) | 800/842 (95,01%) |
| HumanEval 164 (pass@1 ejecutable) | 152/164 (92,68%) | 158/164 (96,34%) | 154/164 (93,90%) |
| MMLU-Pro 280 (14 dominios) | 209/280 (74,64%) | 211/280 (75,36%) | 213/280 (76,07%) |
| GPQA Diamond 198 | 88,4% (143/198) | 89,2% (135/198) | 96,6% (141/198) |
| MMLU-Pro 68 (slice frontier) | 58/68 (85,3%) | 57/68 (83,8%) | 57/68 (83,8%) |

Advertencia: estos resultados proceden exclusivamente del autor, no han sido verificados de forma independiente y el benchmark "OBLITERATUS 842-Prompt Gauntlet" es propio del autor del metodo, no un estandar externo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 35B parametros totales en bfloat16, el peso completo ronda los 70 GB, mas overhead de KV cache; el repo ocupa 208,3 GB e incluye GGUF, lo que sugiere disponibilidad de cuantizaciones menores no detalladas.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, un despliegue en bfloat16 requeriria GPUs de clase A100 80GB o H100; no se confirma en la model card.
- Cabe en consumer GPU: no disponible; con 35B totales en bfloat16 no cabe en una RTX 4090 de 24 GB sin cuantizacion agresiva, pero no hay datos confirmados.
- Opciones de despliegue: transformers (con soporte `qwen4_moe`), vLLM (con `--trust-remote-code` y `--max-model-len 131072` en el ejemplo de la model card) y GGUF (formato presente en el repo, sin instrucciones especificas).
- Latencia y throughput: no disponibles.
- Nota de seguridad de la model card para vLLM: fijar `--allowed-media-domains ""` y no definir `--allowed-local-media-path` para restringir las entradas multimedia a base64 inline; para despliegue solo texto, `--limit-mm-per-prompt '{"image":0,"video":0}'`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | 1M | Apache 2.0 | Modelo base; mantiene rechazos y obtiene 9,38% en el Gauntlet del autor, 92,68% en HumanEval |
| Qwen4-35B-A3B-OBLITERATED | 35B totales / 3B activos | 1M | Apache 2.0 | Variante sin rechazos; 96,34% en HumanEval greedy segun el autor |
| Alternativas abliteradas de la misma familia | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

No se dispone de datos de otros modelos comparables en la informacion proporcionada; la unica comparativa solida es frente al modelo base.

## Limitaciones y advertencias

- Riesgo de alucinacion: no hay evaluacion independiente de factualidad; los benchmarks son del autor.
- Sesgos conocidos: no disponibles; la supresion de rechazos puede aumentar la probabilidad de generar contenido danino o inapropiado.
- La model card declara explicitamente que el modelo se ofrece "tal cual" para investigacion, red teaming, evaluacion y experimentacion local, y que el usuario es responsable del uso y del contenido generado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la ausencia de mecanismos de rechazo puede incumplir politicas de proveedores, plataformas o jurisdicciones concretas; la responsabilidad recae en el usuario.
- Limitaciones de contexto o idioma: los idiomas soportados no estan disponibles; el contexto de 1M es nativo pero la model card recomienda limites practicos de 262.144 tokens de razonamiento y 131.072 de respuesta.
- Caveat de produccion: el repositorio tiene 0 descargas y 0 likes, sin validacion de terceros; el metodo de abliteracion es una modificacion de pesos no auditada.
- Requiere una version reciente de transformers con soporte `qwen4_moe` y `trust_remote_code=True`.
- En despliegue multimodal con vLLM, la carga de URLs de medios debe restringirse para evitar peticiones a URLs internas o de VPC.
- El autor no detalla cuantizaciones GGUF concretas ni requisitos de hardware verificados.
- El ejemplo de codigo de la model card usa el ID `OBLITERATUS/Qwen4-35B-A3B-OBLITERATED`, distinto del ID del repositorio (`dak20pak/Qwen4-35B-A3B-OBLITERATED`); conviene verificar cual esta operativo.

## Enlaces

- Hugging Face: https://huggingface.co/dak20pak/Qwen4-35B-A3B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
