# aag1091/netconfig-yang-inkling-2-mini

## Resumen

NetConfig YANG · Inkling 2 Mini es una coleccion de siete adaptadores LoRA (PEFT) publicados por aag1091 (Avinash Gosavi) sobre el modelo base thinkingmachines/Inkling-2-Mini. Su proposito es responder preguntas sobre el esquema YANG de Cisco IOS XE 26.2.1 y proponer ediciones de configuracion para switches Catalyst 9300, cubriendo tareas de traduccion de especificaciones a YANG, deteccion de conflictos, reconciliacion de estado y composicion de cambios.

El repositorio agrupa checkpoints experimentales (v71 como punto de entrada, v98, v143, v247, v270, v371) con evaluaciones publicadas en el proyecto Stateful Bench v0.2.0 y en NetConfEval Step 1. Los adaptadores son de investigacion offline: no envian peticiones NETCONF ni RESTCONF y no se ha validado la aceptacion en dispositivos reales, CML ni Batfish.

Su relevancia actual radica en que ilustra el uso de LoRA especializados sobre modelos pequenos para automatizacion de red con restricciones de esquema, con metricas publicas comparables entre checkpoints. El tamano del repositorio (10,4 GB) incluye los artefactos de los distintos checkpoints guardados en subcarpetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (modelo base thinkingmachines/Inkling-2-Mini) |
| Parametros totales | no disponible (adaptadores LoRA; el modelo base no declara cifra en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos de adaptador en safetensors; el modelo base puede cuantizarse segun su propia documentacion) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json por carpeta de checkpoint) |

## Arquitectura y entrenamiento

Se trata de adaptadores LoRA de bajo rango cargados con la libreria PEFT sobre thinkingmachines/Inkling-2-Mini. Cada checkpoint se almacena en su propia subcarpeta (`checkpoints/v371`, etc.) con `adapter_config.json` y `adapter_model.safetensors`, y se aplica sobre el modelo base usando su plantilla de chat nativa. El dominio de entrenamiento son tareas de configuracion de red: preguntas sobre YANG de Cisco IOS XE 26.2.1, edicion de configuracion para Catalyst 9300, deteccion de conflictos entre cambios y reconciliacion de estado.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. Si documenta que algunos nombres de checkpoint (v247-control, v247-blend y v371) se emparejaron con Tinker mediante marcas de tiempo, orden de entrenamiento y fechas de subida, sin verificar hashes de pesos. El checkpoint v372 no incluye pesos en el repositorio: solo se publican resultados, y el sampler guardado requiere una nueva sesion de Tinker y almacenamiento temporal para exportar.

## Capacidades

- Generacion de texto tecnico en ingles orientada a YANG de Cisco IOS XE 26.2.1.
- Traduccion de especificaciones en lenguaje natural a fragmentos de configuracion YANG.
- Deteccion de conflictos entre ediciones de configuracion propuestas.
- Reconciliacion de estado de configuracion (comparar estado deseado y actual).
- Composicion de multiples ediciones sobre el mismo dispositivo (tareas multi-edit).
- Validacion contra esquema YANG (comprobaciones sintacticas y de esquema, no de aceptacion en dispositivo).
- No soporta envio de peticiones NETCONF ni RESTCONF: la salida es texto de configuracion, no trafico de control.
- No se documentan capacidades de vision, audio, tool calling ni razonamiento multi-paso fuera del dominio YANG.

## Casos de uso

- Asistente de consulta de esquema YANG: responder preguntas sobre nodos, tipos y restricciones del esquema IOS XE 26.2.1 para ayudar a ingenieros de red a localizar rutas de configuracion correctas antes de editar.
- Generacion borrador de cambios de configuracion: transformar una especificacion funcional en un fragmento YANG para Catalyst 9300 como borrador para revision humana.
- Revision de conflictos en propuestas de cambio: comparar dos ediciones y marcar conflictos antes de aplicarlas, usando los checkpoints orientados a conflicto (v98 destaca en deteccion exacta y reconciliacion).
- Composicion de cambios multi-edicion: encadenar varias ediciones sobre el mismo switch y verificar el estado final, tarea en la que v98 y v143 alcanzaron 120/120 en el holdout frente a 40/120 de v71.
- Pipeline de pre-validacion de configuracion: integrar el adaptador como paso offline que produce YANG candidato y lo pasa a un validador de esquema propio, antes de cualquier despliegue por NETCONF o RESTCONF.
- Investigacion y evaluacion comparativa: reproducir las metricas de Stateful Bench v0.2.0 o NetConfEval Step 1 para comparar checkpoints LoRA sobre un modelo base pequeno.
- Formacion de ingenieros de red: usar las respuestas del modelo como material de estudio supervisado sobre el esquema YANG, con verificacion en documentacion oficial.

## Benchmarks y rendimiento

Stateful Bench v0.2.0, 648 casos publicos (porcentaje de casos superados). Negrita en los mejores por columna:

| Checkpoint | YANG (300) | Conflicts (148) | Reconciliation (96) | Composition (104) |
|---|---:|---:|---:|---:|
| v71 | **94,3 %** | 11,5 % | 33,3 % | 46,2 % |
| v98 | 86,0 % | **41,9 %** | **53,1 %** | 83,7 % |
| v143 | 89,3 % | 3,4 % | 49,0 % | **89,4 %** |
| v247-control† | 92,7 % | 18,9 % | 16,7 % | 20,2 % |
| v247-blend† | 91,0 % | 13,5 % | 0,0 % | 23,1 % |
| v270 | 83,3 % | 7,4 % | 7,3 % | 72,1 % |
| v371† | 83,7 % | 6,8 % | 40,6 % | 70,2 % |

† Nombres emparejados con Tinker por marcas de tiempo, orden y fechas, sin verificacion de hash de pesos.

Evaluacion original de 214 casos y NetConfEval Step 1 nativo:

| Checkpoint | Bench214 | Translation mean | Conflict mean | Conflict flag accuracy |
|---|---:|---:|---:|---:|
| v71 (por defecto) | 203/214 | 98,2 % | 94,6 % | 97,1 % |
| v98 | 203/214 | 96,3 % | 70,7 % | 70,4 % |
| v143 | 204/214 | 91,2 % | 70,5 % | 65,6 % |
| v270 | 203/214 | 96,0 % | 34,7 % | 34,4 % |
| v247-control | 205/214 | 99,0 % | 90,8 % | 95,7 % |
| v247-blend | 202/214 | 96,0 % | 21,2 % | 20,1 % |
| v371 (ultimo) | 202/214 | 89,3 % | 58,8 % | 50,9 % |

Resultados adicionales reportados:

- Multi-edit: v98 y v143 alcanzaron el estado final correcto en 120/120 casos de holdout, frente a 40/120 de v71; los otros cuatro checkpoints no ejecutaron ese holdout.
- v372 (sin pesos publicados): 200/214 en NetConfig frente a 203/214 de v71; Translation mean y Conflict mean fueron 44,92 % y 0,05 % (frente a 98,21 % y 94,57 %); Conflict flags correctos 0/1.680. Tres respuestas malformadas que rompieron el scorer se contaron como fallo.
- Todos los checkpoints fallaron los 32 casos de reconciliacion que requeran ediciones.

## Requisitos de hardware

- No se especifican requisitos de VRAM en la documentacion. Los adaptadores LoRA son ligeros, pero la inferencia depende del modelo base thinkingmachines/Inkling-2-Mini, cuyo tamano no se detalla en la informacion.
- El repositorio completo ocupa 10,4 GB, principalmente por los artefactos de los multiples checkpoints; para inferencia solo se necesita descargar el checkpoint elegido y el modelo base.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Despliegue: carga mediante `transformers` + `peft` (ejemplo en la model card); el checkpoint se selecciona con `subfolder="checkpoints/v371"` o el nombre correspondiente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NetConfig YANG · Inkling 2 Mini (v71/v98/v143) | LoRA sobre Inkling-2-Mini | no disponible | no disponible | Apache-2.0 | Hugging Face, PEFT |
| (checkpoints) v71, v98, v143 | LoRA dentro del mismo repo | no disponible | no disponible | Apache-2.0 | Hugging Face, PEFT |
| Otros adaptadores comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

Dentro del propio repositorio, la comparativa practica es entre checkpoints: v71 destaca en YANG (94,3 %), v98 en conflictos y reconciliacion (41,9 % y 53,1 %), v143 en composicion (89,4 %). No se proporcionan modelos equivalentes de terceros para comparar.

## Limitaciones y advertencias

- Uso de investigacion offline: las comprobaciones de esquema no garantizan aceptacion en dispositivo. No se ha ejecutado validacion con CML, Batfish ni hardware real.
- Los adaptadores no envian peticiones NETCONF ni RESTCONF; no sustituyen a un sistema de gestion de configuracion.
- Solo ingles: el repositorio declara `language: en`.
- Todos los checkpoints fallaron los 32 casos de reconciliacion que requeran ediciones, lo que limita el uso en reconciliacion completa.
- Riesgo de alucinacion en rutas YANG y valores de tipos; debe validarse siempre contra el esquema oficial.
- Resultados variables segun checkpoint: v372 muestra degradacion fuerte en deteccion de conflictos (0/1.680 flags correctos) y Translation mean del 44,92 %, con tres respuestas malformadas.
- Algunos checkpoints (v247-control, v247-blend, v371) no tienen hash de pesos verificado; el emparejamiento se hizo por metadatos de Tinker.
- v372 no incluye pesos; su sampler requiere nueva sesion de Tinker y almacenamiento temporal.
- Sesgos conocidos: no disponibles.
- Licencia Apache-2.0 permisiva para uso comercial, pero sujeta al cumplimiento de la licencia del modelo base (no detallada en la informacion).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aag1091/netconfig-yang-inkling-2-mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Version del README con informes completos y checksums: https://huggingface.co/aag1091/netconfig-yang-inkling-2-mini/blob/4885c9b59cef4335d23352a3b1f34207a29c9a77/README.md
- Guia de 648 casos NetConfEval: https://github.com/aag1091-alt/netconfig-stateful-bench/blob/main/NETCONFEVAL.md
- Resultados Stateful Bench (informe): https://github.com/aag1091-alt/netconfig-stateful-bench/blob/main/results/inkling-648/REPORT.md
- Tabla de puntuaciones CSV: https://github.com/aag1091-alt/netconfig-stateful-bench/blob/main/results/inkling-648/comparison.csv
- Resultados v372: https://github.com/aag1091-alt/netconfig-slm/tree/aba5927cb06ce58cc1f18bc027103361c9bb3bdb/yang-learn/inkling-v372
- Proyecto NetConfig (GitHub): https://github.com/aag1091-alt/netconfig-slm
- Proyecto NetConfig (web): https://www.avinashgosavi.com/netconfig/
- Perfil del autor: https://www.avinashgosavi.com/about/
- Estudio de incidente sobre cuatro modelos: https://www.avinashgosavi.com/post/netconfig-recovery-verification/
- Issue para compartir resultados de agentes: https://github.com/aag1091-alt/netconfig-openenv/issues/1
