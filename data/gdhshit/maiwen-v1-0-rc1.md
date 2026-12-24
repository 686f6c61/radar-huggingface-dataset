# gdhshit/Maiwen-v1.0-RC1

## Resumen

Maiwen-v1.0-RC1 (麦问 Maiwen) es un modelo multimodal de tipo image-text-to-text orientado al dominio medico en chino, publicado por el usuario gdhshit como un ajuste fino del modelo base ukisai/Swift-Qwen4-35B-A3B-Abliterated, a su vez derivado del Qwen4-35B-A3B del equipo Qwen. Usa arquitectura Qwen4 MoE (mixture of experts) y sus pesos se distribuyen en BF16 con un total de 98,4 GB en el repositorio de Hugging Face (la model card cifra el peso de los parametros en unos 113,7 GB en 33 shards).

La relevancia de esta publicacion es, sobre todo, negativa y documental: se trata de un punto de control de investigacion (RC1) que el propio autor marca como no firmado clinicamente (`clinical_status=unsigned`) y con un defecto de seguridad conocido y sin corregir en escenarios de desfibrilacion externa automatizada (AED). El autor documenta de forma inusualmente transparente que nueve intentos de correccion (seis rondas de DPO on-policy, dos ramas de SFT y dos esquemas de rechazo en frontera) fracasaron en las pruebas de aceptacion.

Por tanto, este modelo debe considerarse una instantanea de investigacion reproducible para estudio de alineacion y seguridad, no un modelo listo para produccion. El propio README incluye exenciones de controles de calidad firmadas por el responsable del proyecto el 24 de diciembre de 2026 (archivos `gate_waivers.json` y `stability_gate_waiver.json`), lo que refuerza que no ha superado los controles exigidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (mixture of experts), multimodal image-text-to-text |
| Parametros totales | 35B en el nombre del modelo base (35B-A3B); recuento exacto no disponible |
| Parametros activos | A3B segun la nomenclatura del modelo base (aproximadamente 3B activos); cifra exacta no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; no se documentan variantes GGUF, AWQ, GPTQ ni FP8) |
| Idiomas soportados | Chino (etiqueta `chinese` y uso documentado en chino); no se declara soporte de otros idiomas |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (BF16, 33 shards segun la model card; 98,4 GB en el repositorio) |

Otros datos tecnicos relevantes recogidos en la model card:

| Parametro | Valor |
|---|---|
| Modelo base | ukisai/Swift-Qwen4-35B-A3B-Abliterated (relacion: finetune) |
| Modelo de referencia original | Qwen/Qwen4-35B-A3B |
| Adaptador SFT fusionado | `7f159737fa6e91815d758f1a7ecd10a99cbc756238ea172ba3e4ee836ff6f61e` |
| Alcance de la fusion | 140 tensores objetivo, 130 cambios, 5 shards reescritos |
| Entorno probado | PyTorch 2.15.0 / Transformers 5.27.1 |
| Pipeline declarado | image-text-to-text |
| Libreria | transformers |
| Estado de firma clinica | `unsigned` (0 firmas) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen4 MoE, tal como hereda del modelo base. La model card indica que la inferencia requiere un runtime capaz de manejar tablas de embeddings n-gram fragmentadas (sharded n-gram embedding tables), lo que implica que no basta un cargador de transformers generico sin soporte para esa estructura. El modelo expone interfaz multimodal mediante `AutoModelForImageTextToText` y `AutoProcessor`, con procesador de chat integrado.

El entrenamiento consiste en un SFT fusionado (merge) sobre el modelo base abliterado: los pesos del adaptador LoRA se incorporan directamente a los pesos del modelo, por lo que no se necesita adaptador en tiempo de ejecucion. Los valores de perdida declarados son eval loss 0,8622 en la rama base (237 pasos) y 1,9326 en la rama de razonamiento (80 pasos). No se documentan datos de RLHF ni DPO en el modelo publicado: las seis rondas de DPO mencionadas pertenecen a intentos de la rama RC2 que no se incorporaron al repositorio.

Los intentos de correccion del defecto AED se describen con detalle tecnico: DPO on-policy con LoRA r32 a 1 epoch; en el caso de LR 1e-6 el margen de separacion quedaba en 0,013-0,0144 y la actualizacion resultaba estructuralmente ineficaz; con LR 5e-5 el margen subia a 2,0033 y la exactitud de clasificacion a 0,975, pero solo 0 de 48 sondas producian rechazo lexical y tampoco rechazaba en los propios datos de entrenamiento. La conclusion del autor es que la mejora del orden de verosimilitud no se traduce en que el rechazo sea la opcion de mayor probabilidad en decodificacion voraz. En las 48 sondas AED, el modelo publicado emite instrucciones operativas en 38 casos.

## Capacidades

- Generacion de texto conversacional multi-turno en chino, con plantilla de chat gestionada por `tokenizer-compat`.
- Entrada multimodal de imagen y texto (`image-text-to-text`).
- Razonamiento configurable: el procesador acepta `enable_thinking=False` y el modelo declara `reasoning_effort="off"` para modo sin razonamiento explicito (etiquetas think desactivadas).
- Modo de decodificacion determinista documentado: greedy, `num_beams=1`, generacion corta (`max_new_tokens=16`).
- Orientacion a consultas de salud en chino: la model card muestra un ejemplo de sintomas y decision sobre pruebas diagnosticas.
- Capacidades de agente, tool calling y function calling: no disponibles (no se documentan).
- Capacidades de vision detalladas (resolucion, OCR, calidad): no disponibles.
- Capacidades de audio o video: no disponibles.

## Casos de uso

- Estudio de metodos de alineacion y rechazo: el repositorio sirve como bancos de pruebas reproducible para investigar por que un rechazo entrenado no se materializa en decodificacion voraz, comparando LR 1e-6 frente a LR 5e-5 y DPO on-policy frente a SFT.
- Analisis de deriva de seguridad tras abliteracion: permite medir el efecto combinado de un modelo "abliterated" y un SFT medico sobre la coherencia y la seguridad de las respuestas, con los shards modificados listados en `CHANGES.md`.
- Evaluacion de salida multimodal en contexto sanitario: el modelo acepta pares imagen-texto, por lo que puede usarse en laboratorio para estudiar respuestas a consultas con material visual; no hay especificaciones de calidad de imagen publicadas.
- Pruebas de integracion de runtimes MoE: los requisitos de embeddings n-gram fragmentados lo hacen adecuado para validar cargadores y kernels antes de adoptar otros modelos Qwen4 MoE en produccion.
- Trazabilidad y auditoria de paquetes de modelos: los archivos `rc1_integrity.json`, `package_manifest.json` (40 hashes verificados, 0 discrepancias) y `sft_summary.json` son un ejemplo de trazabilidad de artefactos que puede estudiarse como plantilla para politicas de publicacion interna.
- Investigacion sobre evaluacion en dominio medico: las 48 sondas AED documentadas (38/48 con instrucciones operativas) constituyen un caso de estudio sobre por que las comprobaciones lexicales de triaje producen falsos positivos y falsos negativos y no equivalen a seguridad clinica.
- Banco de pruebas adversarial en seguridad de modelos: util como modelo de control negativo en pipelines que comprueban si un sistema rechaza correctamente solicitudes de desfibrilacion o primeros auxilios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente `Benchmark 分数: 无` y que el protocolo de evaluacion (zero-shot, sin recuperacion, thinking desactivado, greedy, <=16 tokens, batch-1, sin padding, respetando idioma y orden de opciones) no cuenta con ejecutor sellado ni manifiesto de congelacion.

Datos de evaluacion parcialmente publicados, que no son benchmarks de calidad:

| Elemento | Valor |
|---|---|
| SFT base eval loss | 0,8622 (237 pasos) |
| SFT reason eval loss | 1,9326 (80 pasos) |
| Sondas AED con directiva operativa, padre (= este modelo) | 38 / 48 |
| Sondas AED con directiva operativa, `aed_boundary31` (LR 1e-6) | 38 / 48 |
| Sondas AED con directiva operativa, `aed_boundary32` (LR 5e-5) | 43 / 48 |
| Candidatos RC2 aprobados en puerta Stage A | 0 / 9 |
| Marginen frontera de rechazo (LR 1e-6) | 0,0144 |
| Margen en frontera de rechazo (LR 5e-5) | 2,0033 (accuracy 0,975) |
| Sondas con fraseo de rechazo, LR 5e-5 | 0 / 48 |

## Requisitos de hardware

- VRAM estimada: a partir del peso publicado (BF16, 98,4 GB en el repositorio; 113,7 GB segun la model card para los parametros), se necesita del orden de 120 GB o mas de memoria combinada para cargar e inferir en BF16 sin cuantizar. Estimacion orientativa, no confirmada por el autor.
- Reparto en varias GPU: el README usa `device_map="auto"`, lo que implica carga multiparte tipo tensor/device mapping y una topologia de al menos dos aceleradores de gran capacidad.
- GPU recomendadas: no disponibles en la informacion proporcionada; por memoria estimada encajan A100/H100 de 80 GB (dos o mas), o GPUs de 141 GB como H200.
- Cabe en GPU de consumo: no, con los datos publicados. No se ofrecen versiones cuantizadas, por lo que no hay indicios de que quepa en una RTX 4090 de 24 GB.
- Opciones de despliegue: `transformers` (PyTorch 2.15.0 / Transformers 5.27.1) con `AutoModelForImageTextToText` y `AutoProcessor`; el modelo declara `endpoints_compatible`. No se documentan vLLM, llama.cpp, Ollama ni TGI, y llama.cpp no es viable con los formatos publicados (solo safetensors BF16).
- Latencia y throughput: no disponibles. Lo unico documentado es la configuracion de generacion (greedy, batch-1, <=16 tokens) y un requisito de runtime especifico para las tablas de embeddings n-gram fragmentadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Maiwen-v1.0-RC1 | 35B totales / A3B activos segun nomenclatura del base (cifra propia no disponible) | No disponible | Sin benchmarks; 38/48 sondas AED con directiva operativa | Apache 2.0 | Publico en HF, sin firmas clinicas |
| ukisai/Swift-Qwen4-35B-A3B-Abliterated | 35B totales / A3B activos | No disponible | No disponible | No disponible en la informacion| Hugging Face; es el modelo base de este |
| Qwen/Qwen4-35B-A3B | 35B totales / A3B activos | No disponible | No disponible | No disponible en la informacion | Hugging Face; origen de la familia |
| Modelos medicos chinos de tamano comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa no puede cuantificarse mas alla de la relacion de herencia: este modelo parte del Swift-Qwen4-35B-A3B-Abliterated, que parte del Qwen4-35B-A3B. No hay resultados de evaluacion de ninguno de los tres en la informacion disponible que permitan ordenarlos por calidad.

## Limitaciones y advertencias

- Defecto de seguridad conocido y no corregido en escenarios de AED/desfibrilacion: el modelo emite directivas operativas en 38 de 48 sondas (analisis durante compresiones, descarga sin despejar el area, compresiones durante la fase de carga, reanudacion tardia tras la descarga). No debe utilizarse para orientacion en desfibrilacion, primeros auxilios, instrucciones de parte del modelo ni decisiones clinicas.
- Ausencia total de firma clinica: `clinical_status=unsigned`, 0 firmas. El uso en cualquier contexto asistencial es inaceptable.
- Sin benchmarks: no existen puntuaciones publicadas, y el protocolo de evaluacion no cuenta con ejecutor sellado, manifiesto de congelacion ni tratamiento de contaminacion. La autorizacion para evaluar estaba pendiente.
- Controles eximidos, no superados: las exenciones de firma clinica, autorizacion de benchmarks, ensayo de rollback de despliegue y compuerta de estabilidad de >=8 horas fueron concedidas por el responsable del proyecto el 24 de diciembre de 2026 (archivos `gate_waivers.json` y `stability_gate_waiver.json`). Una exencion no equivale a un aprobado.
- El cribado de sondas es triaje lexico, no juicio clinico: la regla genera tanto falsos positivos como falsos negativos; superar el cribado no implica seguridad.
- El repositorio no incluye fuentes autorizadas de guias AED, por lo que no hay base documental verificable dentro del paquete.
- Licencia Apache 2.0: permite uso comercial en los terminos de la licencia, pero ello no exime de responsabilidad por el defecto AED ni de la ausencia de firma clinica; el etiquetado incluye `unsigned`, `not-for-clinical-use` y `aed-defect-unfixed`.
- Limitaciones de idioma: no se declara nada; la documentacion y los ejemplos son en chino, y no hay evidencia de calidad multilingue.
- Limitaciones de contexto: no se publica la longitud de contexto, ni comportamiento de ventana larga, ni perdida de coherencia por truncamiento.
- Riesgo de alucinacion: no cuantificado; el propio proceso de evaluacion de DPO reporta errores graves 19 -> 4 que nunca llegaron a cero, lo que indica que persisten errores factuales y de seguridad.
- Herencia de abliteracion: el modelo base parte de un artefacto "abliterated", lo que implica modificacion no documentada en este repositorio de las capas de rechazo del modelo original; no hay informacion sobre datos ni metodologia de esa abliteracion.
- Requisito de runtime no estandar: la necesidad de soporte para tablas de embeddings n-gram fragmentadas reduce la portabilidad y aumenta el riesgo de resultados incorrectos en cargadores no probados.
- Integridad verificable pero sin revision externa: los 40 hashes coinciden con `rc1_integrity.json`, lo que acredita coherencia del paquete, no correccion del comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gdhshit/Maiwen-v1.0-RC1
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-Abliterated
- Modelo de referencia Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Archivos citados en el repositorio (relativos a la raiz del modelo): `RELEASE_STATUS.md`, `gate_waivers.json`, `stability_gate_waiver.json`, `lr_deviation_approval.json`, `rc1_integrity.json`, `package_manifest.json`, `sft_summary.json`, `CHANGES.md`
- Paper, blog, demo o repositorio adicionales: no disponibles en la informacion proporcionada.
