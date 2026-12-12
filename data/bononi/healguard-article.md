# bononi/healguard-article

## Resumen

HealGuard no es un modelo generativo al uso, sino un artefacto de investigación publicado en Hugging Face bajo el identificador `bononi/healguard-article`. Se trata de un trabajo presentado a la pista 3 (Agentic Fine-Tuning) de una competición, cuyo resultado principal es que ningún modelo fue desplegado: se construyó una puerta de despliegue pre-registrada (HealGate) que rechazó las diez candidaturas evaluadas, incluida una mejora de +10 puntos en éxito bruto.

El problema que aborda es el de los agentes que invocan herramientas (tool calling) contra API de terceros que cambian con el tiempo: un campo renombrado, un token de paginación distinto o un argumento obligatorio nuevo rompen el agente. La respuesta habitual es ajustar un adaptador LoRA sobre trazas correctivas, lo que puede provocar olvido catastrófico y sustituir un error visible por una respuesta silenciosamente incorrecta. HealGuard propone un criterio estadístico estricto para autorizar un despliegue solo si la mejora es real, no degrada otras familias de tareas ni la eficiencia y no introduce nuevos modos de fallo.

El modelo base empleado es `CohereLabs/tiny-aya-global` (3.350 millones de parámetros), ajustado con LoRA de rango 16 y alpha 32 en cuantización 4-bit nf4, con SFT, DPO y KL-DPO sobre trazas verificadas por replay. El repositorio en Hugging Face no contiene pesos ni una model card convencional: es un artículo técnico (de ahí el sufijo `-article`) con cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base `CohereLabs/tiny-aya-global`); adaptadores LoRA sobre el base |
| Parametros totales | 3.350 millones (modelo base); adaptadores LoRA con rango 16 y alpha 32 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit nf4 para el ajuste; no se documentan otras cuantizaciones de inferencia |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repositorio es un artículo, no se publican pesos) |

## Arquitectura y entrenamiento

El trabajo parte de `CohereLabs/tiny-aya-global`, un transformer decoder-only de 3.350 millones de parámetros, y le aplica adaptadores LoRA de rango 16 y alpha 32 sobre una cuantización 4-bit nf4. El entrenamiento combina SFT, DPO y KL-DPO sobre pares correctivos generados a partir de rollouts del agente y verificados mediante replay determinista. El pipeline completo es: mundo sembrado, inyección de deriva de API, rollout del agente, clasificador determinista, generación de pares correctivos verificados, ajuste LoRA/DPO/KL-DPO y, finalmente, la puerta HealGate con veredicto DEPLOY, REJECT o NEED_MORE_DATA registrado en un log de solo adición.

La innovación principal no es arquitectónica sino metodológica: una puerta de despliegue pre-registrada con umbrales congelados antes de abrir el bloque final de evaluación (`min_n=40`, ganancia mínima de +0,10, bootstrap emparejado con alpha 0,05 y 10.000 iteraciones con semilla 42, caída máxima por familia de 0,05, pasos no superiores a 1,05 veces, tasa de redundancia no superior y ningún nuevo modo de fallo por encima del 2 %). El entorno de evaluación es un mundo de auditoría de nube determinista con cinco derivas de API inyectadas y un oráculo determinista, sin juez LLM.

## Capacidades

- Invocación de herramientas (tool calling) contra un registro de herramientas fijado, con presupuesto acotado de 24 turnos de modelo.
- Auditoría de nube determinista: consulta de recursos, detección de buckets o recursos expuestos y emisión de informes.
- Razonamiento multi-paso con planificación acotada y finalización explícita de la tarea.
- Recuperación ante derivas de API: el adaptador candidato aprende la llamada corregida tras un renombrado de campo o cambio de token de paginación.
- Clasificación de fallos mediante un clasificador determinista (sin LLM juez), lo que permite medir éxito bruto y éxito con fundamento (grounded).
- No se documentan capacidades de visión, audio, thinking mode ni soporte multilingüe.

## Casos de uso

- Auditoría de seguridad en la nube: el agente recorre recursos de una cuenta y emite un informe; un cliente fijado que falla en silencio es peor que uno que da error, porque devuelve un informe limpio con la cuenta expuesta. El modelo base con adaptadores sirve para probar correcciones ante cambios de API.
- Validación de adaptadores antes de producción: HealGate permite decidir si un LoRA correctivo se despliega comparando éxito bruto y con fundamento, caída por familia y aparición de nuevos modos de fallo.
- Integración con API de terceros inestables (pagos, CRM, ticketing, observabilidad): el mismo patrón de deriva y puerta de despliegue se aplica a cualquier agente que llame a un proveedor externo.
- Investigación en olvido catastrófico: el artículo documenta cómo un adaptador puede subir el éxito agregado mientras colapsa una familia de tareas, útil para diseñar experimentos de fine-tuning con controles estadísticos.
- Evaluación de agentes con conjuntos desbalanceados: la distinción entre éxito bruto y éxito con fundamento (mitad del benchmark es `none`, responder `[]` es gratis) sirve para corregir métricas engañosas en benchmarks de agentes.
- Reproducción de pipelines de ajuste: el repositorio describe el flujo completo (mundo sembrado, inyección de deriva, rollouts, pares verificados, DPO) para replicar el experimento con `tiny-aya-global`.

## Benchmarks y rendimiento

| Configuracion | Bloque | Exito bruto | Exito con fundamento |
|---|---|---|---|
| v0 (base) | D1 (deriva) | 75,0 % | 35,0 % |
| v0 (base) | D5 (deriva) | 56,5 % | 36,5 % |
| v0 (base) | D5 (limpio) | 80,0 % | 45,0 % |
| Runtime Guard | D1 (deriva) | 85,0 % | 58,3 % |
| Runtime Guard | D1 (limpio) | 73,3 % | no disponible |
| D1-H (error genérico) | D1 (deriva) | 16/20 aciertos | no disponible |

El veredicto de la puerta para Runtime Guard fue REJECT: 11,7 % de fallos `residual` y 3,3 % de `premature_finish` como nuevos modos de fallo, por encima del umbral del 2 %. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el ajuste se realizó en 4-bit nf4 sobre un modelo de 3.350 millones de parámetros, lo que sugiere viabilidad en GPU de consumo, pero no se documentan cifras.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no confirmada explícitamente; por tamaño (3.350 millones) sería plausible, pero no hay datos publicados.
- Opciones de despliegue: no disponible (el repositorio no publica pesos).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HealGuard (sobre tiny-aya-global) | 3.350 M + LoRA | no disponible | Adaptador correctivo con puerta de despliegue | no disponible | Solo artículo, sin pesos |
| CohereLabs/tiny-aya-global | 3.350 M | no disponible | Modelo base multilingüe | no disponible | Pesos en Hugging Face |
| Adaptadores LoRA convencionales sobre el mismo base | 3.350 M + LoRA | no disponible | Fine-tuning sin puerta estadística | variable | Según autor |

No se dispone de datos de benchmarks estándar para establecer una comparación de rendimiento con alternativas; la comparación disponible es metodológica (presencia o ausencia de puerta pre-registrada y de métrica con fundamento).

## Limitaciones y advertencias

- El resultado principal es negativo: ningún modelo fue desplegado y la puerta nunca emitió DEPLOY, por lo que no existe un artefacto validado para producción.
- El repositorio es un artículo, no un modelo: no se publican pesos, tokenizador ni configuración de inferencia.
- El benchmark tiene un 50 % de tareas `none`, lo que infla el éxito bruto; cualquier métrica agregada sin la versión con fundamento sobreestima la competencia del agente.
- El guard evaluado introduce un 11,7 % de fallos `residual` y un 3,3 % de `premature_finish`, es decir, sustituye errores de esquema visibles por respuestas silenciosamente incorrectas.
- El entorno es un mundo de auditoría de nube determinista y sintético; la generalización a API reales no está demostrada.
- La licencia no está declarada, lo que impide evaluar el uso comercial.
- No se documentan sesgos, idiomas soportados ni límites de contexto, por lo que no pueden evaluarse riesgos de alucinación o cobertura lingüística.
- El presupuesto del agente está acotado a 24 turnos y las herramientas son de solo lectura; el comportamiento fuera de ese régimen no se ha probado.

## Enlaces

- Hugging Face: https://huggingface.co/bononi/healguard-article
- Modelo base: https://huggingface.co/CohereLabs/tiny-aya-global
- Paper, blog, repositorio de código y demos: no disponibles en la información proporcionada.
