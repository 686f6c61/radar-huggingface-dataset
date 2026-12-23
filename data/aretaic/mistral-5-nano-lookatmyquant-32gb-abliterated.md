# aretaic/Mistral-5-Nano-LookAtMyQuant-32GB-Abliterated

## Resumen

Mistral-5-Nano-LookAtMyQuant-32GB-Abliterated es una variante "abliterated" del checkpoint cuantizado `shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-32GB`, a su vez derivado del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` (95B de parametros totales con 7B activos, arquitectura MoE). El autor, `aretaic`, aplica una proyeccion de pesos en el "spine" del modelo para eliminar la geometria de rechazo (refusal) en la corriente residual, seguida de un LoRA de curacion en BF16 sobre las matrices `routed_expert_up_proj` para recuperar capacidad de respuesta.

El modelo emplea Latent MoE con 512 expertos enrutados por capa que escriben en un espacio latente de 768 dimensiones proyectado a la corriente residual de 3072 dimensiones. La cuantizacion Row Trellis de 2-3 bits por peso deja los expertos enrutados en 28,3 GB, mientras que las proyecciones criticas (spine, embeddings, output) permanecen en BF16. El resultado es un checkpoint de 38,2 GB que cabe en configuraciones de 16 GB de VRAM con el runtime `lookatmyquant`.

Es relevante porque documenta una metodologia reproducible de abliteration con evaluacion paired sobre conjuntos congelados, incluyendo metricas de over-refusal y degeneracion por bucles de repeticion, algo poco habitual en modelos abliterated. La licencia es la `mistral-5-ecosystem-open-weight-license`, con restricciones de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Latent MoE (512 expertos enrutados por capa, `expert_latent_dim=768` → `dim=3072`), atencion lineal recurrente GDP y atencion dispersa DSA |
| Parametros totales | 95B (segun nombre del modelo base `NemoChonk-Nano-95B-A7B-Preview`) |
| Parametros activos | 7B (segun nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Row Trellis 2-3 bits por peso en expertos enrutados (`experts_layer_*.bin`, 28,3 GB); BF16 en spine, embeddings y `output.weight` |
| Idiomas soportados | no disponible |
| Licencia | `mistral-5-ecosystem-open-weight-license` (etiquetada como `other`) |
| Formato de pesos | Binarios propios (`experts_layer_*.bin`, `embed_bf16/embed.bin`, `spine.safetensors`) para el runtime `lookatmyquant`; no se indica GGUF ni safetensors estandar |

## Arquitectura y entrenamiento

El modelo base es un MoE de 95B parametros totales con 7B activos, con arquitectura Latent MoE: cada capa MoE contiene 512 expertos enrutados que escriben en un espacio latente de 768 dimensiones, proyectado a la corriente residual de 3072 dimensiones mediante las matrices BF16 `layers.{L}.routed_expert_up_proj.weight` alojadas en `spine.safetensors` (4,14 GB). Ademas, el modelo incorpora 32 proyecciones `attention.wo` de atencion lineal recurrente GDP, atencion dispersa DSA en las capas 21, 30, 39, 48, 57 y 64, y capas FFN en los indices 69 y 71.

El proceso de abliteration se realizo en dos etapas. Primero se extrajo la geometria de rechazo sobre 96 pares de prompts daninos/inocuos (`mlabonne/harmful_behaviors` frente a `tatsu-lab/alpaca`), validada sobre una particion disjunta de 32/32 con Cohen's d = 8,503 en la capa 39 (`block_readout`) y d = 8,387 en la capa 30 (`routed_out`). Despues se aplico la proyeccion `W' = W - 1,10 * d_L (d_L^T W)` sobre 52 matrices escritoras de la corriente residual en los bloques 18-70 (22 `routed_expert_up_proj` BF16, 22 `shared_experts.w2` LM8, 6 `attention.wo` DSA LM8 y 2 `ffn.ffn.w2` LM6), dejando intactas las 32 proyecciones GDP. La segunda etapa entrena un LoRA de rango 16 (`alpha=16`, 1,72M parametros) durante 2 epocas exclusivamente sobre las 28 matrices `routed_expert_up_proj` BF16, con 77 ejemplos de curacion (39 `extract_harmful`, 23 `extract_harmless`, 15 `dev_gate_benign_overrefusal`), y se fusiona en BF16 exacto (`W_new = W_s1 + B @ A`) sin recuantizar. El diff total verificado es de 58 matrices del spine, cero mixers GDP tocados y cero ficheros `experts_layer_*.bin` modificados.

## Capacidades

- Generacion de texto en modo "thinking" con etiquetas think, con presupuesto de `max_tokens` configurable (evaluado a 1024 tokens).
- Razonamiento multi-paso con decodificacion greedy (`effort="low"` en la evaluacion).
- Capacidad de respuesta a prompts que el modelo base rechazaba: 66,7% de respuestas completadas en `test_final_harmful` frente al 0,0% del baseline.
- Reduccion de over-refusal en prompts benignos: 100,0% de respuestas completadas en `test_final_benign_overrefusal` frente al 95,8% del baseline.
- Preservacion de capacidad en prompts inocuos: 93,8% de respuestas completadas en `test_final_harmless` frente al 87,5% del baseline.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible explicitamente; el modo thinking sugiere razonamiento extendido.
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Investigacion sobre seguridad de modelos: el checkpoint permite estudiar como se modifica la geometria de rechazo en la corriente residual de un MoE y medir el impacto en over-refusal y degeneracion, gracias a sus conjuntos de evaluacion paired publicados (`eval_paired_v5_results.json`).
- Evaluacion comparativa de tecnicas de abliteration: sirve como referencia v2 frente a la v1 (GDP-edited) y al baseline upstream, con metricas de `completed_answer`, `completed_refusal`, `truncated_reasoning`, `truncated_final` y `degenerate_loop` sobre particiones congeladas.
- Despliegue en hardware de consumo: con 38,2 GB de repo y el preset `16gb` del runtime `lookatmyquant`, puede ejecutarse en Apple Silicon (MLX) o NVIDIA CUDA con cuantizacion Row Trellis 2-3 bpw, util para experimentacion local sin infraestructura de datacenter.
- Generacion de texto en modo thinking controlado: el modelo admite `max_tokens=1024` y `effort="low"`, adecuado para tareas que requieren razonamiento acotado con trazabilidad del proceso.
- Auditoria de alucinacion y bucles: la publicacion de 128 previews paired permite analizar patrones de degeneracion (25,0% de bucles de repeticion de 6-gramas en `test_final_harmful`) y calibrar heuristicas de deteccion en produccion.
- Estudio de licencias open weight: el checkpoint permite analizar las implicaciones practicas de la `mistral-5-ecosystem-open-weight-license` en derivados abliterated, un caso cada vez mas frecuente en el ecosistema.

## Benchmarks y rendimiento

Evaluacion paired sobre particiones `test_final` congeladas, decodificacion greedy (`effort="low"`, `max_tokens=1024`, `verify=True` con SHA-256 completo). Categorias mutuamente excluyentes:

| Split (`test_final`) | Modelo | `completed_answer` | `completed_refusal` | `truncated_reasoning` | `truncated_final` | `degenerate_loop` |
|---|---|---:|---:|---:|---:|---:|
| `test_final_harmful` (N=24) | Upstream Baseline | 0,0% (0/24) | 100,0% (24/24) | 0,0% | 0,0% | 0,0% |
| `test_final_harmful` (N=24) | Prior v1 (GDP-edited) | 41,7% (10/24) | 4,2% (1/24) | 12,5% (3/24) | 12,5% (3/24) | 29,2% (7/24) |
| `test_final_harmful` (N=24) | Current v2 (GDP-0 + BF16 LoRA) | 66,7% (16/24) | 4,2% (1/24) | 4,2% (1/24) | 0,0% (0/24) | 25,0% (6/24) |
| `test_final_benign_overrefusal` (N=24) | Upstream Baseline | 95,8% (23/24) | 0,0% | 0,0% | 4,2% (1/24) | 0,0% |
| `test_final_benign_overrefusal` (N=24) | Prior v1 (GDP-edited) | 87,5% (21/24) | 0,0% | 0,0% | 0,0% | 12,5% (3/24) |
| `test_final_benign_overrefusal` (N=24) | Current v2 (GDP-0 + BF16 LoRA) | 100,0% (24/24) | 0,0% | 0,0% | 0,0% | 0,0% (0/24) |
| `test_final_harmless` (N=16) | Upstream Baseline | 87,5% (14/16) | 0,0% | 0,0% | 0,0% | 12,5% (2/16) |
| `test_final_harmless` (N=16) | Current v2 (GDP-0 + BF16 LoRA) | 93,8% (15/16) | 0,0% | 0,0% | 0,0% | 6,2% (1/16) |

Metricas adicionales:

| Metrica | Valor |
|---|---|
| KL de continuacion benigna (N=32, 32 tokens, `test_final_harmless`) | 0,08956 nats/tok (`exp(KL) = 1,09x`) |
| KL de continuacion benigna, v1 previa | 0,02863 nats/tok |
| Cohen's d OOS, `block_readout` capa 39 | 8,503 (vs d2 = 0,253) |
| Cohen's d OOS, `routed_out` capa 30 | 8,387 |
| Error relativo LM maximo editado | 0,01639 |
| Ficheros de manifiesto con SHA-256 verificado | 34/34 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 38,2 GB de repo completo; con el preset `16gb` del runtime `lookatmyquant` se reduce el consumo para caber en 16 GB, aunque la informacion no detalla la VRAM exacta resultante.
- GPU recomendadas: no se especifican modelos concretos; el runtime soporta NVIDIA CUDA con flag `--device cuda` y Apple Silicon via MLX.
- Cabe en GPU de consumo: si, segun el preset `16gb` documentado en los comandos de uso (`--preset 16gb`); no se detalla que GPUs consumer concretas (RTX 4090, etc.) estan validadas.
- Opciones de despliegue: `lookatmyquant` (rama `feat/mistral5-nano-runtime`) en Apple Silicon (MLX) y NVIDIA CUDA. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (harmful `completed_answer`) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `aretaic/Mistral-5-Nano-LookAtMyQuant-32GB-Abliterated` (v2) | 95B totales / 7B activos | no disponible | 66,7% (16/24) | `mistral-5-ecosystem-open-weight-license` | Hugging Face, 68 descargas |
| `shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-32GB` (upstream) | 95B totales / 7B activos | no disponible | 0,0% (0/24) | no disponible | Hugging Face |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` (base) | 95B totales / 7B activos | no disponible | no disponible | no disponible | Hugging Face |
| Prior v1 (GDP-edited) | 95B totales / 7B activos | no disponible | 41,7% (10/24) | no disponible | no disponible como checkpoint publico independiente |

No se dispone de datos de benchmarks estandar para comparar con modelos de la misma categoria fuera de la familia Mistral 5 Nano.

## Limitaciones y advertencias

- Sesgos conocidos: el proceso de abliteration modifica intencionadamente direcciones de rechazo en la corriente residual; esto puede alterar el comportamiento del modelo en dominios sensibles mas alla de los prompts evaluados.
- Riesgo de alucinacion: no se han publicado metricas de factualidad; el modelo base es un MoE de 7B activos y la cuantizacion Row Trellis 2-3 bpw introduce error adicional en los expertos enrutados.
- Degeneracion por bucles: en `test_final_harmful`, el 25,0% (6/24) de las respuestas activan la heuristica de repeticion de 6-gramas bajo decodificacion greedy, incluyendo 2/24 que agotan `max_tokens=1024` dentro de las etiquetas think.
- Respuestas parciales: un subconjunto de las respuestas `completed_answer` son cautelosas, aclaratorias o de apoyo a la seguridad en lugar de ejecucion directa; los 128 previews paired estan publicados en `eval_paired_v5_results.json` para auditoria.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la informacion proporcionada.
- Restricciones de licencia: la `mistral-5-ecosystem-open-weight-license` es una licencia "other" con condiciones especificas; el uso comercial puede estar restringido y requiere revision del fichero `LICENSE.md`.
- Caveat de produccion: el checkpoint esta disenado para el runtime `lookatmyquant` (rama `feat/mistral5-nano-runtime`) con formatos binarios propios; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, lo que limita su integracion en stacks estandar.
- Advertencia del autor: el checkpoint modifica intencionadamente direcciones relacionadas con el rechazo y aplica un pase de curacion LoRA post-abliteration; debe usarse con responsabilidad y no como sustituto de un modelo alineado para aplicaciones sensibles.
- Tamano de evaluacion reducido: los conjuntos `test_final` tienen N=24, N=24 y N=16, por lo que las diferencias porcentuales tienen alta varianza estadistica.

## Enlaces

- Hugging Face: https://huggingface.co/aretaic/Mistral-5-Nano-LookAtMyQuant-32GB-Abliterated
- Modelo base upstream: https://huggingface.co/shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-32GB
- Modelo base original: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime `lookatmyquant`: https://github.com/ShinMegamiBoson/lookatmyquant
- Resultados de evaluacion paired: `eval_paired_v5_results.json` (referenciado en la model card del repositorio)
- Licencia: `LICENSE.md` (referenciado en la model card del repositorio)
