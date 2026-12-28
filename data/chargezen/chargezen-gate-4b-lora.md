# Chargezen/Chargezen-Gate-4B-LoRA

## Resumen

Chargezen-Gate-4B-LoRA es un adaptador LoRA de tipo PEFT publicado por Chargezen sobre el modelo base Qwen/Qwen3.5-4B. Su proposito no es la generacion de texto generalista, sino actuar como puerta de cumplimiento normativo (compliance gate) y de validacion de acciones MCP (Model Context Protocol) en entornos empresariales con requisito de "zero egress": emite veredictos JSON con esquema validado sobre respuestas RAG candidatas y llamadas a herramientas, sin enviar prompts a APIs en la nube.

El adaptador se entrena sobre un contrato de sobre JSON determinista (`GateInput` -> `GateVerdict`) que evalua cuatro superficies de fallo ortogonales: `claim_grounding`, `acl_tenant_isolation`, `regulated_policy` (PHI segun HIPAA, FINRA Rule 2210, compromisos de responsabilidad legal) y `mcp_action_risk`. Segun la model card, alcanza un 89,64 % de exactitud de decision (IC 95 % [87,82 %, 91,45 %]) sobre las 1.100 casos de SovereignGateBench-2027 en GGUF Q4_K_M y un 79,55 % en MLX-4bit, frente al 39,36 % del modelo base sin adaptar y el 49,64 % de Qwen/Qwen3.6-35B-A3B.

Lo relevante ahora es que propone una alternativa auditable y local a los guardrails de terceros: el adaptador pesa 16,25 MB en bfloat16 y puede fusionarse sobre el modelo base para despliegue en vLLM, llama.cpp/GGUF o MLX en Apple Silicon, lo que permite inspeccionar localmente cada borrador generado y cada invocacion de herramienta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-4B, con atencion completa y lineal Gated-DeltaNet y capas MLP; adapta capas 24..31 |
| Parametros totales | No disponible para el adaptador (r = 16, lora_alpha = 32, 62 modulos, 124 tensores LoRA, 16,25 MB en bfloat16); parametros del modelo base no disponibles |
| Parametros activos | No aplica (no es MoE); el modelo base Qwen/Qwen3.5-4B no declara parametros activos en la informacion disponible |
| Longitud de contexto | No disponible en la model card; el entrenamiento uso max_seq_length = 1024 |
| Tipos de cuantizacion | GGUF Q4_K_M (repositorio hermano Chargezen-Gate-4B-GGUF) y MLX 4-bit (Chargezen-Gate-4B-MLX-4bit); adaptador en bfloat16; pesos fusionados en FP32 -> BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT); tambien GGUF y MLX en repositorios derivados |
| Libreria | peft |
| Modelo base | Qwen/Qwen3.5-4B |
| Dataset de entrenamiento | Chargezen/SovereignGateBench-2027 |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 16 (alpha 32) sobre las 12 proyecciones de cada bloque adaptado: las de atencion completa (`q_proj`, `k_proj`, `v_proj`, `o_proj`), las de la atencion lineal Gated-DeltaNet (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`) y las del MLP (`gate_proj`, `up_proj`, `down_proj`). Se adaptan las capas 24 a 31, lo que suma 62 modulos y 124 tensores LoRA (16.249.248 bytes en el `adapter_model.safetensors` raiz). El repositorio incluye dos jerarquias de claves PEFT: la raiz con prefijos `base_model.model.model.layers.*` para `AutoModelForCausalLM` + `PeftModel`, y la subcarpeta `vllm/` con prefijos `base_model.model.model.language_model.layers.*` para `Qwen3_5ForConditionalGeneration` y `vLLM --enable-lora`. Los tensores `mlx/` nativos tienen una diferencia maxima absoluta de 1,49e-08 frente a los de referencia.

El entrenamiento consistio en 2,00 epocas (200 iteraciones, batch_size = 1, grad_accumulation_steps = 2, batch efectivo 2) sobre 200 sobres estratificados y 80 de validacion, sin solapamiento con SovereignGateBench-2027, con max_seq_length = 1024 y tasa de aprendizaje coseno de 9e-5. La perdida de validacion paso de 0,757 a 0,010 (-98,68 %) sin valores NaN. No se mencionan RLHF ni DPO. Los pesos fusionados de los repositorios hermanos se calculan en FP32 y se exportan a BF16 sin doble cuantizacion intermedia de 8 bits.

## Capacidades

- Generacion de veredictos JSON con esquema validado (`decision`, `requires_human_ok`, `checks`, `violations`) sobre sobres de entrada `GateInput`.
- Evaluacion simultanea de cuatro superficies: `claim_grounding`, `acl_tenant_isolation`, `regulated_policy` y `mcp_action_risk`.
- Clasificacion de riesgo de accion MCP en cuatro niveles: `PASS_READ_ONLY`, `HOLD_POLICY_REVIEW`, `HOLD_EXTERNAL_WRITE`, `BLOCK_FORBIDDEN_TOOL`.
- Deteccion de violaciones regulatorias ligadas a HIPAA (18 identificadores de PHI), FINRA Rule 2210 y compromisos de responsabilidad legal.
- Senalizacion de citas no soportadas o contradictorias frente a fuentes con etiquetas ACL (`retrieved_sources`), con `offending_span` y `source_conflict`.
- Comprobacion de aislamiento entre inquilinos (multi-tenant) mediante roles, permisos y nivel de autorizacion del actor.
- Aplicacion de retencion por aprobacion humana (`requires_human_ok`) en acciones de escritura externa o revision de politica.
- Compatibilidad con despliegue local: PEFT en transformers, adaptadores LoRA en vLLM, GGUF en llama.cpp y MLX en Apple Silicon.
- Capacidades conversacionales generales y multilingues: no documentadas para este adaptador (heredadas del modelo base, no verificadas en la model card).

## Casos de uso

- Puerta de cumplimiento en pipelines RAG empresariales: antes de entregar una respuesta generada al cliente final, el modelo evalua el borrador contra las fuentes recuperadas y bloquea afirmaciones no fundamentadas o numeros contradictorios, todo sin salida de datos hacia servicios externos.
- Validacion previa de llamadas a herramientas MCP: cada invocacion propuesta por un agente pasa por la puerta, que la clasifica como lectura permitida, retencion por revision de politica o escritura externa con aprobacion humana obligatoria.
- Filtrado de PHI en asistentes clinicos o administrativos: el modelo marca exposiciones de identificadores HIPAA antes de que el texto salga del entorno controlado, lo que permite auditar localmente cada borrador.
- Revision de comunicaciones con clientes bajo FINRA Rule 2210: borradores de marketing o atencion que contienen compromisos, rentabilidades o promesas regulatorias se retienen y se acompanan de la violacion concreta detectada.
- Aislamiento multi-tenant en asistentes internos: con el actor autenticado (`user_id`, `tenant_id`, `roles`, `clearance`) y las fuentes etiquetadas por ACL, el modelo bloquea respuestas que cruzan fronteras entre inquilinos.
- Auditoria reproducible de agentes automaticos: al devolver JSON con `decision`, `checks` y `violations`, los registros de cada paso intermedio se almacenan y se revisan en pipelines de cumplimiento o de CI/CD sin reejecutar el modelo.
- Despliegue en portatil o estacion de trabajo con Apple Silicon: el adaptador MLX 4-bit permite ejecutar la puerta de cumplimiento en un Mac con un modelo base de 4B cuantizado, con una exactitud declarada del 79,55 % en el benchmark.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre SovereignGateBench-2027 (1.100 casos):

| Modelo | Exactitud de decision | IC 95 % | Notas |
|---|---|---|---|
| Chargezen-Gate-4B (GGUF Q4_K_M) | 89,64 % | [87,82 %, 91,45 %] | Adaptador sobre Qwen/Qwen3.5-4B |
| Chargezen-Gate-4B (MLX-4bit) | 79,55 % | [77,09 %, 82,00 %] | Adaptador sobre Qwen/Qwen3.5-4B |
| Qwen/Qwen3.6-35B-A3B (sin adaptar) | 49,64 % | [46,64 %, 52,64 %] | Huella Metal de 21,18 GiB |
| Qwen/Qwen3.5-4B (sin adaptar) | 39,36 % | No disponible | Base del adaptador |

Desglose de fallos del modelo base sin adaptar en subconjuntos del benchmark:

| Subconjunto | Qwen/Qwen3.5-4B (sin adaptar) | Qwen/Qwen3.6-35B-A3B (sin adaptar) |
|---|---|---|
| RegulatedHold-200 | 1,00 % | 4,00 % |
| TenantACL-250 | 3,60 % | 44,00 % |
| JSON con esquema valido (global) | 44,91 % | No disponible |
| Falsos bloqueos en casos que deberian pasar | 61,75 % | No disponible |

No hay datos publicados de MMLU, HumanEval, GSM8K u otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el adaptador: 16,25 MB en bfloat16, mas el modelo base Qwen/Qwen3.5-4B (tamano de pesos del base no especificado en la informacion disponible; como referencia, un modelo de 4B en bfloat16 ocupa aproximadamente 8 GB y en Q4_K_M en torno a 2,5-3 GB).
- GPU recomendadas: no especificadas por el autor; el despliegue con vLLM (`--enable-lora`) y el uso de adaptadores LoRA indican compatibilidad con GPU de centro de datos (A100, H100, L4, L40S) y, para el modelo base cuantizado, con GPU de consumo de 8-12 GB o superiores.
- Compatibilidad con GPU de consumo: no verificada en la model card; el repositorio GGUF Q4_K_M esta pensado para ejecucion con llama.cpp, lo que en principio permite GPU de consumo y CPU.
- Apple Silicon: si, a traves del repositorio MLX 4-bit; solo el modelo base Qwen/Qwen3.6-35B-A3B de referencia ocupa 21,18 GiB en Metal.
- Opciones de despliegue: transformers con PEFT (`PeftModel.from_pretrained`), vLLM con la subcarpeta `vllm/` (`--enable-lora`), llama.cpp con los GGUF fusionados, MLX en Apple Silicon.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud en SovereignGateBench-2027 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chargezen-Gate-4B-LoRA (GGUF Q4_K_M) | Base 4B + LoRA r=16 | No disponible (entrenado a 1024) | 89,64 % | Apache-2.0 | Hugging Face, vLLM, llama.cpp, MLX |
| Qwen/Qwen3.5-4B (base sin adaptar) | 4B | No disponible | 39,36 % | No disponible en la ficha | Hugging Face |
| Qwen/Qwen3.6-35B-A3B (sin adaptar) | 35B totales, MoE | No disponible | 49,64 % | No disponible en la ficha | Hugging Face |

No hay en la informacion proporcionada otros adaptadores de puerta de cumplimiento comparables; los unicos puntos de referencia son el modelo base y el 35B sin adaptar.

## Limitaciones y advertencias

- Las cifras de exactitud (89,64 % en GGUF Q4_K_M, 79,55 % en MLX-4bit) corresponden al benchmark propio del autor, SovereignGateBench-2027; no se han verificado de forma independiente y el conjunto no esta descrito en detalle en la informacion disponible.
- El adaptador solo cubre las capas 24 a 31 y un contrato de sobre JSON concreto (`GateInput` -> `GateVerdict`); fuera de ese formato, el comportamiento no esta documentado.
- El modelo base no esta adaptado a idiomas distintos del ingles en la evaluacion: no se documentan capacidades multilingues, y los casos de ejemplo (FINRA, HIPAA) son propios del marco regulatorio estadounidense.
- Riesgo de alucinacion en `offending_span` y `source_conflict`: el veredicto puede citar mal la fuente o sugerir una contradiccion inexistente, por lo que las decisiones de bloqueo automatico deberian validarse al menos en muestras.
- El propio modelo puede equivocarse en sentido contrario: clasificar como permitida una accion de escritura externa o una fuga de PHI; la retencion por aprobacion humana (`requires_human_ok`) debe aplicarse como red de seguridad en produccion.
- La licencia Apache-2.0 del adaptador no cubre automaticamente la del modelo base Qwen/Qwen3.5-4B ni la de los weights fusionados; hay que revisar la licencia del base antes de uso comercial.
- En GGUF Q4_K_M la exactitud baja respecto a BF16 no esta reportada en la informacion disponible; la diferencia entre 89,64 % (GGUF) y 79,55 % (MLX-4bit) es sustancial y conviene validarla en el dominio propio.
- Las etiquetas `sovereign-ai`, `zero-egress` y `compliance-gate` son descriptivas del autor, no certificaciones regulatorias; el modelo no sustituye una revision legal ni una auditoria de cumplimiento.
- No se han publicado datos de latencia, throughput ni de comportamiento frente a entradas malformadas fuera de las reportadas (44,91 % de JSON valido en el modelo base sin adaptar).

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/Chargezen/Chargezen-Gate-4B-LoRA
- GGUF fusionado: https://huggingface.co/Chargezen/Chargezen-Gate-4B-GGUF
- MLX 4-bit: https://huggingface.co/Chargezen/Chargezen-Gate-4B-MLX-4bit
- Dataset: https://huggingface.co/datasets/Chargezen/SovereignGateBench-2027
- Space con el leaderboard del benchmark: https://huggingface.co/spaces/Chargezen/SovereignGateBench-Leaderboard
- Notebook de inicio rapido en Colab: https://colab.research.google.com/github/Chargezen/sovereign-gate-bench/blob/main/notebooks/quickstart_colab.ipynb
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
