# mikan-919/galois-01

## Resumen

Galois-01 es un modelo de lenguaje experimental de tipo Mixture-of-Experts (MoE) con arquitectura propietaria denominada "galois_waterfall_mes_moe", desarrollado por el usuario mikan-919 y publicado en Hugging Face bajo licencia Apache 2.0. Su rasgo mas distintivo es que opera a nivel de bytes UTF-8 sin tokenizador ("tokenizer-free", "byte-level"), lo que elimina por completo la necesidad de un vocabulario preentrenado y permite procesar texto japones directamente como secuencias de bytes.

El modelo se publica como una escalera de seis variantes de parametros decrecientes (de 981.182 a 32.828 parametros activos en float32) con el objetivo declarado de medir empiricamente el punto de transicion donde la conversacion en japones se mantiene o colapsa. La variante insignia (981K parametros, 3,8 MiB en FP32) alcanza un BPB de validacion de 1,5244 y una tasa de exito conversacional del 100% con consenso de 8 clones ("Waterfall Swarm"), mientras que la variante de 129.564 parametros se identifica como el minimo viable para conversacion de un turno.

Es relevante ahora como estudio de leyes de escalado extremo en regimen sub-1M, y por su propuesta de arquitectura hibrilida con memorias episodicas ("NoPE MES-KV") y mecanismos de copia de bytes ("ByteCopySpeller") que sustituyen el almacenamiento de conocimiento en matrices densas FFN. No obstante, se trata de un modelo de investigacion con 0 descargas y 0 likes en el momento de la consulta, sin benchmarks estandar publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | galois_waterfall_mes_moe (MoE heterogeneo con estado: NoPE MES-KV x2 + Pure DTPR-H x2, 3-Site Orthogonal Waterfall-Council) |
| Parametros totales | 981.194 (variante insignia, metadatos del Hub); escalera completa: 981.182 / 485.117 / 230.140 / 129.564 / 64.988 / 32.828 activos en float32 |
| Parametros activos | 981.182 en la variante 1m (4 expertos, mezcla heterogenea) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se publican en FP32; la model card menciona tamanos INT8 aproximados para la variante 120k: ~127 KiB) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Hugging Face) y checkpoint nativo CUDA `best_wf_mes_moe.bin` |

## Arquitectura y entrenamiento

Galois-01 emplea una arquitectura MoE heterogenea con estado, combinando dos tipos de expertos: "NoPE MES-KV" (bancos de slots episodicos sin codificacion posicional) y "Pure DTPR-H" (expertos orientados a coser particulas y terminaciones de predicado en japones). Sobre esta base se anade un mecanismo de consenso denominado "Waterfall-Council" con tres sitios ortogonales y un modulo "ByteCopySpeller" que transcribe terminologia de dominio directamente desde los asientos de premisa de tipo K, en lugar de almacenarla en matrices FFN densas. La implementacion es en PyTorch puro (`PreTrainedModel`) con decodificacion "3-Byte Joint Beam" de estado O(1) y soporte de "Waterfall Swarm" con B = 1..32 clones.

El entrenamiento se realizo sobre datos de conversacion en japones con evaluacion bajo benchmarks de fuga cero ("zero-leakage"), midiendo BPB de validacion sobre 256 episodios no vistos. No se especifica el numero total de tokens de entrenamiento ni la composicion del dataset; si se indica el numero de pasos por variante (entre 2,38M y 6,0M pasos segun la escala). No se menciona RLHF ni DPO. La innovacion tecnica principal es la eliminacion total del tokenizador (procesamiento directo de bytes UTF-8 "Byte-RGB") y la verificacion de paridad numerica entre un backend CUDA NVRTC y la implementacion PyTorch de Hugging Face (diferencia de BPB inferior a 0,0001 en todas las escalas).

## Capacidades

- Generacion de texto a nivel de bytes UTF-8 sin tokenizador, con soporte nativo de japones.
- Conversacion multi-turno (hasta 3 turnos evaluados) con retencion de contexto.
- Copia de entidades no vistas desde documentos de contexto ("unseen entity copy").
- Razonamiento de tipo OpenQA sobre documentos proporcionados.
- Deliberacion mediante consenso "Waterfall Swarm" con hasta 32 clones (B = 1..32) sin reentrenamiento.
- Decodificacion por haz conjunto de 3 bytes ("3-Byte Joint Beam") con estado O(1).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion sobre leyes de escalado en regimen sub-1M: el modelo permite reproducir la escalera completa de seis variantes (981K a 32K) para estudiar el punto exacto de transicion donde la conversacion en japones colapsa, con paridad numerica verificada entre backends CUDA y PyTorch.
- Prototipado de tokenizadores libres en japones: al operar sobre bytes UTF-8 sin vocabulario, sirve como banco de pruebas para pipelines que necesitan procesar texto japones arbitrario sin dependencias de tokenizador.
- Experimentos de consenso y auto-verificacion: la generacion con "Waterfall Swarm" (B = 8) permite medir como el consenso entre clones mejora la tasa de exito conversacional (de 5/7 a 7/7 en la variante 1m) sin reentrenar.
- Docencia y divulgacion sobre arquitecturas MoE: la implementacion PyTorch pura con `trust_remote_code=True` y la documentacion de cada componente (NoPE MES-KV, DTPR-H, ByteCopySpeller) la convierten en material didactico de bajo coste computacional.
- Evaluacion de paridad de inferencia: los checkpoints nativos CUDA y los safetensors permiten validar que un backend personalizado (NVRTC) reproduce exactamente las salidas de Hugging Face, util como caso de prueba de pipelines de despliegue.
- Pruebas de copia de entidades en contextos largos: el modulo ByteCopySpeller y los benchmarks de copia de entidades no vistas (hasta 26,6% de acierto en la variante 120k) permiten evaluar tecnicas de transcripcion desde documentos de contexto en modelos diminutos.

## Benchmarks y rendimiento

La model card publica resultados propios sobre seis escalas (no se incluyen benchmarks estandar como MMLU, HumanEval o GSM8K):

| Escala | Parametros activos | Val Real BPB | Ganancia dMute | Copia Suite A (F1) | Suite B (T2 / T3) | OpenQA Suite C | Conversacion (B=1 / B=8) |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1m | 981.182 | 1,5244 | +1,0017 | 4,2% (6,2%) | 56,2% / 37,5% | 66,7% | 5/7 / 7/7 (100%) |
| 480k | 485.117 | 1,7448 | +0,9334 | 20,3% (18,4%) | 31,2% / 16,7% | 64,6% | 4/7 / 6/7 (86%) |
| 240k | 230.140 | 1,8967 | +0,4259 | 21,7% (21,3%) | 62,5% / 52,1% | 64,6% | 5/7 / 3/7 |
| 120k | 129.564 | 2,0966 | +0,4486 | 26,6% (23,1%) | 60,4% / 10,4% | 47,9% | 6/7 (86%) / 5/7 (71%) |
| 60k | 64.988 | 2,2988 | +0,4542 | 3,5% (8,7%) | 33,3% / 22,9% | 41,7% | 2/7 / 2/7 |
| 30k | 32.828 | 2,6955 | +0,6477 | 0,0% (3,9%) | 2,1% / 0,0% | 0,0% | 0/7 / 0/7 |

Paridad verificada entre CUDA NVRTC y PyTorch HF sobre 256 episodios de validacion no vistos:

| Escala | Parametros activos | Tamano FP32 | CUDA Val BPB | HF PyTorch Val BPB | Diferencia |
|---|---:|---:|---:|---:|---:|
| 1m | 981.182 | 3832,7 KiB | 1,5244 | 1,5244 | 0,0000 |
| 480k | 485.117 | 1895,0 KiB | 1,7448 | 1,7449 | 0,0001 |
| 240k | 230.140 | 899,0 KiB | 1,8967 | 1,8967 | 0,0000 |
| 120k | 129.564 | 506,1 KiB | 2,0966 | 2,0966 | 0,0000 |
| 60k | 64.988 | 253,9 KiB | 2,2988 | 2,2987 | 0,0001 |
| 30k | 32.828 | 128,2 KiB | 2,6955 | 2,6955 | 0,0000 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MiB en FP32 para la variante insignia (3,8 MiB de pesos) y menos de 0,5 MiB para la variante 120k (506 KiB). El estado de decodificacion es O(1) segun la model card.
- GPU recomendadas: cualquier GPU consumer o incluso CPU es suficiente; no se requiere A100 ni H100. La model card menciona un backend CUDA NVRTC propio, pero no especifica modelos de GPU concretos.
- Cabe holgadamente en cualquier GPU consumer (RTX 3050, RTX 4090, etc.) y en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (implementacion PyTorch pura incluida en el repo). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de modelos comparables publicados en la misma categoria (tokenizer-free byte-level sub-1M con MoE y memorias episodicas) en la informacion proporcionada. Como referencia de escala, los modelos de lenguaje japones open source habituales (por ejemplo, familias de cientos de millones a miles de millones de parametros) operan con tokenizador y ordenes de magnitud mas de parametros, por lo que la comparacion directa no es significativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Galois-01 (1m) | 981.194 | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de investigacion con 0 descargas y 0 likes en el Hub; no hay evidencia de uso en produccion ni validacion externa independiente.
- Solo soporta japones; no se documenta multilingue.
- Las tasas de acierto son bajas en terminos absolutos: copia de entidades no vistas del 26,6% en el mejor caso (variante 120k) y 4,2% en la insignia; OpenQA maximo del 66,7%.
- Las escalas inferiores a 129.564 parametros colapsan: la variante 60k muestra tartamudeo silabico y la 30k produce "sopa de particulas" con 0/7 de exito conversacional.
- La variante 120k, identificada como minimo viable para un turno, cae al 10,4% de retencion en el turno 3.
- No se especifican datos de entrenamiento (tokens, composicion del dataset) ni proceso de alineacion (RLHF/DPO), lo que dificulta evaluar sesgos.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor del modelo; riesgo de seguridad en entornos no controlados.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks estandar y de garantias de calidad desaconseja su uso en produccion.
- No se documenta longitud de contexto, latencia ni throughput.

## Enlaces

- Hugging Face: https://huggingface.co/mikan-919/galois-01
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
