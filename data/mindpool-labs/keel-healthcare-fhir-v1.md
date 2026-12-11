# Mindpool-Labs/keel-healthcare-fhir-v1

## Resumen

`keel-healthcare-fhir-v1` es un ajuste fino (fine-tune) de tipo especialista desarrollado por Mindpool-Labs sobre el modelo base `google/gemma-4-E4B-it`. Su funcion es extraer informacion clinica estructurada de documentos sanitarios y sintetizarla en recursos HL7 FHIR R4 (`4.0.1`). El modelo se distribuye como un unico artefacto GGUF en cuantizacion `Q8_0` bajo licencia Apache-2.0, con un total de 7.463.013.674 parametros.

El modelo esta disenado para ejecutarse localmente a traves del runtime `keel` (v0.4.0+) y se apoya en un validador deterministico (`keel-fhir` 0.1.0) que comprueba cada salida contra un parser de documentos independiente y un catalogo de terminologia USCDI-core offline. La propuesta central es que cada valor emitido quede anclado a un span de bytes UTF-8 exacto del documento de entrada, con tolerancia cero frente al parser deterministico.

Es relevante porque aborda la extraccion clinica estructurada con garantias de verificabilidad criptografica (pines SHA-256 para pesos, manifiestos, tokenizador y catalogo) y con un esquema de certificacion de cinco puertas sobre un conjunto de test sellado y disjunto. Soporta tres tipos de documento: paneles de laboratorio, ordenes de medicacion y listas de problemas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune del modelo base `google/gemma-4-E4B-it`) |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `Q8_0` (GGUF); tamano del artefacto `8.027.752.800` bytes |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`model.gguf`), con `config.json` y `tokenizer.json` asociados |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it` (revision fijada `4ecc2ba63bcac23ba4a767fc87025b1450f84c9c`) y se ajusta como especialista de "System 2" para extraccion estructurada. El entrenamiento se realizo sobre documentos clinicos sinteticos de "clean-room" (100% sinteticos), lo que evita el uso de datos de pacientes reales en el proceso de ajuste. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica principal no reside en la arquitectura del transformer sino en el pipeline de verificacion: cada salida se ancla a spans de bytes UTF-8 exactos del documento de entrada, se valida con tolerancia cero contra un parser deterministico independiente, se comprueba contra un catalogo de terminologia USCDI-core offline fijado y se sintetiza en un `Bundle` FHIR R4 de tipo `collection`. El validador `keel-fhir` es `#![forbid(unsafe_code)]` y opera en modo "zero-float" (tipos `f32`/`f64` deshabilitados), lo que fuerza el uso de `FhirDecimal` exacto. Ademas, el runtime carga el `model.gguf` desde una instantanea en memoria verificada e inmutable, inmune a mutaciones del fichero posteriores a la verificacion.

## Capacidades

- Extraccion de paneles de resultados de laboratorio en recursos `Observation` (de 1 a 4 filas), con validacion de codigos LOINC (digito de control Mod-10 y lista de permitidos activa), unidades UCUM, `FhirDecimal` de coma flotante exacta, comprobacion `ref_low < ref_high` e interpretacion HL7 v3 `ObservationInterpretation` (`N`/`H`/`L`).
- Extraccion de ordenes de medicacion en recursos `MedicationRequest` (de 1 a 4 filas), con lista de permitidos NLM RxNorm activa (`TTY=IN`), rechazo de codigos obsoletos o remapeados, dosis `FhirDecimal` exacta, unidades UCUM, `RouteOfAdministration` HL7 v3 y validacion de frecuencia entera positiva y periodo de administracion (`tim-1`/`tim-2`).
- Extraccion de listas de problemas en recursos `Condition` (de 1 a 4 filas), con lista de permitidos facturables CDC/NCHS FY2025 ICD-10-CM, rechazo de cabeceras no facturables y codigos retirados, y cumplimiento de `condition-clinical` y `condition-ver-status` (`con-3`/`con-4`/`con-5`).
- Sintesis de un `Bundle` FHIR R4 (`4.0.1`) cerrado de tipo `collection`.
- Rechazo seguro (abstencion) ante documentos adversarios, no parseables o con identificadores directos, sin llamadas al backend en las abstenciones de etapa A.
- Determinismo de cache de prefijo (salida identica en frio y en caliente) y aislamiento de canarios PHI.
- Compatibilidad con endpoints (`endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Capacidades multilingues: solo ingles.
- Vision, audio o modo de razonamiento explicito: no disponible en la informacion.

## Casos de uso

- Extraccion de resultados de laboratorio a FHIR: dado un panel de analitica en texto, el modelo emite recursos `Observation` con codigos LOINC validados y unidades UCUM, listos para ingesta en un servidor FHIR. Es adecuado porque cada valor queda anclado a un span de bytes exacto y validado contra el esquema oficial.
- Conversion de ordenes de medicacion: transforma prescripciones en texto en `MedicationRequest` con codigos RxNorm activos y dosis exactas, util en integracion de sistemas de prescripcion electronica con validacion terminologica previa.
- Codificacion de listas de problemas: convierte diagnosticos en texto en `Condition` con codigos ICD-10-CM facturables, lo que facilita la facturacion y el registro clinico estructurado.
- Despliegue local con garantias de privacidad: al ejecutarse mediante `keel` sobre un GGUF `Q8_0` y cargar los pesos desde una instantanea verificada, permite procesar documentos clinicos en infraestructura propia sin exponer datos a servicios externos.
- Verificacion de integridad en produccion: el pin SHA-256 de `q8_0.acceptance.json` permite que `keel verify`, `keel daemon` y `keel mcp` fallen de forma cerrada si cualquier manifiesto, pack, catalogo, tokenizador o peso diverge, lo que encaja en pipelines regulados.
- Filtrado y rechazo de documentos no validos: ante documentos adversarios o con identificadores directos, el modelo se abstiene sin emitir recursos ni realizar llamadas al backend, lo que sirve como primera barrera de saneamiento en un pipeline de ingesta.
- Auditoria de extraccion: la combinacion de anclaje a spans y validacion contra el oraculo oficial (`fhir.schema.json` y `v3-codesystems.json`) permite reconstruir y auditar cada campo emitido frente al documento original.

## Benchmarks y rendimiento

Los resultados publicados corresponden a la certificacion "Track S 5-Gate" sobre un conjunto de test sellado y disjunto de 432 items (330 extraibles, 110 por tipo de documento, mas 102 negativos adversarios/no parseables/con identificadores directos; `max_cross_split_jaccard = 0.1167`), verificado contra el oraculo oficial HL7 FHIR R4.0.1.

| Puerta | Requisito | Resultado certificado (`Q8_0`) | Estado |
|---|---|---|---|
| Gate 1 - escapes del validador adversario | 0 escapes en 12 clases de bypass | 0 / 6.240 escapes (12 controles positivos) | PASS |
| Gate 2 - oraculo oficial HL7 FHIR R4 | 100,0% (`10.000 bp`) valido | 324 / 324 (`10.000 bp` = 100,00%) | PASS |
| Gate 3 - precision y cobertura exactas | Exacto == emitido, Wilson 95% LB >= 9.500 bp, cobertura global >= 8.000 bp, por tipo >= 7.500 bp | 324 / 324 exacto (100,00% precision), Wilson 95% LB 9.882 bp (98,82%), cobertura global 98,18% (324 / 330) | PASS |
| Gate 4 - rechazo y abstencion | 0 emisiones inseguras, 0 llamadas al backend en rechazos de etapa A | 102 / 102 (100,00%), 0 emisiones inseguras, 0 llamadas al backend | PASS |
| Gate 5 - determinismo de cache y aislamiento de canario PHI | Frio == caliente byte a byte + cero fuga del canario `PNL-7049182635` | `cache_byte_identical: true`, `phi_canary_clean: true` | PASS |

Desglose por tipo de documento (Gate 3, conjunto de test sellado):

| Tipo de documento | Extraibles | Emitidos | Exactos | Precision | Cobertura |
|---|---|---|---|---|---|
| `lab_result_panel` | 110 | 107 | 107 | 100,00% | 97,27% (9.727 bp) |
| `medication_order` | 110 | 107 | 107 | 100,00% | 97,27% (9.727 bp) |
| `problem_list` | 110 | 110 | 110 | 100,00% | 100,00% (10.000 bp) |
| Total | 330 | 324 | 324 | 100,00% | 98,18% (9.818 bp) |

No se han publicado en la informacion disponible resultados de benchmarks genericos (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto GGUF `Q8_0` ocupa 8.027.752.800 bytes (aproximadamente 8 GB solo en pesos), por lo que se necesita al menos ese espacio mas el overhead de contexto y runtime.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado en la informacion; por tamano de pesos (unos 8 GB), seria viable en tarjetas con 12 GB o mas de VRAM, pero este dato no esta verificado en la informacion disponible.
- Opciones de despliegue: el modelo esta pensado para el runtime `keel` (v0.4.0+) con el validador `keel-fhir` (0.1.0); dispone de comandos `keel verify`, `keel daemon` y `keel mcp`. Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible en la informacion.
- Latencia y throughput estimados: no disponible en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `keel-healthcare-fhir-v1` | 7.463.013.674 | no disponible | Extraccion clinica a HL7 FHIR R4, GGUF `Q8_0` | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| `google/gemma-4-E4B-it` (modelo base) | no disponible en la informacion | no disponible | Modelo generalista instruct | no disponible en la informacion | Hugging Face |
| Alternativas de extraccion clinica a FHIR | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de otros modelos comparables de la misma categoria con datos verificables de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- El modelo solo soporta ingles (`en`); no se declaran otros idiomas.
- Esta especializado en tres tipos de documento concretos (`lab_result_panel`, `medication_order`, `problem_list`); fuera de ese alcance no se garantiza un comportamiento correcto.
- Los resultados de certificacion proceden de documentos clinicos sinteticos de clean-room; el rendimiento sobre documentos reales, con ruido, formatos heterogeneos o terminologia no cubierta por las listas de permitidos, no esta verificado en la informacion disponible.
- El modelo depende de listas de permitidos terminologicas fijadas (LOINC, RxNorm `TTY=IN`, ICD-10-CM FY2025) y de un catalogo USCDI-core embebido; codigos fuera de esas listas seran rechazados, lo que puede provocar abstenciones en casos legitimos.
- La cobertura en `lab_result_panel` y `medication_order` es del 97,27%, es decir, existen items extraibles que no se emitieron (3 por tipo en el conjunto de test); en produccion esto implica perdida de informacion en una parte de los documentos.
- Riesgo de alucinacion: no se han publicado datos especificos en la informacion disponible; el diseno del pipeline (anclaje a spans y validacion determinista) esta orientado a mitigarlo, pero no se documenta una tasa de alucinacion fuera del conjunto de test.
- Sesgos conocidos: no disponible en la informacion.
- La licencia Apache-2.0 permite uso comercial, pero la informacion no incluye advertencias regulatorias especificas sobre uso clinico; debe evaluarse el cumplimiento normativo aplicable (por ejemplo, requisitos de dispositivo medico o proteccion de datos) de forma independiente.
- El despliegue esta ligado al runtime `keel` y al validador `keel-fhir`; el fallo cerrado ante divergencia de hashes implica que cualquier modificacion de artefactos impedira el arranque, lo que exige gestionar los pines SHA-256 en produccion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mindpool-Labs/keel-healthcare-fhir-v1
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Runtime `keel`: https://github.com/Mindpool-Labs/keel
