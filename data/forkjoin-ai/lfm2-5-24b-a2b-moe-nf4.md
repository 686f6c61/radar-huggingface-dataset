# forkjoin-ai/lfm2.5-24b-a2b-moe-nf4

## Resumen

Este repositorio no contiene un modelo funcional. Se trata de un checkpoint cuantizado en NF4 de un supuesto modelo MoE de 24B parámetros totales con 2B activos (denominado "lfm2.5-24b-a2b-moe"), publicado por el usuario forkjoin-ai, pero la propia model card lo marca explícitamente como inválido y desaconseja cargarlo. El artefacto `moe_nf4.safetensors` se generó con un error de ordenación de expertos: las cargas útiles se anexaron en el orden lexicográfico que devuelve `safe_open.keys()` (0, 1, 10, 11, ..., 19, 2, 20, ...), de modo que la ranura `e` acabó conteniendo la e-ésima clave en lugar del experto `e`. Con 32 expertos por capa MoE, el fallo desordena 30 de cada 32 expertos en cada capa.

El autor documenta la consecuencia medida: un análogo de 8B generaba texto degenerado donde la referencia en bf16 no lo hacía, lo que inicialmente se interpretó como un umbral de precisión y resultó ser el bug. La corrección pasa por asignación por índice, con una carga que rechaza el modelo si alguna ranura de experto queda sin rellenar, y verificada mediante una auditoría contra los tensores w1/w3 del checkpoint original (ranura 10 <- experto 10, error relativo 0,0065 en int8).

La relevancia de esta ficha es, por tanto, fundamentalmente operativa: sirve para identificar un artefacto defectuoso, evitar su descarga en producción y redirigir al repositorio corregido (`forkjoin-ai/lfm2.5-24b-a2b-moe-nf4-v2`), que contiene el mismo modelo en shards por capa con el formato `ken.moe.nf4.v2`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) sobre transformer, según los tags y la estructura de expertos descrita; detalles de atención y capas no disponibles |
| Parámetros totales | 24B (según el nombre del repositorio) |
| Parámetros activos | 2B (según el nombre del repositorio) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NF4 (NormalFloat de 4 bits, bitsandbytes); el autor menciona además una referencia en bf16 y una auditoría en int8 |
| Idiomas soportados | no disponible |
| Licencia | other (sin texto de licencia disponible) |
| Formato de pesos | safetensors (`moe_nf4.safetensors`, ~11,8 GB en el repo); el repo corregido usa `ken.moe.nf4.v2` con shards `moe_nf4/L*.safetensors` (11,03 GiB) y `non_expert.safetensors` (1,90 GiB) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna más allá de que se trata de un modelo de mezcla de expertos con 24B parámetros totales y 2B activos, presumiblemente derivado de la familia LFM (Liquid Foundation Models) por el prefijo del nombre, aunque esto no se confirma en la model card. La estructura relevante para el fallo es la presencia de 32 expertos por capa MoE, cuyos pesos se empaquetan en un único tensor `moe_nf4.safetensors` junto con los pesos no expertos.

No hay datos sobre volumen de tokens de entrenamiento, composición del dataset, fases de RLHF/DPO ni innovaciones técnicas de decodificación. Lo único documentado con rigor es el proceso de cuantización y su defecto: la generación del artefacto NF4 mediante un cargador que ordenaba las claves de forma lexicográfica en lugar de numérica, y el procedimiento de auditoría posterior que compara los pesos cuantizados contra los tensores w1/w3 originales del checkpoint. El repositorio corregido separa los pesos por capa y añade una comprobación de integridad que impide cargar el modelo si algún experto no está asignado.

## Capacidades

- No se puede evaluar ninguna capacidad real del modelo en este repositorio: el artefacto está declarado inválido por el propio autor y produce salidas degeneradas.
- Generación de texto: no verificable en este checkpoint; el análogo de 8B generó texto degenerado frente a la referencia bf16.
- Razonamiento, código, matemáticas y capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- El modelo corregido (`lfm2.5-24b-a2b-moe-nf4-v2`) sería el punto de partida para cualquier evaluación de capacidades, pero su model card no forma parte de la información proporcionada.

## Casos de uso

- Auditoría de artefactos de cuantización: este repositorio sirve como caso de estudio documentado de un bug de ordenación de expertos en MoE cuantizados, útil para diseñar validaciones en pipelines de publicación de modelos.
- Verificación de integridad en MLOps: el patrón descrito (rechazar la carga si alguna ranura de experto queda sin rellenar, auditar contra w1/w3) es directamente reutilizable en herramientas de control de calidad de checkpoints.
- Reproducción de fallos: permite reproducir el comportamiento degenerado de un MoE mal empaquetado y contrastarlo con la referencia bf16 para calibrar umbrales de detección.
- Formación y divulgación: ejemplo didáctico de por qué el orden de `safe_open.keys()` no debe usarse como índice de experto.
- Migración al repositorio corregido: cualquier uso real del modelo debe hacerse contra `forkjoin-ai/lfm2.5-24b-a2b-moe-nf4-v2`, no contra este repositorio.
- Trazabilidad de releases: el enlace a las "receipts" (`open-source/gnosis/gnosis-ken/CORTEX.md`, sección 5ep) documenta el proceso de detección y corrección, útil como referencia de gobernanza de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo es la auditoría de pesos del autor: coincidencia de la ranura 10 con el experto 10 con error relativo de 0,0065 en int8.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 11,8 GB en safetensors NF4; en el repo corregido, los shards MoE suman 11,03 GiB y los pesos no expertos 1,90 GiB, lo que da un total de aproximadamente 12,9 GiB de pesos.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño de pesos, cabría en GPUs consumer con 16 GB o más de VRAM, pero esto es una estimación de tamaño, no un dato del autor.
- Cabe en GPU consumer: probablemente sí en modelos con 16 GB o más, sujeto a la memoria de activaciones y al contexto, que no se especifican.
- Opciones de despliegue: no disponibles; el formato propietario `ken.moe.nf4.v2` del repo corregido sugiere un cargador específico, no compatible directamente con vLLM, llama.cpp, Ollama o TGI sin conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| forkjoin-ai/lfm2.5-24b-a2b-moe-nf4 (este repo) | 24B | 2B | no disponible | other | Inválido, no cargar |
| forkjoin-ai/lfm2.5-24b-a2b-moe-nf4-v2 | 24B | 2B | no disponible | other | Corregido, recomendado por el autor |
| Referencia bf16 del mismo modelo | 24B | 2B | no disponible | no disponible | Funcional según el autor |

No se dispone de datos de benchmarks ni de especificaciones de contexto que permitan una comparación de rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- El repositorio está marcado como inválido por el propio autor: no debe cargarse como modelo en ningún entorno.
- El bug de ordenación de expertos desordena 30 de 32 expertos en cada capa MoE, lo que produce texto degenerado.
- El tag `invalid` en Hugging Face confirma el estado defectuoso del artefacto.
- La licencia es "other" sin texto disponible: no se puede confirmar el uso comercial ni las restricciones asociadas.
- No hay información sobre sesgos, riesgo de alucinación ni limitaciones idiomáticas porque el modelo no es funcional en este formato.
- El formato `ken.moe.nf4.v2` del repo corregido es propietario y puede requerir un cargador específico, lo que limita la portabilidad a stacks estándar.
- Cualquier evaluación de capacidades debe hacerse contra el repositorio v2 o la referencia bf16, nunca contra este.

## Enlaces

- Repositorio de Hugging Face (inválido): https://huggingface.co/forkjoin-ai/lfm2.5-24b-a2b-moe-nf4
- Repositorio corregido recomendado: https://huggingface.co/forkjoin-ai/lfm2.5-24b-a2b-moe-nf4-v2
- Receipts de la auditoría: `open-source/gnosis/gnosis-ken/CORTEX.md`, sección 5ep (ruta indicada en la model card, sin URL pública en la información disponible)
