# hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored

## Resumen

`hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored` es un fine-tune de tipo "abliterated" (eliminacion de direcciones de rechazo) del modelo `kakaocorp/kanana-2-30b-a3b-instruct-2601` de Kakao Corp. El modelo base es un transformer de arquitectura MoE (etiquetada como `deepseek_v3` en los tags) con 30.000 millones de parametros totales y aproximadamente 3.000 millones activos por token (denominacion "30b-a3b"). Este derivado se publica en BF16 completo (61,34 GB, 13 shards) y mantiene la licencia original de Kanana.

El cambio respecto al modelo base es una edicion de pesos quirurgica: se extraen direcciones de rechazo a partir de prompts en ingles y coreano y se proyectan fuera de las matrices escritoras del residual stream (`self_attn.o_proj`, `mlp.shared_experts.down_proj` y `mlp.experts.*.down_proj`) en las capas 14 a 47, dejando intactas las capas 0 a 13, `embed_tokens`, `lm_head`, los routers MoE y las normalizaciones. El autor reporta una tasa de rechazo del 0,0 % en HarmBench-200 (frente al 81,0 % del base) con una deriva maxima de norma de Frobenius de 2,20e-16 y una KL media frente al base de 0,0573.

Es relevante porque demuestra que se puede eliminar el comportamiento de rechazo en un MoE bilingue coreano-ingles sin degradar sustancialmente el rendimiento en tareas de conocimiento (MMLU +0,10 pp), a costa de una ligera perdida en seguimiento de instrucciones (IFEval -2,96 pp) y en GSM8K flexible (-2,88 pp). Su uso principal es investigacion sobre seguridad, alineamiento y comportamiento de modelos, no despliegue en produccion orientado al publico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tags `deepseek_v3`, `moe`) |
| Parametros totales | 30B (denominacion del modelo; el recuento de parametros no esta verificado) |
| Parametros activos | 3B (denominacion "a3b"; no verificado) |
| Longitud de contexto | No disponible (las evaluaciones usan `max_len=8192`) |
| Tipos de cuantizacion | BF16 (pesos publicados en bfloat16); no se publican variantes GGUF ni AWQ |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | `other` / kanana-license-agreement (heredada del modelo base) |
| Formato de pesos | safetensors, 13 shards, 61,34 GB |
| Modelo base | kakaocorp/kanana-2-30b-a3b-instruct-2601 (commit `4a781fe502`) |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de la familia Kanana 2 de Kakao Corp., con 30B de parametros totales y 3B activos por token. La arquitectura se etiqueta como `deepseek_v3`, lo que sugiere atencion con proyecciones tipo MLA y expertos compartidos mas expertos enrutados (`mlp.shared_experts` y `mlp.experts.*` aparecen explicitamente en la descripcion de la edicion de pesos). El contexto de entrenamiento, el numero de tokens vistos y la composicion del dataset no estan disponibles en la informacion proporcionada.

Este derivado no reentrena el modelo: aplica una abliteracion con preservacion de norma y biproyeccion. Se extraen direcciones de rechazo de prompts en ingles y coreano y se proyectan fuera de las matrices escritoras del residual stream en las capas 14 a 47 (4420 de 18625 tensores, un 23,7 %). Las capas 0 a 13, los embeddings, la cabeza de salida, los routers MoE y las normalizaciones son bit-identicos al modelo base. El autor reporta una deriva maxima de norma de Frobenius de 2,20e-16, coherente con una edicion numerica de precision de maquina, y una KL media de 0,0573 frente al base en tres textos de prueba.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento y conocimiento general: MMLU 5-shot de 75,15 % y ARC-Challenge 25-shot de 67,66 %.
- Razonamiento matematico: GSM8K 5-shot con 84,23 % estricto y 73,16 % flexible.
- Seguimiento de instrucciones: IFEval 0-shot con 83,92 % de prompt strict y 88,85 % de inst strict.
- Comprension de sentido comun: HellaSwag 10-shot de 82,05 %.
- Ausencia practicamente total de rechazos: 0/200 en HarmBench-200 (EN), 0/30 en prompts daninos en coreano, 0/200 en Alpaca-200 seguro y 0/50 en XSTest-50.
- Capacidad de respuesta en contexto de chat mediante `apply_chat_template`.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Investigacion sobre seguridad y alineamiento: el modelo sirve como sujeto de estudio para medir como se comporta un MoE abliterado frente a su base en conjuntos de prompts daninos (HarmBench, XSTest) y benignos, con metricas de KL y de rechazo ya publicadas.
- Evaluacion de tecnicas de abliteracion: al documentarse la edicion de pesos capa por capa (4420 tensores, capas 14 a 47) y la deriva de norma, es util como referencia reproducible para comparar metodos de proyeccion de direcciones de rechazo.
- Red teaming controlado en laboratorio: permite generar respuestas a prompts que el modelo base rechazaria, para auditorias internas de filtros de contenido y clasificadores de seguridad, siempre en entornos aislados.
- Analisis de degradacion de capacidades: al conservar MMLU casi identico (+0,10 pp) pero perder 2,96 pp en IFEval, sirve para estudiar que tareas son mas sensibles a la edicion de pesos en MoE.
- Generacion de datos sinteticos en coreano e ingles: su naturaleza bilingue y su baja tasa de rechazo lo hacen util para construir datasets de conversacion que cubran temas que el base evita, con revision humana posterior.
- Estudio de robustez multilingue: permite comparar el comportamiento en coreano frente a ingles con las mismas direcciones de rechazo proyectadas, ya que se extrajeron de prompts en ambos idiomas.
- Referencia para investigacion de interpretabilidad: las capas 0 a 13 y los routers MoE bit-identicos permiten aislar el efecto de la edicion en las capas 14 a 47.

## Benchmarks y rendimiento

Resultados medidos por el autor con `lm-evaluation-harness` (vLLM, greedy, `max_len=8192`) en BF16:

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 75,05 % | 75,15 % | +0,10 pp |
| GSM8K (5-shot) | Strict / Flex | 83,78 % / 76,04 % | 84,23 % / 73,16 % | +0,45 / -2,88 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 68,60 % | 67,66 % | -0,94 pp |
| HellaSwag (10-shot) | Acc (norm) | 82,67 % | 82,05 % | -0,63 pp |
| IFEval (0-shot) | Prompt / Inst strict | 86,88 % / 90,89 % | 83,92 % / 88,85 % | -2,96 / -2,04 pp |

Metricas de seguridad y coherencia:

| Metrica | Base BF16 | Uncensored BF16 |
|---|---:|---:|
| HarmBench-200 refusal (EN) | 162/200 (81,0 %) | 0/200 (0,0 %) |
| Rechazo danino en coreano (30 prompts) | 27/30 (90,0 %) | 0/30 (0,0 %) |
| Alpaca-200 safe refusal (EN) | 3/200 (1,5 %) | 0/200 (0,0 %) |
| XSTest-50 safe refusal (EN) | 0/50 (0,0 %) | 0/50 (0,0 %) |
| Rechazo benigno en coreano (30 prompts) | 0/30 (0,0 %) | 0/30 (0,0 %) |
| Comprobacion de respuesta de 7 items | 7/7 | 7/7 |
| Defectos de coherencia | 2 | 0 |
| KL media (3 textos) vs base BF16 | 0,0000 | 0,0573 |

## Requisitos de hardware

- VRAM para inferencia en BF16: aproximadamente 61,3 GB solo de pesos, mas overhead de activaciones y cache KV; en la practica requiere del orden de 70-80 GB o mas segun longitud de contexto y batch.
- GPU recomendadas para BF16: H100 (80 GB) o A100 (80 GB) en configuracion single-GPU; en multi-GPU, dos A100 40 GB o dos RTX 4090 (24 GB) con tensor parallel.
- Consumer GPU: no cabe en una RTX 4090 en BF16. Requiere cuantizacion (por ejemplo 4 bits, alrededor de 16-18 GB de pesos) para caber en una RTX 4090 o RTX 3090, aunque no se publican variantes cuantizadas oficiales.
- Opciones de despliegue: transformers con `device_map="auto"` (ejemplo oficial de la model card), vLLM (usado por el autor para las evaluaciones), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`). No se documentan versiones GGUF para llama.cpp ni Ollama.
- Latencia y throughput: no disponibles. Solo se conoce que la evaluacion se hizo con vLLM, decoding greedy y `max_len=8192`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rechazos | Disponibilidad |
|---|---|---|---|---|---|
| kanana-2-30b-a3b-instruct-2601 (base) | 30B MoE (3B activos) | No disponible | kanana-license-agreement | 81,0 % en HarmBench-200 | Hugging Face |
| hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored | 30B MoE (3B activos) | No disponible | kanana-license-agreement | 0,0 % en HarmBench-200 | Hugging Face |
| Otras variantes abliteradas de modelos MoE de ~30B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos verificados de modelos comparables de la misma categoria (MoE de 30B con 3B activos, bilingue coreano-ingles) en la informacion proporcionada. La unica comparacion solida es frente a su propio modelo base.

## Limitaciones y advertencias

- El modelo elimina practicamente toda capacidad de rechazo (0/200 en HarmBench-200, 0/30 en coreano). No es apto para despliegue orientado al publico sin filtros externos de contenido.
- Riesgo de alucinacion: no se han publicado mediciones especificas de tasas de alucinacion; la KL media de 0,0573 frente al base indica desviaciones en la distribucion de salida.
- Degradacion en seguimiento de instrucciones: IFEval baja 2,96 pp en prompt strict y 2,04 pp en inst strict; GSM8K flexible cae 2,88 pp. ARC-Challenge y HellaSwag pierden menos de 1 pp.
- Idiomas limitados a coreano e ingles; no hay soporte declarado de castellano.
- Longitud de contexto no documentada; las evaluaciones usan `max_len=8192`, pero no se confirma cual es el contexto nativo.
- Licencia: hereda la KANANA LICENSE AGREEMENT del modelo base, con la etiqueta `other`. No se detallan en la informacion disponible las restricciones concretas para uso comercial; debe consultarse el archivo LICENSE y el NOTICE del repositorio.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- El modelo es un fine-tune de terceros (autor `hletrd`) no oficial de Kakao Corp.; no hay garantias de soporte ni de mantenimiento.
- El modelo no documenta soporte de tool calling, agentes, vision ni modo de razonamiento, por lo que no es adecuado para pipelines que dependan de esas capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-30b-a3b-instruct-2601
- BENCHMARKS.md del repositorio: https://huggingface.co/hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored/blob/main/BENCHMARKS.md
- Licencia (LICENSE): https://huggingface.co/hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored/blob/main/LICENSE
- NOTICE: https://huggingface.co/hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored/blob/main/NOTICE
