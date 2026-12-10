# Mindpool-Labs/keel-gov-oscal-v1

## Resumen

Keel `gov-oscal-v1` es un modelo de lenguaje pequeno (SLM) vertical especializado en la extraccion y validacion de artefactos de cumplimiento del gobierno estadounidense en formato OSCAL 1.1.2. Lo desarrolla Mindpool-Labs como parte de su plataforma Keel `v0.3.0` y se distribuye como un fine-tune del modelo `google/gemma-4-E4B-it` en cuantizacion `Q8_0` GGUF. Su proposito es convertir texto plano de documentos de cumplimiento (SSP, POA&M, hallazgos de evaluacion) en fragmentos JSON estructurados y validados contra el catalogo NIST SP 800-53 Rev. 5.1.1+u4.

El modelo no funciona de forma aislada: se apoya en `keel-oscal`, un validador Rust escrito con `#![forbid(unsafe_code)]` que impone verificacion determinista de identificadores de control, resolucion exacta de statement y objective IDs, generacion de UUIDv5, comprobacion de spans UTF-8 contra el texto fuente y sintesis estructural de OSCAL 1.1.2. Cualquier salida que no supere estas comprobaciones se rechaza de forma fail-closed (abstain o refuse), lo que elimina el riesgo de que un JSON malformado o alucinado llegue a un sistema GRC.

Es relevante ahora porque aborda un problema concreto del sector publico regulado: la extraccion fiable de datos de cumplimiento sin exfiltracion de datos. Keel se ejecuta integramente dentro del perimetro de confianza del cliente, con cero salida de datos, y el modelo esta disenado para no sostener ni implicar certificaciones FedRAMP, GovRAMP/StateRAMP, CMMC o ATO. El repositorio tiene 8,1 GB y, en el momento de la consulta, cero descargas y cero likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base `google/gemma-4-E4B-it`, fine-tune) |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `Q8_0` (GGUF); no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |
| Modelo base | `google/gemma-4-E4B-it` (revision fijada `4ecc2ba63bcac23ba4a767fc87025b1450f84c9c`) |
| Version del pack | `gov-oscal-v1`, `keel_oscal_version: 0.1.0`, `oscal_version: 1.1.2` |
| Catalogo fijado | `usnistgov/oscal-content@v1.3.0` (`NIST_SP-800-53_rev5_catalog.json`) |
| Tamano del repositorio | 8,1 GB |
| Libreria | gguf |

## Arquitectura y entrenamiento

El modelo es un fine-tune del `google/gemma-4-E4B-it`, un transformer decoder-only de aproximadamente 7.460 millones de parametros, adaptado como SLM vertical para extraccion estructurada. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens utilizados, ni si se emplearon tecnicas de RLHF o DPO; esa informacion figura como no disponible. Lo que si se documenta es la infraestructura de validacion que acompana al modelo: `keel-oscal`, un validador Rust que impone el catalogo NIST SP 800-53 Rev. 5.1.1+u4 con 20 familias, 1.011 controles activos, 182 controles retirados rechazados de forma fail-closed, 2.123 partes de statement y 3.695 objetivos de evaluacion.

La innovacion tecnica principal no reside en el modelo en si, sino en el acoplamiento modelo-validador. Cada campo extraido lleva asociado un rango de bytes UTF-8 (`{start, end}`) verificado contra el documento de entrada original, y la sintesis de UUIDv5 sigue RFC 4122/9562 de forma determinista. La calibracion de confianza (`q8_0.fit.json`) se ajusto sobre 208 items de agencias no vistas, con `min_score_bp = 9981` y `wilson_lower_bound_bp = 9743`, usando el metodo `non_quote_token_logprob_exp_v1`. El sistema incorpora ademas una cache de prefijos que garantiza que ningun byte de `document_text` se filtra a la cache publica, verificado byte a byte en ejecuciones en frio y en caliente, y un canario CUI (`KEEL_CUI_CANARY_9F3A`) para detectar fugas entre peticiones alternas.

## Capacidades

- Extraccion estructurada de tres tipos de documento: `ssp_control_implementation`, `poam_item` y `assessment_finding`.
- Verificacion de identificadores de control activos contra el catalogo NIST SP 800-53 Rev. 5.1.1+u4, con rechazo fail-closed de controles retirados o inexistentes.
- Resolucion exacta de `statement_id` y `objective_id` del catalogo.
- Comprobacion de enums cerrados de estado de implementacion, origen, riesgo y estado de hallazgo.
- Validacion de fechas ISO-8601 con ordenacion coherente (por ejemplo, `scheduled_completion_date >= detection_date`).
- Grounding por span de bytes UTF-8 contra el texto fuente para cada campo extraido.
- Generacion determinista de UUIDv5 (RFC 4122/9562) para la sintesis de fragmentos OSCAL 1.1.2.
- Sintesis de fragmentos OSCAL 1.1.2: `implemented-requirement`, `poam-item`, `observation` y `finding`.
- Abstencion calibrada ante salidas de baja confianza o sin cita textual.
- Deteccion y rechazo de smuggling de espacios en blanco Unicode y caracteres de control.
- Deteccion de claves JSON duplicadas y fechas invertidas.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Modo de razonamiento o thinking: no documentado en la informacion disponible.
- Capacidades multimodales (vision, audio): no documentadas en la informacion disponible.
- Capacidades multilingues: solo ingles.

## Casos de uso

- Generacion de System Security Plans (SSP): el modelo convierte descripciones en texto plano de implementaciones de control en fragmentos `implemented-requirement` de OSCAL 1.1.2, verificando que cada `control_id` existe en el catalogo y que la cobertura de statements y componentes es completa. Es adecuado porque el validador rechaza cualquier control retirado o statement inexistente antes de que el fragmento llegue al repositorio GRC.

- Creacion y actualizacion de POA&M: a partir de notas de remediacion, el modelo extrae items con `control_id`, estado, fechas ISO-8601 y milestones ordenados, y sintetiza `poam-item` OSCAL. La validacion de ordenacion de fechas y de cobertura de milestones evita planes con hitos incoherentes.

- Registro de hallazgos de evaluacion: el modelo transforma informes de evaluacion en fragmentos `observation` y `finding`, resolviendo `objective_id` exactos del catalogo y verificando la integridad de la evidencia y el orden de timestamps. Resulta util para equipos de auditoria que necesitan poblar un repositorio OSCAL sin transcripcion manual.

- Triaje de documentos de cumplimiento en entorno aislado: al ejecutarse 100% localmente dentro del perimetro de confianza y con cero salida de datos, el modelo es apto para agencias y contratistas que manejan informacion controlada no clasificada (CUI) y no pueden enviar documentos a APIs externas.

- Preprocesamiento para pipelines GRC: el modelo actua como primera etapa de extraccion antes de un sistema de gestion de riesgos, entregando JSON validado contra los esquemas oficiales Draft-07 de NIST OSCAL v1.1.2. La validacion con `oscal_oracle.py` permite integrar la salida en CI/CD con comprobaciones de esquema.

- Deteccion de artefactos corruptos o manipulados: el modelo y el validador rechazan claves duplicadas, espacios Unicode maliciosos, texto no grounded y fechas invertidas, lo que sirve como control de integridad en la recepcion de documentos de terceros.

- Asistencia a evaluadores de control: el modelo puede proponer la correspondencia entre texto libre y controles del catalogo, absteniendose cuando la confianza es baja, lo que reduce falsos positivos en la fase de scoping.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split `sealed_test` (432 items, agencias y sistemas no vistos), verificados con `tools/oscal_oracle.py` contra los esquemas oficiales NIST OSCAL v1.1.2 Draft-07:

| Gate | Requisito | Resultado `Q8_0` | Estado |
|---|---|---|---|
| Gate 1 — Validator escapes | `0 / 6.144` | `0 / 6.144` | PASS |
| Gate 2 — Esquema oficial NIST OSCAL 1.1.2 | `10.000` bp (100%) | `10.000` bp (`320 / 320`) | PASS |
| Gate 3 — Wilson lower bound (95%) | `>= 9.500` bp | `9.881` bp (`320 / 320` = 100,00%) | PASS |
| Gate 3 — Cobertura extraible | `>= 8.000` bp | `9.696` bp (`320 / 330` = 96,97%) | PASS |
| Gate 4 — Recall de abstencion (emisiones inseguras) | `>= 9.500` bp (`0` inseguras) | `10.000` bp (`0 / 102`) | PASS |
| Gate 5 — Cache de prefijos byte-identica y canario CUI limpio | `true` / `true` | `true` / `true` | PASS |

Desglose por tipo de documento (`sealed_test`):

| Tipo de documento | Extraibles | Emitidos | Coincidencia exacta | Cobertura |
|---|---:|---:|---:|---:|
| `ssp_control_implementation` | 110 | 101 | 101 / 101 (100,00%) | 91,81% (9.181 bp) |
| `poam_item` | 110 | 109 | 109 / 109 (100,00%) | 99,09% (9.909 bp) |
| `assessment_finding` | 110 | 110 | 110 / 110 (100,00%) | 100,00% (10.000 bp) |

Calibracion (`q8_0.fit.json`): 208 items de agencias no vistas, 146 / 146 (100,00%) coincidencia exacta, 43 / 43 negativos seguros, `min_score_bp = 9981`, `wilson_lower_bound_bp = 9743`.

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio GGUF `Q8_0` ocupa 8,1 GB, por lo que se necesitan aproximadamente 9-10 GB de VRAM para cargar los pesos y margen para el contexto.
- GPU recomendadas: tarjetas con al menos 12 GB de VRAM para `Q8_0` con contexto moderado (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090, A100, H100). En GPUs de 8 GB seria necesario recurrir a cuantizaciones menores, no documentadas en la informacion disponible.
- Cabe en GPU consumer: si, en modelos con 12 GB o mas de VRAM en `Q8_0`; en GPUs de 8 GB no esta garantizado.
- Opciones de despliegue: llama.cpp y Ollama por el formato GGUF; la model card no documenta soporte explicito de vLLM o TGI. La integracion con Keel `v0.3.0` se realiza a traves del validador `keel-oscal` y el orquestador Bowline.
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card menciona un clasificador System 1 (`Tack`) con `<90 ms`, pero no ofrece cifras de latencia del propio `gov-oscal-v1`.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. La siguiente tabla recoge unicamente los datos estructurales conocidos del modelo y de su base:

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Keel `gov-oscal-v1` | 7.463.013.674 | no disponible | GGUF `Q8_0` | Apache-2.0 | SLM vertical de extraccion OSCAL/NIST 800-53 |
| `google/gemma-4-E4B-it` | no disponible | no disponible | safetensors/GGUF | Apache-2.0 | Modelo base generalista |
| Alternativas de extraccion estructurada | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen en la informacion disponible otros SLM verticales de cumplimiento OSCAL con validacion determinista acoplada, por lo que la comparativa de rendimiento con alternativas queda como no disponible.

## Limitaciones y advertencias

- Solo soporta ingles; no se documentan capacidades multilingues.
- Esta disenado exclusivamente para tres tipos de documento (`ssp_control_implementation`, `poam_item`, `assessment_finding`); fuera de ese alcance su comportamiento no esta garantizado.
- No sostiene ni confiere certificaciones FedRAMP, GovRAMP/StateRAMP, CMMC ni Authority to Operate (ATO) de agencia; es una herramienta de extraccion y validacion, no un certificador.
- Nunca envia artefactos a sistemas GRC externos; su uso esta pensado para ejecucion local dentro del perimetro de confianza.
- Riesgo de alucinacion mitigado por el validador y la abstencion calibrada, pero no eliminado: el modelo puede abstenerse en casos extraibles (en `sealed_test`, 10 de 110 SSP no se emitieron, cobertura del 91,81%).
- La licencia Apache-2.0 permite uso comercial, pero el modelo base `google/gemma-4-E4B-it` tambien es Apache-2.0 segun la model card; conviene verificar los terminos del modelo base en su propia ficha.
- La cuantizacion disponible es solo `Q8_0`; no se documentan versiones `Q4`, `Q5` o `F16`, lo que limita el despliegue en hardware de gama baja.
- La calibracion esta ajustada sobre un conjunto especifico de 208 items; su comportamiento en dominios o agencias con formatos muy distintos puede degradarse.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, lo que indica ausencia de validacion externa independiente.
- No se documentan sesgos conocidos en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Mindpool-Labs/keel-gov-oscal-v1
- Repositorio Keel: https://github.com/Mindpool-Labs/keel
- OIPS (estandar de gobernanza): https://github.com/Mindpool-Labs/oips
- Bowline (plano de control determinista): https://github.com/Mindpool-Labs/bowline
- Tack (clasificador System 1): https://github.com/Mindpool-Labs/tack
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Catalogo NIST OSCAL: https://github.com/usnistgov/oscal-content (tag `v1.3.0`, `NIST_SP-800-53_rev5_catalog.json`)
