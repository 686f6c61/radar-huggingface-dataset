# agu18dec/olens_ablations

## Resumen

`olens_ablations` es un repositorio de artefactos de investigación publicado por el usuario agu18dec en Hugging Face, no un modelo de lenguaje generativo al uso. Contiene una ronda de ablaciones sistemáticas sobre un pipeline de "lentes" (lenses) e "inversores" (inverters) que reconstruyen activaciones internas de un transformer a partir de representaciones latentes. Cada brazo del experimento difiere de la receta de referencia en exactamente una bandera de configuración, manteniendo fijos datos, pool, semilla de recorte, conjunto de capas, tasa de aprendizaje, batch y semillas.

El hallazgo principal que documenta la model card es que la métrica que el programa optimiza y reporta (FVE con blanqueamiento, whitened-FVE) anticorrelaciona con la calidad real de la lente: el modelo autorregresivo entrenado sin blanqueamiento obtiene peor puntuación en esa regla pero produce una lente materialmente mejor, y llevar ambos brazos a saturación no corrige la inversión del orden. El repositorio incluye reconstrucores, inversores, brazos con RL (GRPO) y estudiantes destilados de 4 viñetas.

Por el momento no hay información pública sobre arquitectura base, parámetros, contexto ni licencia. El tamaño del repositorio (772 GB) y la ausencia de descargas y likes sugieren un artefacto de investigación reciente y sin adopción externa. Es relevante para investigadores que trabajen en interpretabilidad mecanística, extracción de características y evaluación de representaciones internas, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (artefactos de ablación sobre un transformer no especificado) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El repositorio no describe un modelo base, sino una familia de brazos experimentales sobre un pipeline de reconstrucción de activaciones. Los reconstructores (`ars/`) son modelos autorregresivos que predicen activaciones objetivo bajo distintas funciones de pérdida: coseno blanqueado sobre vectores centrados (`--loss-space whiten`, la receta de referencia), normalización unitaria de la salida (`--head-output unitnorm`), coseno sin blanqueamiento pero con centrado (`--loss-space rawcos_c`) y coseno puro sin blanqueamiento ni centrado (`--loss-space rawcos`). Los inversores (`inverters/`) son lentes que leen cada AR y se entrenan hasta saturación para servir de profesores en la destilación.

El entrenamiento de los brazos con RL parte de una lente saturada destilada en un estudiante de 4 viñetas (K=4, penalización de longitud mu=0.0002, 4.000 filas por capa en 21 capas, 1 época, inicializado desde el punto final de la lente y con el diccionario embebido por el AR del propio brazo) y se afina con GRPO durante 300 pasos usando el AR del brazo como recompensa. La innovación metodológica destacable es la demostración de que la métrica de validación interna (FVE blanqueado) ordena los brazos de forma inversa a la calidad de la lente resultante, lo que invalida su uso como criterio de selección.

## Capacidades

- Reconstrucción de activaciones internas de un transformer a partir de representaciones latentes, con evaluación mediante cross-entropy de validación sobre un conjunto fijo de 594 recortes.
- Entrenamiento de lentes (inversores) que leen las reconstrucciones de cada AR y se llevan a saturación.
- Destilación de lentes en estudiantes compactos de 4 viñetas con diccionario de etiquetas.
- Afinamiento con GRPO usando el AR del propio brazo como función de recompensa.
- Evaluación comparativa entre brazos con reglas fijas (8192 filas congeladas para reconstructores, 231 ítems para los brazos RL).
- No se documentan capacidades de generación de texto, código, matemáticas, visión, tool calling ni agentes.

## Casos de uso

- Investigación en interpretabilidad mecanística: usar los pares AR-lente para estudiar qué información codifican las activaciones de capas intermedias y cómo varía según la función de pérdida del reconstructor.
- Auditoría de métricas internas: replicar el experimento de anticorrelación entre FVE blanqueado y calidad de lente para validar o descartar métricas de validación en pipelines propios de extracción de características.
- Selección de funciones de pérdida en reconstrucción de activaciones: comparar `whiten`, `rawcos_c` y `rawcos` con presupuestos de pasos igualados para decidir qué objetivo usar en un SAE o un crosscoder.
- Destilación de lentes a estudiantes compactos: reutilizar la receta de 4 viñetas (K=4, mu=0.0002, 4.000 filas por capa) para producir explicaciones legibles de activaciones en producción.
- Afinamiento con RL de explicaciones: emplear el esquema GRPO con recompensa basada en el AR para alinear estudiantes de explicación con la fidelidad de reconstrucción.
- Control de calidad de pipelines de features: usar el brazo `ao.ab.k2.scramble` (FVE de suelo sin información, CE 3,4192) como línea base para detectar lentes que no aportan información real.

## Benchmarks y rendimiento

Calidad de lente (CE de validación sobre 594 recortes u64, menor es mejor; comparar solo a pasos acumulados igualados):

| Brazo | Pasos acumulados | Ejemplos | Tokens de span | Val CE |
|---|---|---|---|---|
| `base` | 42.899 | 43.928.576 | 782M | 1,1996 |
| `unitcos` | 28.351 | 29.031.424 | 515M | 1,2323 |
| `rawcos_c` | 29.351 | 30.055.424 | 533M | 1,1952 |
| `rawcos` | 42.899 | 43.928.576 | 782M | 1,1341 |
| `tf.scaled` | 15.516 | 15.888.384 | 281M | 1,3734 |
| `tf.raw` | 15.516 | 15.888.384 | 281M | 1,3547 |

Calidad de reconstructor (regla congelada de 8192 filas, dos bases de blanqueamiento):

| AR | FVE (base chat) | FVE (base pooled) | Pérdida coseno blanqueado (chat) |
|---|---|---|---|
| `ar.asst.ptag.chat.k2.s3_final` | 0,1830 | 0,1957 | 1,2388 |
| `ar.ab.k2.unitcos_final` | 0,1656 | 0,1783 | 1,2771 |
| `ar.ab.k2.base_final` | 0,1652 | 0,1779 | 1,2779 |
| `ar.asst.ptag.chat.k2.s0_ex11404800` | 0,1606 | — | 1,2893 |
| `ar.ab.k2.rawcos_c_final` | 0,1102 | 0,1243 | 1,4066 |
| `ar.ab.k2.rawcos_final` | 0,0920 | 0,1022 | 1,5067 |
| `ar.asst.ptag.chat.k2.s0_ex2880000` | 0,0752 | — | 1,5039 |
| `ar.xm.4b.p1_ex11405184` | 0,0526 | — | 1,5763 |
| `ar.xm.4b.p1_ex2880384` | 0,0335 | — | 1,6622 |
| `ar.xm.27b.p1.affmap_ex11405184` | 0,0088 | — | 1,8424 |
| `ar.xm.27b.p1.affmap.kaiming_ex11405184` | 0,0084 | — | 1,8455 |
| `ar.xm.27b.p1.affmap_ex2880384` | 0,0066 | — | 1,8663 |

Brazos con RL (regla fija de 231 ítems, puntuada a través del AR de referencia):

| Checkpoint | FVE medio | Mediana | L20-32 / L36-48 / L52-60 | Sin viñeta | Viñetas/gen | % 3/4/5/6+ | Tokens por viñeta |
|---|---|---|---|---|---|---|---|
| `rl.ab4.unitcos.g0` paso 100 | 0,2782 | 0,2666 | 0,2447 / 0,2602 / 0,3414 | 0,0% | 4,009 | 1,7 / 95,7 / 2,6 / 0,0 | 9,78 |
| `rl.ab4.unitcos.g0` paso 200 | 0,3003 | 0,2865 | 0,2589 / 0,2773 / 0,3792 | 0,0% | 3,981 | 4,1 / 93,3 / 2,2 / 0,2 | 10,14 |
| `rl.ab4.unitcos.g0` paso 300 | 0,3183 | 0,3109 | 0,2760 / 0,2974 / 0,3956 | 0,0% | 4,050 | 6,7 / 82,0 / 10,0 / 1,1 | 11,43 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 772 GB e incluye múltiples brazos de AR, lentes, inversores y estudiantes; el espacio necesario depende del subconjunto que se descargue.
- GPU recomendadas: no disponible. Los brazos `ar.xm.27b.*` sugieren escalas de hasta 27 mil millones de parámetros en el AR de referencia, lo que requeriría GPUs de 80 GB o múltiples aceleradores para entrenamiento, pero no se especifica.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; no se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (ablaciones de lentes e inversores sobre activaciones internas) con parámetros, contexto y licencia verificables.

## Limitaciones y advertencias

- La model card advierte explícitamente de que los `val_fve` registrados durante el entrenamiento no son comparables entre brazos, porque cada brazo recorta su propio conjunto de validación de su propia ola.
- Los brazos detenidos antes por recorte de presupuesto tienen totales menores; comparar sus puntos finales con un brazo totalmente entrenado invierte el orden (por ejemplo, `unitcos` parece peor que `base` en puntos finales pero es idéntico a pasos igualados).
- La métrica que el pipeline optimiza (FVE blanqueado) anticorrelaciona con la calidad de la lente; no debe usarse como criterio de selección sin validación externa.
- El brazo `ao.ab.k2.w56.gt` (inyectar residuos verdaderos en lugar de reconstrucciones del AR) obtiene CE 1,5400, peor que su pareja `ao.ab.k2.w56.scaled` con reconstrucciones (1,2777), lo que sugiere que la inyección de verdad fundamental no mejora la lente en este montaje.
- Licencia no disponible: no puede asumirse uso comercial.
- Idiomas soportados no disponibles; el material es fundamentalmente de investigación y no está orientado a usuarios finales.
- Riesgo de alucinación y sesgos: no aplica en el sentido habitual, al no ser un modelo generativo desplegable; los riesgos son de validez experimental y de reproducibilidad.
- El repositorio no incluye pipeline declarado ni descargas, lo que dificulta verificar el estado de los artefactos.

## Enlaces

- Hugging Face: https://huggingface.co/agu18dec/olens_ablations
