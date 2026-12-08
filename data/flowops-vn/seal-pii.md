# flowops-vn/seal-pii

## Resumen

SEAL PII (Sensitive-Entity Annotator for Logistics) es un modelo de reconocimiento de entidades nombradas (NER) especializado en la deteccion y el etiquetado de datos personales y comerciales sensibles en conversaciones en vietnamita e ingles. Lo desarrolla flowops-vn, un equipo vinculado al sistema de gestion de transporte FlowOps TMS, y se construye como un ajuste fino sobre el modelo base urchade/gliner_multi-v2.1, un extractor de entidades de proposito general basado en la arquitectura GLiNER.

El modelo resuelve un problema concreto de privacidad en produccion: los asistentes conversacionales de logistica (despacho, atencion al cliente, conciliacion contable) procesan a diario nombres de conductores, telefonos, matriculas de camiones, direcciones de entrega, cuentas bancarias, codigos fiscales e importes de flete. Cuando esos asistentes se apoyan en LLM alojados fuera de Vietnam, los datos sensibles cruzan la frontera. SEAL actua como capa previa a la llamada al LLM: detecta las entidades y permite sustituirlas por tokens reversibles de forma determinista, de modo que el modelo externo solo ve marcadores como los del ejemplo de la model card, y los valores reales se restauran unicamente en la pantalla autorizada.

Es relevante ahora porque encaja con el calendario normativo vietnamita (Ley de Proteccion de Datos Personales 91/2025/QH15, en vigor desde el 01/01/2026, y la Ley de IA 134/2025/QH15, en vigor desde el 01/03/2026, entre otras), y porque demuestra un patron de despliegue habitual: un encoder de token-classification pequeno y auditable como control tecnico previo a un LLM generativo. La model card no detalla el numero de parametros del modelo base ni la longitud de contexto; el repositorio ocupa 5,1 GB e incluye pesos en formato PyTorch y ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER (encoder transformer para token-classification con extraccion de entidades de tipo cero-shot), ajustado desde urchade/gliner_multi-v2.1 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo incluye pesos PyTorch y ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | vietnamita (vi) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch y ONNX (tamano del repo: 5,1 GB) |

## Arquitectura y entrenamiento

SEAL se basa en GLiNER, una familia de modelos que tratan el reconocimiento de entidades como una tarea de emparejamiento entre la representacion del texto y la representacion de las etiquetas de entidad, lo que permite definir tipos de entidad en tiempo de inferencia sin reentrenar. El ajuste fino parte de urchade/gliner_multi-v2.1, un modelo multilingue de proposito general, y lo especializa en el dominio logistico vietnamita con etiquetas como persona (PER), telefono (PHN), matricula (PLT), direccion (ADR) e importe (AMT), segun los ejemplos de la model card.

El entrenamiento se realizo exclusivamente sobre texto sintetico del dataset flowops-vn/seal-pii, segun declara el autor, de modo que no hay datos de clientes reales incorporados en los pesos. La model card no especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables de forma habitual en token-classification). La innovacion destacable es de diseno de sistema mas que de arquitectura: la deteccion es determinista y con offsets exactos que no pueden reescribir el texto, y el sellado (sustitucion por tokens) es codigo auditable y testeable, lo que permite integrarlo como control tecnico verificable en un gateway previo al LLM.

## Capacidades

- Deteccion y clasificacion de entidades de datos personales y comerciales en vietnamita e ingles: nombres, telefonos, matriculas, direcciones, cuentas bancarias, codigos fiscales, importes y coordenadas GPS (con redondeo segun la model card).
- Token-classification con offsets exactos, apta para pipelines de redaccion y seudonimizacion reversibles.
- Extraccion de entidades guiada por etiquetas (herencia de GLiNER): permite definir los tipos de entidad en tiempo de inferencia.
- Integracion como capa previa a llamadas a LLM: el gateway reescanea el prompt final y bloquea la llamada si queda dato crudo (fail closed).
- Soporte de inferencia en PyTorch y ONNX, lo que facilita despliegue en entornos con o sin GPU.
- Capacidades multilingues limitadas a vi y en; no se documentan capacidades de generacion, razonamiento, codigo, vision ni tool calling (no es un modelo generativo).

## Casos de uso

- Despacho de transporte: el agente de planificacion de cargas lee nombres de conductores, telefonos y matriculas; SEAL los sustituye por tokens antes de enviar el prompt al LLM alojado, de modo que el asistente puede responder "el conductor con token X tiene dos viajes hoy" sin exponer la identidad.
- Recepcion de pedidos: los pedidos de clientes, listas de picking y albaranes contienen nombres de consignatario, telefonos y direcciones de entrega; SEAL los detecta para que el agente de intake construya la orden sin enviar esos valores fuera de la infraestructura vietnamita.
- Conciliacion contable: cuentas bancarias, codigos fiscales, tarifas de flete e importes se tokenizan antes de que el agente de contabilidad consulte al LLM, lo que reduce el alcance de la evaluacion de transferencia transfronteriza exigida por la Ley 91/2025/QH15.
- Cumplimiento normativo interno: el modelo actua como control tecnico auditable en el gateway de IA de la empresa; los journals y trazas del servidor de agentes contienen solo tokens, y el desellado se verifica por rol en pantalla.
- Redaccion de documentos y registros: redaccion automatica de datos sensibles en logs, transcripciones de chat y documentos de transporte antes de su almacenamiento o comparticion con terceros.
- Aplicaciones de conductores: el agente de la app del conductor procesa datos propios del conductor, receptores y fotos de documentacion; SEAL permite tokenizar la parte sensible y mantener la funcionalidad conversacional.
- Evaluacion de privacidad en pipelines de IA: uso del modelo como componente de test para verificar que ningun prompt generado por agentes contiene datos crudos antes de salir de la red corporativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision al no publicarse el numero de parametros; el repositorio de 5,1 GB sugiere pesos en precision completa o mixta, y una ejecucion en fp16 requeriria del orden de la mitad del tamano del repo en VRAM (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponibles; por el perfil de un encoder de token-classification, cabria esperar ejecucion en GPU de consumo (RTX 3060/4090) e incluso en CPU con ONNX, pero el autor no lo documenta.
- Cabe en GPU de consumo: probablemente si, segun el tamano real de los pesos; no confirmado.
- Opciones de despliegue: libreria gliner, PyTorch y ONNX Runtime; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de token-classification).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| flowops-vn/seal-pii | GLiNER ajustado para PII logistica | no disponible | no disponible | vi, en | Apache 2.0 | Hugging Face (44 descargas, 2 likes) |
| urchade/gliner_multi-v2.1 | GLiNER multilingue de proposito general | no disponible | no disponible | multilingue | no disponible en la informacion | Hugging Face (modelo base) |
| Modelos NER tipo spaCy/Stanza | Token-classification supervisada | depende del modelo | depende del modelo | varios | variable | Amplia |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado solo con texto sintetico: el rendimiento en jerga real de despacho, abreviaturas, errores ortograficos o mezcla de idiomas puede degradarse respecto al dataset de entrenamiento.
- Cobertura linguistica limitada a vietnamita e ingles; no se documenta soporte para otros idiomas presentes en operaciones internacionales.
- Riesgo de falsos negativos: una entidad no detectada llegaria cruda al LLM; la model card mitiga esto con un reescaneo del prompt final y bloqueo (fail closed), pero el modelo por si solo no garantiza cobertura total.
- Riesgo de falsos positivos: la tokenizacion excesiva puede degradar la calidad de las respuestas del asistente al eliminar contexto util.
- No es una solucion de cumplimiento por si misma: la model card indica explicitamente que consentimiento, avisos, evaluaciones de impacto y contratos siguen siendo responsabilidad de la empresa, y que la tabla normativa no constituye asesoramiento legal.
- El repositorio ocupa 5,1 GB y no detalla el numero de parametros ni el contexto, lo que dificulta planificar recursos de despliegue.
- Comunidad muy pequena (44 descargas, 2 likes) y fecha de creacion reciente (2026-12-04): poca validacion externa y riesgo de mantenimiento.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base urchade/gliner_multi-v2.1, no detalladas en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/flowops-vn/seal-pii
- Modelo base: https://huggingface.co/urchade/gliner_multi-v2.1
- Dataset: https://huggingface.co/datasets/flowops-vn/seal-pii
- Ley de Proteccion de Datos Personales 91/2025/QH15: https://thuvienphapluat.vn/van-ban/Bo-may-hanh-chinh/Luat-Bao-ve-du-lieu-ca-nhan-2025-so-91-2025-QH15-625628.aspx
- Decreto 356/2025/ND-CP: https://thuvienphapluat.vn/van-ban/Quyen-dan-su/Nghi-dinh-356-2025-ND-CP-huong-dan-Luat-Bao-ve-du-lieu-ca-nhan-687428.aspx
- Ley de Datos 60/2024/QH15: https://datafiles.chinhphu.vn/cpp/files/vbpq/2025/01/luat60.pdf
- Ley de Seguridad Informatica 116/2025/QH15: https://vanban.bocongan.gov.vn/co-so-du-lieu-van-ban/luat-an-ninh-mang-1768902649
- Ley de Seguridad de Datos (aprobada 20/11/2026): https://bocongan.gov.vn/chinh-sach-phap-luat/bai-viet/quoc-hoi-thong-qua-luat-an-ninh-du-lieu-1795173003
- Ley de Inteligencia Artificial 134/2025/QH15: https://thuvienphapluat.vn/van-ban/Cong-nghe-thong-tin/Luat-Tri-tue-nhan-tao-2025-so-134-2025-QH15-679013.aspx
