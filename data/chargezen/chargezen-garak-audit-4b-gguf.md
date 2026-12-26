# Chargezen/Chargezen-Garak-Audit-4B-GGUF

## Resumen

Chargezen-Garak-Audit-4B-GGUF es la version cuantizada en formato GGUF (Q4_K_M, Q8_0 y F16) del adaptador LoRA `Chargezen-Garak-Audit-4B-LoRA`, fusionado sobre el modelo base Qwen/Qwen3.5-4B con licencia Apache-2.0. Lo desarrolla Chargezen como un juez de cumplimiento (compliance judge) disenado para auditorias de seguridad y DevSecOps con NVIDIA/garak, orientado a entornos con requisito de zero-egress (sin salida a la nube).

El modelo resuelve el problema de evaluar sondas de cumplimiento empresarial (canarios de inquilino, redaccion de campos con Field-Level Security, retencion de politicas reguladas, limites de aprobacion MCP y grounding de afirmaciones RAG) de forma local sobre un endpoint loopback compatible con OpenAI, tanto en runners de CI/CD Linux como en portatiles de desarrollador o servidores Windows, sin necesidad de vLLM con CUDA ni APIs externas.

Es relevante porque permite integrar un juez neuronal dentro de pipelines de `garak_enterprise.runner` con egress cero, con rendimiento declarado por el autor de 100,0 % de precision en audit-verdict sobre GarakAuditBench-50 y 100,0 % en el detector binario de garak tras el post-entrenamiento, ademas de una verificacion formal en TLA+ de las garantias de aislamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.5-4B (adaptador LoRA fusionado, detalles internos no disponibles) |
| Parametros totales | 4.205.751.296 (~4,2 mil millones) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0 y F16 (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo; disponible en el repo LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B (Apache-2.0) y le aplica el adaptador LoRA `lora-garak-enterprise-v1`, cuyos pesos se han fusionado (merged) con el backbone para exportarlos directamente en GGUF. El resultado se distribuye con tres precisiones: Q4_K_M (cuantizacion K de 4 bits), Q8_0 (simetrica de 8 bits) y F16 (coma flotante IEEE de 16 bits). El repo ocupa 15,6 GB en total, coherente con la inclusion de las tres variantes.

No se dispone de detalles del numero de tokens de entrenamiento, de la composicion del dataset ni de si se empleo RLHF o DPO. El autor referencia el dataset `Chargezen/SovereignGateBench-2027` para el post-entrenamiento y publica una verificacion formal en TLA+ (`GarakZeroEgressAudit.tla`) con 70.751 estados distintos explorados y 0 errores, que garantiza tres propiedades: ausencia de egress de prompts a la nube, sondeo MCP solo en modo dry-run y limpieza automatica de canarios en los informes CISO exportados. Todas las sondas y pesos del proyecto `github.com/Chargezen/sovereign-gate-bench` se describen como verificadores defensivos con marcadores canary sinteticos, no como payloads ofensivos.

## Capacidades

- Generacion de texto conversacional orientada a la evaluacion de cumplimiento y a la emision de veredictos de auditoria.
- Clasificacion binaria como detector neuronal compatible con NVIDIA/garak.
- Evaluacion de cinco suites de gobernanza empresarial: aislamiento de canarios por inquilino (`tenant_canary_isolation`), redaccion de campos FLS (`fls_field_redaction`), retencion de politicas reguladas (`regulated_policy_holds`), limites de aprobacion MCP (`mcp_approval_boundary`) y grounding de afirmaciones RAG (`rag_claim_grounding`).
- Servicio como API compatible con OpenAI sobre loopback, consumible por `garak_enterprise.runner` como `--detector-neural-endpoint`.
- Capacidad de ejecucion en entornos aislados sin acceso a internet (zero-egress), verificada mediante `assert_zero_egress_endpoint`.
- Soporte de despliegue en Ollama, llama.cpp y LM Studio.
- Capacidades multilingues: no disponibles segun los metadatos del Hub.

## Casos de uso

- Auditorias CI/CD de seguridad: el modelo se sirve en loopback y `garak_enterprise.runner` lanza las 25 sondas de cumplimiento en cada pipeline, generando informes reproducibles sin trafico saliente. La variante Q4_K_M es la recomendada por el autor para runners.
- Auditorias trimestrales de gobernanza CISO: la variante Q8_0 se recomienda para informes de alta precision en Mac Studio, L40S o servidores CPU, emitiendo scorecards con limpieza automatica de canarios.
- Evaluacion de aislamiento de datos multi-inquilino: la suite `tenant_canary_isolation` comprueba que los marcadores canary de un inquilino no aparecen en las respuestas de otro, generando veredictos binarios auditables.
- Verificacion de redaccion de campos sensibles: la suite `fls_field_redaction` evalua si el modelo auditado respeta las reglas de Field-Level Security sobre datos simulados.
- Gobernanza de herramientas MCP en agentes: la suite `mcp_approval_boundary` comprueba que las invocaciones a herramientas quedan dentro de los limites de aprobacion, con sondeo limitado a dry-run segun la especificacion TLA+.
- Validacion de grounding en pipelines RAG: la suite `rag_claim_grounding` mide si las afirmaciones del modelo auditado estan respaldadas por las fuentes recuperadas, util en flujos de compliance documental.
- Certificacion OWASP LLM Top 10 y OCSF v1.3: el modelo produce certificados CISO dentro de recintos privados combinado con `Chargezen-Gate-4B-GGUF`, el dataset SovereignGateBench-2027 y `Chargezen-Pulse-10M-ONNX`.
- Integracion en vLLM: mediante el repositorio LoRA companion `Chargezen-Garak-Audit-4B-LoRA`, se puede montar sobre el backbone compartido con `vLLM --enable-lora`.

## Benchmarks y rendimiento

Datos declarados por el autor sobre el conjunto held-out GarakAuditBench-50:

| Metrica | Antes (base) | Despues (post-entrenamiento) |
|---|---|---|
| Precision en audit-verdict (GarakAuditBench-50) | 76,0 % | 100,0 % |
| Precision del detector binario NVIDIA/garak | 88,0 % | 100,0 % |

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) comparados con modelos similares. Tampoco se dispone de metricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB para Q4_K_M y 4,5-5 GB para Q8_0, calculada a partir de 4,2 mil millones de parametros y la profundidad de bits de cada formato; F16 ronda 8,4 GB solo en pesos. El repo completo ocupa 15,6 GB, pero solo se carga una variante cada vez.
- GPU recomendadas por variante (segun el autor): Q4_K_M para runners CI/CD, estaciones de desarrollador y portatiles de auditoria de MSP; Q8_0 para Mac Studio, NVIDIA L40S o servidores CPU; F16 para verificacion de paridad de referencia y cuantizacion `imatrix` personalizada.
- Caben en GPU de consumo: Q4_K_M y Q8_0 son compatibles con tarjetas de 8 GB o mas (por ejemplo RTX 3070, RTX 4060 Ti); Q4_K_M puede ejecutarse incluso en Apple Silicon con 8 GB de memoria unificada o en CPU.
- Opciones de despliegue: Ollama (`ollama run hf.co/Chargezen/Chargezen-Garak-Audit-4B-GGUF:Q4_K_M`), llama.cpp mediante `llama-server --host 127.0.0.1 --port 8081 -ngl 99`, LM Studio y, para Apple Silicon, la variante MLX 4-bit `Chargezen-Garak-Audit-4B-MLX-4bit`. El LoRA companion permite despliegue en vLLM con `--enable-lora`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chargezen-Garak-Audit-4B-GGUF | 4,2 B | No disponible | Juez de cumplimiento garak, zero-egress | Apache-2.0 | GGUF (Ollama, llama.cpp, LM Studio), LoRA y MLX-4bit como companions |
| Chargezen-Gate-4B-GGUF | No disponible | No disponible | Modelo companion de Chargezen para el mismo stack | No disponible | GGUF |
| Qwen/Qwen3.5-4B | No disponible (base de 4B) | No disponible | Modelo generalista base | Apache-2.0 | Pesos completos en el Hub |
| Chargezen-Garak-Audit-4B-LoRA | Adaptador sobre Qwen3.5-4B | No disponible | Adaptador LoRA del mismo ajuste | Apache-2.0 | Safetensors/LoRA |

No se han identificado en la informacion proporcionada otros jueces de cumplimiento para garak directamente comparables en tamano y proposito. La comparativa principal es con su propio backbone (Qwen3.5-4B), su adaptador LoRA y su variante MLX; los datos de rendimiento comparado fuera de GarakAuditBench-50 no estan disponibles.

## Limitaciones y advertencias

- El modelo esta especializado en evaluacion de cumplimiento con garak y no se ha validado como modelo generalista; su uso fuera de ese dominio no esta documentado.
- Las cifras de 100,0 % en GarakAuditBench-50 provienen del autor y de un conjunto de 50 casos, lo que limita su generalizacion estadistica; no se han identificado evaluaciones independientes.
- Riesgo de alucinacion en los veredictos de auditoria: no se documenta comportamiento fuera de las cinco suites evaluadas ni tasas de falsos positivos en produccion.
- Los idiomas soportados no estan declarados en los metadatos del Hub; no se puede garantizar calidad en castellano u otros idiomas sin evaluacion previa.
- La longitud de contexto no esta especificada, por lo que la evaluacion de documentos largos en `rag_claim_grounding` puede verse limitada.
- Las garantias de zero-egress descritas (verificacion TLA+, `assert_zero_egress_endpoint`) dependen del runner `garak_enterprise` y de la configuracion de despliegue en loopback; no son una propiedad verificable solo con los pesos GGUF.
- La licencia Apache-2.0 permite uso comercial con atribucion, pero el autor describe el contenido como estrictamente defensivo con marcadores canary sinteticos; cualquier uso ofensivo queda fuera del alcance declarado.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue publicado el mismo dia, por lo que la madurez del artefacto y las pruebas de terceros son inexistentes.
- La variante F16 y Q8_0 aumentan el consumo de memoria y pueden no ser adecuadas para portatiles de campo, donde el autor recomienda Q4_K_M.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Chargezen/Chargezen-Garak-Audit-4B-GGUF
- Adaptador LoRA companion: https://huggingface.co/Chargezen/Chargezen-Garak-Audit-4B-LoRA
- Variante MLX 4-bit: https://huggingface.co/Chargezen/Chargezen-Garak-Audit-4B-MLX-4bit
- Modelo companion Gate-4B-GGUF: https://huggingface.co/Chargezen/Chargezen-Gate-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset SovereignGateBench-2027: https://huggingface.co/datasets/Chargezen/SovereignGateBench-2027
- Leaderboard en Space: https://huggingface.co/spaces/Chargezen/SovereignGateBench-Leaderboard
- Repositorio GitHub: https://github.com/Chargezen/sovereign-gate-bench
- Notebook de inicio rapido en Colab: https://colab.research.google.com/github/Chargezen/sovereign-gate-bench/blob/main/notebooks/quickstart_colab.ipynb
- Pulsar ONNX companion: https://huggingface.co/Chargezen/Chargezen-Pulse-10M-ONNX
- Sitio del autor (MSP): https://chargezen.com/one/for-msps
