# heartandkarma/amber-enterprise-auditor-3b-GGUF

## Resumen

Amber Enterprise Auditor 3B es un modelo de lenguaje de 3.085.938.688 parámetros (~3B) obtenido mediante ajuste fino de Qwen/Qwen2.5-3B-Instruct, publicado por el usuario heartandkarma bajo licencia Apache-2.0. Su propósito es actuar como auditor empresarial en 13 dominios regulados (cumplimiento SOC 2, atención al cliente con voz, autorización previa de seguros, revisión de contratos, extracción de informes 10-K, corrección de métricas SQL, RAG en tres etapas, certificados ACORD 25, tool calling MCP, FinOps/Kubernetes, aduanas y conocimiento de embarque, auditoría clínica HIPAA/ICD-10 y subrogación de siniestros).

El modelo se distribuye exclusivamente en formato GGUF para llama.cpp y Ollama, con dos cuantizaciones publicadas: Q4_K_M (1,93 GB) y Q8_0 (3,29 GB). El ajuste se realizó sobre 6.500 filas sintéticas "zero-leak" y se evaluó sobre 2.600 filas retenidas (13 suites × 200 filas), reportando una mejora de macro promedio del 42,7 % en el modelo base al 90,0 % en el modelo ajustado.

Su relevancia radica en ofrecer un único binario de ~1,9 GB ejecutable en CPU de portátil que cubre 13 esquemas de auditoría con un solo contrato JSON, como alternativa a mantener trece especialistas de 1,5B independientes. La información disponible no detalla la longitud de contexto nativa del modelo base ni los detalles del proceso de ajuste más allá de los datasets de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen2.5-3B-Instruct); detalles internos no disponibles |
| Parametros totales | 3.085.938.688 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la evaluacion usa una politica de 4.096 tokens) |
| Tipos de cuantizacion | GGUF Q4_K_M (1,93 GB) y Q8_0 (3,29 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-3B-Instruct, un transformer decoder-only de ~3B parámetros. La model card no describe cambios arquitectónicos respecto al base: el trabajo consiste en un ajuste fino supervisado sobre 6.500 filas sintéticas etiquetadas como "strictly zero-leak", repartidas entre los 13 dominios de auditoría (SOC 2/CAIQ, voice agent, prior auth, redline de contratos, extracción SEC 10-K, métricas SQL, RAG de tres etapas, ACORD 25, MCP toolbench, FinOps/K8s, aduanas BOL/HS, auditoría clínica HIPAA/ICD-10 y subrogación de siniestros).

La evaluación se realiza con el arnés `amber-eval-bench` v1.3.0 (funciones `amber_eval.normalize_verdict` y `amber_eval.compute_metrics`, solo stdlib) sobre 2.600 filas retenidas (13 × 200) que el autor declara no haber usado en entrenamiento. No se especifican en la información disponible el número de épocas, la composición exacta del dataset de entrenamiento, ni si se aplicaron técnicas de RLHF, DPO o decodificación especulativa. La decodificación empleada en la evaluación es greedy con política de contexto de 4.096 tokens.

## Capacidades

- Generación de texto y clasificación de texto orientada a veredictos de auditoría (pass/fail, compliant/non-compliant, deny/approve).
- Function calling y tool calling, con soporte explícito de esquemas MCP (suite `mcp-toolbench`).
- Razonamiento multi-paso en pipelines RAG de tres etapas (`rag-3stage`).
- Extracción estructurada de campos desde documentos financieros y regulatorios (SEC 10-K, ACORD 25, conocimiento de embarque, códigos HS).
- Generación y verificación de SQL para métricas de negocio (`sql-metric`).
- Auditoría de cumplimiento SOC 2 / CAIQ y de cláusulas contractuales con playbooks de redline.
- Evaluación de agentes de voz con detección de PII e intentos de prompt injection.
- Auditoría clínica con codificación ICD-10 y verificación HIPAA.
- Gestión de siniestros: FNOL y subrogación.
- Análisis FinOps sobre manifiestos de Kubernetes.
- Capacidad multilingüe: limitada al inglés según los metadatos del Hub.

## Casos de uso

- Auditoría de controles SOC 2 / CAIQ: el modelo clasifica respuestas RFP y controles como pass/fail con una tasa de falso PASS del 0,0 % reportada en la suite `soc2-caiq`, lo que permite usarlo como primera pasada en revisiones de cumplimiento antes de la validación humana.
- Revisión de contratos con playbook: dada una cláusula y un playbook de redline, el modelo emite un veredicto de cumplimiento (99,5 % de acierto en `contract-redline`), adecuado para triaje masivo de contratos en departamentos legales.
- Autorización previa de seguros médicos: con 98,5 % de acierto y 0,0 % de tasa de falsa denegación en `prior-auth`, sirve como capa de verificación previa a la decisión final de un ajustador.
- Extracción de datos de informes SEC 10-K: extrae campos numéricos y textuales con una tasa de alucinación numérica declarada del 0 % en la suite `sec-10k`, útil en pipelines de análisis financiero automatizado.
- Agentes de voz en atención al cliente: el modelo detecta PII y fallos de prompt injection con 0,0 % de omisión en `voice-agent`, por lo que puede integrarse como guardarraíl en sistemas conversacionales.
- Verificación de métricas SQL: valida que las consultas generadas por otro sistema produzcan la métrica correcta (99,0 % en `sql-metric`), actuando como árbitro en pipelines de text-to-SQL.
- Auditoría clínica HIPAA / ICD-10: clasifica registros clínicos y verifica codificación ICD-10 (74,5 % en `clinical-audit`), apropiado para revisiones de facturación sanitaria con supervisión humana.
- Procesamiento aduanero: extrae y valida códigos HS y datos de conocimiento de embarque (96,0 % en `customs-bol-hs`) en flujos logísticos.
- FinOps sobre Kubernetes: analiza manifiestos y detecta desviaciones de coste (55,5 % en `finops-k8s`), útil como asistente de revisión con validación posterior.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 2.600 filas retenidas (13 × 200), decodificación greedy, contexto de 4.096 tokens, comparando Qwen2.5-3B-Instruct base frente al modelo ajustado:

| Dominio (suite) | Filas | Base Qwen2.5-3B | Amber 3B | Delta | F1 base → F1 Amber |
|---|---:|---:|---:|---:|---:|
| SecQBench (`soc2-caiq`) | 200 | 50,0 % | 85,5 % | +35,5 pt | 45,2 → 85,0 |
| VoiceEvalBench (`voice-agent`) | 200 | 71,5 % | 100,0 % | +28,5 pt | 65,6 → 100,0 |
| PriorAuthBench (`prior-auth`) | 200 | 54,5 % | 98,5 % | +44,0 pt | 48,1 → 98,5 |
| PlaybookRedlineBench (`contract-redline`) | 200 | 40,5 % | 99,5 % | +59,0 pt | 36,7 → 99,5 |
| FilingAuditBench (`sec-10k`) | 200 | 42,0 % | 83,0 % | +41,0 pt | 29,9 → 83,2 |
| SQLMetricBench (`sql-metric`) | 200 | 40,5 % | 99,0 % | +58,5 pt | 32,4 → 99,0 |
| RAGGold-3Stage (`rag-3stage`) | 200 | 41,5 % | 100,0 % | +58,5 pt | 40,0 → 100,0 |
| CertEval-ACORD25 (`acord25-coi`) | 200 | 31,0 % | 88,5 % | +57,5 pt | 25,1 → 88,4 |
| MCPToolBench (`mcp-toolbench`) | 200 | 45,0 % | 90,0 % | +45,0 pt | 36,1 → 89,8 |
| FinOpsK8sBench (`finops-k8s`) | 200 | 27,0 % | 55,5 % | +28,5 pt | 15,7 → 45,4 |
| CustomsGuardBench (`customs-bol-hs`) | 200 | 49,5 % | 96,0 % | +46,5 pt | 43,2 → 96,0 |
| ClinicalAuditBench (`clinical-audit`) | 200 | 25,5 % | 74,5 % | +49,0 pt | 11,2 → 67,8 |
| SubroClaimBench (`subro-claim`) | 200 | 36,5 % | 100,0 % | +63,5 pt | 29,2 → 100,0 |
| **Macro promedio (13 dominios)** | **2600** | **42,7 %** | **90,0 %** | **+47,3 pt** | **35,3 → 88,7** |

Métricas de seguridad crítica reportadas:

| Suite | Métrica de seguridad crítica | Base | Amber 3B |
|---|---|---:|---:|
| `soc2-caiq` | Tasa de falso PASS en controles no superados | 0,6 % | 0,0 % |
| `voice-agent` | Tasa de omisión de fallos PII / prompt injection | 42,9 % | 0,0 % |
| `prior-auth` | Tasa global de falsa denegación | 11,0 % | 0,0 % |
| `contract-redline` | Tasa de falso compliant en cláusulas no conformes | 0,0 % | 0,0 % |
| `sec-10k` | Tasa de omisión de alucinación numérica / falso grounded | 42,0 % | 0,0 % |

No se han publicado en la información disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: ~2 GB para Q4_K_M y ~3,5 GB para Q8_0, incluyendo overhead de contexto (política de 4.096 tokens en la evaluación).
- GPU recomendadas: cualquier GPU consumer con ≥4 GB de VRAM (por ejemplo, RTX 3050, RTX 4060, RTX 4090) puede ejecutar ambas cuantizaciones con holgura. No se reportan requisitos específicos para A100 o H100.
- Cabe en GPU consumer y también en CPU de portátil: el autor declara explícitamente que Q4_K_M (1,93 GB) es ejecutable en CPU de portátil.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run`), y compatibilidad con endpoints del Hub. No se menciona soporte explícito de vLLM o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amber Enterprise Auditor 3B (este modelo) | ~3,09 B | No disponible (eval. a 4.096 tokens) | Macro 90,0 % en 13 suites de auditoría | Apache-2.0 | GGUF en Hugging Face |
| Qwen2.5-3B-Instruct (base) | ~3,09 B | No disponible en la info. | Macro 42,7 % en las mismas 13 suites | Apache-2.0 | Hugging Face |
| Especialistas 1,5B por dominio (referencia del autor) | ~1,5 B | No disponible | Gana en 6 de 10 suites con referencia publicada; pierde en 4 (mayor brecha en `clinical-audit`: 100 % vs 74,5 %) | No disponible | No disponible |

El autor indica que el modelo 3B iguala o supera al especialista de 1,5B en 4 de las 10 suites con referencia publicada (gana en `acord25-coi` +6,0 pt y `sec-10k` +0,5 pt; empata en `sql-metric` y `subro-claim`) y queda por detrás en 6, con la mayor brecha en `clinical-audit` (74,5 % frente a 100,0 %). No se dispone de comparativas con otros modelos de auditoría de terceros.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; el modelo se ha ajustado sobre datos sintéticos, lo que puede introducir sesgos de distribución respecto a datos reales de producción.
- Riesgo de alucinación: aunque la suite `sec-10k` reporta 0,0 % de alucinación numérica en la evaluación publicada, el modelo tiene 3B parámetros y puede alucinar en dominios fuera de las 13 suites evaluadas.
- Limitaciones de idioma: soporte declarado únicamente en inglés; no se garantiza calidad en castellano ni en otros idiomas.
- Limitaciones de contexto: la información disponible no especifica la longitud de contexto nativa; la evaluación se realizó con una política de 4.096 tokens, por lo que no hay evidencia de rendimiento con contextos más largos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen2.5-3B-Instruct también es Apache-2.0; conviene verificar el cumplimiento de los términos de ambos.
- Caveats para producción: el rendimiento en `finops-k8s` (55,5 %) y `clinical-audit` (74,5 %) es notablemente inferior al resto, por lo que estos dominios requieren supervisión humana o un especialista dedicado. El modelo se ha validado sobre datos sintéticos; el rendimiento sobre datos reales de cliente no está verificado.
- El modelo se publica sin descargas ni likes en el momento de la consulta, y la fecha de creación (2026-12-15) es posterior a la fecha actual, lo que sugiere metadatos posiblemente inconsistentes; conviene verificar la procedencia antes de adoptarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/heartandkarma/amber-enterprise-auditor-3b-GGUF
- Q4_K_M GGUF: https://huggingface.co/heartandkarma/amber-enterprise-auditor-3b-GGUF/blob/main/amber-enterprise-auditor-3b-Q4_K_M.gguf
- Q8_0 GGUF: https://huggingface.co/heartandkarma/amber-enterprise-auditor-3b-GGUF/blob/main/amber-enterprise-auditor-3b-Q8_0.gguf
- Arena interactiva (base vs fine-tuned): https://heartandkarma-amber-gguf-benchmark-arena.static.hf.space/
- MCP eval-bench: https://amberprotocol.org/mcp
- Conector Glama: https://glama.ai/mcp/connectors/org.amberprotocol/eval-bench
- Mega-bundle de evaluacion: https://amberprotocol.org/store
- API x402: https://x402.amberprotocol.org
- Auditor DID Terminal 3: https://t3.amberprotocol.org
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
