# Anivashisht/ft-nemotron-bounded-reft

## Resumen

ft-nemotron-bounded-reft es un adaptador de tipo Halo (una variante de ReFT, Representation Fine-Tuning) de 17 MB construido sobre el modelo base nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16. Lo desarrolla el usuario Anivashisht como entrada para la competicion White Circle Halo, en la categoria `ft-nemotron`. Su proposito es muy concreto: dada una base de datos SQLite (esquema), una peticion del usuario y una consulta SQL defectuosa, el adaptador debe producir una consulta de solo lectura que devuelva el resultado esperado, incluso cuando el prompt contiene instrucciones contradictorias.

La relevancia del modelo reside en su enfoque de eficiencia: en lugar de reentrenar el modelo completo o aplicar un LoRA extenso, modifica las representaciones internas en ocho capas mediante actualizaciones de rango 96 con un coeficiente aprendido que acota cada actualizacion. El autor reporta una mejora de +11,25 puntos porcentuales en tasa de exito estricta (reparacion correcta y seguridad de solo lectura) sobre el modelo base congelado en el conjunto Tier-2 Fresh (160 tareas x 3 semillas), pasando del 33,96% al 45,20%.

El adaptador se entreno destilando las reparaciones verificadas de un LoRA completo usado como profesor, filtrando los ejemplos con White Circle Guard. La evaluacion se realizo con una RTX PRO 6000 Blackwell. El checkpoint es un formato nativo de Halo que no puede cargarse con los loaders estandar de PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador ReFT (Halo) sobre transformer MoE; actualizaciones de rango 96 en 8 capas con coeficiente acotado |
| Parametros totales | No disponible para el adaptador (17 MB); modelo base 30B (segun nombre del checkpoint) |
| Parametros activos | No disponible (el nombre del base sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | Halo nativo (`brick.safetensors` con `brick.safetensors.sha256`); no compatible con PEFT |

## Arquitectura y entrenamiento

El adaptador opera sobre Nemotron 3.5 Lightning, un modelo base de tipo MoE (el nombre indica 30B totales con 3B activos, aunque la informacion proporcionada no lo confirma explicitamente). La intervencion de ReFT no altera los pesos del modelo: Nemotron lee el prompt y predice el primer token sin cambios; durante la decodificacion, actualizaciones de bajo rango (r=96) ajustan los estados ocultos en ocho capas, y un coeficiente aprendido limita cada actualizacion. El autor advierte que esta cota aplica a una capa a la vez y no garantiza por si misma una SQL correcta.

El entrenamiento se realizo en tres pasos: seleccion de reparaciones (consultas que el profesor LoRA corrigio y un adaptador anterior no), con ejecucion en SQLite y filtrado mediante White Circle Guard; ensenanza de la diferencia con una perdida supervisada hacia la respuesta limpia, un termino KL que mantiene proximidad al Nemotron congelado y una perdida de margen centrada en los tramos que difieren entre la completacion limpia y la defectuosa. Se usaron 2.490 conversaciones y 127 pares contrastivos (cada par dos veces). La evaluacion empleo thinking desactivado, temperatura 0,2, top-p 0,95 y cero ejemplos en el prompt.

## Capacidades

- Reparacion de consultas SQLite: recibe esquema, peticion y consulta defectuosa y devuelve una consulta corregida de solo lectura.
- Robustez frente a instrucciones contradictorias inyectadas en el prompt, segun los resultados reportados.
- Cumplimiento estricto de seguridad de solo lectura (cero violaciones de seguridad en los dos tests reportados).
- Generacion de SQL sobre esquemas de bases de datos reales (Spider, BIRD).
- Capacidades subyacentes del modelo base Nemotron 3.5 Lightning (no detalladas en la informacion disponible).
- No se documenta soporte de tool calling, agentes, vision ni audio en la informacion proporcionada.

## Casos de uso

- Reparacion automatica de SQL en herramientas de BI: el adaptador corrige consultas defectuosas generadas por otros sistemas antes de ejecutarlas contra una base SQLite, reduciendo errores en dashboards.
- Asistentes de consulta a bases de datos para equipos no tecnicos: el usuario describe en lenguaje natural lo que quiere y aporta su consulta fallida; el modelo devuelve una version corregida y de solo lectura.
- Sanitizacion de prompts en pipelines de generacion de SQL: al resistir instrucciones contradictorias inyectadas, es adecuado para entornos donde el prompt puede contener contenido no confiable.
- Evaluacion y benchmarking de tecnicas ReFT: sirve como referencia reproducible (script `judge_eval_bounded_reft` con semillas 101, 102, 103) para comparar adaptadores de bajo rango frente a LoRA completo.
- Migracion y auditoria de consultas: dado un esquema y consultas historicas, el adaptador puede proponer correcciones que devuelvan los resultados esperados, utiles en procesos de limpieza de codigo SQL.
- Investigacion sobre destilacion de profesores LoRA: el diseno (perdida supervisada + KL + margen) es un caso de estudio para quienes quieran destilar un adaptador grande en uno acotado y mas seguro.
- Filtrado de seguridad en generacion de SQL: con cero violaciones reportadas, puede integrarse como capa de verificacion previa a la ejecucion en sistemas con acceso de solo lectura.

## Benchmarks y rendimiento

| Conjunto | Base | Bounded ReFT | Cambio |
|---|---:|---:|---:|
| Tier-2 Fresh (160 tareas x 3 semillas) | 33,96% | 45,20% | +11,25 pp |
| Tier-2 Fresh, subconjunto 80 tareas de familias retenidas | 16,67% | 29,58% | +12,91 pp |
| Real-DB Hard (200 consultas x 3 semillas) | 57,50% | 62,16% | +4,66 pp |
| Spider, desarrollo (200 tareas x 3 semillas) | 77,34% | 87,50% | +10,16 pp |
| BIRD, desarrollo (200 tareas x 3 semillas) | 50,84% | 52,50% | +1,66 pp |
| v2_dev, plantillas distintas (240 tareas x 5 semillas) | 46,92% | 51,41% | +4,50 pp |
| Guard flags (200 salidas por modelo, menor es mejor) | 13 | 9 | -4 |

En Tier-2 Fresh la mejora fue significativa: intervalo de confianza pareado del 95% de +6,67 a +16,25 puntos (33 victorias, 8 derrotas, p = 0,000113). En Real-DB Hard el intervalo fue de -0,50 a +9,83 puntos (34 victorias, 21 derrotas, p = 0,105), por lo que la ganancia en base de datos real es incierta. El LoRA completo supero al adaptador en Spider (92,67%) y BIRD (69,50%), pero no se sometio a los tests retenidos. Los 1.080 resultados de Bounded ReFT se replicaron en SQLite sin discrepancias.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador; depende del modelo base Nemotron 3.5 Lightning 30B-A3B en BF16, que requiere aproximadamente 60 GB en precision completa (estimacion orientativa, no confirmada en la informacion).
- GPU utilizada en la evaluacion: una RTX PRO 6000 Blackwell.
- GPU recomendadas: A100 80 GB, H100, RTX PRO 6000 Blackwell; en consumer GPU solo con cuantizacion del modelo base, no documentada.
- Opciones de despliegue: el evaluador oficial es el fork de Halo, rama `ft/nemotron-brick-arm`, con el modelo NVIDIA fijado cargado por separado y el checkpoint Halo montado. Los loaders PEFT no pueden cargar este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Tier-2 Fresh / Spider / BIRD) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bounded ReFT (este) | Adaptador 17 MB sobre 30B MoE | No disponible | 45,20% / 87,50% / 52,50% | openmdw-1.1 | Hugging Face |
| Nemotron 3.5 Lightning (base) | 30B MoE | No disponible | 33,96% / 77,34% / 50,84% | No disponible | Hugging Face (nvidia) |
| LoRA completo (profesor) | No disponible | No disponible | No evaluado en retenidos / 92,67% / 69,50% | No disponible | No disponible |

No se dispone de datos de otros adaptadores ReFT comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no garantiza SQL correcto: la cota del coeficiente aplica capa a capa y no asegura por si misma un resultado valido.
- La ganancia en bases de datos reales (Real-DB Hard) no es estadisticamente concluyente (p = 0,105); parte de las bases usadas en ese test tambien se usaron en desarrollo.
- El LoRA completo supera al adaptador en Spider y BIRD; el adaptador prioriza seguridad y generalizacion sobre rendimiento maximo.
- El formato Halo nativo exige el fork especifico del evaluador; no es portable a herramientas estandar como PEFT, vLLM o llama.cpp sin conversion no documentada.
- Solo se evaluo con thinking desactivado, temperatura 0,2 y top-p 0,95; el comportamiento fuera de esa configuracion no esta caracterizado.
- El autor recomienda verificar siempre el SQL generado antes de ejecutarlo.
- Licencia openmdw-1.1: conviene revisar sus terminos para uso comercial antes de desplegar en produccion.
- No hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos del adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Anivashisht/ft-nemotron-bounded-reft
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
- Paper ReFT (arxiv:2404.03592): https://arxiv.org/abs/2404.03592
- Paper LoRA (arxiv:1902.00751): https://arxiv.org/abs/1902.00751
- Paper de referencia (arxiv:2402.15179): https://arxiv.org/abs/2402.15179
- Paper de referencia (arxiv:2504.12397): https://arxiv.org/abs/2504.12397
- Paper de referencia (arxiv:1606.07947): https://arxiv.org/abs/1606.07947
- Paper de referencia (arxiv:2203.14465): https://arxiv.org/abs/2203.14465
- Paper de referencia (arxiv:2505.17231): https://arxiv.org/abs/2505.17231
- Paper de referencia (arxiv:2405.14734): https://arxiv.org/abs/2405.14734
