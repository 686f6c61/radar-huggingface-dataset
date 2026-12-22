# medalion-tech/pl-med-aos-specjalizacja-router

## Resumen

`pl-med-aos-specjalizacja-router` es un modelo de clasificación de texto en polaco desarrollado por medalion-tech, orientado a la investigación sobre el enrutamiento de solicitudes de consulta ambulatoria planificada (AOS) hacia una de 31 especialidades médicas (AOS y POZ) o a la abstención cuando la petición es ambigua. Está construido sobre `jhu-clsp/mmBERT-base` (arquitectura transformer encoder multitilingüe) y se distribuye en formato ONNX con cuantización W8A32 (312 MB), pensado para ejecución en CPU mediante `onnxruntime`.

El modelo es relevante porque aborda un problema real de la sanidad pública polaca (clasificación de derivaciones según el catálogo de la NFZ) con un enfoque conservador: incorpora reglas de abstención, detección de servicios fuera de catálogo y verificación de requisitos de derivación. Sin embargo, el propio autor advierte de que se trata de un modelo exclusivamente experimental, entrenado con datos sintéticos, sin validación clínica y con errores documentados en auditoría, por lo que no es apto para uso clínico ni para automatizar decisiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (base: jhu-clsp/mmBERT-base) |
| Parametros totales | no disponible (modelo base mmBERT-base; cifra exacta no publicada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A32 (ONNX) |
| Idiomas soportados | polaco (pl) |
| Licencia | Apache 2.0 (ver NOTICE del repositorio para detalles) |
| Formato de pesos | ONNX (onnxruntime), 312 MB |

## Arquitectura y entrenamiento

El modelo se basa en `jhu-clsp/mmBERT-base`, un encoder transformer multitilingüe, y se ha ajustado para una tarea de clasificación de texto con 31 clases de especialidad más clases de abstención y aclaración. La inferencia se realiza sobre ONNX Runtime con cuantización W8A32, lo que reduce el tamaño a 312 MB y permite ejecución en CPU. El pipeline declarado es `text-classification`.

Según la model card, el modelo se entrenó exclusivamente con datos sintéticos y no ha pasado validación clínica. La versión descrita corresponde a "pesos mmBERT-base v6, código v6.5". No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El sistema combina la salida de la red neuronal con reglas heurísticas posteriores (por ejemplo, `verify_dental_specialty`, `verify_eye_specialty`, detección de servicios no soportados y gestión de requisitos de derivación según los artículos 57 y 59 de la ley polaca de prestaciones sanitarias).

## Capacidades

- Clasificación de solicitudes de consulta ambulatoria planificada en 31 especialidades AOS y POZ.
- Abstención explícita (`abstain_reason`, `needs_clarification`, `low_confidence`) cuando la petición es ambigua o fuera de alcance.
- Detección de servicios fuera del catálogo (por ejemplo, optometría) y derivación a verificación humana (`unsupported_service`).
- Propuesta de código NFZ efectivo (`effective_nfz_code`) considerando la edad del paciente.
- Evaluación de requisitos de derivación (`referral_required_by_default`, `referral_required_nfz`) con estados de verificación estatutaria (VIH, tuberculosis, rehabilitación art. 59, venereología 1202).
- Procesamiento por lotes (`route_batch`) y entrada con edad del paciente (`route(text, patient_age_years=...)`).
- Salida estructurada con `primary_code`, `top_k`, `raw_top_k`, `confidence`, `independent_review_required=True` en todos los casos.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación sobre enrutamiento de derivaciones en el sistema sanitario polaco: el modelo permite estudiar cómo un clasificador automático distribuye solicitudes entre especialidades AOS/POZ y en qué casos conviene abstenerse, sirviendo como banco de pruebas para diseñar sistemas de triaje asistido.
- Análisis offline de corpus de solicitudes sintéticas: al ejecutarse en CPU con ONNX W8A32 (312 MB), permite procesar lotes de documentos en entornos sin GPU para evaluar la cobertura del catálogo de especialidades.
- Detección de solicitudes fuera de catálogo: las reglas de `unsupported_service` identifican peticiones como optometría y las marcan para verificación, útil en estudios de calidad de derivaciones.
- Evaluación de requisitos de derivación: el modelo propone estados `required_by_default`, `not_required_by_default` o `possible_statutory_exemption_verify`, lo que permite analizar el impacto de las reglas del art. 57 y 59 en un conjunto de solicitudes.
- Auditoría de sesgos y errores del propio sistema: los fallos documentados en la auditoría R10 (por ejemplo, reumatología clasificada como urología con 0,9567) sirven como casos de prueba para investigar robustez de clasificadores clínicos.
- Prototipado de interfaces de revisión humana: la salida incluye `independent_review_required=True` y campos de aclaración, adecuada para diseñar flujos donde un revisor humano valida cada sugerencia antes de cualquier acción.
- Estudio de sensibilidad a formato de entrada: la model card documenta que sustituir un salto de línea por un espacio elimina la señal de VIH en un ejemplo, lo que convierte al modelo en un caso de estudio sobre preprocesado de texto clínico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona métricas como ECE (calibración) y resultados de una auditoría independiente (R10) con ejemplos concretos de error, pero no ofrece tablas comparativas con MMLU, HumanEval, GSM8K ni métricas estándar de clasificación.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en modo CPU; el artefacto ONNX W8A32 ocupa 312 MB, por lo que la memoria RAM necesaria es del orden de cientos de MB.
- GPU recomendadas: no se especifican; el modelo está diseñado para CPU con `onnxruntime`.
- Cabe en cualquier equipo consumer: sí, al ser un encoder base cuantizado de 312 MB.
- Opciones de despliegue: ONNX Runtime (librería declarada `onnxruntime`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `medalion-tech/pl-med-aos-specjalizacja-router` | no disponible (base mmBERT-base) | no disponible | Clasificación de especialidad médica (31 clases) en polaco | Apache 2.0 | Hugging Face, ONNX |
| `jhu-clsp/mmBERT-base` | no disponible en la información | no disponible | Modelo base multitilingüe | no disponible en la información | Hugging Face |
| Otros clasificadores clínicos en polaco | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar con alternativas específicas de la misma categoría.

## Limitaciones y advertencias

- Uso exclusivamente offline y de investigación: el modelo no ha pasado validación clínica y no debe emplearse para evaluar riesgo vital, determinar derechos, emitir derivaciones ni automatizar citas.
- Entrenado con datos sintéticos: el rendimiento en texto clínico real no está garantizado.
- Errores documentados en auditoría R10: solicitudes de reumatología clasificadas como urología con confianza 0,9567; peticiones explícitas de neurología o cirugía general mal dirigidas; solicitud de psicología por ansiedad derivada a psiquiatría sin aviso; pérdida de la señal de VIH al sustituir un salto de línea por un espacio.
- El parámetro `routine_confirmed_by_reviewer` es una declaración del llamador; la aplicación debe garantizar una revisión humana real. Ambos modelos devuelven `independent_review_required=True`.
- Riesgo de alucinación en la clasificación: la red puede proponer especialidades incoherentes (por ejemplo, cirugía vascular para "control de glaucoma") que las reglas posteriores solo mitigan parcialmente; el ranking de la red sigue siendo erróneo.
- Limitaciones de idioma: solo polaco.
- Limitaciones de contexto: no se especifica la longitud máxima; la model card advierte de que las heurísticas de separación de resultados de laboratorio y de detección de servicios administrativos son frágiles.
- Restricciones de licencia: Apache 2.0, pero la model card remite a un fichero NOTICE con detalles adicionales que deben revisarse antes de uso comercial.
- Advertencia sobre edad y titularidad: el modelo puede sugerir porradnias pediátricas para adultos y no resuelve a quién pertenece un resultado analítico; debe indicarse la edad de la persona concernida.
- Las reglas de derivación reflejan casos seleccionados de los artículos 57 y 59 de la ley polaca de 2025; deben verificarse las normas vigentes y el contrato del centro antes de cualquier uso.

## Enlaces

- Hugging Face: https://huggingface.co/medalion-tech/pl-med-aos-specjalizacja-router
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Texto consolidado de la ley polaca de prestaciones sanitarias de 2025 (referencia citada en la model card): https://eli.gov.pl/api/acts/DU/2025/1461/text/O/D20251461.pdf#page=84
