# mmbu/BioMed-Jev

## Resumen

BioMed-Jev es un adaptador LoRA publicado por el usuario mmbu sobre el modelo base h2oai/h2o-lightning-4b (4.000 millones de parametros). Su funcion no es responder preguntas biomedicas, sino actuar como juez (judge) de respuestas abiertas de modelos de vision-lenguaje en tareas de medical-vqa: mapea la respuesta de un modelo a la etiqueta mas especifica dentro de una taxonomia biomedica local de hasta 26 nodos candidatos, sin ver cual es la respuesta correcta.

El adaptador se acompania de un pipeline determinista de lectura en dos pasadas y una consulta al arbol taxonomico que produce metricas de acierto monotonicas por nivel (L0-L2) y una localizacion exhaustiva de errores en 9 categorias (por ejemplo, respuesta correcta, demasiado general, demasiado especifica, rama incorrecta o fuera de taxonomia). Se libera junto al benchmark mmbu/biomedtaxonomy y al codigo de evaluacion en GitHub.

Es relevante porque sustituye el juicio por API de modelos frontera (166 s y 2,00 USD por 1.000 llamadas) por una inferencia local de un adaptador sobre un modelo de 4B (aproximadamente 7,4 s y 0,0033 USD por 1.000 llamadas), con un acuerdo del 96,2% en nodos y del 96,5% en clases respecto al ensemble de dos LoRA de referencia. La licencia es Apache 2.0 y el repo ocupa 1,0 GB. El modelo tiene 5 descargas y 0 likes en el momento de la consulta; la ficha corresponde a una publicacion reciente (creada el 14 de diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA sobre transformer base `h2oai/h2o-lightning-4b` (revision `v1.2.3`); modulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj` |
| Parametros totales | 4.000 millones en el modelo base; parametros exactos del adaptador no disponibles (rango LoRA r=64, alpha=64) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 2.048 tokens en entrenamiento (max sequence length); contexto maximo del modelo base no disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`adapter_model.safetensors` + `adapter_config.json` en la raiz del repo); requiere `peft>=0.21.2` |

## Arquitectura y entrenamiento

El adaptador se construye por concatenacion de pesos sin perdida (50/50) de dos ejecuciones LoRA de `r=32, alpha=64` sobre `h2oai/h2o-lightning-4b`, resultando en un unico LoRA de `r=64` y `lora_alpha=64` (escalado efectivo 1,0) con dropout de 0,05 y 12 modulos objetivo. El entrenamiento fue de 1 epoca en `bfloat16`, con AdamW (lr=1e-4), schedule coseno con 3% de warmup, batch efectivo de 32 y longitud maxima de 2.048, durante 1.386 pasos.

El pipeline de inferencia es especifico: un pre-filtro deterministico de reglas exactas y alias (`biomed_jev.rules.rule_match`) tras eliminar los bloques de razonamiento delimitados por las etiquetas think resuelve el 27,6% de las respuestas abiertas (8.614 de 31.234) antes de la inferencia neuronal. Despues, una primera pasada (`map`) hace softmax sobre hasta 26 candidatos de la taxonomia local mas `HEDGED`, `OTHER` y `NO_ANSWER` mediante lectura de logit de un solo token; una segunda pasada (`exact`) comprueba si/no la especificidad del candidato elegido con umbral calibrado en 0,55. Finalmente, el arbol taxonomico determinista (`biomed_jev.scoring.classify_ladder` y `classify_turn`) produce los aciertos monotonicos L0-L2 y la clasificacion de error. No se indica el volumen de tokens de entrenamiento ni si se empleo RLHF o DPO; la informacion disponible no lo confirma.

## Capacidades

- Clasificacion de respuestas abiertas de medical-vqa contra una taxonomia biomedica local de hasta 26 nodos candidatos mas tres etiquetas de control (`HEDGED`, `OTHER`, `NO_ANSWER`).
- Evaluacion ciega al gold: el juez nunca ve cual es la respuesta correcta.
- Produccion de aciertos monotonicos por nivel jerarquico L0-L2 y de 9 buckets de localizacion de errores.
- Clasificacion por turno en 6 clases de relacion (`correct`, `too_fine`, `too_coarse`, `wrong_sibling`, `wrong_branch`, `off_taxonomy`) mas `hedged` y `no_answer`.
- Eliminacion de bloques de razonamiento (etiquetas think) antes de la lectura, con pre-filtro deterministico de reglas y alias.
- Lectura calibrada en dos pasadas con decision binaria de especificidad a umbral 0,55.
- Sin capacidades de tool calling, generacion abierta, vision nativa ni audio segun la informacion disponible.
- Solo ingles.

## Casos de uso

- Evaluacion automatica de sistemas de medical-vqa: el juez clasifica cada respuesta abierta de un modelo candidato en la taxonomia biomedica sin acceso a la etiqueta correcta, lo que obliga a la evaluacion a apoyarse en la jerarquia y no en una coincidencia literal.
- Auditoria de errores por nivel jerarquico: a partir de los aciertos L0-L2 y los 9 buckets se puede cuantificar que porcentaje de fallos son respuestas demasiado generales frente a demasiado especificas o de rama incorrecta, algo util para elegir mejoras de prompt o de entrenamiento.
- Sustitucion de jueces por API: en pipelines que hoy llaman a un modelo frontera para juzgar respuestas, el adaptador local reduce el coste de 2,00 a 0,0033 USD por 1.000 llamadas y la latencia de 166 s a 7,4 s, manteniendo un acuerdo del 96,2% en nodos con el ensemble de referencia.
- Generacion de conjuntos de validacion para nuevos benchmarks: las salidas por nivel y por bucket permiten construir etiquetas de error exhaustivas de forma reproducible con un pre-filtro por reglas (27,6% de casos resueltos sin GPU).
- Investigacion sobre taxonomias medicas: el juez sirve para analizar como modelos distintos (incluidos modelos no vistos en entrenamiento, como GPT-6 Astra) degradan la especificidad de sus respuestas en 12 taxonomias retenidas y sin solapamiento con las de entrenamiento.
- Monitorizacion de regresiones en modelos de pregunta-respuesta biomedica: un gate de pruebas con 547 filas estratificadas mide cobertura de clases y error estricto L0/L1/L2 (1,5% / 3,3% / 0,3% para el adaptador publicado) antes de desplegar un cambio de modelo.

## Benchmarks y rendimiento

Evaluacion sobre 547 respuestas abiertas estratificadas, 12 taxonomias retenidas sin solapamiento con entrenamiento y tres modelos de respuesta, incluido uno no visto (GPT-6 Astra). Metricas ponderadas por estrato con intervalos de confianza bootstrap al 95% agrupados por imagen.

| Juez (backbone `h2o-lightning-4b`) | Nodo (%) | Clase (%) | κ | Recall too_coarse (%) | Error estricto L0/L1/L2 (%) | Acuerdo con ensemble de 2 LoRA |
|---|---:|---:|---:|---:|---:|---:|
| Base zero-shot | 63,9 | 74,1 | 0,649 | 30,6 | 5,6 / 7,6 / 1,7 | 56,5% nodo / 60,7% clase |
| BioMed-Jev (LoRA unico `r=64`, publicado) | 86,2 | 90,7 | 0,873 | 84,9 | 1,5 / 3,3 / 0,3 | 96,2% nodo / 96,5% clase |
| BioMed-Jev `FINALr3` (ensemble de 2 LoRA, referencia del paper) | 87,4 | 92,3 | 0,895 | 78,6 | 1,5 / 2,3 / 0,3 | 100,0% / 100,0% |

Desglose de la referencia `FINALr3` (n=547) con intervalos bootstrap:

| Metrica | Valor | IC 95% |
|---|---|---|
| Precision de nodo | 87,4% | [83,4%, 91,3%] |
| Precision de nodo (solo modelo, reglas desactivadas) | 87,5% | [83,4%, 91,4%] |
| Precision de bucket/clase | 92,3% | [89,4%, 95,0%] |
| Cohen κ | 0,895 | [0,855, 0,931] |
| Macro F1 (6 clases principales, ponderado / sin ponderar) | 0,834 / 0,807 | No disponible |
| Recall `correct` (n=96) | 97,8% | [94,0%, 100,0%] |
| Recall `too_fine` (n=102) | 92,7% | [86,1%, 98,0%] |
| Recall `too_coarse` (n=98) | 78,6% | [62,2%, 94,8%] |
| Recall `wrong_sibling` (n=158) | 91,7% | [86,9%, 95,2%] |
| Recall `wrong_branch` (n=29) | 61,2% | [31,1%, 100,0%] |
| Recall `off_taxonomy` (n=61) | 97,7% | [94,6%, 100,0%] |
| Error estricto (L0 / L1 / L2) | 1,5% / 2,3% / 0,3% | No disponible |
| Error laxo (L0 / L1 / L2) | 1,0% / 5,9% / 0,0% | No disponible |

Consenso de anotacion: tres llamadas independientes a Claude Opus 5.5 coinciden por unanimidad en 522 de 547 filas (95,4%); los cuatro adjudicadores coinciden en 479 de 547 filas. El subconjunto con consenso 4 de 4 (n=479) alcanza 93,3% de precision de nodo y 95% en la metrica de clase, cuyo valor exacto queda truncado en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Un backbone de 4.000 millones de parametros en `bfloat16` requiere del orden de 8 GB de pesos mas activaciones y cache KV, pero el dato exacto no aparece en la ficha del autor.
- GPU recomendadas: no disponible. La medicion de throughput se hizo "en una GPU" sin especificar modelo.
- Compatibilidad con GPU de consumo: no disponible de forma explicita; el modelo no requiere un despliegue distribuido segun la informacion disponible.
- Opciones de despliegue: carga nativa con PEFT (`PeftModel.from_pretrained(base, "mmbu/BioMed-Jev")`, `peft>=0.21.2`), con pre-filtro de reglas y lector propio (`biomed_jev`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 7,4 s por 1.000 llamadas y 0,0033 USD por 1.000 llamadas en una GPU, frente a 166 s y 2,00 USD por 1.000 llamadas con juicio por API de modelos frontera (mas de 20 veces mas rapido y mas de 500 veces mas barato).

## Comparativa con modelos similares

No se dispone de alternativas comparables publicadas en la informacion proporcionada; el autor solo compara contra variantes del mismo backbone y del mismo adaptador.

| Modelo | Backbone | Adaptador | Nodo (%) | Clase (%) | κ | Licencia |
|---|---|---|---:|---:|---:|---|
| BioMed-Jev | `h2oai/h2o-lightning-4b` v1.2.3 | LoRA unico `r=64` | 86,2 | 90,7 | 0,873 | Apache 2.0 |
| BioMed-Jev `FINALr3` | `h2oai/h2o-lightning-4b` v1.2.3 | Ensemble de 2 LoRA | 87,4 | 92,3 | 0,895 | Apache 2.0 |
| Base zero-shot | `h2oai/h2o-lightning-4b` v1.2.3 | Ninguno | 63,9 | 74,1 | 0,649 | Apache 2.0 |
| Juez API frontera (referencia de coste) | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo ingles; no se declara soporte de otros idiomas.
- La evaluacion se hace sobre 547 respuestas abiertas de medical-vqa y 12 taxonomias; las metricas no garantizan generalizacion a dominios biomedicos distintos ni a taxonomias con mas de 26 nodos candidatos.
- `wrong_branch` es la clase con peor recall en la referencia (61,2%) y el intervalo de confianza es muy amplio (31,1% a 100,0%) sobre solo 29 ejemplos; esa distincion fina no es fiable.
- `too_coarse` tiene un recall inferior al del ensemble cuando se usa el adaptador publicado (84,9% frente a 78,6% del ensemble, aunque con IC no disponibles para esa fila); el resto de metricas pueden variar entre variantes.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: la salida es una clasificacion restringida al conjunto de hasta 26 nodos mas tres etiquetas de control, por lo que el riesgo se manifiesta como asignacion erronea de nodo o como `OTHER`/`NO_ANSWER` incorrecto, no como texto libre inventado.
- El pipeline depende de componentes deterministas externos al adaptador (reglas de alias, umbral 0,55 y arbol taxonomico); el uso del adaptador sin esas piezas no reproduce los resultados reportados.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base tiene su propia licencia que debe revisarse por separado.
- La model card contiene una seccion de metricas truncada en la informacion disponible; conviene consultar el repo para completar los datos.
- Repositorio con 5 descargas y 0 likes: es un artefacto de investigacion reciente, no un modelo validado para produccion.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/mmbu/BioMed-Jev
- Dataset de benchmark: https://huggingface.co/datasets/mmbu/biomedtaxonomy
- Codigo de evaluacion: https://github.com/dcunhrya/biomedtaxonomy
- Modelo base: https://huggingface.co/h2oai/h2o-lightning-4b
