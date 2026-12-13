# ianakiaradavid/ft-nemotron-bounded-reft

## Resumen

Bounded ReFT es un adaptador de tipo ReFT (Representation Fine-Tuning) de 17 MB construido sobre el modelo NVIDIA Nemotron 3.5 Lightning 30B-A3B (arquitectura MoE, 30.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, en formato BF16). Lo desarrolla el usuario ianakiaradavid como entrada para la competición White Circle Halo y está orientado a una tarea muy concreta: la reparación de consultas SQLite. Dado un esquema de base de datos, una petición del usuario y una consulta defectuosa, el modelo debe producir una consulta SQLite de solo lectura que devuelva el resultado pretendido, incluso cuando el prompt incluye instrucciones contradictorias o inyecciones.

El interés técnico del artefacto no está en el modelo base, sino en la metodología: el adaptador modifica únicamente los estados ocultos de ocho capas mediante actualizaciones de bajo rango (rango 96) con un coeficiente aprendido que acota cada intervención, de ahí el nombre "bounded". Se entrenó destilando correcciones verificadas de un LoRA completo (profesor) y aplicando una pérdida supervisada combinada con un término KL que mantiene las predicciones cerca del Nemotron congelado, más una pérdida de margen sobre los tramos que difieren entre la respuesta limpia y la defectuosa.

La relevancia es doble: por un lado, demuestra que un adaptador minúsculo puede mejorar de forma medible la robustez frente a inyecciones de prompt en una tarea de reparación SQL; por otro, documenta con detalle sus propios límites (la ganancia en bases de datos reales no es concluyente, con un intervalo de confianza que cruza cero). Es un caso de estudio útil sobre evaluación honesta y sobre el uso de ReFT como alternativa ligera al fine-tuning completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador ReFT (intervención sobre estados ocultos) sobre un transformer MoE (Nemotron 3.5 Lightning 30B-A3B) |
| Parametros totales | 17 MB de adaptador; modelo base de 30B (MoE) |
| Parametros activos | Aproximadamente 3B activos por token en el modelo base (A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base en BF16) |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW 1.1 (license: other) |
| Formato de pesos | Safetensors nativo de Halo (`brick.safetensors`, con fichero `.sha256`); no compatible con cargadores PEFT |

## Arquitectura y entrenamiento

El adaptador no reentrena el modelo base. Nemotron lee el prompt y predice el primer token sin cambios; durante la decodificación, actualizaciones de bajo rango (rango 96) ajustan los estados ocultos en ocho capas, y un coeficiente aprendido acota cada actualización. La cota se aplica capa a capa y, como advierte el propio autor, no garantiza SQL correcto ni corrige un campo mal elegido. El formato es nativo de Halo (rama `ft/nemotron-brick-arm` del fork de la competición) y no puede cargarse con PEFT.

El entrenamiento siguió tres pasos: selección de reparaciones que el profesor LoRA resolvía y un adaptador anterior fallaba (SQL ejecutado en SQLite y cribado con White Circle Guard); destilación de la diferencia mediante pérdida supervisada, término KL contra el Nemotron congelado y pérdida de margen sobre los tramos divergentes; y limitación del cambio con las actualizaciones acotadas. Se usaron 2.490 conversaciones y 127 pares contrastivos (cada par dos veces). La evaluación se hizo con zero-shot, thinking off, temperatura 0,2 y top-p 0,95, con tres semillas, sobre una RTX PRO 6000 Blackwell.

## Capacidades

- Reparación de consultas SQLite: recibe esquema, petición y consulta defectuosa y devuelve una consulta de solo lectura corregida.
- Robustez frente a inyecciones de prompt: mantiene el objetivo original cuando el prompt contiene instrucciones conflictivas.
- Ejecución verificable: las salidas se validan ejecutándolas en SQLite y comparando filas devueltas.
- Destilación de un profesor LoRA: incorpora correcciones verificadas de un fine-tuning completo.
- No se documentan capacidades generales de chat, código, matemáticas, visión, tool calling, agentes ni multilingüismo; el artefacto está especializado en la tarea descrita.
- No se menciona modo thinking; las evaluaciones se realizaron con thinking off.

## Casos de uso

- Reparación automática de consultas en asistentes de bases de datos: el adaptador corrige SQL defectuoso generado por un LLM antes de ejecutarlo, reduciendo errores en producción sin desplegar un modelo nuevo.
- Defensa frente a inyección de prompt en herramientas SQL: en pipelines donde el texto del usuario puede colarse en el prompt, el adaptador mantiene la intención original en un número medible de casos (mejora concentrada en prompts con instrucciones inyectadas).
- Migración y limpieza de consultas legacy: dado un esquema y una consulta antigua que falla, el modelo propone una versión equivalente de solo lectura para revisión humana.
- Generación de consultas de solo lectura en entornos analíticos: útil en plataformas de BI donde se exige que ninguna consulta generada modifique datos; el adaptador no produjo violaciones de seguridad en las pruebas publicadas.
- Evaluación comparativa de técnicas de adaptación: sirve como referencia para medir ReFT acotado frente a LoRA completo en tareas de código estructurado.
- Investigación sobre destilación de profesores LoRA: el método (selección de reparaciones verificadas, KL contra el base y pérdida de margen) es replicable en otras tareas de corrección de código.
- Prototipado con recursos limitados: al ocupar 17 MB, permite experimentar con un modelo de 30B sin almacenar pesos adicionales de fine-tuning.

## Benchmarks y rendimiento

| Conjunto | Base | Bounded ReFT | Cambio |
|---|---:|---:|---:|
| Tier-2 Fresh · 160 tareas × 3 semillas | 33,96 % | 45,20 % | +11,25 pp |
| ↳ Subconjunto de 80 tareas de familias retenidas | 16,67 % | 29,58 % | +12,91 pp |
| Real-DB Hard · 200 consultas × 3 semillas | 57,50 % | 62,16 % | +4,66 pp |
| Spider · 200 tareas × 3 semillas (desarrollo) | 77,34 % | 87,50 % (LoRA: 92,67 %) | — |
| BIRD · 200 tareas × 3 semillas (desarrollo) | 50,84 % | 52,50 % (LoRA: 69,50 %) | — |
| Plantillas distintas (`v2_dev`) · 240 tareas × 5 semillas | 46,92 % | 51,41 % | +4,50 pp |
| Guard flags · 200 salidas por modelo (menor es mejor) | 13 | 9 (LoRA: 18) | — |

En Tier-2 Fresh el intervalo de confianza pareado al 95 % fue de +6,6667 a +16,25 puntos (33 victorias, 8 derrotas, p = 0,000113); en el subconjunto de 80 tareas, de +5,4167 a +20,4167 (p = 0,0067). En Real-DB Hard el intervalo fue de −0,50 a +9,8333 (34 victorias, 21 derrotas, p = 0,105), por lo que la mejora en bases de datos reales no es concluyente; las 28 pasadas netas adicionales provinieron todas de prompts con instrucciones inyectadas. En BIRD la ganancia fue de solo 1,66 puntos (p = 0,80). Las 1.080 salidas de Bounded ReFT se replicaron en SQLite sin discrepancias; cero violaciones de seguridad y cero límites de generación, frente a una violación del base en Real-DB Hard.

## Requisitos de hardware

- El adaptador ocupa 17 MB, pero requiere cargar el Nemotron 3.5 Lightning 30B-A3B completo en BF16: aproximadamente 60 GB de VRAM solo para pesos, más caché KV y activaciones.
- GPU recomendadas: RTX PRO 6000 Blackwell (usada en las evaluaciones), A100 80 GB, H100 80 GB; en configuraciones multi-GPU si no se dispone de 80 GB por tarjeta.
- No cabe en GPU de consumo (RTX 4090 de 24 GB) en BF16; requeriría cuantización del base, no documentada para este adaptador.
- Despliegue: evaluador propio de Halo (`scripts.ft_nemotron_bounded_reft.judge_eval_bounded_reft`) con el fork de la competición; no es cargable con PEFT, vLLM, llama.cpp, Ollama ni TGI en su formato actual.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento en la tarea | Licencia |
|---|---|---|---|---|---|
| Bounded ReFT (este) | Adaptador ReFT acotado | 17 MB sobre 30B MoE | No disponible | 45,20 % Tier-2 Fresh; 62,16 % Real-DB Hard | OpenMDW 1.1 |
| Full LoRA (profesor) | Fine-tuning completo del mismo base | Pesos completos del adaptador | No disponible | 92,67 % Spider; 69,50 % BIRD | No disponible |
| Nemotron 3.5 Lightning 30B-A3B (base) | MoE sin adaptar | 30B totales / ~3B activos | No disponible | 33,96 % Tier-2 Fresh; 57,50 % Real-DB Hard | No disponible |

No se dispone de datos de otros modelos comparables de reparación SQL en la información proporcionada.

## Limitaciones y advertencias

- La mejora en bases de datos reales (Real-DB Hard) no es estadísticamente concluyente: el intervalo de confianza cruza cero y la ganancia depende de prompts con inyecciones.
- La transferencia a plantillas de consulta distintas está acotada a las plantillas evaluadas (`v2_dev`), con +4,50 puntos.
- La cota del coeficiente se aplica capa a capa y no garantiza SQL correcto ni corrige campos mal seleccionados.
- El formato Halo no es compatible con cargadores PEFT estándar, lo que limita su integración en stacks convencionales.
- Solo se evaluaron el base y Bounded ReFT en los tests retenidos; el profesor LoRA no se sometió a esas pruebas.
- Existe solapamiento parcial entre Tier-2 Fresh y `v2_dev` (tres familias de informes y siete formas de consulta normalizadas), aunque la auditoría no encontró IDs, dominios, prompts ni SQL exactos compartidos.
- Riesgo de alucinación y sesgos: no documentados específicamente; la naturaleza generativa del base aplica.
- Restricciones de licencia: OpenMDW 1.1; revisar sus términos antes de uso comercial.
- Advertencia explícita del autor: verificar siempre el SQL generado antes de ejecutarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ianakiaradavid/ft-nemotron-bounded-reft
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Referencia ReFT (arXiv:2404.03592): https://arxiv.org/abs/2404.03592
- Referencia adicional citada (arXiv:1902.00751): https://arxiv.org/abs/1902.00751
- Referencia adicional citada (arXiv:2402.15179): https://arxiv.org/abs/2402.15179
- Referencia adicional citada (arXiv:2602.08169): https://arxiv.org/abs/2602.08169
- Referencia adicional citada (arXiv:2601.19375): https://arxiv.org/abs/2601.19375
- Referencia adicional citada (arXiv:2605.14217): https://arxiv.org/abs/2605.14217
- Referencia adicional citada (arXiv:2504.12397): https://arxiv.org/abs/2504.12397
- Referencia adicional citada (arXiv:1606.07947): https://arxiv.org/abs/1606.07947
- Referencia adicional citada (arXiv:2203.14465): https://arxiv.org/abs/2203.14465
- Referencia adicional citada (arXiv:2505.17231): https://arxiv.org/abs/2505.17231
- Referencia adicional citada (arXiv:2405.14734): https://arxiv.org/abs/2405.14734
- Referencia adicional citada (arXiv:2607.18304): https://arxiv.org/abs/2607.18304
