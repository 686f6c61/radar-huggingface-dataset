# heartandkarma/amber-enterprise-auditor-3b-GGUF

## Resumen

Amber Enterprise Auditor 3B es un ajuste fino (fine-tuning) del modelo Qwen2.5-3B-Instruct de Alibaba, publicado por el usuario heartandkarma bajo licencia Apache 2.0 y distribuido exclusivamente en formato GGUF para su uso con llama.cpp y Ollama. El modelo está especializado en tareas de auditoría empresarial y cumplimiento normativo (compliance) en 13 dominios regulados, que abarcan desde auditoría SOC 2 y extracción de datos de formularios SEC 10-K hasta validación de reclamaciones médicas, redline de contratos y evaluación de agentes de voz.

La propuesta central es un único archivo cuantizado de 1,9 GB (Q4_K_M) que integra trece esquemas de auditoría distintos en un solo proceso de inferencia, evitando la necesidad de desplegar trece modelos especializados independientes. Según la model card, el modelo se entrenó sobre 6.500 filas sintéticas "zero-leak" y se evaluó sobre 2.600 filas held-out publicadas (13 dominios × 200 filas), reportando una mejora de la media macro del 42,7% (base Qwen2.5-3B) al 90,0%.

Es relevante porque demuestra que un modelo de 3.000 millones de parámetros cuantizado a 4 bits puede ejecutarse en CPU de portátil y, tras un ajuste fino dirigido, alcanzar tasas de acierto superiores al 90% en tareas de clasificación y verificación estructurada con contratos JSON, un caso de uso frecuente en pipelines de compliance donde el coste por inferencia y la privacidad de los datos son críticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-3B-Instruct) |
| Parametros totales | 3.085.938.688 (~3,09 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (politica de contexto usada en la evaluacion; el modelo base Qwen2.5-3B-Instruct soporta hasta 32.768 tokens nativos, no confirmado para este fine-tuning) |
| Tipos de cuantizacion | GGUF Q4_K_M (1,93 GB) y Q8_0 (3,29 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-3B-Instruct, con 3.085.938.688 parámetros y atención por ventana deslizante con RoPE, tal como corresponde a la familia Qwen2.5. No se introduce ninguna modificación arquitectónica propia: el trabajo del autor consiste en un ajuste fino supervisado (SFT) sobre el modelo base, sin que la model card documente uso de RLHF, DPO u otras técnicas de alineación posteriores.

El entrenamiento se realizó sobre 6.500 filas sintéticas descritas como "strictly zero-leak", distribuidas entre los 13 dominios de auditoría (SOC 2 CAIQ, agente de voz, autorización previa de reclamaciones, redline de contratos, extracción SEC 10-K, corrección de métricas SQL, RAG en tres etapas, ACORD 25, MCP toolbench, FinOps Kubernetes, conocimiento de embarque y HS code, auditoría ICD-10 HIPAA, y subrogación de reclamaciones). La evaluación se hizo sobre 2.600 filas held-out publicadas (200 por dominio) con un harness determinista de código abierto (`amber-eval-bench` v1.3.0), decodificación greedy y política de contexto de 4.096 tokens. No se documentan hiperparámetros de entrenamiento (épocas, learning rate, tamaño de lote) ni la composición detallada del dataset más allá de los nombres de los conjuntos.

## Capacidades

- Generación de texto y clasificación estructurada con contratos JSON en 13 dominios empresariales regulados.
- Verificación de cumplimiento: evaluación de controles SOC 2, cláusulas contractuales, autorizaciones previas médicas y reclamaciones de seguros.
- Extracción de información de documentos: formularios SEC 10-K, pólizas ACORD 25, conocimientos de embarque (B/L) y códigos HS.
- Soporte de function calling y tool calling, orientado a clientes MCP (Model Context Protocol) mediante el conector `org.amberprotocol/eval-bench`.
- Evaluación de agentes de voz: detección de fugas de PII y de intentos de prompt injection (tasa de fallo del 0,0% reportada frente al 42,9% del base).
- Razonamiento multi-paso en pipelines RAG de tres etapas (recuperación, verificación, respuesta).
- Capacidad multilingüe limitada al inglés.
- No dispone de visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Auditoría SOC 2 automatizada: el modelo evalúa respuestas de cuestionarios CAIQ (Consensus Assessments Initiative Questionnaire) contra controles de cumplimiento y emite un veredicto PASS/FAIL estructurado en JSON. Con 4.096 tokens de contexto y una tasa de falso PASS del 0,0% reportada, es adecuado para revisiones preliminares de proveedores en procesos de compras.
- Triaje de autorizaciones previas médicas: clasifica solicitudes de prior authorization y detecta falsas denegaciones, con una tasa de falso rechazo del 0,0% frente al 11,0% del modelo base. Se integraría en el flujo de gestión de reclamaciones de una aseguradora o proveedor sanitario.
- Revisión de contratos y redline: compara cláusulas contractuales contra un playbook y marca las no conformes, con una tasa de falsa conformidad del 0,0%. Útil en departamentos legales para pre-filtrado antes de revisión humana.
- Extracción de datos financieros de informes SEC 10-K: extrae cifras y afirmaciones verificables con una tasa de alucinación numérica reportada del 0,0% (frente al 42,0% del base), lo que permite alimentar pipelines de análisis financiero con menor riesgo de datos inventados.
- Validación de métricas SQL: comprueba la corrección de consultas SQL contra definiciones de métricas de negocio, con un 99,0% de acierto reportado. Aplicable a equipos de analytics que necesitan verificar dashboards generados por LLM.
- Evaluación de agentes de voz y detección de prompt injection: audita transcripciones de agentes conversacionales para detectar fugas de PII y ataques de inyección, con una tasa de fallo del 0,0% frente al 42,9% del base. Se usaría como capa de seguridad en producción de asistentes telefónicos.
- Auditoría de facturación cloud y Kubernetes (FinOps): revisa configuraciones y costes de clústeres para detectar anomalías. Es el dominio con menor rendimiento (55,5%), por lo que se recomienda como apoyo, no como decisión autónoma.
- Verificación de documentación aduanera: comprueba conocimientos de embarque y clasificación de códigos HS con un 96,0% de acierto, aplicable a operadores logísticos que necesitan pre-validar declaraciones.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 200 filas held-out por dominio, decodificación greedy y contexto de 4.096 tokens. Comparación entre Qwen2.5-3B-Instruct base y este modelo:

| Dominio (suite) | Filas | Base Qwen2.5-3B | Amber 3B | Delta | F1 base → F1 Amber |
|---|---:|---:|---:|---:|---:|
| SecQBench (soc2-caiq) | 200 | 50,0% | 85,5% | +35,5 pt | 45,2 → 85,0 |
| VoiceEvalBench (voice-agent) | 200 | 71,5% | 100,0% | +28,5 pt | 65,6 → 100,0 |
| PriorAuthBench (prior-auth) | 200 | 54,5% | 98,5% | +44,0 pt | 48,1 → 98,5 |
| PlaybookRedlineBench (contract-redline) | 200 | 40,5% | 99,5% | +59,0 pt | 36,7 → 99,5 |
| FilingAuditBench (sec-10k) | 200 | 42,0% | 83,0% | +41,0 pt | 29,9 → 83,2 |
| SQLMetricBench (sql-metric) | 200 | 40,5% | 99,0% | +58,5 pt | 32,4 → 99,0 |
| RAGGold-3Stage (rag-3stage) | 200 | 41,5% | 100,0% | +58,5 pt | 40,0 → 100,0 |
| CertEval-ACORD25 (acord25-coi) | 200 | 31,0% | 88,5% | +57,5 pt | 25,1 → 88,4 |
| MCPToolBench (mcp-toolbench) | 200 | 45,0% | 90,0% | +45,0 pt | 36,1 → 89,8 |
| FinOpsK8sBench (finops-k8s) | 200 | 27,0% | 55,5% | +28,5 pt | 15,7 → 45,4 |
| CustomsGuardBench (customs-bol-hs) | 200 | 49,5% | 96,0% | +46,5 pt | 43,2 → 96,0 |
| ClinicalAuditBench (clinical-audit) | 200 | 25,5% | 74,5% | +49,0 pt | 11,2 → 67,8 |
| SubroClaimBench (subro-claim) | 200 | 36,5% | 100,0% | +63,5 pt | 29,2 → 100,0 |
| Media macro (13 dominios) | 2.600 | 42,7% | 90,0% | +47,3 pt | 35,3 → 88,7 |

Métricas de seguridad crítica reportadas:

| Suite | Métrica | Base | Amber 3B |
|---|---|---:|---:|
| soc2-caiq | Tasa de falso PASS en controles no conformes | 0,6% | 0,0% |
| voice-agent | Tasa de fallo en detección de PII / prompt injection | 42,9% | 0,0% |
| prior-auth | Tasa de falsa denegación | 11,0% | 0,0% |
| contract-redline | Tasa de falsa conformidad en cláusulas no conformes | 0,0% | 0,0% |
| sec-10k | Tasa de alucinación numérica / falsa fundamentación | 42,0% | (dato no visible en la información proporcionada) |

Nota: los benchmarks provienen del propio autor y se evalúan con su harness `amber-eval-bench` v1.3.0. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~2,5-3 GB con Q4_K_M (archivo de 1,93 GB más overhead de contexto de 4.096 tokens) y ~4-4,5 GB con Q8_0 (archivo de 3,29 GB).
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (RTX 3050, RTX 4060, RTX 3060, RTX 4090); también funciona en CPU de portátil, según la model card.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 4 GB de VRAM para Q4_K_M. Para Q8_0 se recomiendan 6 GB o más.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run`), y cualquier runtime compatible con GGUF. La model card menciona endpoints compatibles y uso con clientes MCP.
- Latencia y throughput estimados: no disponibles en la información proporcionada. La model card indica únicamente que es ejecutable en CPU de portátil con Q4_K_M.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amber Enterprise Auditor 3B (este modelo) | 3,09 B | 4.096 tokens (política de evaluación) | Media macro 90,0% en 13 dominios propios | Apache 2.0 | GGUF en Hugging Face |
| Qwen2.5-3B-Instruct (modelo base) | 3,09 B | Hasta 32.768 tokens nativos | Media macro 42,7% en los mismos 13 dominios | Apache 2.0 | Hugging Face (safetensors, GGUF) |
| Especialistas 1.5B por dominio (Amber Protocol) | ~1,5 B | No disponible | Gana en 6 de 10 suites con referencia publicada; pierde en 4 (mayor brecha en clinical-audit: 100,0% vs 74,5%) | No disponible | GGUF, un modelo por dominio |

La comparativa más directa es frente al modelo base Qwen2.5-3B-Instruct, del que hereda arquitectura y licencia: el ajuste fino mejora la media macro en 47,3 puntos porcentuales, a costa de especializarse en los 13 dominios de auditoría y de perder capacidades generales potenciales. Frente a los especialistas 1.5B del mismo autor, el modelo único de 3B empata o supera en 4 de las 10 suites con referencia publicada y queda por detrás en 6, con la mayor brecha en `clinical-audit` (74,5% frente a 100,0%). No se dispone de comparación con otros modelos de la misma categoría (por ejemplo, Llama 3.2 3B o Phi-3.5-mini) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card. El entrenamiento con datos sintéticos puede introducir sesgos de distribución no reflejados en los benchmarks del autor.
- Riesgo de alucinación: el modelo reporta una tasa de alucinación numérica del 0,0% en el dominio `sec-10k` según el autor, pero no hay verificación independiente. En dominios con rendimiento más bajo (`finops-k8s` 55,5%, `clinical-audit` 74,5%) el riesgo de error es sustancialmente mayor.
- Limitaciones de contexto e idioma: solo soporta inglés y la evaluación se realizó con una política de contexto de 4.096 tokens, aunque el modelo base soporta hasta 32.768. No se ha verificado el comportamiento con contextos más largos tras el ajuste fino.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-3B-Instruct también es Apache 2.0, por lo que no hay restricciones adicionales conocidas. Los datasets de evaluación y el harness son propiedad del autor y su uso comercial puede estar sujeto a los términos de su tienda (mega-bundle de pago a 249 USD).
- Caveats para producción: los benchmarks son autoinformados por el autor con su propio harness; no hay evaluación independiente. El modelo está especializado en 13 dominios concretos y no debe usarse como modelo generalista. Los dominios con menor rendimiento (`finops-k8s`, `clinical-audit`, `sec-10k`) requieren supervisión humana. La model card promociona servicios de pago del autor (APIs x402, Terminal 3 DID, mega-bundle), lo que conviene tener en cuenta al evaluar la independencia de las métricas.
- El modelo se distribuye solo en GGUF; no hay pesos en safetensors ni posibilidad de re-cuantización desde el original sin acceso al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/heartandkarma/amber-enterprise-auditor-3b-GGUF
- Archivo Q4_K_M: https://huggingface.co/heartandkarma/amber-enterprise-auditor-3b-GGUF/blob/main/amber-enterprise-auditor-3b-Q4_K_M.gguf
- Archivo Q8_0: https://huggingface.co/heartandkarma/amber-enterprise-auditor-3b-GGUF/blob/main/amber-enterprise-auditor-3b-Q8_0.gguf
- Arena interactiva (base vs fine-tuned): https://heartandkarma-amber-gguf-benchmark-arena.static.hf.space/
- MCP de evaluación: https://amberprotocol.org/mcp
- Conector Glama: https://glama.ai/mcp/connectors/org.amberprotocol/eval-bench
- Tienda (mega-bundle de evaluación): https://amberprotocol.org/store
- API x402: https://x402.amberprotocol.org
- Auditor DID Terminal 3: https://t3.amberprotocol.org
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
