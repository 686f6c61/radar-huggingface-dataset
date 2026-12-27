# Chargezen/Chargezen-10K-Forensics-4B-GGUF

## Resumen

Chargezen-10K-Forensics-4B-GGUF es una cuantización en formato GGUF de un ajuste LoRA de rango 24 sobre Qwen/Qwen3.5-4B, desarrollado por Chargezen para auditar forense y automáticamente notas al pie de formularios SEC 10-K. El modelo convierte párrafos de divulgación contable en inglés (US GAAP / Non-GAAP) en salidas JSON estructuradas que incluyen clasificación forense, acción de auditoría, estado de reconciliación aritmética, discrepancia en puntos básicos y un resumen sin cifras inventadas.

El problema que resuelve es concreto: pedir a un modelo de 4B sin adaptar que haga aritmética decimal sobre notas al pie de un 10-K provoca errores de suma en puntos básicos y parafraseo de cifras redondeadas. La solución combina un hook determinista de aritmética XBRL (`[COMPUTED_XBRL_ARITHMETIC_FACTS]`) con un post-entrenamiento LoRA que calibra umbrales de política (`FLAG_ANALYST_REVIEW` frente a `HOLD_DISCREPANCY`) y la citación literal de números. Según la model card, la precisión exacta en el split de test CIK-disjoint de `SecFootnoteForensicsBench-2027` (`n = 60`) pasa del 8,33 % (base sin adaptar) al 73,33 % con el modelo ajustado.

Su relevancia práctica radica en el despliegue local sin salida de datos: se distribuye en Q4_K_M (2,55 GiB) y Q8_0 (4,17 GiB), ejecutable con un solo comando en Ollama o llama.cpp, lo que permite triaje de notas al pie en un portátil sin exponer borradores previos a la presentación a APIs externas. Está acotado a párrafos de nota al pie en inglés de entre 145 y 740 caracteres y no constituye una opinión de auditoría CPA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen/Qwen3.5-4B, ajustado con LoRA de rango 24) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (2,55 GiB) y Q8_0 (4,17 GiB); formato GGUF |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con Ollama y llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de 4.205.751.296 parámetros, y se post-entrena con LoRA de rango 24 sobre 480 divulgaciones de notas al pie de formularios SEC 10-K. El ajuste emplea prompting enmascarado (`masked-prompt LoRA fine-tuning`) durante 100 iteraciones, reduciendo la pérdida de validación de 0,8911 a 0,0244 (-97,26 %) en 5,67 minutos sobre un Apple M5 Pro con 14,08 GB de memoria Metal en pico.

Los datos proceden de dos fuentes: la API `companyfacts` de XBRL de SEC EDGAR (dominio público de EE. UU.), con partidas US-GAAP de más de 40 registrantes públicos (Revenues, CostOfGoodsAndServicesSold, ResearchAndDevelopmentExpense, SellingGeneralAndAdministrativeExpense, OperatingIncomeLoss, NetIncomeLoss, ShareBasedCompensation, DepreciationDepletionAndAmortization, NetCashProvidedByUsedInOperatingActivities), y párrafos de notas al pie del Item 8 de formularios 10-K reales del dataset `TeraflopAI/SEC-EDGAR` (Apache 2.0). El benchmark de evaluación es `Chargezen/SecFootnoteForensicsBench-2027`, con split de test CIK-disjoint de 60 divulgaciones.

La innovación técnica destacable está en la exportación: para evitar la corrupción de RMSNorm y Conv1D al convertir pesos fundidos de MLX a GGUF, se "des-sanean" los 81 tensores RMSNorm (offset de -1,0) y se transponen los 24 pesos `conv1d` antes de ejecutar `convert_hf_to_gguf.py` y `llama-quantize`. La validación posterior incluye comprobaciones duales con `llama-simple`: retención de conocimiento general (verificación de "Paris": True) y formato JSON de dominio.

## Capacidades

- Generación de texto en inglés orientada a auditoría forense de notas al pie de formularios SEC 10-K.
- Salida estructurada en JSON con los campos `forensic_class`, `audit_action`, `arithmetic_reconciled`, `discrepancy_bps` y `summary`.
- Razonamiento aritmético asistido por el hook determinista `[COMPUTED_XBRL_ARITHMETIC_FACTS]`, que interpreta cifras precalculadas de XBRL.
- Clasificación de política de auditoría: distinción entre `FLAG_ANALYST_REVIEW` (requiere revisión) y `HOLD_DISCREPANCY` (discrepancia a retener).
- Citación literal de cifras: el modelo rechaza inventar números fuera del texto proporcionado y de los hechos calculados.
- Cálculo y reporte de discrepancias en puntos básicos (`discrepancy_bps`) con tolerancia ±2 bps.
- Compatibilidad conversacional y de endpoints (tags `conversational`, `endpoints_compatible`).
- Compatibilidad nativa con Ollama y llama.cpp para despliegue local.
- No se documenta soporte de tool calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Triaje de notas al pie en 10-K: el modelo recibe un párrafo de nota al pie (145-740 caracteres) junto con los hechos aritméticos XBRL precalculados y devuelve un JSON con clasificación forense y acción de auditoría, permitiendo a un analista priorizar divulgaciones sospechosas antes de la revisión manual.
- Conciliación aritmética automática de subtotales: el hook XBRL calcula la discrepancia en puntos básicos y el modelo valida si la nota al pie reconcilia con los hechos XBRL; es adecuado porque elimina el error de división mental de decimales típico del modelo base sin adaptar (que sube la precisión del 8,33 % al 30,00 % solo con el hook, y al 73,33 % con el ajuste).
- Detección de redondeos engañosos: el modelo cita verbatim las cifras presentes en el texto y marca como discrepancia cualquier parafraseo de cifras redondeadas ausentes en el filing, lo que reduce el riesgo de que un analista confíe en una cifra que no aparece en el documento.
- Pre-cribado local sin salida de datos: un analista puede ejecutar `ollama run hf.co/Chargezen/Chargezen-10K-Forensics-4B-GGUF:Q4_K_M` en su portátil y revisar borradores previos a la presentación sin enviarlos a APIs externas, cumpliendo con requisitos de confidencialidad pre-filing.
- Integración en pipelines de revisión de filings: la salida JSON con esquema validado (98,33 % de validez en la evaluación) permite encadenar elcribado con un gate INT8 ONNX como `Chargezen-GAAPDrift-12M-ONNX` (6,073 ms) para filtrar divergencias GAAP antes de escalar a revisión humana.
- Demo de navegador sin egreso: la Space `Chargezen/SEC-10K-Footnote-Forensics-and-XBRL-Reconciler` emplea el modelo para triaje interactivo de notas al pie directamente en el navegador, útil para formación de analistas o validación rápida de un filing concreto.
- Clasificación de acciones de auditoría en lote: el modelo devuelve `FLAG_ANALYST_REVIEW` frente a `HOLD_DISCREPANCY` con umbrales calibrados, lo que permite enrutar automáticamente cada nota al pie a la cola de revisión humana o a retención, reduciendo el volumen de revisión manual.

## Benchmarks y rendimiento

Ablación de tres vías sobre `SecFootnoteForensicsBench-2027`, split de test CIK-disjoint, `n = 60`, temperatura 0,0:

| Brazo de ablación | JSON schema válido | Precisión exacta forense + bps + 0 alucinación | Lift vs. brazo A (IC bootstrap 95 %) | McNemar exacto p vs. brazo C |
|---|---:|---:|---:|---:|
| Brazo A: Qwen3.5-4B sin adaptar (solo nota al pie) | 100,00 % | 8,33 % | baseline | 3,820e-11 |
| Brazo B: Qwen3.5-4B sin adaptar + `[COMPUTED_XBRL_ARITHMETIC_FACTS]` | 93,33 % | 30,00 % | +21,67 % | 1,060e-04 |
| Brazo C: LoRA post-entrenado + `[COMPUTED_XBRL_ARITHMETIC_FACTS]` | 98,33 % | 73,33 % | +65,00 % (IC 95 % [+51,67 %, +76,67 %]) | — |

El ajuste reduce la pérdida de validación de 0,8911 a 0,0244 (-97,26 %) en 5,67 minutos de entrenamiento (Apple M5 Pro, 14,08 GB de memoria Metal en pico). No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 2,55 GiB en Q4_K_M y 4,17 GiB en Q8_0 según los tamaños de los archivos GGUF publicados (el repo total ocupa 7,2 GB, suma de ambas cuantizaciones). La VRAM en ejecución será ligeramente superior por el contexto y la caché KV, que no se documentan.
- GPU recomendadas: no disponible en la information proporcionada. La model card documenta el ajuste en un Apple M5 Pro (14,08 GB de memoria Metal en pico), pero no especifica GPU objetivo para inferencia.
- Compatibilidad con GPU de consumo: con 2,55 GiB en Q4_K_M y 4,17 GiB en Q8_0, encaja holgadamente en GPU de consumo de 8 GB o más (por ejemplo, RTX 4060/4070/4090) y en Apple Silicon con memoria unificada; no se documentan pruebas específicas por modelo.
- Opciones de despliegue: Ollama (`ollama run hf.co/Chargezen/Chargezen-10K-Forensics-4B-GGUF:Q4_K_M`) y llama.cpp (`llama-cli -hf Chargezen/Chargezen-10K-Forensics-4B-GGUF:Q4_K_M`), con tag `endpoints_compatible`. También se referencia el gate INT8 ONNX `Chargezen/Chargezen-GAAPDrift-12M-ONNX` (6,073 ms) como componente complementario.
- Latencia y throughput: no disponible. No se documentan mediciones de latencia o tokens por segundo en inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chargezen-10K-Forensics-4B-GGUF (LoRA + hook XBRL) | 4.205.751.296 | no disponible | 73,33 % exacta (n = 60) | Apache 2.0 | GGUF, Ollama, llama.cpp |
| Qwen/Qwen3.5-4B sin adaptar (brazo A) | 4.205.751.296 | no disponible | 8,33 % exacta | según el modelo base (no disponible en la información) | disponible en Hugging Face |
| Qwen/Qwen3.5-4B + hook XBRL (brazo B) | 4.205.751.296 | no disponible | 30,00 % exacta | según el modelo base (no disponible en la información) | disponible en Hugging Face |
| Otros auditores forenses 10-K de 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa significativa se establece frente al propio modelo base y su variante con hook aritmético, que son los dos brazos documentados. No se han localizado alternativas de la misma categoría (auditoría forense de notas al pie de 10-K en GGUF de 4B) en la información proporcionada.

## Limitaciones y advertencias

- Alcance reducido: el modelo está acotado a párrafos de nota al pie en inglés de entre 145 y 740 caracteres; no cruza referencias con balances multi-página, puentes indirectos de flujo de caja ni calculation linkbases XBRL más allá de un párrafo.
- No es una opinión de auditoría CPA: debe utilizarse como pre-cribado de analista, no como dictamen legal o contable.
- Idiomas: solo inglés; no hay soporte documentado para otros idiomas, lo que limita su uso en filings no angloparlantes.
- Riesgo de alucinación: el modelo rechaza inventar cifras fuera del texto y de los hechos calculados, pero la evaluación de "cero alucinación numérica" se realizó específicamente en el benchmark de 60 divulgaciones; no hay garantía general fuera de ese dominio.
- Restricciones de licencia: Apache 2.0 permite uso comercial, sujeto a las obligaciones de atribución de la licencia; el modelo base Qwen/Qwen3.5-4B tiene su propia licencia que debe verificarse por separado antes de producción.
- Cadena de exportación delicada: la conversión requirió des-sanear los 81 tensores RMSNorm (offset de -1,0) y transponer los 24 pesos `conv1d`; re-cuantizaciones o re-exportaciones sin seguir este procedimiento pueden corromper pesos.
- Datos de la model card muy recientes: el repositorio tiene 0 descargas y 0 likes en la fecha de consulta, lo que impide estimar la adopción y la robustez comunitaria del modelo.
- Sin datos de longitud de contexto, latencia ni throughput publicados: estos parámetros deben medirse en el despliegue objetivo antes de planificar capacidad.

## Enlaces

- Hugging Face: https://huggingface.co/Chargezen/Chargezen-10K-Forensics-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de evaluación: https://huggingface.co/datasets/Chargezen/SecFootnoteForensicsBench-2027
- Dataset de origen de filings: https://huggingface.co/datasets/TeraflopAI/SEC-EDGAR
- Gate ONNX complementario: https://huggingface.co/Chargezen/Chargezen-GAAPDrift-12M-ONNX
- Space demo: https://huggingface.co/spaces/Chargezen/SEC-10K-Footnote-Forensics-and-XBRL-Reconciler
- API XBRL de la SEC: https://data.sec.gov/api/xbrl/companyfacts/
