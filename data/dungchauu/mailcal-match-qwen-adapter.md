# Dungchauu/mailcal-match-qwen-adapter

## Resumen

MailCal Task 2 — CV-Job Match LoRA Adapter (V2) es un adaptador LoRA desarrollado por Dungchauu que se monta sobre el modelo base Qwen/Qwen3-1.7B. Su proposito es convertir un modelo de lenguaje generalista de 1.700 millones de parametros en un extractor estructurado de evidencias para emparejar curriculos (CV) con criterios de ofertas de empleo, siguiendo el esquema JSON `recruit-contracts-v2.schema.json` (version 2.0.0) bajo la tarea `recruit.cv-job-match`.

El adaptador no es un modelo autonomo: se distribuye como un checkpoint PEFT (formato safetensors, ~0,1 GB) que requiere cargar el modelo base Qwen3-1.7B y aplicar los pesos LoRA encima. Resuelve un problema muy concreto de reclutamiento automatizado: dado un CV y una lista de criterios de una oferta, el modelo debe decidir si cada criterio esta soportado por evidencia textual del CV, no encontrado o ilegible, devolviendo spans de texto anclados y un estado de revision.

Es relevante ahora porque demuestra que un modelo pequeno (1.7B) con un adaptador LoRA de rango bajo (r=8) y un dataset de solo 248 registros verificados puede alcanzar validez de esquema del 100% y precision de soporte del 100% en un dominio vertical, con un coste de inferencia muy bajo. La version V2 corrige los fallos de la V1 (que solo lograba 60% de validez de esquema y 50% de falsos soportes) mediante entrenamiento continuado y seleccion de checkpoint por `eval_loss`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre transformer decoder-only Qwen3-1.7B |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3-1.7B tiene 1.700 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-1.7B; no especificada en la model card) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles y vietnamita (segun tags y dataset: 51,6% EN / 48,4% VI) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); requiere `adapter_config.json` y `adapter_model.safetensors` |

## Arquitectura y entrenamiento

El adaptador es un LoRA modular con rango `r=8`, `alpha=16` y `dropout=0.05`, aplicado sobre las siete proyecciones lineales del transformer base (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). El modelo base es Qwen/Qwen3-1.7B, fijado a la revision `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`. Al ser un adaptador, no introduce cambios arquitectonicos propios: hereda la atencion y el decoder de Qwen3.

El entrenamiento se realizo sobre el dataset `cv_job_match_train_v2`, compuesto por 248 registros verificados (184 de entrenamiento y 64 de desarrollo), distribuidos en 31 familias de empleo independientes (IT y 16 dominios no-IT/operativos), con un 51,6% en ingles y un 48,4% en vietnamita, entre 1 y 5 criterios por caso, todos los valores del enum `kind`, parafraseo de CV y descripciones de puesto, variantes de CV ciego, casos multi-chunk con `chunk_start > 0`, y casos limite de inyeccion de prompt y solapamiento temporal. Se auditaron 16.240 pares contra `recruit_eval_v3` con 0 fugas de datos.

La optimizacion continuo desde el checkpoint V1 durante 4 epocas, con `grad_accum=4`, `lr=1e-4`, scheduler coseno y 184 pasos de optimizador. El mejor checkpoint se selecciono automaticamente en la epoca 2 (paso 92) por `eval_loss`: 0,09661 frente a 0,27279 de la V1 en el dev de V2 (una reduccion del 64,6%). No se menciona uso de RLHF ni DPO.

## Capacidades

- Extraccion de informacion estructurada: genera JSON conforme al esquema `recruit-contracts-v2.schema.json` (version 2.0.0) para la tarea `recruit.cv-job-match`.
- Emparejamiento CV-oferta con evidencia: para cada criterio de la oferta, decide si esta soportado, no encontrado o ilegible, y devuelve spans de texto del CV que justifican la decision.
- Salida con anclaje de spans: los spans generados se re-anclan con el script `match_cv_job.py` (19/19 spans correctos en la evaluacion).
- Senal de revision: clasifica casos que requieren revision humana (`review_needed`), con 80% de acierto en el conjunto de evaluacion.
- Manejo de casos limite: CV ciego, inyeccion de prompt, solapamiento temporal de experiencias y documentos multi-chunk.
- Multilingue EN/VI: entrenado y evaluado en ingles y vietnamita.
- Generacion de texto base: hereda las capacidades generales de Qwen3-1.7B, aunque el adaptador esta especializado en la tarea de matching.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la model card.

## Casos de uso

- Filtrado automatizado de candidatos: dado un CV y los criterios de una oferta, el modelo devuelve por cada criterio si hay evidencia, no la hay o es ilegible, permitiendo descartar o priorizar candidatos sin revision manual linea a linea.
- Generacion de informes de matching auditables: la salida JSON con spans anclados permite que un revisor humano verifique por que un candidato cumple o no cada criterio, util en procesos con requisitos de transparencia.
- Triaje de requisitos en portales de empleo: integrado en un pipeline de ingestion, el adaptador clasifica automaticamente miles de pares CV-oferta y marca solo los casos dudosos para revision (`review_needed`).
- Procesamiento de CV ciegos: las variantes de CV ciego del dataset permiten usar el modelo en procesos de seleccion que ocultan datos personales, manteniendo la evaluacion por criterios.
- Extraccion de evidencias en dominios no-IT: al cubrir 16 dominios operativos ademas de IT, sirve para logistica, atencion al cliente, operaciones o administracion, no solo para perfiles tecnicos.
- Deteccion de candidatos que requieren revision: la senal `review_needed` con 80% de acierto permite enrutar casos ambiguos a un reclutador en lugar de automatizar la decision final.
- Despliegue de bajo coste en produccion: al ser un adaptador sobre un modelo de 1.7B, puede ejecutarse en una sola GPU consumer, lo que lo hace viable para startups o equipos con presupuesto limitado.

## Benchmarks y rendimiento

Evaluacion sobre el conjunto retenido `recruit_eval_v3` (10 casos de `recruit.cv-job-match`):

| Metrica | Base Qwen3-1.7B | Match V1 (33 pasos) | Match V2 (mejor ckpt-92) |
|---|---|---|---|
| Validez JSON | — | 10/10 (100%) | 10/10 (100%) |
| Validez de esquema | 0/10 (0%) | 6/10 (60%) | 10/10 (100%) |
| Tasa de falsos soportes (menor es mejor) | — | 2/4 (50%) | 0/4 (0,0%) |
| Precision de soportes | 0% | 60% | 100% (3/3) |
| F1 Not-Found / Unreadable | 0,00 / 0,00 | 0,00 / 0,00 | 1,00 / 1,00 |
| Precision de estado por criterio | 0/10 | 3/10 (30%) | 6/10 (60%) |
| F1 macro por criterio | 0,000 | 0,109 | 0,600 |
| Precision de revision necesaria | 0/10 | 6/10 (60%) | 8/10 (80%) |
| Spans anclados (con re-anclaje) | — | — | 19/19 (100,0%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA ocupa ~0,1 GB; el modelo base Qwen3-1.7B en fp16 requiere aproximadamente 3,4 GB de pesos, mas overhead de activaciones y KV cache. En cuantizacion de 4 bits el modelo base puede bajar de 2 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM en fp16; una RTX 3060/4060 Ti, RTX 4090 o A100/H100 son suficientes y sobradas. El adaptador en si es trivial en memoria.
- Cabe en GPU consumer: si, en la mayoria de GPU consumer modernas (RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090 24 GB).
- Opciones de despliegue: `transformers` + `peft` (flujo documentado en la model card); tambien es compatible con vLLM, TGI o llama.cpp si se fusiona el adaptador con el modelo base y se convierte a GGUF, aunque esto no se documenta explicitamente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MailCal Match V2 (este) | 1.7B + LoRA r=8 | No disponible | Extraccion estructurada CV-oferta EN/VI | Apache 2.0 | Hugging Face |
| Qwen3-1.7B base | 1.7B | No disponible | LLM generalista | Apache 2.0 | Hugging Face |
| MailCal Match V1 | 1.7B + LoRA | No disponible | Misma tarea, version anterior | Apache 2.0 | Hugging Face (mismo repo) |

No se dispone de datos de benchmarks comparativos con otros adaptadores de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta especializado en una unica tarea (`recruit.cv-job-match`) y un unico esquema (`recruit-contracts-v2.schema.json` 2.0.0); no es un modelo generalista.
- El dataset de entrenamiento es muy pequeno (248 registros) y la evaluacion se realiza sobre solo 10 casos, por lo que las metricas tienen alta varianza y pueden no generalizar a dominios o idiomas no cubiertos.
- Idiomas soportados limitados a ingles y vietnamita; no se documenta rendimiento en castellano ni en otros idiomas.
- La longitud de contexto no esta especificada en la model card; depende del modelo base Qwen3-1.7B y no se garantiza el manejo de CV muy largos.
- Riesgo de alucinacion en spans o criterios no presentes en el CV, aunque la evaluacion reporta 0 falsos soportes en el conjunto retenido; el conjunto es demasiado pequeno para descartar este riesgo en produccion.
- Requiere revision humana en los casos marcados como `review_needed`; no debe usarse como decision automatica de contratacion sin supervision.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-1.7B tiene su propia licencia que debe verificarse por separado.
- Los casos de inyeccion de prompt estan cubiertos en el entrenamiento, pero no se documenta una evaluacion especifica de robustez frente a ataques adversariales en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dungchauu/mailcal-match-qwen-adapter
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio PEFT: https://github.com/huggingface/peft
- Repositorio Transformers: https://github.com/huggingface/transformers
