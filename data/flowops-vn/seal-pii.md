# flowops-vn/seal-pii

## Resumen

SEAL PII (Sensitive-Entity Annotator for Logistics) es un modelo de reconocimiento de entidades nombradas (NER) especializado en la detección de datos personales y comerciales sensibles en conversaciones de logística y transporte en vietnamita e inglés. Lo desarrolla flowops-vn como componente de seguridad de FlowOps AI-Native TMS, un sistema de gestión de transporte con agentes de IA integrados. El modelo actúa como una capa de sellado previa a cualquier llamada a un LLM externo: sustituye nombres, teléfonos, matrículas, direcciones, cuentas bancarias y tarifas por tokens reversibles, de modo que el proveedor del modelo solo recibe texto anonimizado.

Técnicamente es un fine-tune de urchade/gliner_multi-v2.1, un modelo GLiNER de token-classification basado en encoder, con capacidad zero-shot para etiquetas definidas en tiempo de inferencia. El repositorio ocupa 1,2 GB y el modelo se distribuye bajo licencia Apache 2.0. Su relevancia actual es normativa: responde a la entrada en vigor de la Ley vietnamita de Protección de Datos Personales (91/2025/QH15, en vigor desde el 01/01/2026) y de la Ley de Datos (60/2024/QH15), que tratan el procesamiento de datos recogidos en Vietnam en plataformas extranjeras como transferencia transfronteriza sujeta a evaluación de impacto y sanciones de hasta el 5 % de los ingresos del año anterior.

El modelo se entrenó exclusivamente con texto sintético (dataset flowops-vn/seal-pii), de modo que no contiene datos de clientes en sus pesos. No se han publicado resultados de benchmarks ni métricas de evaluación en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GLiNER (encoder transformer para token-classification con etiquetas zero-shot); fine-tune de urchade/gliner_multi-v2.1 |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | vietnamita (vi), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio de 1,2 GB; librería gliner) |

## Arquitectura y entrenamiento

SEAL PII parte de urchade/gliner_multi-v2.1, un modelo de la familia GLiNER que formula la extracción de entidades como una tarea de emparejamiento entre representaciones de tokens y representaciones de etiquetas. Esto permite definir las etiquetas en el momento de la inferencia sin reentrenar el modelo, lo que encaja con un esquema de sellado por campo (PER, PHN, PLT, ADR, AMT, entre otras) donde cada etiqueta tiene su propia política de tratamiento: tokenización completa, conservación de provincia o aplicación de la política del tenant.

El entrenamiento se realizó mediante fine-tuning sobre el dataset flowops-vn/seal-pii, compuesto íntegramente por texto sintético. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO (poco probables en un modelo de token-classification). La model card destaca como propiedad de diseño que la detección se realiza con un único encoder y offsets exactos que no pueden reescribir el texto, y que el sellado posterior es código determinista, auditable y testeable, en línea con los requisitos de gestión de riesgos de la Ley de IA vietnamita (134/2025/QH15).

## Capacidades

- Detección de entidades de tipo PII y datos comerciales sensibles en vietnamita e inglés: nombres de persona, números de teléfono, matrículas de vehículos, direcciones, importes y tarifas de flete, cuentas bancarias, códigos fiscales y números de identificación.
- Token-classification con offsets exactos: el modelo devuelve posiciones de carácter sobre el texto original, lo que permite sustituir entidades por tokens reversibles sin alterar el resto del contenido.
- Etiquetado zero-shot mediante la formulación GLiNER: las categorías de entidad se definen en inferencia, lo que facilita añadir nuevos tipos de dato sin reentrenar.
- Procesamiento de texto conversacional informal de logística, incluyendo mensajes de dispatchers con abreviaturas y mezcla de vietnamita e inglés.
- Integración como paso previo (gateway) a llamadas a LLM: el modelo no genera texto ni razona; su función es exclusivamente de detección y sellado.
- Soporte de un guard posterior que reescanea el prompt final y bloquea la llamada si se detectan datos sin sellar (fail closed).
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento; no es un modelo generativo.

## Casos de uso

- Anonimización previa a LLM en atención al dispatcher: cada mensaje del operador pasa por SEAL antes de llegar al asistente alojado; el LLM recibe tokens como ⟦PER·3c1⟧ o ⟦PHN·9a2⟧ y puede seguir razonando sobre ellos sin ver los valores reales.
- Cumplimiento de la Ley de Protección de Datos Personales vietnamita: al reducir lo que cruza la frontera a tokens y mantener los valores en un vault en infraestructura vietnamita, se acota el alcance de la evaluación de impacto de transferencia transfronteriza exigida por el artículo 20.
- Captación de pedidos y albaranes: el agente de intake lee nombres de consignatario, teléfonos y direcciones de entrega; SEAL los sella antes de construir el prompt, permitiendo la extracción estructurada sin exponer datos del cliente.
- Conciliación contable y de fletes: el agente de contabilidad procesa cuentas bancarias, códigos fiscales, tarifas y anticipos; el sellado por campo permite que el LLM razone sobre importes tokenizados y que solo el personal autorizado vea los valores al desellar en pantalla.
- Registro y trazabilidad de agentes: los journals, trazas y logs del servidor de agentes contienen únicamente tokens, de modo que una auditoría interna o una inspección regulatoria no expone PII en los ficheros de log.
- Aplicación móvil de conductores: los datos propios del conductor, receptores y fotos de documentación pasan por el mismo gateway, garantizando que ningún agente llame directamente a un LLM externo.
- Clasificación de datos por nivel de riesgo: al asignar una etiqueta por campo (token completo, conservación de provincia, política del tenant), se aplica la clasificación de datos exigida por la Ley de Datos (60/2024/QH15) antes de construir cualquier prompt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 1,2 GB, pero el tamaño exacto de los pesos y su huella en VRAM no se especifican.
- GPU recomendadas: no disponibles. Al tratarse de un encoder de token-classification, es previsible que quepa en GPU de consumo, pero no hay datos publicados que lo confirmen.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: la librería indicada es gliner (PyTorch); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que además no aplican a un modelo de token-classification no generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas en la información proporcionada. Como referencia estructural, el modelo se apoya en urchade/gliner_multi-v2.1, del que hereda la formulación GLiNER multilingüe; cualquier comparación cuantitativa con otros detectores de PII (por ejemplo, modelos NER genéricos o clasificadores basados en transformers) requeriría métricas que no se han publicado.

| Modelo | Base | Idiomas | Licencia | Especialización |
|---|---|---|---|---|
| flowops-vn/seal-pii | urchade/gliner_multi-v2.1 | vi, en | Apache 2.0 | PII y datos comerciales en logística |
| urchade/gliner_multi-v2.1 | GLiNER | multilingüe | no disponible en esta ficha | NER zero-shot genérico |
| Alternativas de detección de PII | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado solo con texto sintético: el rendimiento sobre jerga real, errores ortográficos o variantes dialectales del vietnamita no está validado con métricas publicadas.
- Cobertura limitada a vietnamita e inglés; otros idiomas presentes en operaciones internacionales no están soportados.
- Riesgo de falsos negativos: una entidad no detectada llegaría al LLM externo; la model card mitiga esto con un guard que reescanea el prompt y bloquea la llamada (fail closed), pero la eficacia del guard no se cuantifica.
- Riesgo de falsos positivos: el sellado excesivo puede degradar la calidad del razonamiento del agente al ocultar contexto útil.
- No es una solución de cumplimiento por sí sola: consentimiento, avisos, evaluaciones de impacto y contratos siguen siendo responsabilidad de la empresa; la propia model card lo advierte y aclara que no constituye asesoramiento legal.
- El modelo no genera texto: no debe evaluarse como un LLM, sino como un componente de preprocesado en un pipeline.
- Sin descargas ni adopción registradas en Hugging Face en el momento de la consulta, lo que limita la evidencia externa sobre su robustez en producción.
- No se documentan sesgos específicos ni el impacto diferencial sobre nombres vietnamitas con diacríticos o transliteraciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flowops-vn/seal-pii
- Modelo base: https://huggingface.co/urchade/gliner_multi-v2.1
- Dataset de entrenamiento: https://huggingface.co/datasets/flowops-vn/seal-pii
- Ley de Protección de Datos Personales 91/2025/QH15: https://thuvienphapluat.vn/van-ban/Bo-may-hanh-chinh/Luat-Bao-ve-du-lieu-ca-nhan-2025-so-91-2025-QH15-625628.aspx
- Decreto 356/2025/NĐ-CP: https://thuvienphapluat.vn/van-ban/Quyen-dan-su/Nghi-dinh-356-2025-ND-CP-huong-dan-Luat-Bao-ve-du-lieu-ca-nhan-687428.aspx
- Ley de Datos 60/2024/QH15: https://datafiles.chinhphu.vn/cpp/files/vbpq/2025/01/luat60.pdf
- Ley de Seguridad Cibernética 116/2025/QH15: https://vanban.bocongan.gov.vn/co-so-du-lieu-van-ban/luat-an-ninh-mang-1768902649
- Ley de Seguridad de Datos (aprobada 20/11/2026): https://bocongan.gov.vn/chinh-sach-phap-luat/bai-viet/quoc-hoi-thong-qua-luat-an-ninh-du-lieu-1795173003
- Ley de Inteligencia Artificial 134/2025/QH15: https://thuvienphapluat.vn/van-ban/Cong-nghe-thong-tin/Luat-Tri-tue-nhan-tao-2025-so-134-2025-QH15-679013.aspx
