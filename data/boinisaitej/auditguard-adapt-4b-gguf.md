# boinisaitej/auditguard-adapt-4b-GGUF

## Resumen

AuditGuard-Adapt-4B es un modelo de lenguaje especializado en auditoría de cumplimiento normativo, desarrollado por el usuario boinisaitej sobre el modelo base Qwen/Qwen3.5-4B. Su función es recibir un fragmento de contrato con proveedores o un registro de incidentes de producción y devolver un informe JSON estrictamente válido que incluye el texto con todos los datos personales y credenciales redactados, las reglas de política incumplidas, una cita de evidencia literal por cada violación y una propuesta de redacción conforme.

El modelo aborda dos problemas concretos: la fuga de cláusulas de riesgo (transferencias transfronterizas, consentimiento presunto, notificación tardía de brechas) y la exposición de datos personales durante el propio proceso de revisión. Al ejecutarse localmente como GGUF de 4 bits, evita enviar información sensible a APIs de terceros.

Con 4.205.751.296 parámetros y un tamaño de repositorio de 2,7 GB, el modelo se distribuye bajo licencia Apache 2.0 y está orientado exclusivamente al idioma inglés. Su relevancia radica en la combinación de redacción de PII, salida estructurada verificable y ejecución offline en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B), ajuste LoRA sobre proyecciones de atención y MLP |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF de 4 bits (según model card); otras cuantizaciones no disponibles |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo); el ajuste se realizó sobre safetensors del modelo base |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer denso de aproximadamente 4.200 millones de parámetros. Sobre él se aplicó un ajuste supervisado (SFT) con LoRA de rango 32 y alpha 64 sobre todas las proyecciones de atención y MLP del modelo de lenguaje, dejando intacta la torre de visión del modelo base. El entrenamiento usó `train_on_inputs=false`, 4 épocas y 96 pasos de optimizador sobre 2.193 filas, con una pérdida de entrenamiento que descendió de 0,275 a 0,018 y una pérdida de evaluación en held-out de 0,059.

El conjunto de datos se construyó mediante un pipeline denominado Adaption (Forge, Blueprint, Expand) que generó 2.100 filas candidatas a partir de 100 semillas con etiquetas construidas por inserción controlada de PII. Tras un filtro de calidad estricto se conservaron 1.693 filas, a las que se añadieron 500 contratos de plantilla para reequilibrar reglas con pocos ejemplos (SLA-02 tenía solo 4). El conjunto final incluye 2.193 filas y se publica junto con las filas rechazadas y sus motivos. Se aplicó decontaminación por Jaccard de 8-gramas contra el conjunto de evaluación y separación por paridad de índice entre plantillas de semillas y de holdout.

## Capacidades

- Generación de informes JSON estrictamente válidos con campos `doc_type`, `redacted_text`, `violations`, `is_compliant`.
- Redacción de PII: Aadhaar, PAN, UPI, correo electrónico, teléfono, IP, claves de API y contraseñas, incluidas formas ofuscadas, sustituidas por etiquetas del tipo `[KIND_REDACTED]`.
- Clasificación de documentos en `contract_clause` o `incident_log`.
- Detección de violaciones contra un libro de reglas fijo de 10 reglas (`DPDP-01..03`, `SLA-01..04`, `SEC-01..03`).
- Cita de evidencia literal (`evidence_quote`) que debe ser subcadena exacta del texto redactado, lo que permite auditar cada marca.
- Propuesta de redacción conforme (`suggested_redline`) para cada violación.
- Coherencia lógica: `is_compliant` es verdadero si y solo si `violations` está vacío.
- Ejecución offline como GGUF de 4 bits.
- No se documentan capacidades de tool calling, agentes multi-paso, visión operativa ni audio en la información disponible.

## Casos de uso

- Triaje de contratos con proveedores: el modelo recibe una cláusula contractual y devuelve las reglas incumplidas con cita literal, lo que permite a un revisor humano priorizar qué contratos necesitan revisión legal antes de firmar.
- Redacción de registros de incidentes: ante un log de producción con direcciones IP, correos o claves de API, el modelo genera una versión redactada apta para compartir con equipos externos sin filtrar credenciales.
- Cumplimiento del DPDP Act indio: al aplicar un libro de reglas derivado de la DPDP Act de 2023 y las DPDP Rules de 2025, sirve como primera pasada para detectar transferencias transfronterizas, consentimiento presunto o notificaciones de brecha fuera de plazo.
- Automatización de auditorías internas: la salida JSON estrictamente válida se puede ingerir directamente en un pipeline de ticketing o en un panel de cumplimiento sin post-procesado manual.
- Procesamiento local de datos sensibles: al ejecutarse como GGUF de 4 bits en hardware propio, permite revisar documentos que no pueden enviarse a APIs alojadas por restricciones regulatorias.
- Generación de redlines para negociación: cada violación incluye un texto de reemplazo conforme, que el equipo legal puede usar como borrador en la negociación con el proveedor.
- Verificación de coherencia en revisiones: la garantía de que `evidence_quote` es subcadena exacta del texto redactado permite construir validadores automáticos que rechacen salidas no auditables.

## Benchmarks y rendimiento

La model card incluye una tabla de resultados en holdout (250 documentos, decodificación greedy) con columnas de validez de esquema JSON, F1 de violaciones, recall de redacción de PII, grounding de evidencia, filas sin fugas y precisión de veredicto. Sin embargo, los valores numéricos de esa tabla no están presentes en la información proporcionada (la tabla aparece truncada tras la cabecera). No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 2,7 GB, lo que corresponde a una cuantización GGUF de 4 bits de un modelo de 4.200 millones de parámetros.
- VRAM estimada para inferencia: aproximadamente 3-4 GB con la cuantización de 4 bits, más overhead de contexto; no se dispone de cifra oficial.
- Cabe en GPU de consumo: tarjetas con 6-8 GB de VRAM o más (por ejemplo, RTX 3060, RTX 4060, RTX 4070) deberían poder ejecutarlo; no se confirma en la información disponible.
- GPU de datacenter recomendadas para mayor throughput: A100, H100, L40S; no se dispone de cifras de latencia o throughput.
- Opciones de despliegue: llama.cpp y Ollama son compatibles con el formato GGUF; la model card menciona `ollama:auditguard-adapt` en el script de evaluación. vLLM y TGI no se confirman para este artefacto GGUF concreto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AuditGuard-Adapt-4B | 4.205.751.296 | no disponible | Auditoría de cumplimiento DPDP, redacción de PII, salida JSON | Apache 2.0 | Hugging Face (GGUF) |
| Qwen/Qwen3.5-4B (base) | ~4.200 millones | no disponible | Modelo generalista multimodal | según modelo base | Hugging Face |
| Modelos de redacción de PII genéricos (regex/NER) | no aplica | no aplica | Redacción de entidades | variable | variable |

La model card compara el modelo ajustado con el base Qwen3.5-4B y con una línea base basada en regex en el script `eval_benchmark.py`, pero los valores numéricos de esa comparación no están disponibles en la información proporcionada. No se dispone de comparación con otros modelos especializados en cumplimiento del DPDP Act.

## Limitaciones y advertencias

- No constituye asesoramiento legal: la propia model card indica que la salida debe tratarse como triaje de primera pasada para un revisor humano.
- El libro de reglas es fijo y derivado de la DPDP Act india de 2023, las DPDP Rules de 2025 y prácticas comunes de SLA empresarial; no cubre otros marcos regulatorios (RGPD, HIPAA, etc.).
- Solo soporta inglés; no se documenta rendimiento en otros idiomas.
- Riesgo de alucinación en las citas de evidencia: aunque el diseño exige que `evidence_quote` sea subcadena exacta del texto redactado, no se aportan métricas de grounding en la información disponible.
- Sesgos conocidos: no documentados en la información proporcionada.
- La longitud de contexto no está especificada, lo que limita la planificación de despliegue para documentos largos.
- El modelo se creó en diciembre de 2026 y no registra descargas ni likes, por lo que no hay evidencia de uso en producción ni validación independiente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen/Qwen3.5-4B, no detallada en la información disponible.
- El pipeline de datos reportó problemas significativos en la expansión (1.747 de 2.000 documentos duplicados, 763 citas con PII sin redactar, 88 errores de esquema), lo que sugiere que la calidad del conjunto final depende fuertemente de los filtros aplicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/boinisaitej/auditguard-adapt-4b-GGUF
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/boinisaitej/auditguard-adapt-data
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Plataforma Adaption: https://adaptionlabs.ai
