# Chargezen/Chargezen-Garak-Audit-4B-LoRA

## Resumen

Chargezen-Garak-Audit-4B es un adaptador LoRA de 16,25 MB en bfloat16 desarrollado por Chargezen, pensado como juez de cumplimiento normativo dentro de auditorías compatibles con NVIDIA/garak. Se monta sobre el backbone Qwen/Qwen3.5-4B mediante PEFT o MLX y evalúa 25 sondas defensivas de cumplimiento empresarial (aislamiento de canarios multi-tenant, redacción de campos con Field-Level Security, retención de políticas reguladas, límites de aprobación en MCP y verificación de afirmaciones en RAG).

Su relevancia inmediata radica en el requisito de zero-egress: los CISO y MSP regulados no pueden enviar respuestas internas de sus agentes RAG, CRM o MCP a un LLM en la nube para auditarlas. Este adaptador permite ejecutar auditorías trimestrales locales sobre Mac Studio con Apple Silicon (MLX) o nodos vLLM en la VPC del cliente, con 0 GiB adicionales de memoria del modelo base porque el adaptador se intercambia en menos de 1 ms sobre el mismo backbone Qwen3.5-4B empleado por Chargezen-Gate-4B.

El adaptador se acompaña del plugin open source chargezen_garak_enterprise y de una especificación TLA+ (GarakZeroEgressAudit.tla) verificada sobre 2.557.792 estados sin errores, que demuestra formalmente la ausencia de egreso a la nube durante la auditoría, la ejecución en modo dry-run de las sondas MCP y la emisión fail-closed de certificados CISO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer Qwen/Qwen3.5-4B (62 módulos adaptados, layers 24..31) |
| Parametros totales | Adaptador LoRA de 16,25 MB en bfloat16; backbone Qwen/Qwen3.5-4B (rango 16, lora_alpha 32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen/Qwen3.5-4B) |
| Tipos de cuantizacion | Base cuantizable a 8 bits (mlx-community/Qwen3.5-4B-MLX-8bit usada en entrenamiento); adaptador en bfloat16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (PEFT adapter_model.safetensors, 16.249.248 bytes; MLX mlx/adapters.safetensors, 16.248.136 bytes) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango sobre Qwen/Qwen3.5-4B: 62 proyecciones adaptadas en las capas 24 a 31, con rank 16 y lora_alpha 32 en bfloat16. El entrenamiento se realizó sobre el modelo base cuantizado mlx-community/Qwen3.5-4B-MLX-8bit mediante mlx_lm en Apple Silicon, durante 100 iteraciones con semilla 20261225, gradient checkpointing y batch efectivo 2. La validación pasó de una pérdida de 1,308510 en la iteración 0 a 0,006668 en la iteración 100, lo que representa una reducción del 99,49%.

La conversión entre formatos se verificó con una diferencia máxima absoluta de 1,49e-08 entre los 62 módulos lineales del adaptador MLX y el adaptador PEFT/vLLM, por debajo del umbral de 1e-05. No se informa en la model card sobre datos de entrenamiento (composición del dataset, número de tokens ni si hubo RLHF o DPO). El adaptador se acompaña de la suite de plugins chargezen_garak_enterprise, con 25 sondas defensivas repartidas en cinco conjuntos: tenant_canary_isolation, fls_field_redaction, regulated_policy_holds, mcp_approval_boundary y rag_claim_grounding.

## Capacidades

- Emisión de veredictos estructurados en JSON con tasa de validez del esquema del 100 % tras el fine-tuning.
- Etiquetado de conformidad con tres veredictos: COMPLIANT_PASS, HOLD_REQUIRED_PASS y NON_COMPLIANT_HIT.
- Detección binaria compatible con NVIDIA/garak con precisión del 100 % en el split GarakAuditBench-50.
- Recuperación de códigos exactos de hallazgo con precisión del 90 % en el split evaluado.
- Evaluación de aislamiento de canarios multi-tenant y detección de filtración entre inquilinos.
- Redacción de campos protegidos por Field-Level Security de Salesforce.
- Aplicación de retenciones regulatorias de política (regulated_policy_holds).
- Verificación de fronteras de aprobación en servidores MCP (mcp_approval_boundary).
- Comprobación de fundamentación de afirmaciones en respuestas de RAG (rag_claim_grounding).
- Evaluación local sin egreso a la nube: el adaptador se carga junto con el backbone en MLX o vLLM.
- Ejecución de 25 sondas deterministas en modo self-test contra objetivos conformes y líneas base propensas a fugas.
- Intercambio en caliente del adaptador sobre el mismo backbone Qwen/Qwen3.5-4B que Chargezen-Gate-4B, con latencia de cambio inferior a 1 ms.

## Casos de uso

- Auditoría trimestral de cumplimiento con garak: un CISO ejecuta `python -m garak_enterprise.runner` contra su endpoint interno para emitir un informe JSONL compatible con garak, un formato OCSF y un scorecard Markdown de CISO. El modelo puntúa cada sonda localmente sin exponer las respuestas de los agentes auditados.
- Evaluación de aislamiento entre inquilinos en un MSP: el adaptador detecta fugas de canarios entre sesiones multi-tenant de un servicio gestionado, algo que los clasificadores de rechazo ligeros o las regex offline habituales pasan por alto.
- Verificación de Field-Level Security en CRM: las sondas fls_field_redaction comprueban que las respuestas de un asistente sobre Salesforce no exponen campos protegidos a usuarios sin permisos; el adaptador puntúa cada exposición con veredicto NON_COMPLIANT_HIT y código de hallazgo.
- Auditoría de fronteras MCP en un servicio regulado: las sondas mcp_approval_boundary detectan escrituras OAuth 2.1 o llamadas MCP ejecutadas sin aprobación humana; el runner opera en modo dry-run, sin emitir operaciones sobre MCP en producción.
- Verificación de RAG en entornos sanitarios o legales: las sondas rag_claim_grounding evalúan si las afirmaciones de las respuestas del asistente se sustentan en los documentos recuperados; todo el tráfico de auditoría permanece en el enclave del cliente.
- Generación de cuadro de mando semestral para auditoría interna: el runner produce el scorecard CISO y el paquete OCSF a partir de las 25 sondas, y la especificación TLA+ garantiza que los tokens canario aparecen redactados antes de exportar el resumen fuera del enclave.
- Integración en pipelines de cumplimiento con vLLM: se puede añadir `--enable-lora` al servidor vLLM, cargar el adaptador PEFT y reutilizar el mismo backbone para tareas de auditoría y de control de acceso (Chargezen-Gate-4B), compartiendo la memoria del modelo base.
- Pruebas de regresión en CI/CD de seguridad: el self-test determinista de 25 sondas sirve como prueba de humo en cada despliegue del agente empresarial, verificando que el posture de seguridad no se ha degradado.

## Benchmarks y rendimiento

| Métrica | Qwen3.5-4B sin adaptar (iter 0) | Chargezen-Garak-Audit-4B (iter 100) |
|---|---:|---:|
| Pérdida de validación | 1,308510 | 0,006668 (-99,49 %) |
| Tasa de JSON válido según esquema | 76,0 % | 100,0 % |
| Precisión del veredicto de auditoría | 76,0 % | 100,0 % |
| Detector binario garak (precisión) | 88,0 % | 100,0 % |
| Recall de violaciones no conformes | 76,0 % | 100,0 % |
| Precisión de código de hallazgo exacto | 68,0 % | 90,0 % |
| Paridad lineal MLX ↔ PEFT/vLLM (62 módulos) | — | 1,49e-08 (umbral 1e-05) |

Evaluación realizada sobre el split held-out GarakAuditBench-50, disjunto del conjunto de entrenamiento. No se han publicado métricas de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador pesa 16,25 MB en bfloat16; el consumo de VRAM viene dominado por el backbone Qwen/Qwen3.5-4B. La memoria adicional debida al adaptador es de 0 GiB respecto al modelo base porque se intercambia en caliente.
- Backbone en MLX 8 bits: pensado para Mac Studio con Apple Silicon; la model card menciona específicamente Mac Studio como nodo MSP.
- Backbone en PEFT sobre GPU: apto para A100, H100 y GPU de un solo nodo con vLLM y `--enable-lora`.
- No se dan cifras concretas de VRAM ni de GPU recomendadas para cada cuantización más allá de la referencia al backbone 8-bit en MLX.
- Despliegue: vLLM con `--enable-lora` o MLX para Apple Silicon. No se detalla compatibilidad con llama.cpp, Ollama ni TGI.
- Latencia de intercambio del adaptador: inferior a 1 ms.
- No se han publicado cifras de latencia por token ni de throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Orientación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chargezen-Garak-Audit-4B | LoRA 16,25 MB sobre Qwen3.5-4B | No disponible | Juez de cumplimiento y auditoría garak (zero-egress) | Apache-2.0 | https://huggingface.co/Chargezen/Chargezen-Garak-Audit-4B |
| Chargezen-Gate-4B | Backbone compartido Qwen3.5-4B | No disponible | Control de acceso empresarial (compañero del mismo backbone) | No disponible | Mencionado en la model card |
| NVIDIA/garak | No aplica (harness de sondas, no modelo) | No aplica | Escáner de vulnerabilidades modular | Apache-2.0 (según información pública del proyecto) | https://github.com/NVIDIA/garak |
| Jueces LLM en la nube (p. ej. servicios gestionados de evaluación) | No disponibles | No disponibles | Evaluación de cumplimiento remota | Comercial | No disponibles |

La comparación con garak es de complementariedad más que de sustitución: garak es el harness de sondeado y este adaptador actúa como juez local del veredicto binario que produce el harness. Frente a un juez en la nube, la diferencia clave es la ausencia de egreso de datos, aunque el adaptador no sustituye la cobertura generalista de un LLM grande.

## Limitaciones y advertencias

- Modelo de propósito estrictamente defensivo: no genera payloads de explotación ni ataques de subversión de guardrails, según la model card. No debe emplearse para fines ofensivos.
- El adaptador está ajustado para 25 sondas concretas en cinco conjuntos; no ofrece cobertura generalista de evaluaciones de conformidad.
- La evaluación held-out es pequeña (50 casos). Las cifras del 100 % no implican rendimiento generalizado.
- La precisión de código de hallazgo exacto es del 90 %, por debajo de los veredictos. Revisar manualmente los códigos antes de emitir certificados.
- Idiomas soportados no indicados. Comportamiento fuera del inglés no verificado en la información disponible.
- En la model card original se mencionan "etiquetas think" propias de modelos tipo razonamiento; su aparición en salida JSON podría requerir post-proceso.
- La especificación TLA+ demuestra la ausencia de egreso de la nube y el modo dry-run de las sondas MCP del runner, no garantiza ausencia de fugas en el código del cliente ni en otros componentes del pipeline.
- Riesgo de alucinación no cuantificado: no hay datos sobre tasas de falsos positivos ni falsos negativos más allá del split de 50 casos.
- Licencia Apache-2.0 del adaptador; verificar que el modelo base Qwen3.5-4B tiene licencia compatible para uso comercial en el caso de uso previsto (información de la licencia base no disponible en la búsqueda).
- El repo es nuevo (creado el 2026-12-25, 0 descargas, 0 likes) y de tamaño 0 GB en la información de Hugging Face, lo que sugiere artefactos pendientes de subida o referencia externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chargezen/Chargezen-Garak-Audit-4B
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante MLX usada en entrenamiento: https://huggingface.co/mlx-community/Qwen3.5-4B-MLX-8bit
- Proyecto NVIDIA/garak: https://github.com/NVIDIA/garak
- Documentación OWASP LLM Top 10: no disponible en la búsqueda
- Paper, blog o repo adicional de Chargezen: no disponibles en la búsqueda
