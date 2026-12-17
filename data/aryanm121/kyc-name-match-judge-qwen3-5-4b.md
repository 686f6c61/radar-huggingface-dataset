# AryanM121/kyc-name-match-judge-qwen3.5-4b

## Resumen

`kyc-name-match-judge-qwen3.5-4b` es un adaptador LoRA (PEFT) entrenado sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por AryanM121 con la herramienta AutoScientist de Adaption. Su proposito es especifico: decidir si dos nombres procedentes de documentos de identidad indios (KYC) corresponden a la misma persona, devolviendo una decision estructurada en JSON con una razon categorica. Resuelve un problema donde la similitud de cadenas falla de forma sistematica: nombres escritos en alfabeto latino frente a devanagari, transliteraciones variables, iniciales, reordenamientos de nombre y apellidos, o diferencias de una sola letra entre personas distintas.

El modelo no es un LLM de proposito general, sino un clasificador de pares de nombres con salida JSON restringida a tres decisiones (SAME, NEEDS_PROOF, DIFFERENT) y once razones tipificadas. Esta disenado como herramienta de triaje que enruta pares a revision humana, no como sistema de aprobacion automatica de identidades. Su relevancia practica radica en que un adaptador de 170 MB sobre un modelo de 4B puede ejecutarse en un unico GPU en instalaciones propias o incluso en CPU, lo que permite procesar datos personales bajo requisitos de localizacion de datos (DPDP Act 2023, directiva RBI de 2018) sin enviar nombres a infraestructura externa.

El adaptador se publica bajo licencia Apache 2.0, con soporte declarado de ingles, hindi y marati, y fue entrenado sobre el dataset `AryanM121/indian-kyc-name-pairs`. El repositorio ocupa 0.2 GB e incluye 128 capas LoRA activas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-4B) con adaptador LoRA (PEFT) |
| Parametros totales | 4B en el modelo base; adaptador LoRA de aproximadamente 170 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la model card reporta ejecucion en fp16 en T4 y bf16 en CPU) |
| Idiomas soportados | Ingles (en), hindi (hi), marati (mr) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de 128 capas montado sobre Qwen/Qwen3.5-4B, un transformer decoder-only de 4.000 millones de parametros. El entrenamiento se realizo con AutoScientist de Adaption sobre el dataset `AryanM121/indian-kyc-name-pairs`, compuesto por pares de nombres indios etiquetados con decision y razon. La model card indica que los conjuntos de test estan separados por nombre: ningun nombre de pila, segundo nombre, apellido o par de aspecto similar presente en los tests aparece en los datos de entrenamiento, y los scripts de construccion lo verifican mediante aserciones.

La innovacion tecnica no reside en la arquitectura, sino en la formulacion de la tarea: el modelo emite un objeto JSON con dos campos (`decision` y `reason`) restringidos a un conjunto cerrado de categorias. Las decisiones son SAME (con razones EXACT, HONORIFIC, REORDERED, SPELLING_VARIANT, SCRIPT_VARIANT), NEEDS_PROOF (INITIALS, MISSING_PART, SURNAME_MISMATCH) y DIFFERENT (GIVEN_NAME_MISMATCH, MIDDLE_NAME_MISMATCH, INITIAL_CONFLICT). Esta restriccion convierte un problema abierto de comparacion de cadenas en una clasificacion auditable. No se mencionan tecnicas de RLHF, DPO ni decodificacion especulativa en la informacion disponible.

## Capacidades

- Comparacion de pares de nombres con salida JSON estructurada de decision y razon, con tasa de JSON valido del 100% en todos los conjuntos de evaluacion reportados.
- Manejo de variantes de escritura: honorificos, reordenamiento de componentes del nombre, variantes ortograficas y diferencias de alfabeto (latino frente a devanagari).
- Deteccion de coincidencias parciales por iniciales (por ejemplo, `Lakshmi K Reddy` frente a `Lakshmi Kumar Reddy`), que se clasifican como NEEDS_PROOF.
- Distincion entre diferencias de una sola letra que implican personas distintas (por ejemplo, `Seema` frente a `Reema`) y variantes ortograficas legitimas (`Laxmi Tewari` frente a `Lakshmi Tiwari`).
- Capacidad multilingue limitada a ingles, hindi y marati, con evaluacion especifica de pares cruzados entre latin y devanagari.
- No se documentan capacidades de generacion abierta, razonamiento general, codigo, matematicas, vision, tool calling ni uso como agente. El modelo esta especializado en la tarea de comparacion de nombres.

## Casos de uso

- Triaje de verificacion KYC en entidades reguladas: el modelo recibe el nombre tal como aparece en un PAN en latin y el nombre de un Aadhaar o voter ID en devanagari, y devuelve SAME, NEEDS_PROOF o DIFFERENT con la razon. Los pares NEEDS_PROOF se enrutan a un revisor humano con el motivo ya identificado (iniciales, parte faltante, apellido discrepante), lo que reduce el tiempo de revision.
- Onboarding bancario y de entidades de pago: integrado en el pipeline de apertura de cuenta, permite descartar automaticamente coincidencias exactas o con honorificos y aislar los casos ambiguos, manteniendo los nombres dentro de la infraestructura del banco para cumplir expectativas de localizacion de datos.
- Revision de expedientes historicos: procesamiento por lotes de pares ya almacenados para detectar falsos positivos de sistemas de coincidencia difusa previos. Con un rendimiento de aproximadamente 3 pares por segundo en modo batcheado, un millon de pares requiere del orden de 90 horas en un solo GPU.
- Cumplimiento en aseguradoras y telecomunicaciones: verificacion de que el nombre del titular en la poliza o contrato coincide con el documento de identidad presentado, con categorias de razon que sirven como registro de auditoria de la decision.
- Deteccion de suplantacion por errores de una letra: el modelo clasifica como DIFFERENT pares como `Seema Lal Reddy` frente a `REEMA LAL REDDY`, donde la coincidencia difusa clasica y el modelo base sin entrenar aceptan a la persona equivocada. Es el caso de error mas costoso en KYC y el que el modelo reduce a una tasa de falsos positivos del 0% en test_v1 y del 2,3% en el conjunto cruzado de alfabetos.
- Despliegue en entornos con CPU o GPU de gama media: al tratarse de un adaptador de 170 MB sobre un modelo de 4B, puede ejecutarse en un unico GPU en instalaciones propias o en CPU con unos segundos por par, lo que lo hace viable para instituciones sin infraestructura de aceleradores dedicada.
- Generacion de colas de revision priorizadas: combinando la decision con la razon, un sistema posterior puede ordenar la cola humana dando prioridad a SURNAME_MISMATCH o INITIAL_CONFLICT frente a SPELLING_VARIANT.

## Benchmarks y rendimiento

Los resultados proceden de la model card, con decodificacion greedy, modo thinking desactivado y ejecucion en CPU en bf16, salvo la reproduccion independiente en T4 en fp16. Macro-F1 se calcula sobre las tres decisiones; "hard F1" es la macro-F1 sobre pares dificiles; "false accept" es la proporcion de pares no SAME clasificados como SAME.

| Metodo | test_v1 (440) F1 / hard F1 / false accept / JSON valido | test_v2 (440) F1 / hard F1 / false accept / JSON valido | cross-script (330) F1 / hard F1 / false accept / JSON valido |
|---|---|---|---|
| Fuzzy clasico (Levenshtein + token sort) | 54,3 / 27,3 / 11,2 / n/a | 54,2 / 27,9 / 13,3 / n/a | 16,4 / 16,4 / 0,0 / n/a |
| Qwen3.5-4B sin entrenar, few-shot | 75,7 / 68,0 / 5,8 / 100,0 | 72,7 / 65,4 / 7,1 / 100,0 | 43,9 / 43,9 / 32,4 / 100,0 |
| Qwen3.5-2B ajustado v1 | 70,5 / 67,6 / 6,7 / 100,0 | 68,5 / 67,8 / 8,3 / 100,0 | 51,7 / 51,7 / 43,4 / 100,0 |
| Qwen3.5-4B ajustado v2 | 96,2 / 92,3 / 0,4 / 100,0 | 95,7 / 92,4 / 1,2 / 100,0 | 91,7 / 91,7 / 2,3 / 100,0 |
| Qwen3.5-4B ajustado v3 (este modelo) | 98,1 / 96,4 / 0,0 / 100,0 | 97,9 / 97,2 / 1,2 / 100,0 | 94,5 / 94,5 / 2,3 / 100,0 |

Reproduccion independiente en una Kaggle T4 gratuita (fp16), segun la model card:

| Conjunto de test | Macro-F1 | Hard F1 | False accept | JSON valido |
|---|---|---|---|---|
| test_v1 (440) | 97,8 | 95,8 | 0,0% | 100% |
| test_v2 (440) | 97,9 | 97,2 | 1,2% | 100% |
| Cross-script (330) | 94,2 | 94,2 | 2,3% | 100% |

Frente al modelo base sin entrenar, la macro-F1 sube 22,4 puntos en test_v1 (+30% relativo), 25,2 en test_v2 (+35%) y 50,6 en cross-script (+115%). La tasa de falsos positivos en cross-script cae del 32,4% al 2,3%.

## Requisitos de hardware

- VRAM estimada: la model card reporta un pico de 9,9 GiB en GPU durante la inferencia en fp16 en una T4. El adaptador LoRA ocupa aproximadamente 170 MB adicionales sobre el modelo base de 4B.
- GPU recomendadas: cualquier GPU con al menos 10 GB de VRAM para fp16 (T4, RTX 3060 de 12 GB, RTX 4070, RTX 4090, A100, H100). En bf16 se ha ejecutado en CPU.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o mas en fp16; con cuantizacion del modelo base (no documentada en la model card) el requisito seria menor.
- Opciones de despliegue: la informacion disponible solo documenta ejecucion via PEFT sobre el modelo base y una reproduccion en Kaggle T4. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 1,9 s por par (p50) y 2,0 s (p95) con tamano de lote 1; alrededor de 3 pares por segundo en modo batcheado. Medido en T4 en fp16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3.5-4B + LoRA v3) | 4B base + 170 MB adaptador | No disponible | Macro-F1 98,1 / 97,9 / 94,5 en test_v1 / test_v2 / cross-script | Apache 2.0 | Hugging Face |
| Qwen3.5-4B + LoRA v2 | 4B base + adaptador | No disponible | Macro-F1 96,2 / 95,7 / 91,7 | Apache 2.0 | Version anterior del mismo autor, no disponible como enlace en la informacion proporcionada |
| Qwen3.5-2B ajustado v1 | 2B base + adaptador | No disponible | Macro-F1 70,5 / 68,5 / 51,7 | No disponible | No disponible |
| Qwen3.5-4B sin entrenar (few-shot) | 4B | No disponible | Macro-F1 75,7 / 72,7 / 43,9; false accept 32,4% en cross-script | Apache 2.0 | Hugging Face (modelo base) |
| Fuzzy clasico (Levenshtein + token sort) | No aplica | No aplica | Macro-F1 54,3 / 54,2 / 16,4 | No aplica | Implementacion propia; no lee devanagari |

No se dispone de comparativas con otros modelos especializados en coincidencia de nombres fuera de los incluidos en la model card.

## Limitaciones y advertencias

- El modelo es una ayuda de triaje, no un sistema de aprobacion de identidades. La propia model card indica que no aprueba identidades por si solo y que NEEDS_PROOF implica solicitar documentacion de apoyo a un revisor humano.
- Riesgo de falsos positivos residual: 1,2% en test_v2 y 2,3% en cross-script. En un volumen alto de verificaciones esto implica pares incorrectamente clasificados como SAME que deben gestionarse con controles adicionales.
- Cobertura linguistica limitada a ingles, hindi y marati. No hay evaluacion de otros idiomas ni de otros alfabetos indios mas alla de los presentes en los conjuntos de test (marati, punyabi, bengali, sur de India, musulmanes y parsis en el conjunto cross-script).
- Los conjuntos de evaluacion son pequenos (440, 440 y 330 pares) y proceden del mismo autor del modelo y del dataset; no hay evaluacion independiente fuera de la reproduccion en Kaggle del propio autor.
- La model card esta truncada en la seccion "What changed from v2 to v3", por lo que no se dispone del detalle completo de los cambios entre versiones.
- El modelo base Qwen3.5-4B y el adaptador se distribuyen bajo Apache 2.0, lo que permite uso comercial, pero el tratamiento de datos personales de nombres bajo la DPDP Act 2023 y las directivas del RBI es responsabilidad del operador; la model card lo senala explicitamente como marco de diseno y no como asesoramiento legal.
- No se documentan sesgos demograficos ni evaluacion por genero, religion o region; el dataset incluye nombres de distintas comunidades indias, pero no hay analisis de equidad publicado.
- No se dispone de informacion sobre longitud de contexto, cuantizaciones soportadas ni integracion con servidores de inferencia estandar (vLLM, TGI, llama.cpp), lo que anade trabajo de integracion para despliegues en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia; no hay historial de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AryanM121/kyc-name-match-judge-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/AryanM121/indian-kyc-name-pairs
- Notebook de reproduccion en Kaggle T4: https://www.kaggle.com/code/aryanmashalkar/kyc-name-match-judge-verify-scores-on-t4
