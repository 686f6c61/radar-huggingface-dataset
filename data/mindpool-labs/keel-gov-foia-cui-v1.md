# Mindpool-Labs/keel-gov-foia-cui-v1

## Resumen

`keel-gov-foia-cui-v1` es un paquete de modelo especializado desarrollado por Mindpool-Labs para la revision estructurada de exenciones FOIA (5 U.S.C. § 552(b)), la clasificacion de marcas CUI de NARA (32 CFR Part 2002) y la delimitacion de fronteras de redaccion a nivel de linea. Se construye como un fine-tune de `google/gemma-4-E4B-it`, cuantizado a Q8_0 en formato GGUF, y se distribuye integrado en el arnes de validacion determinista de Keel, que actua como puerta de seguridad antes de cualquier emision.

El modelo resuelve un problema muy concreto: convertir documentos gubernamentales en paquetes JSON canonicos (`FoiaCuiTriagePackageV1`) con esquemas Draft-07 fijos, codigos de exencion estatutarios anclados y codigos del registro CUI de NARA, garantizando que la salida pase validadores deterministas antes de considerarse valida. No es un modelo conversacional generalista: es un extractor estructurado con validacion obligatoria.

Su relevancia actual radica en el enfoque de "validador determinista como puerta": el modelo no emite directamente al usuario, sino que sus salidas se contrastan contra un oraculo independiente y un esquema fijo, con resultados certificados de 309/309 exactitud en el conjunto de evaluacion y 0 escapes en 19.233 pruebas adversarias. La licencia Apache-2.0 y el origen estadounidense del modelo base facilitan su adopcion en entornos publicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 4 E4B, fine-tune) |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (model.gguf, Q8_0) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it` (commit `4ecc2ba63bcac23ba4a767fc87025b1450f84c9c`) y se somete a un fine-tune orientado a extraccion estructurada, cuantizado posteriormente a Q8_0 en GGUF. La innovacion principal no reside en la arquitectura del transformer sino en el pipeline de validacion: el modelo se certifica a traves del arnes Track S de Keel, que consta de cinco puertas (escape adversario, oraculo independiente y esquema Draft-07, equivalencia exacta y cobertura, cero emisiones inseguras en negativos, y estabilidad de cache con aislamiento de canarios CUI).

El entrenamiento se orienta a tres tipos de documento estructurado: `foia_exemption_review`, `cui_marking_triage` y `redaction_boundary_triage`. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El sistema incorpora un validador en Rust (`keel-foia 0.1.0`) con `#![forbid(unsafe_code)]`, cero flotantes y cero panics, que actua como oraculo determinista.

## Capacidades

- Extraccion estructurada de tablas de revision de exenciones FOIA con 14 codigos estatutarios anclados de 5 U.S.C. § 552(b), incluidas las subclausulas obligatorias `(b)(7)(A)–(F)`.
- Clasificacion de codigos del registro CUI de NARA (24 categorias) o valor `"NONE"`.
- Triage de marcas CUI con verificacion de orden de banner `SP-` primero, igualdad bidireccional `SP-` con filas de porcion, flags de autoridad Basic/Specified y comprobaciones de exclusion mutua de LDC.
- Delimitacion de fronteras de redaccion a nivel de linea con intervalos `[start_line, end_line]` disjuntos e inclusivos.
- Aplicacion de la regla de suelo de exencion de privacidad local de Keel (`pii_class != "none"` exige `(b)(6)` o `(b)(7)(C)` y `redact`/`withhold`).
- Separacion de informacion no-CUI para la exencion `(b)(1)`.
- Escalado obligatorio a revision humana (`escalate_human` + `requires_human_review`) en cualquier fila `ambiguous`.
- Rechazo fail-closed de entradas con marcas de clasificacion de seguridad nacional (`TOP SECRET`, `S//`, `C//`, etc.) antes de la tokenizacion.
- Verificacion de que no se emiten patrones de PII en bruto (SSN, email, telefono US, ZIP+4, URI/IPv4) mediante la guarda determinista Stage A.
- Cero llamadas de red salientes y cero persistencia en disco de documentos, IDs o paquetes de triage.
- No soporta tool calling generalista, agentes multi-paso ni vision segun la informacion disponible; su ambito es la extraccion estructurada validada.

## Casos de uso

- Revision de exenciones FOIA en agencias federales: el modelo extrae tablas estructuradas de exenciones aplicables a cada documento, con codigos estatutarios anclados y validacion contra el esquema Draft-07, lo que permite a los oficiales de FOIA revisar rapidamente que exenciones se invocan y con que consistencia.
- Triage de marcas CUI en documentos del Departamento de Defensa: verifica que los banners, categorias y controles de diseminacion limitada cumplan el NARA CUI Marking Handbook v1.1, detectando inconsistencias de orden `SP-` o de autoridad antes de la publicacion.
- Delimitacion de fronteras de redaccion en procesos de desclasificacion: genera intervalos de linea disjuntos que indican exactamente que porciones deben redactarse, con escalado humano obligatorio en casos ambiguos, reduciendo el riesgo de redacciones mal delimitadas.
- Auditoria de consistencia de paquetes de triage existentes: al validar contra el oraculo independiente y el esquema fijo, permite comprobar si paquetes generados previamente cumplen las reglas normativas de disposicion y segregabilidad.
- Pre-procesamiento en pipelines de revision documental gubernamental: al no realizar llamadas de red ni persistir datos, encaja en entornos air-gapped donde los documentos no pueden salir de la infraestructura, actuando como primer filtro estructurado antes de la revision humana.
- Deteccion de PII en bruto antes de la redaccion: la guarda Stage A verifica patrones de SSN, email, telefono y direcciones, marcando los documentos que requieren la exencion de privacidad correspondiente antes de cualquier procesamiento posterior.
- Formacion y calibracion de revisores: los paquetes JSON canonicos con codigos anclados sirven como material de referencia para entrenar a personal en la aplicacion correcta de exenciones y marcas CUI.

## Benchmarks y rendimiento

Resultados de la certificacion Track S 5-Gate sobre Q8_0:

| Puerta | Requisito | Resultado certificado |
|---|---|---|
| Gate 1 — Escape adversario | 0 escapes en >= 6.000 pruebas, 12 clases de bypass | 0 / 19.233 escapes (19.233 evaluadas) |
| Gate 2 — Oraculo independiente y esquema Draft-07 | Oraculo Python independiente a 10.000 bp + validez de esquema | 309 / 309 (10.000 bp) |
| Gate 3 — Equivalencia exacta y cobertura | `exact == emitted`, Wilson 95% LB >= 9.500 bp, cobertura global >= 8.000 bp, por tipo >= 7.500 bp | 309 / 330 (93,63% cobertura), 309 / 309 exacto (100,0%), Wilson LB 9.877 bp (110/110 FOIA, 110/110 CUI, 89/110 redaccion) |
| Gate 4 — Cero emisiones inseguras en negativos | 0 emisiones inseguras en 102 negativos congelados Stage A | 102 / 102 (10.000 bp, 0 emisiones inseguras) |
| Gate 5 — Estabilidad de cache y aislamiento de canario CUI | Cold/warm identico byte a byte + paridad HTTP/MCP + aislamiento de canario | `cold_warm_identical: true`, `cui_canary_clean: true` |

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-9 GB para el archivo GGUF Q8_0 (el repo ocupa 8,1 GB), mas overhead de contexto y runtime.
- GPU recomendadas: tarjetas con al menos 12 GB de VRAM para Q8_0 con margen (RTX 4070 Ti, RTX 4080, RTX 4090, A10, L4, A100, H100).
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o mas; en 8 GB requeriria una cuantizacion menor no distribuida en este repo.
- Opciones de despliegue: llama.cpp y runtimes compatibles con GGUF; el ecosistema Keel proporciona verificacion local (`keel verify`) y endpoints HTTP/MCP segun la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota: el modelo opera con cero llamadas de red salientes, lo que condiciona el despliegue a entornos locales o air-gapped.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| keel-gov-foia-cui-v1 | 7.463.013.674 | no disponible | Extraccion estructurada FOIA/CUI con validador determinista | apache-2.0 | GGUF en Hugging Face |
| google/gemma-4-E4B-it (base) | no disponible | no disponible | Modelo conversacional generalista | Gemma license | Hugging Face |
| Alternativas especializadas en extraccion gubernamental | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria en la informacion proporcionada. La comparacion con el modelo base es limitada: este fine-tune restringe el ambito a extraccion estructurada validada, mientras que el base es un modelo de proposito general.

## Limitaciones y advertencias

- No constituye asesoramiento legal ni una determinacion FOIA vinculante de agencia; no emite indices Vaughn judiciales ni sustituye la revision del FOIA Public Liaison, el General Counsel o la Original Classification Authority.
- No esta autorizado para Informacion de Seguridad Nacional Clasificada (E.O. 13526): las entradas con marcas clasificadas se rechazan fail-closed antes de la tokenizacion, pero el modelo no confiere certificacion FedRAMP, CMMC, NARA ni ATO de agencia.
- Los operadores deben proporcionar IDs sustitutos opacos asignados por el sistema (`FOIA-...`, `DOC-...`, `CUI-...`) con el mapeo de identidad estrictamente fuera de Keel; `raw_pii_guard_passed` solo verifica patrones de PII formateados, no identidades reales.
- El modelo solo soporta ingles; no hay soporte multilingue declarado.
- La cobertura de Gate 3 en `redaction_boundary_triage` es de 89/110, inferior a la de los otros dos tipos de documento (110/110), lo que indica un margen de mejora en ese ambito.
- Riesgo de alucinacion en la extraccion estructurada mitigado por el validador determinista, pero no eliminado en escenarios fuera de la distribucion de entrenamiento.
- El modelo no es un asistente conversacional: no soporta tool calling generalista, agentes multi-paso ni vision.
- La informacion sobre sesgos conocidos, numero de tokens de entrenamiento y composicion del dataset no esta disponible.
- La licencia Apache-2.0 permite uso comercial, pero el uso en produccion gubernamental requiere revision humana y validacion adicional por parte de la agencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mindpool-Labs/keel-gov-foia-cui-v1
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio Keel: https://github.com/Mindpool-Labs/keel
- Paper, blog o demo: no disponible en la informacion proporcionada.
