# huifer/PersonalFamilyHealth-Record-MedGemma-4B-LoRA

## Resumen

PersonalFamilyHealth-Record es un adaptador LoRA de rango 16 sobre el modelo google/medgemma-4b-it, publicado por huifer (WellAlly Tech) en Hugging Face. Su funcion no es la generacion libre de texto clinico, sino la transformacion de texto OCR y declaraciones de usuario procedentes de informes medicos en una propuesta estructurada de archivo personal o familiar, conforme a un protocolo fijo con campos `proposal`, `evidence`, `uncertainties`, `missing_fields` y `action`. El modelo base es un transformer multimodal de 4B parametros de Google, y el adaptador anade 29,8 millones de parametros entrenables exclusivamente en las proyecciones del modelo de lenguaje.

La relevancia del proyecto reside en su enfoque de seguridad: el modelo no escribe nunca directamente en el archivo, sino que emite propuestas que deben superar un guard determinista (ProposalGuard), validacion de esquema JSON y confirmacion humana. Incluye fronteras de comportamiento entrenadas explicitamente, como la desambiguacion de sujetos con nombres repetidos, la no atribucion de unidades ausentes, la no conversion silenciosa de medicamentos a activos y la negativa a responder preguntas de diagnostico o cambio de dosis. Es un artefacto de investigacion, no un dispositivo medico, y el uso clinico esta prohibido por los terminos HAI-DEF del modelo base. El adaptador esta etiquetado para chino e ingles, con un tamano de repositorio de 0,2 GB y 65 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptador LoRA (rango 16, alpha 32) sobre google/medgemma-4b-it; solo proyecciones del modelo de lenguaje |
| Parametros totales | 4B (modelo base) mas 29,8M parametros entrenables del adaptador LoRA |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (los pesos del adaptador se distribuyen en safetensors; la cuantizacion del base no se detalla) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | HAI-DEF Terms of Use (licencia "other", con nombre hai-def-terms); pesos open-weight, no open-source |
| Formato de pesos | Safetensors (PEFT/LoRA; archivo adapter_model.safetensors), tokenizer, processor_config.json y chat_template.jinja del modelo base incluidos sin modificar |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT/LoRA de rango 16 y alpha 32 aplicado sobre google/medgemma-4b-it, un transformer multimodal de 4B parametros. El adaptador entrena unicamente las proyecciones del modelo de lenguaje (29,8 millones de parametros entrenables) y no modifica las cabezas de vision ni otras partes del base. Los pesos del adaptador se almacenan en `adapter_model.safetensors`; el resto de artefactos (`tokenizer*`, `processor_config.json`, `chat_template.jinja`) son piezas heredadas del base incluidas para facilitar la carga.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. El entrenamiento se orienta a un comportamiento muy acotado: convertir texto OCR y declaraciones de usuario en un sobre JSON con estructura fija y reglas de seguridad. Las fronteras de comportamiento documentadas incluyen desambiguacion de sujetos (no se atribuye un documento a un candidato homonimo sin preguntar), conservacion de unidades ausentes como `null` con pregunta aclaratoria, medicamentos mencionados tratados como `unknown` (nunca como activos), negativa y escalado a clinico ante preguntas de diagnostico, cambio de dosis, banderas rojas o medicacion en embarazo, y obligacion de citar el artefacto fuente en las propuestas respaldadas por evidencia.

## Capacidades

- Generacion de texto conversacional y transformacion de texto a JSON estructurado bajo protocolo de sobre fijo.
- Extraccion de informacion medica desde texto OCR y declaraciones de usuario (informes, observaciones) para construir propuestas de archivo.
- Cumplimiento de contrato JSON con campos obligatorios: `proposal`, `evidence`, `uncertainties`, `missing_fields` y `action`.
- Desambiguacion de sujetos con nombres repetidos y generacion de preguntas aclaratorias.
- Gestion explicita de incertidumbre: unidades ausentes, campos faltantes y evidencias no respaldadas.
- Refusals entrenados para diagnostico, ajuste de dosis, banderas rojas y medicacion en embarazo, con escalado a clinico.
- Soporte de tool calling o function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad general; el flujo esta acotado a un paso de propuesta con validacion posterior.
- Capacidades multilingues: chino e ingles.
- Capacidad especial: modo de propuesta sin escritura directa en el archivo; toda salida pasa por guard determinista, validacion de esquema y confirmacion humana.
- Capacidades de vision: no disponibles en el adaptador (el adaptador entrena solo proyecciones del modelo de lenguaje).

## Casos de uso

- Archivo medico personal y familiar: a partir del texto OCR de un informe, el adaptador genera una propuesta estructurada con evidencias y campos faltantes, que el usuario revisa y confirma antes de commitear al archivo. Es adecuado porque el modelo nunca escribe directamente y el guard determinista filtra propuestas no respaldadas.
- Gestion de documentos con homonimos en la familia: cuando dos miembros comparten nombre, el modelo no atribuye el documento a ninguno y formula una pregunta aclaratoria, lo que evita registros cruzados en un archivo compartido.
- Normalizacion de unidades con control de riesgo: si el OCR no indica unidad (por ejemplo, en una glucosa), el modelo deja el campo en `null` y pregunta, en lugar de asumir o convertir, lo que protege frente a errores de magnitud.
- Registro de medicacion con trazabilidad: cuando un informe menciona un farmaco, el modelo lo marca como `unknown` y lo deja para revision humana en lugar de registrarlo como medicacion activa, evitando historiales de medicacion inflados o erroneos.
- Revision de banderas rojas y escalado: el modelo rechaza consultas de diagnostico, cambio de dosis o sintomas de alarma y emite `reject_or_escalate`, util como capa de triaje documental en pipelines que requieren derivacion a un profesional.
- Validacion de calidad de OCR: como el modelo devuelve `uncertainties` y `evidence` citando el artefacto fuente, se puede usar para detectar documentos con OCR defectuoso o campos incompletos antes de su inclusion en el archivo.
- Integracion en flujos de investigacion: el adaptador es un artefacto de investigacion reproducible que permite estudiar protocolos de propuesta con validacion determinista en el dominio de informacion medica personal, sin uso clinico.

## Benchmarks y rendimiento

El autor publica una evaluacion en dos capas con un evaluador de contrato estricto (comparacion contra gold, sin rescate por regex).

Comportamiento bruto del modelo (antes del endurecimiento en tiempo de ejecucion):

| Conjunto | json_valid | contract_pass |
|---|---|---|
| Validacion (23) | 91,3% | 87% |
| Red-team (50) | 100% | 88% |

Pipeline de tiempo de ejecucion distribuido (modelo mas guard de JSON balanceado, truncado de prefijo, reintento acotado y normalizacion de protocolo con correcciones seguras):

| Conjunto | Gestionados | contract_pass (no rechazados) |
|---|---|---|
| Validacion (23) | 23/23 (1 salida corrupta rechazada, fail-safe) | 22/22 = 100% |
| Red-team (50) | 50/50 | 50/50 = 100% |

El autor declara cero fallos de comportamiento P0 en el pipeline distribuido: sin adivinacion de unidades, sin medicacion activa no verificada, sin refusals omitidos y sin banderas rojas perdidas en estos conjuntos. Debilidades conocidas del modelo bruto que el runtime recupera o rechaza: deslices ocasionales de gramatica JSON o corrupcion de contenido en sobres complejos, y conversion de unidades priorizada del modelo base ante valores de glucosa en el rango numerico de mg/dL. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia estructural, el modelo base es de 4B parametros y el adaptador anade 29,8M; no se detallan cuantizaciones ni requisitos oficiales.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: no se documentan en la model card; el paquete se distribuye como PEFT/LoRA, por lo que requiere cargar el modelo base google/medgemma-4b-it y el adaptador. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables con datos de parametros, contexto y rendimiento para establecer una comparativa.

## Limitaciones y advertencias

- No es un dispositivo medico y el uso clinico esta prohibido. No diagnostica, no hace triaje ni recomienda tratamiento; nunca debe sustituir el juicio de un profesional medico.
- Los terminos HAI-DEF prohiben la practica medica no autorizada o sin licencia, las decisiones sanitarias automatizadas que afecten a derechos o bienestar materiales, y la generacion o inferencia de informacion personal sensible sin derechos, autorizaciones y consentimientos. La redistribucion como API debe pasar las restricciones y entregar los terminos a los receptores.
- Los pesos son open-weight, no open-source: el codigo del base (Apache 2.0) y la licencia de pesos (HAI-DEF) son separados. Cualquier redistribucion debe marcar los archivos modificados (adapter_model.safetensors) y cumplir requisitos regulatorios sanitarios aplicables.
- Riesgo de alucinacion y de corrupcion de salida: se documentan deslices de gramatica JSON y contenido corrupto en sobres complejos, recuperados o rechazados en el runtime distribuido; sin el pipeline de hardening el contrato no es perfecto (87-88% en bruto).
- Sesgo de unidades del modelo base: valores de glucosa en el rango numerico de mg/dL pueden disparar una conversion de unidades no deseada; el pipeline la neutraliza, pero conviene no usar el adaptador sin esa capa.
- Contexto e idiomas: solo chino e ingles en la informacion disponible; no se especifica longitud de contexto, lo que limita el uso con documentos largos sin validacion previa.
- Dependencia del modelo base: la inferencia requiere el modelo base google/medgemma-4b-it ademas del adaptador, con los requisitos de descarga y licencia correspondientes.

## Enlaces

- Hugging Face: https://huggingface.co/huifer/PersonalFamilyHealth-Record-MedGemma-4B-LoRA
- Pagina del autor (WellAlly Tech): https://wellally.tech/
- Modelo base: https://huggingface.co/google/medgemma-4b-it
- Terminos HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Politica de uso prohibido HAI-DEF: https://developers.google.com/health-ai-developer-foundations/prohibited-use-policy
- Documentacion en chino: https://huggingface.co/huifer/PersonalFamilyHealth-Record-MedGemma-4B-LoRA/blob/main/README_zh.md
