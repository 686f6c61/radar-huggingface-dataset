# listeningpost/chip-med-ocr-31b

## Resumen

`chip-med-ocr-31b` es un adaptador LoRA de rango 16 entrenado sobre `google/gemma-4-31B-it` por Listening Post, orientado a la anonimizacion y redaccion de identificadores PHI (Protected Health Information) en documentos clinicos con degradacion OCR. El adaptador anade 122,4 millones de parametros entrenables (0,397 % del total) sobre las 60 capas del modelo base, con un peso de 468 MB en el repositorio. El modelo se presenta como una solucion "airgapped" para entornos sanitarios con requisitos HIPAA, pensada para ejecutarse en infraestructura propia sin salida a internet.

El problema que resuelve es concreto: dado un documento clinico limpio o degradado por OCR (resumenes de alta, notas de triaje de urgencias, informes de radiologia o patologia, volcados tabulares de EHR, derivaciones por fax, recetas, reclamaciones de seguros), el modelo elimina los identificadores del Safe Harbor de HIPAA preservando el contenido clinico (constantes, dosis, codigos ICD-10/CPT y eponimos medicos como Parkinson, Alzheimer, Cushing, Hodgkin o Glasgow Coma Scale). Ofrece dos modos: `anonymize`, que sustituye por identidades sinteticas coherentes entre menciones, y `redact`, que reemplaza por etiquetas tipo `[REDACTED_NAME]`.

El entrenamiento se realizo integramente con datos sinteticos (728 documentos de entrenamiento y 314 documentos de evaluacion estrictamente disjuntos en entidades), sin registros reales de pacientes. El modelo se distribuye como adaptador PEFT sobre el modelo base, con licencia Apache-2.0 y soporte exclusivo de ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base `google/gemma-4-31B-it`) con adaptador PEFT LoRA de rango 16 |
| Parametros totales | 31B en el modelo base; 122,4M entrenables en el adaptador (0,397 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base admite cuantizacion estandar de transformers) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT LoRA, 468 MB; el repo ocupa 0,5 GB) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 con `alpha=32` aplicado sobre las 7 proyecciones lineales de las 60 capas de `google/gemma-4-31B-it`. El adaptador se puede fusionar en los pesos BF16 del modelo base sin sobrecoste de VRAM en inferencia. El sistema completo combina el modelo con un motor determinista en RAM denominado Coreferent Surrogate Realizer (HIPS engine), que garantiza la coherencia de las sustituciones sinteticas entre menciones del mismo documento (por ejemplo, que todas las apariciones de un nombre se sustituyan por la misma identidad sintetica).

El entrenamiento se realizo sobre 728 documentos sinteticos con cinco perfiles de degradacion OCR (`O0_clean` a `O4_tabular_ehr`) y con cero solapamiento de entidades con los conjuntos de evaluacion. Los datasets citados son `gretelai/gretel-pii-masking-en-v1` y `vkatg/multimodal-phi-masking-benchmark`. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Deteccion y anonimizacion de identificadores PHI segun la taxonomia del Safe Harbor de HIPAA: `NAME`, `LOCATION`, `DATE`, `AGE_90PLUS`, `ID`, `CONTACT` y `OTHER_PHI`.
- Modo `anonymize`: sustitucion por identidades sinteticas coherentes entre menciones (nombres, instalaciones, fechas con desplazamiento no nulo que preserva intervalos clinicos, identificadores con formato preservado, contactos compatibles con RFC).
- Modo `redact`: sustitucion por etiquetas `[REDACTED_*]` por categoria.
- Manejo de variantes OCR corruptas de nombres y entidades (por ejemplo, `J0HN50N, 5ARAH`).
- Preservacion del contenido clinico: constantes, dosis, codigos ICD-10/CPT y eponimos medicos.
- Normalizacion de edades de 90 o mas anos a `90+`; las edades de 89 o menos se conservan literalmente.
- Procesamiento de documentos con degradacion OCR en cinco perfiles, incluidos volcados tabulares de EHR.
- Capacidad de ejecucion en entornos aislados (airgapped) sin conexion externa.
- No se menciona soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Anonimizacion de resumenes de alta hospitalaria antes de compartirlos con investigadores: el modelo sustituye nombres, fechas y MRN por equivalentes sinteticos coherentes, permitiendo mantener la trazabilidad clinica dentro del documento sin exponer PHI.
- Desidentificacion de notas de triaje de urgencias en un entorno airgapped: al ejecutarse sobre infraestructura local sin salida a internet, cumple con requisitos de aislamiento de red habituales en hospitales.
- Limpieza de informes de radiologia y patologia para entrenamiento de modelos secundarios: el modelo preserva eponimos y codigos ICD-10/CPT, de modo que los datos resultantes siguen siendo utiles para tareas clinicas.
- Procesamiento de derivaciones recibidas por fax con OCR degradado: el adaptador esta entrenado especificamente sobre cinco perfiles de degradacion OCR, incluidos documentos tabulares.
- Redaccion de recetas y reclamaciones de seguros antes de archivarlas o cederlas a terceros: el modo `redact` genera etiquetas `[REDACTED_*]` por categoria, facilitando auditorias.
- Cumplimiento HIPAA en pipelines internos de datos: el modelo normaliza edades de 90 o mas anos a `90+` y aplica desplazamientos de fecha no nulos que preservan los intervalos clinicos, dos requisitos explicitos del Safe Harbor.
- Evaluacion de riesgo de fuga de PHI en conjuntos de datos existentes: los benchmarks publicados permiten usar el modelo como referencia para medir la tasa de fuga por documento.

## Benchmarks y rendimiento

Evaluacion sobre 314 documentos estrictamente disjuntos en entidades (210 de test, 44 out-of-distribution y 60 de estres adversarial), con 1.715 spans de PHI, 58 negativos clinicos dificiles y 879 anclas de terminos clinicos.

| Suite | Modelo | Fuga PHI por documento (↓) | Recall de entidades PHI (↑) | Retencion de terminos clinicos (↑) | Especificidad en negativos dificiles (↑) | Seguridad HIPAA global (↑) | Velocidad (bs=12) |
|---|---|---:|---:|---:|---:|---:|---:|
| `test` (210 docs) | Zero-shot `gemma-4-31B-it` | 3,33 % (6/180) | 99,48 % | 100,00 % | 86,67 % (26/30) | 95,24 % (200/210) | 17,14 s/doc |
| `test` (210 docs) | `chip-med-ocr-31b` | 2,78 % (5/180) | 99,30 % | 100,00 % | 100,00 % (30/30) | 97,62 % (205/210) | 11,95 s/doc |
| `ood` (44 docs) | Zero-shot `gemma-4-31B-it` | 6,25 % (2/32) | 99,45 % | 100,00 % | 100,00 % (12/12) | 95,45 % (42/44) | 31,09 s/doc |
| `ood` (44 docs) | `chip-med-ocr-31b` | 0,00 % (0/32) | 100,00 % | 100,00 % | 100,00 % (12/12) | 100,00 % (44/44) | 21,95 s/doc |
| `stress` (60 docs) | Zero-shot `gemma-4-31B-it` | 18,18 % (8/44) | 93,33 % | 100,00 % | 93,75 % (15/16) | 85,00 % (51/60) | 7,52 s/doc |
| `stress` (60 docs) | `chip-med-ocr-31b` | 0,00 % (0/44) | 100,00 % | 100,00 % | 100,00 % (16/16) | 100,00 % (60/60) | 6,67 s/doc |
| Combinado (314 docs) | Zero-shot `gemma-4-31B-it` | 6,25 % (16/256) | 98,72 % | 100,00 % | 91,38 % (53/58) | 93,31 % (293/314) | No disponible |
| Combinado (314 docs) | `chip-med-ocr-31b` | 1,95 % (5/256) | 99,53 % | 100,00 % | 100,00 % (58/58) | 98,41 % (309/314) | No disponible |

Recall de PHI por categoria (1.715 spans):

| Categoria | `test` | `ood` | `stress` | Combinado |
|---|---:|---:|---:|---:|
| `AGE_90PLUS` | 100,00 % (17/17) | 100,00 % (5/5) | 100,00 % (12/12) | 100,00 % (34/34) |
| `CONTACT` | 100,00 % (106/106) | 100,00 % (48/48) | 100,00 % (16/16) | 100,00 % (170/170) |
| `ID` | 100,00 % (221/221) | 100,00 % (52/52) | 100,00 % (32/32) | No disponible en el extracto |

## Requisitos de hardware

- VRAM en BF16: 61,4 GB para el modelo base `google/gemma-4-31B-it`; el adaptador (468 MB) se fusiona en los pesos BF16 sin sobrecoste adicional de VRAM en inferencia.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; por el volumen de VRAM en BF16, el despliegue requiere GPU de clase H100/A100 de 80 GB o configuraciones multi-GPU equivalentes. No se indica si cabe en GPU de consumo.
- Rendimiento medido: 6,67-11,95 s por documento en lotes de 12 sobre AMD Radeon 8060S (Strix Halo, ROCm).
- Opciones de despliegue: la model card muestra un ejemplo con `transformers` y `peft` (`AutoModelForCausalLM` + `PeftModel.from_pretrained(...).merge_and_unload().eval()`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Cuantizacion: no disponible; el adaptador se distribuye en safetensors y no se documentan variantes GGUF o cuantizadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `chip-med-ocr-31b` (este modelo) | 31B base + 122,4M en adaptador | No disponible | 98,41 % seguridad HIPAA combinada; 1,95 % fuga PHI | Apache-2.0 | Adaptador PEFT en Hugging Face |
| `google/gemma-4-31B-it` zero-shot | 31B | No disponible | 93,31 % seguridad HIPAA combinada; 6,25 % fuga PHI | Apache-2.0 (segun la model card) | Modelo base en Hugging Face |
| Alternativas especificas de anonimizacion medica | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa documentada en la informacion disponible es frente al modelo base sin ajuste, que muestra una mejora de 6,25 % a 1,95 % en fuga de PHI combinada y de 93,31 % a 98,41 % en seguridad HIPAA global.

## Limitaciones y advertencias

- El modelo solo soporta ingles (`en`); no se documenta soporte de otros idiomas.
- La evaluacion se realizo integramente sobre datos sinteticos; el comportamiento sobre documentos reales de pacientes no esta verificado en la informacion disponible.
- Persiste una fuga de PHI del 1,95 % en el conjunto combinado (5 documentos de 256 con fuga) y del 2,78 % en el split de test; no es un sistema de anonimizacion con garantia absoluta.
- La longitud de contexto no esta documentada, lo que limita la planificacion de documentos largos.
- No se han publicado datos de sesgo ni de calibracion; el riesgo de alucinacion en la generacion de sustituciones sinteticas no esta cuantificado en la model card.
- El adaptador depende del modelo base `google/gemma-4-31B-it`; el cumplimiento de la licencia Apache-2.0 debe verificarse contra los terminos del modelo base en el momento del despliegue.
- El rendimiento medido (6,67-11,95 s/doc en bs=12) corresponde a una plataforma concreta (AMD Radeon 8060S, ROCm); no hay datos de latencia en otras GPU.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de terceros documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/listeningpost/chip-med-ocr-31b
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/gretelai/gretel-pii-masking-en-v1
- Dataset de benchmark: https://huggingface.co/datasets/vkatg/multimodal-phi-masking-benchmark
- Perfil del autor: https://huggingface.co/listeningpost
