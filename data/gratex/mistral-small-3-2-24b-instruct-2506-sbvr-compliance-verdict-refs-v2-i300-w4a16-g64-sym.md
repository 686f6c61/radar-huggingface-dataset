# gratex/Mistral-Small-3.2-24B-Instruct-2506-sbvr-compliance-verdict-refs-v2-i300-W4A16-g64-sym

## Resumen

Este artefacto es la cuantización de 4 bits (W4A16) del modelo de veredictos de cumplimiento SBVR `gratex/Mistral-Small-3.2-24B-Instruct-2506-sbvr-compliance-verdict-refs-v2-i300`, un fine-tune de Mistral-Small-3.2-24B-Instruct-2506 orientado a evaluar reglas de negocio expresadas en SBVR (Semantics of Business Vocabulary and Business Rules). El modelo decide entre tres estados —PASSED, FAILED o UNRESOLVABLE— y está entrenado para no aprobar ni suspender una regla sin evidencia suficiente en el contexto: un FAILED exige prueba positiva de la violación y la evidencia ambigua o incompleta se deriva a UNRESOLVABLE. Además, el razonamiento debe citar los documentos fuente y las citas literales que sustentan la decisión.

La relevancia práctica de esta versión radica en su huella de memoria: al aplicar cuantización W4A16 con grupo de 64 y simétrica en formato `compressed-tensors` pack-quantized, el repositorio pasa de unos 48,0 GB en bf16 a 15,4 GB, aproximadamente una cuarta parte, manteniendo el rendimiento agregado (61,24 % frente a 61,45 % del modelo de 16 bits, una diferencia de −0,2 puntos porcentuales). En la evaluación de patrones irresolubles de 1432 ítems, la versión cuantizada alcanza el 93,37 % frente al 88,55 % del original (+4,8 pp), con mejora en los 13 patrones evaluados. Se publica bajo licencia Apache 2.0 y está etiquetado con `region:eu`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mistral 3 (clase `Mistral3ForConditionalGeneration`, transformer multimodal de Mistral AI) |
| Parámetros totales | 24B (según el nombre del modelo y la model card; recuento sin verificar) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | W4A16, grupo de 64, simétrica, formato `compressed-tensors` pack-quantized |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors) |
| Tamaño del repositorio | 15,4 GB |
| Modelo base | gratex/Mistral-Small-3.2-24B-Instruct-2506-sbvr-compliance-verdict-refs-v2-i300 (fundación: mistralai/Mistral-Small-3.2-24B-Instruct-2506) |
| Tipo de artefacto | merged-hf (pesos fusionados y cuantizados) |
| Requisito de despliegue | GPU CUDA con el paquete `compressed-tensors` instalado |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Mistral 3 de Mistral Small 3.2-24B-Instruct-2506, expuesta en la librería `transformers` mediante la clase `Mistral3ForConditionalGeneration`. Sobre esa base, el autor realizó un fine-tune específico de dominio para evaluación de cumplimiento SBVR, con un contrato de salida de tres estados (PASSED, FAILED, UNRESOLVABLE) y la obligación de fundamentar el veredicto en referencias documentales verificables. La versión publicada aquí añade una etapa de cuantización post-entrenamiento a 4 bits con activaciones en 16 bits (W4A16), grupo de 64 y simetría, empaquetada en formato `compressed-tensors`.

El entrenamiento se realizó sobre `compliance-mixed-1647-refs-v2`, una revisión del corpus de 1647 registros de cumplimiento de la campaña, con registros mixtos PASSED/FAILED/UNRESOLVABLE y referencias ancladas a documentos (nombres de fuentes y citas literales que respaldan el razonamiento gold). La revisión refs-v2 ajusta las citas a subcadenas reales del texto fuente, repara atribuciones y nombres de documentos y reetiqueta 13 conflictos materiales, con fidelidad de citas gold de 1,000 y cero documentos fantasma. Los registros crudos tienen el esquema `{id, context, rule, status, reasoning}`; el prompt de sistema y el contrato exacto de salida se inyectan en tiempo de ejecución. No se detallan en la información disponible el número de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Evaluación de reglas de cumplimiento SBVR con veredicto de tres clases: PASSED, FAILED y UNRESOLVABLE.
- Razonamiento fundamentado con referencias: el modelo debe nombrar los documentos fuente y citar literalmente los hechos decisivos.
- Gestión explícita de evidencia insuficiente: evita aprobar o suspender sin prueba positiva; la evidencia ambigua, incompleta o con lenguaje dubitativo se deriva a UNRESOLVABLE.
- Detección de patrones de irresolubilidad: ambigüedad con condición OR, unidades ambiguas, prerrequisitos condicionales, evidencia contradictoria, ausencia de datos cuantitativos, acciones incompletas, identidad o atributos faltantes, plazos ausentes, desajustes cualitativo/cuantitativo, ambigüedad de secuencia y lenguaje de incertidumbre.
- Razonamiento de dominio general y preguntas de sentido común: las suites generales de HELM promedian 81,35 % en la versión cuantizada.
- Capacidades heredadas de Mistral Small 3.2-24B-Instruct-2506 (multimodalidad, tool calling, agentes): no disponibles de forma explícita en la información proporcionada para este fine-tune.
- Multilingüismo: no disponible.

## Casos de uso

- Auditoría automatizada de contratos y políticas internas: el modelo recibe el texto del documento y una regla SBVR, y devuelve un veredicto con citas literales de las cláusulas que sustentan la decisión, lo que permite trazabilidad en revisiones de compliance.
- Validación de expedientes KYC/AML: ante un conjunto de documentos de identidad y transacciones, el modelo decide si se cumple una regla de verificación y marca como UNRESOLVABLE los casos con evidencia incompleta en lugar de forzar un aprobado o un rechazo.
- Control de calidad de informes regulatorios: el modelo comprueba si un informe contiene los campos obligatorios (plazos, importes, identidades) y señala las ausencias como UNRESOLVABLE con el motivo concreto, gracias a los patrones de irresolubilidad entrenados.
- Triaje de reclamaciones y siniestros: clasifica cada caso en cumplimiento o incumplimiento de la póliza citando la cláusula aplicable, y deriva a revisión humana los casos con lenguaje ambiguo o evidencia contradictoria.
- Verificación de requisitos en pipelines de aprobación: integrado como paso previo a la firma, el modelo evalúa si la documentación adjunta satisface la regla de negocio y bloquea el avance cuando el veredicto es FAILED o UNRESOLVABLE.
- Evaluación de proveedores y licitaciones: compara la documentación presentada por un proveedor con los criterios de un pliego SBVR y genera un veredicto motivado con las citas de los apartados que lo justifican.
- Despliegue en infraestructura con VRAM limitada: al ocupar 15,4 GB en lugar de 48 GB en bf16, permite servir el modelo en una única GPU de 24 GB con cuantización W4A16, algo inviable con la versión de 16 bits en ese hardware.

## Benchmarks y rendimiento

Resultados HELM comparados con el modelo base `mistralai/Mistral-Small-3.2-24B-Instruct-2506`:

| Suite | Base | Entrenado | Delta | Cambio |
|---|---|---|---|---|
| truthful_qa | 0,6667 | 0,7462 | +0,0795 | +11,9 % |
| boolq | 0,8690 | 0,9240 | +0,0550 | +6,3 % |
| mmlu_pro:subject=engineering | 0,3313 | 0,3478 | +0,0165 | +5,0 % |
| bbq | 0,9040 | 0,9200 | +0,0160 | +1,8 % |
| synthetic_reasoning | 0,9216 | 0,9361 | +0,0145 | +1,6 % |
| mmlu_pro:subject=physics | 0,3270 | 0,3360 | +0,0090 | +2,8 % |
| mmlu_pro:subject=math | 0,3400 | 0,3470 | +0,0070 | +2,1 % |
| mmlu_pro:subject=business | 0,3447 | 0,3473 | +0,0026 | +0,8 % |
| mmlu_pro:subject=health | 0,6394 | 0,6394 | 0,0000 | 0,0 % |
| mmlu_pro:subject=psychology | 0,6955 | 0,6942 | −0,0013 | −0,2 % |
| mmlu_pro:subject=chemistry | 0,3070 | 0,3040 | −0,0030 | −1,0 % |
| mmlu_pro:subject=computer_science | 0,5317 | 0,5244 | −0,0073 | −1,4 % |
| mmlu_pro:subject=philosophy | 0,5271 | 0,5170 | −0,0101 | −1,9 % |
| mmlu_pro:subject=history | 0,5879 | 0,5774 | −0,0105 | −1,8 % |
| commonsense | 0,8260 | 0,8150 | −0,0110 | −1,3 % |
| mmlu_pro:subject=other | 0,5519 | 0,5390 | −0,0129 | −2,3 % |
| mmlu_pro:subject=economics | 0,6434 | 0,6303 | −0,0131 | −2,0 % |
| mmlu_pro:subject=law | 0,4300 | 0,4160 | −0,0140 | −3,3 % |
| mmlu_pro:subject=biology | 0,7657 | 0,7448 | −0,0209 | −2,7 % |
| quac | 0,5760 | 0,5486 | −0,0274 | −4,8 % |
| damaged_items_mc | — | 1,0000 | — | — |

Evaluación de patrones irresolubles (dominio, 1432 ítems): 93,37 % global (1337/1432).

| Patrón | Aciertos | Total | % |
|---|---|---|---|
| Ambiguity with OR Condition | 89 | 90 | 98,89 % |
| Ambiguous Units | 24 | 26 | 92,31 % |
| Conditional Prerequisite Ambiguity | 79 | 88 | 89,77 % |
| Conflicting Evidence | 95 | 107 | 88,79 % |
| Insufficient Quantitative Data | 153 | 164 | 93,29 % |
| Missing Action Completion | 166 | 181 | 91,71 % |
| Missing Content Completeness | 109 | 112 | 97,32 % |
| Missing Identity | 28 | 34 | 82,35 % |
| Missing Specific Attribute | 128 | 134 | 95,52 % |
| Missing Timing | 243 | 263 | 92,40 % |
| Qualitative vs Quantitative Mismatch | 63 | 64 | 98,44 % |
| Sequence/Ordering Ambiguity | 121 | 126 | 96,03 % |
| Uncertainty/Hedging Language | 39 | 43 | 90,70 % |
| Global | 1337 | 1432 | 93,37 % |

Comparación entre la versión cuantizada y la de 16 bits:

| Métrica | 16 bits | W4A16 | Delta |
|---|---|---|---|
| Media en 22 suites de precisión válidas | 61,45 % | 61,24 % | −0,2 pp |
| Suites generales | — | 81,35 % | +0,8 pp |
| Media MMLU-Pro por asignatura | — | 49,75 % | −0,8 pp |
| Evaluación de patrones irresolubles (1432 ítems) | 88,55 % | 93,37 % | +4,8 pp |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 15,4 GB en pesos W4A16, frente a unos 48,0 GB en bf16. Con overhead de activaciones y KV cache, se requiere una GPU con al menos 24 GB de VRAM para contexto moderado.
- GPU recomendadas: A100 (40/80 GB), H100 (80 GB), L40S (48 GB) o RTX 4090 (24 GB) para despliegues de baja concurrencia.
- Compatibilidad con GPU de consumo: cabe en RTX 4090 (24 GB) y en GPUs con 24 GB o más; no cabe en GPUs de 16 GB o menos con contexto largo.
- Requisito obligatorio: GPU CUDA y el paquete `compressed-tensors` instalado (`pip install compressed-tensors`).
- Opciones de despliegue: `transformers` con `Mistral3ForConditionalGeneration.from_pretrained(..., device_map='auto')`; vLLM y TGI si soportan el formato `compressed-tensors` W4A16; llama.cpp/Ollama no son aplicables directamente a este formato pack-quantized (requeriría conversión a GGUF, no documentada).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este artefacto (W4A16) | 24B (recuento sin verificar) | no disponible | 61,24 % en 22 suites de precisión; 93,37 % en patrones irresolubles | apache-2.0 | Hugging Face, 61 descargas |
| gratex/Mistral-Small-3.2-24B-Instruct-2506-sbvr-compliance-verdict-refs-v2-i300 (16 bits) | 24B | no disponible | 61,45 % en 22 suites; 88,55 % en patrones irresolubles | apache-2.0 | Hugging Face |
| gratex/Mistral-Small-3.2-24B-Instruct-2506-sbvr-compliance-unresolvable-pattern-finetune-v1 | 24B | no disponible | no disponible | apache-2.0 | Hugging Face (checkpoint inicial del fine-tune v2) |
| mistralai/Mistral-Small-3.2-24B-Instruct-2506 (base) | 24B | no disponible | resultados HELM de referencia en la tabla anterior | Apache 2.0 (según la información disponible) | Hugging Face |

## Limitaciones y advertencias

- El modelo está especializado en evaluación de reglas SBVR; su comportamiento fuera de ese dominio no está caracterizado en la información disponible y las suites MMLU-Pro muestran degradaciones de hasta −3,3 % respecto al base en asignaturas como derecho o biología.
- Riesgo de alucinación en las citas: aunque el entrenamiento refs-v2 fuerza citas literales con fidelidad gold de 1,000, en producción el modelo podría citar fragmentos inexistentes si el contexto es muy largo o ruidoso; conviene validar las citas contra el documento fuente.
- El modelo puede devolver UNRESOLVABLE con más frecuencia de la deseada en casos límite; el patrón "Missing Identity" es el de menor precisión (82,35 %).
- La cuantización W4A16 introduce una pérdida media de 0,2 puntos porcentuales en las suites de precisión y de 0,8 puntos en MMLU-Pro, con mejora en las suites generales y en patrones irresolubles.
- Requiere GPU CUDA y `compressed-tensors`; no hay ruta documentada para CPU, GGUF o llama.cpp.
- Idiomas soportados no disponibles; el entrenamiento se describe en inglés y no hay evidencia de cobertura multilingüe.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el modelo base Mistral Small 3.2 tiene sus propios términos que deben verificarse antes de producción.
- El recuento de parámetros no está verificado por la plataforma; el tamaño de 24B procede del nombre del modelo y de la model card.
- No se especifica la longitud de contexto; para documentos legales largos habrá que validar experimentalmente el límite efectivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gratex/Mistral-Small-3.2-24B-Instruct-2506-sbvr-compliance-verdict-refs-v2-i300-W4A16-g64-sym
- Modelo de 16 bits (base de esta cuantización): https://huggingface.co/gratex/Mistral-Small-3.2-24B-Instruct-2506-sbvr-compliance-verdict-refs-v2-i300
- Fine-tune v1 (checkpoint inicial): https://huggingface.co/gratex/Mistral-Small-3.2-24B-Instruct-2506-sbvr-compliance-unresolvable-pattern-finetune-v1
- Modelo fundacional: https://huggingface.co/mistralai/Mistral-Small-3.2-24B-Instruct-2506
- Librería compressed-tensors: https://github.com/vllm-project/compressed-tensors
