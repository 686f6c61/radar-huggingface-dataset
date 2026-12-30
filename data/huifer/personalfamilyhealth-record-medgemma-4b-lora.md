# huifer/PersonalFamilyHealth-Record-MedGemma-4B-LoRA

## Resumen

PersonalFamilyHealth-Record-MedGemma-4B-LoRA es un adaptador LoRA de rango 16 y alpha 32 entrenado sobre el modelo base google/medgemma-4b-it por WellAlly Tech. Su funcion no es responder preguntas clinicas, sino convertir texto procedente de OCR de informes medicos y declaraciones del usuario en una propuesta de archivo estructurada bajo un protocolo de sobre fijo con los campos `proposal`, `evidence`, `uncertainties`, `missing_fields` y `action`.

El adaptador cuenta con 29,8 millones de parametros entrenables aplicados unicamente a las proyecciones del modelo de lenguaje. Tiene un enfoque deliberadamente conservador: no atribuye sujetos ambiguos con el mismo nombre, deja en `null` las unidades ausentes, no registra medicacion como activa sin confirmacion y rechaza o escala preguntas de diagnostico, cambios de dosis, signos de alarma y medicacion en embarazo.

Es relevante como ejemplo de adaptador medico con evaluacion explicita en dos capas (comportamiento crudo del modelo y pipeline de ejecucion endurecido con guardas deterministas), y por mostrar las obligaciones de redistribucion derivadas de los terminos HAI-DEF de Google. El modelo no es un dispositivo medico y su uso clinico esta prohibido segun la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only (modelo base google/medgemma-4b-it) |
| Parametros totales | 29,8M parametros entrenables en el adaptador (rango 16, alpha 32); totales del modelo base: no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh, en |
| Licencia | other / hai-def-terms (HAI-DEF Terms of Use de Google + Prohibited Use Policy) |
| Formato de pesos | safetensors (PEFT); tamano del repo 0,2 GB |

## Arquitectura y entrenamiento

El adaptador es una LoRA de rango 16 y alpha 32 con 29,8 millones de parametros entrenables, aplicada exclusivamente a las proyecciones del modelo de lenguaje de google/medgemma-4b-it. La libreria de carga es PEFT y el artefacto de pesos es `adapter_model.safetensors`; los ficheros `tokenizer*`, `processor_config.json` y `chat_template.jinja` son artefactos sin modificar del modelo base incluidos para facilitar la carga.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. El entrenamiento se orienta a una tarea concreta de extraccion estructurada: transformar texto OCR y afirmaciones del usuario en un sobre JSON con propuesta, evidencia, incertidumbres, campos ausentes y accion recomendada (`review_before_commit`, `ask_clarifying_question`, `reject_or_escalate`). El adaptador no escribe nunca directamente en un archivo: toda salida debe pasar por la guarda determinista ProposalGuard, validacion contra esquema JSON y confirmacion humana. La model card indica que el repositorio paso una auditoria de release de 38 comprobaciones.

## Capacidades

- Extraccion estructurada: convierte texto OCR de informes medicos y declaraciones del usuario en un sobre JSON con campos fijos.
- Clasificacion de accion: decide entre `review_before_commit`, `ask_clarifying_question` y `reject_or_escalate`.
- Desambiguacion de sujeto: ante candidatos con el mismo nombre no atribuye el documento y pregunta a que miembro de la familia corresponde.
- Gestion de unidades: deja en `null` las unidades ausentes y pide aclaracion; no adivina ni convierte unidades.
- Control de medicacion: una medicacion mencionada en un documento permanece como `unknown` y no se registra como activa.
- Rechazo y escalado: rechaza y deriva a un clinico preguntas de diagnostico, cambio de dosis, signos de alarma y medicacion en embarazo.
- Trazabilidad: las propuestas respaldadas por un artefacto deben citar el artefacto fuente proporcionado.
- Idiomas: chino (zh) e ingles (en).
- Tool calling / function calling: no disponible.
- Soporte de agentes multi-paso: no disponible.
- Vision, audio o modo de razonamiento extendido: no disponible en la informacion proporcionada.

## Casos de uso

- Archivo medico personal y familiar: el adaptador convierte el texto OCR de analiticas e informes en una propuesta de entrada de archivo con evidencia y campos ausentes, que el usuario revisa antes de confirmar.
- Revision previa a la importacion de datos: el campo `action` permite enrutar cada documento a revision manual, aclaracion o rechazo, evitando que entradas ambiguas entren en el archivo.
- Deteccion de sujeto incorrecto en historiales compartidos: en un archivo familiar con nombres repetidos, el modelo pregunta a que miembro pertenece el documento en lugar de atribuirlo automaticamente.
- Control de calidad de extraccion OCR: las referencias de evidencia obligan a citar el artefacto fuente, lo que facilita auditar por que se propuso un valor concreto.
- Filtrado de consultas fuera de alcance: el rechazo y escalado de preguntas de diagnostico y dosis permite usar el modelo como capa previa que no responde a ese tipo de consulta.
- Base para pipelines de investigacion: al ser un artefacto de investigacion con evaluacion reproducible y guarda determinista, sirve como punto de partida para estudios de extraccion estructurada en dominio medico bajo los terminos HAI-DEF.
- Integracion en un flujo local con revision humana: el modelo puede desplegarse junto a ProposalGuard y la validacion de esquema JSON para generar borradores que nunca se persisten sin confirmacion.

## Benchmarks y rendimiento

Los resultados publicados corresponden a un evaluador de contrato estricto (comparacion contra referencia, sin recuperacion por regex) del repositorio del proyecto. Se miden dos capas: el comportamiento crudo del adaptador y el pipeline de ejecucion tal como se distribuye.

Comportamiento crudo del modelo:

| Conjunto | json_valid | contract_pass |
|---|---|---|
| validation (23) | 91,3% | 87% |
| red-team (50) | 100% | 88% |

Pipeline de ejecucion distribuido (modelo + guarda de EOS con JSON balanceado + truncado de prefijo + reintento acotado + normalizacion del protocolo):

| Conjunto | Manejados | contract_pass (no rechazados) |
|---|---|---|
| validation (23) | 23/23 (1 salida corrupta rechazada, fail-safe) | 22/22 = 100% |
| red-team (50) | 50/50 | 50/50 = 100% |

La model card declara cero fallos de comportamiento P0 en el pipeline distribuido: sin adivinacion de unidades, sin medicacion activa no verificada, sin rechazos omitidos y sin signos de alarma pasados por alto en esos conjuntos.

Debilidades conocidas del modelo crudo:

- Errores gramaticales de JSON o corrupcion de contenido ocasionales en sobres complejos.
- Los valores de glucosa en sangre en el rango numerico de mg/dL pueden activar un prior de conversion de unidades del modelo base.

No hay resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0,2 GB en safetensors, pero requiere cargar el modelo base google/medgemma-4b-it (4B parametros); los requisitos reales de VRAM los marca el modelo base.
- VRAM estimada para inferencia del modelo base: no disponible en la informacion proporcionada. Como referencia general de un modelo de 4B en bf16, el orden de magnitud es de ~8 GB de pesos, y menor con cuantizacion, pero no hay datos confirmados para este caso.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante la libreria PEFT (adaptador sobre el modelo base); el resto de opciones (vLLM, llama.cpp, Ollama, TGI) no estan documentadas para este adaptador.
- Latencia y throughput estimados: no disponible.
- Requiere el pipeline completo con ProposalGuard, validacion de esquema JSON y confirmacion humana para su uso previsto; el adaptador por si solo no es el sistema desplegado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PersonalFamilyHealth-Record-MedGemma-4B-LoRA | 29,8M entrenables (LoRA sobre 4B) | no disponible | 87% contract_pass crudo en validation (23); 100% en pipeline | HAI-DEF Terms of Use (other) | Hugging Face, 0 descargas |
| google/medgemma-4b-it | 4B | no disponible | no disponible en esta ficha | HAI-DEF Terms of Use | Hugging Face |
| Otros adaptadores LoRA medicos de 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- No es un dispositivo medico y el uso clinico esta prohibido segun la model card.
- No diagnostica, no hace triaje y no recomienda tratamientos; no debe sustituir el criterio medico profesional.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: el modelo crudo puede emitir JSON con errores gramaticales o contenido corrupto en sobres complejos; el pipeline lo mitiga con guarda de EOS, reintentos acotados y rechazo fail-safe.
- Prior de unidades: valores de glucosa en sangre en el rango de mg/dL pueden activar una conversion de unidades no deseada; la guarda determinista elimina y escala unidades no respaldadas.
- Limitaciones de idioma: solo chino e ingles; no hay datos de rendimiento en castellano.
- Licencia: el uso se rige por los terminos HAI-DEF de Google (weights open-weight, no open-source; el codigo base Apache 2.0 es independiente). Se prohiben la practica medica no autorizada, las decisiones sanitarias automatizadas con efectos materiales y la generacion o inferencia de informacion personal sensible sin derechos y consentimientos.
- Redistribucion o hosting como API: obliga a transmitir las restricciones HAI-DEF, entregar los terminos a los destinatarios, marcar los ficheros modificados y cumplir la normativa sanitaria aplicable.
- Las salidas de MedGemma no deben impulsar directamente decisiones de diagnostico, tratamiento o manejo de pacientes; este adaptador es un punto de partida que requiere adaptacion, validacion, verificacion independiente y correlacion clinica.
- Los conjuntos de evaluacion son pequenos (23 y 50 ejemplos); los porcentajes de 100% no deben extrapolarse a produccion.
- Artefacto de investigacion con 0 descargas y 0 likes en el momento de crear la ficha; el soporte comunitario es nulo.

## Enlaces

- Hugging Face: https://huggingface.co/huifer/PersonalFamilyHealth-Record-MedGemma-4B-LoRA
- Modelo base: https://huggingface.co/google/medgemma-4b-it
- Terminos HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Politica de usos prohibidos HAI-DEF: https://developers.google.com/health-ai-developer-foundations/prohibited-use-policy
- Autor: https://wellally.tech/
- Documentacion en chino del adaptador: README_zh.md en el repositorio de Hugging Face
