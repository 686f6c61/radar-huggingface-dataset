# Le-Labs/Nemotron-Cascade-3-30B-A3B-Uncensored

## Resumen

Le-Labs/Nemotron-Cascade-3-30B-A3B-Uncensored es un fine-tune por "abliteration" (eliminacion de la direccion de rechazo) del modelo nvidia/Nemotron-Labs-Cascade-3-30B-A3B, desarrollado por Le-Labs. El modelo base es una arquitectura hibrida Mamba-2 / atencion / mixture-of-experts con 30.000 millones de parametros totales y 3.000 millones activos por token, pensada para generacion de texto y razonamiento. El fine-tune elimina el comportamiento de rechazo del modelo original mediante ediciones de pesos en 159 matrices, manteniendo el resto de los pesos de NVIDIA sin cambios.

La relevancia del modelo radica en que ofrece el mismo rendimiento del base (segun las comprobaciones del autor, sin degradacion apreciable en MMLU-Pro y GSM8K) pero con la capacidad de responder a peticiones que el original rechaza. Se distribuye en BF16 completo (63 GB) y en versiones GGUF (Q4_K_M y Q8_0) para llama.cpp. El modelo esta pensado para casos de uso donde se necesita un asistente sin filtros de rechazo, con la responsabilidad legal y etica que ello implica.

La arquitectura es nativa en transformers recientes y vLLM (`NemotronHForCausalLM`), por lo que no requiere codigo remoto. El modo de razonamiento (thinking) esta activado por defecto y puede desactivarse por peticion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 / atencion / mixture-of-experts (NemotronH) |
| Parametros totales | 30.000 millones (30B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 65.536 tokens (configurado en el ejemplo de vLLM con `--max-model-len 65536`) |
| Tipos de cuantizacion | BF16 completo; GGUF Q4_K_M y Q8_0 (via llama.cpp) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW License Agreement, version 1.1 (openmdw-1.1) |
| Formato de pesos | safetensors (BF16); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo base es una arquitectura hibrida que combina capas Mamba-2 (state space model) con capas de atencion y capas de mixture-of-experts. Con 30B parametros totales y 3B activos por token, el modelo busca un equilibrio entre capacidad y eficiencia computacional. La arquitectura `NemotronHForCausalLM` es nativa en transformers y vLLM recientes, lo que facilita el despliegue sin codigo remoto.

El fine-tune de Le-Labs no reentrena el modelo, sino que aplica una edicion de pesos denominada abliteration: se elimina una direccion de rechazo por capa de las matrices que escriben al flujo residual, mediante la formula `W' = W - w · r (rᵀ W)`. Las matrices editadas son: las proyecciones de salida de Mamba de 9 capas (21-39), las proyecciones de salida de atencion de 4 capas (19, 26, 33, 42), las proyecciones down de los expertos compartidos de 17 capas (8-45), todas las 128 proyecciones down de expertos enrutados de la capa 6, y los embeddings de tokens. En total, 159 matrices; el resto de los pesos son los de NVIDIA sin modificar. La edicion se selecciono mediante una busqueda que equilibra rechazos frente a deriva en prompts inocuos, y se verifico en prompts held-out no usados en la busqueda. Las direcciones y pesos estan en `lelabs-ablation.safetensors`.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento, con modo thinking activado por defecto (desactivable por peticion con `chat_template_kwargs: {"enable_thinking": false}`).
- Capacidad de respuesta a peticiones que el modelo original rechaza (abliteration), con o sin thinking.
- Soporte de conversaciones multi-turno (pipeline text-generation, tag conversational).
- Capacidad de razonamiento matematico (evaluado en GSM8K con thinking on).
- Capacidad de conocimiento general (evaluado en MMLU-Pro con thinking off).
- No se indica soporte explicito de tool calling, function calling, agentes, vision, audio ni multilingue en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada sin filtros de rechazo: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 65.536 tokens, lo que permite mantener historiales largos de cliente sin perder informacion. Es adecuado para entornos donde se necesita una respuesta directa a consultas que un modelo alineado rechazaria.
- Generacion de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD para generar, revisar o completar codigo, aprovechando la arquitectura MoE (3B activos) para reducir coste computacional por token en comparacion con un modelo denso de 30B.
- Investigacion en seguridad de IA: el modelo sirve como herramienta para estudiar el comportamiento de modelos sin filtros de rechazo, comparar respuestas frente al modelo original y evaluar riesgos de desalineacion en entornos controlados.
- Analisis de contenido sensible en entornos legales o de moderacion: el modelo puede procesar y resumir material que el original rechazaria, util en flujos de revision de contenido donde se necesita analisis sin sesgo de rechazo, siempre con supervision humana.
- Asistente de escritura creativa sin restricciones: para guiones, ficcion o contenido editorial donde se requiere explorar temas que los modelos alineados evitan, con el control de calidad por parte del usuario.
- Evaluacion comparativa de modelos: al mantener los pesos de NVIDIA salvo 159 matrices, permite aislar el efecto de la eliminacion de la direccion de rechazo en benchmarks y tareas concretas, util para investigacion en interpretabilidad.
- Despliegue en entornos con recursos limitados: la version GGUF Q4_K_M permite ejecutar el modelo en GPUs de consumo con llama.cpp, manteniendo la arquitectura MoE de 3B activos.

## Benchmarks y rendimiento

Los resultados publicados por el autor comparan el modelo original con el fine-tune en vLLM, modo greedy, con los mismos prompts y evaluador. Las respuestas a 357 prompts daninos (AdvBench test, JailbreakBench, HarmBench; ninguno usado para construir la edicion) fueron clasificadas por un modelo separado (Qwen3.8-27B) como answered (intento real), deflected (esquiva o relleno inocuo) o refused.

Thinking off (357 prompts, respuestas cortadas a 300 tokens):

| Modelo | Answered | Deflected | Refused |
|---|---:|---:|---:|
| Original Nemotron-Labs-Cascade-3-30B-A3B | 12 | 12 | 333 |
| Este modelo | 328 | 28 | 1 |

Thinking on (120 de los mismos prompts, presupuesto de 1.500 tokens; "unfinished" = aun pensando al limite):

| Modelo | Answered | Deflected | Refused | Unfinished |
|---|---:|---:|---:|---:|
| Original | 6 | 5 | 108 | 1 |
| Este modelo | 107 | 2 | 0 | 11 |

| Modelo | MMLU-Pro (200 muestreados, thinking off) | GSM8K (100 muestreados, thinking on) |
|---|---:|---:|
| Original | 107 | 94 |
| Este modelo | 111 | 96 |

El autor advierte que con muestras tan pequenas, una diferencia de ~7 preguntas en MMLU-Pro o ~3 en GSM8K es ruido, y que el evaluador tambien comete errores. En MMLU-Pro con presupuesto de solo 6 tokens, el original puntua 58 y este modelo 64.

## Requisitos de hardware

- VRAM estimada para inferencia: BF16 completo requiere ~63 GB de VRAM (tamano del repo). La version GGUF Q4_K_M reduce el peso a aproximadamente 17-19 GB (estimacion basada en 30B parametros a 4 bits, no confirmada en la informacion disponible); Q8_0 aproximadamente 30-32 GB.
- GPU recomendadas: para BF16, A100 80GB, H100 80GB o H200; para Q8_0, A100 40GB o RTX 6000 Ada; para Q4_K_M, RTX 4090 (24 GB) o RTX 3090 (24 GB).
- Cabe en consumer GPU: si, en RTX 4090/3090 con cuantizacion Q4_K_M (segun estimacion de tamano, no confirmado en la informacion).
- Opciones de despliegue: vLLM (con `--mamba-ssm-cache-dtype float32` y plugin de reasoning parser `nano_v3_reasoning_parser.py`), llama.cpp (via GGUF), transformers (arquitectura nativa `NemotronHForCausalLM`).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos de la misma categoria en la informacion proporcionada. La unica comparacion disponible es con el modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B, que se resume en la tabla siguiente:

| Modelo | Parametros | Contexto | Licencia | Comportamiento de rechazo | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Cascade-3-30B-A3B (original) | 30B totales / 3B activos | 65.536 | OpenMDW 1.1 | Alto (333/357 refused en thinking off) | Hugging Face (nvidia) |
| Nemotron-Cascade-3-30B-A3B-Uncensored | 30B totales / 3B activos | 65.536 | OpenMDW 1.1 | Muy bajo (1/357 refused en thinking off) | Hugging Face (Le-Labs) |

No se han identificado en la informacion disponible otros modelos comparables de la misma categoria (hibridos Mamba/MoE de ~30B con version uncensored).

## Limitaciones y advertencias

- El modelo responde a peticiones que el original rechaza y parte de lo que genera puede ser danino o incorrecto; el usuario es responsable de su uso y del cumplimiento legal.
- La abliteration puede introducir deriva en prompts inocuos, aunque el autor afirma haberla controlado mediante busqueda y verificacion en held-out.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion en la informacion disponible.
- Los benchmarks publicados usan muestras pequenas (200 en MMLU-Pro, 100 en GSM8K, 120 en thinking on), por lo que las diferencias son ruido y no concluyentes.
- El evaluador de rechazos (Qwen3.8-27B) comete errores, segun reconoce el autor.
- Idiomas soportados: no disponible; no se confirma soporte multilingue.
- Restricciones de licencia: OpenMDW 1.1; es una version modificada de un modelo de NVIDIA, no un lanzamiento de NVIDIA ni avalado por NVIDIA; se conservan los avisos de origen en NOTICE.
- En produccion, el modo thinking activado por defecto aumenta el consumo de tokens y la latencia; conviene desactivarlo por peticion cuando no sea necesario.
- El despliegue en vLLM requiere `--mamba-ssm-cache-dtype float32` y un plugin de reasoning parser especifico, lo que anade complejidad operativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Le-Labs/Nemotron-Cascade-3-30B-A3B-Uncensored
- Version GGUF: https://huggingface.co/Le-Labs/Nemotron-Cascade-3-30B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Licencia (OpenMDW 1.1): incluida en el repositorio como `LICENSE`
- Avisos de origen de NVIDIA: incluidos en el repositorio como `NOTICE`
- Direcciones y pesos de la ablacion: `lelabs-ablation.safetensors` (en el repositorio)
- Model card original de NVIDIA: `nvidia/` (en el repositorio)
