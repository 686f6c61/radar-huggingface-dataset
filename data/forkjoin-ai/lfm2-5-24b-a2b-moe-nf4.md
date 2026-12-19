# forkjoin-ai/lfm2.5-24b-a2b-moe-nf4

## Resumen

LFM2.5-24B-A2B-MoE-NF4 es un repositorio de pesos cuantizados en NF4 de un modelo MoE (mixture of experts) de 24B parámetros totales con aproximadamente 2B parámetros activos, publicado por forkjoin-ai bajo el identificador `forkjoin-ai/lfm2.5-24b-a2b-moe-nf4`. El repositorio contiene un único fichero `moe_nf4.safetensors` de 11,03 GiB y está etiquetado con `transformers`, `moe`, `quantization` y `lfm2`.

El dato crítico de esta ficha es que el propio autor declara el artefacto como **INVÁLIDO** y recomienda explícitamente no cargarlo. Según la model card, los pesos se generaron con un bug de ordenación de expertos: los payloads se añadieron en el orden lexicográfico que devuelve `safe_open.keys()` (`0, 1, 10, …, 19, 2, 20, …`), de modo que el slot `e` contiene la clave e-ésima en lugar del experto `e`. Con 32 expertos por capa MoE, esto desalinea 30 de los 32 expertos en cada capa con expertos.

El repositorio se conserva únicamente como evidencia del defecto, no como artefacto utilizable. El autor indica que debe usarse `lfm2.5-24b-a2b-moe-int4pack` en su lugar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), 32 expertos por capa según la model card |
| Parametros totales | 24B (según el identificador del modelo) |
| Parametros activos | ~2B (según el identificador `A2B`) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NF4 (NormalFloat 4-bit) |
| Idiomas soportados | no disponible |
| Licencia | MPL-2.0 (la model card enlaza a `LICENSE` en el monorepo de forkjoin-ai; la metadata de HF indica `other`) |
| Formato de pesos | safetensors (`moe_nf4.safetensors`, 11,03 GiB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas de mezcla de expertos (MoE) con 32 expertos por capa, según se desprende de la descripción del bug de ordenación en la model card. El modelo base aparentemente pertenece a la familia LFM2.5 con 24B parámetros totales y ~2B activos (nomenclatura `A2B`), pero no se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras.

El repositorio no es un modelo entrenado sino un artefacto de cuantización NF4 producido por un loader con un defecto de ordenación. La model card describe que el loader asignó los payloads de expertos en orden lexicográfico de claves (`0, 1, 10, …, 19, 2, 20, …`) en lugar de en orden numérico, lo que provoca que el slot `e` contenga la clave e-ésima lexicográfica y no el experto `e`. En capas con 32 expertos, esto desalinea 30 de los 32 expertos. La model card menciona como consecuencia medida que un análogo de 8B generó texto degenerado donde la referencia en bf16 no lo hacía, lo que inicialmente se interpretó como un umbral de precisión en lugar de un bug. El autor describe la corrección en CORTEX §5ep (asignación por índice, rechazo ante cualquier slot sin rellenar y auditoría contra `w1/w3` del checkpoint).

## Capacidades

No se pueden atribuir capacidades funcionales a este repositorio porque el autor declara explícitamente que los pesos están corruptos y no deben cargarse. A título informativo, el modelo base LFM2.5-24B-A2B al que parece referirse tendría las capacidades propias de un transformer MoE de 24B con ~2B activos, pero no se dispone de información verificada en la documentación proporcionada sobre:

- Generación de texto, razonamiento, código o matemáticas
- Soporte de tool calling o function calling
- Soporte de agentes o razonamiento multi-paso
- Capacidades multilingües
- Modo thinking, visión o audio

## Casos de uso

Ninguno. El autor indica explícitamente "Do not load this as a model" y recomienda usar `lfm2.5-24b-a2b-moe-int4pack`. Los únicos usos legítimos de este repositorio son:

- Evidencia de auditoría: conservar el artefacto como registro reproducible del defecto de ordenación de expertos en el loader, tal como indica la model card ("retained as evidence", "Retained as the record of the defect, not as an artifact").
- Referencia para pruebas de regresión: usar el fichero para validar que una versión corregida del loader detecta el desalineamiento comparando contra `w1/w3` del checkpoint original.
- Documentación de incidentes: citar el caso en guías internas sobre verificación de artefactos cuantizados antes de publicarlos.
- Formación interna: ilustrar por qué el orden de `safe_open.keys()` no debe usarse para asignar slots de expertos.
- Comparación de tamaños: usar los 11,03 GiB del fichero como referencia del tamaño esperado de una cuantización NF4 de un MoE de 24B.
- Reproducción del bug: ejecutar el loader defectuoso sobre otro checkpoint para confirmar que reproduce el mismo patrón de desalineamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas del modelo base ni del artefacto cuantizado; únicamente menciona cualitativamente que el análogo de 8B generó texto degenerado con este tipo de payload desalineado.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de pesos ocupa 11,03 GiB en NF4; se necesitaría además memoria para el grafo de activaciones, KV cache y overhead del runtime, pero no se dispone de cifras verificadas para este modelo concreto.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible; por tamaño de fichero (11,03 GiB) requeriría al menos una GPU con más de 12 GB de VRAM si los pesos fuesen válidos, pero no se puede confirmar.
- Opciones de despliegue: la metadata indica `transformers` y `endpoints_compatible`, pero el autor desaconseja cargar el modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| forkjoin-ai/lfm2.5-24b-a2b-moe-nf4 | 24B totales / ~2B activos | no disponible | MPL-2.0 (metadata HF: other) | Inválido según el autor |
| forkjoin-ai/lfm2.5-24b-a2b-moe-int4pack | 24B totales / ~2B activos (presumible) | no disponible | no disponible | Recomendado por el autor como alternativa |
| LFM2.5-24B-A2B (modelo base) | 24B totales / ~2B activos | no disponible | no disponible | No disponible en la información proporcionada |

## Limitaciones y advertencias

- **Artefacto inválido**: los pesos están desalineados entre expertos en todas las capas MoE; el autor indica explícitamente que no debe cargarse como modelo.
- **Riesgo de resultados engañosos**: la model card advierte de que el fallo puede leerse erróneamente como un problema de precisión de la cuantización (se observó en un análogo de 8B que generaba texto degenerado donde la referencia en bf16 no lo hacía).
- **Sesgos conocidos**: no disponible; no se ha evaluado el modelo base en la información proporcionada.
- **Riesgo de alucinación**: no evaluable; el artefacto produce salidas corruptas por construcción.
- **Restricciones de licencia**: MPL-2.0 según la model card; la metadata de Hugging Face indica `other`. Verificar el fichero `LICENSE` del monorepo antes de cualquier uso.
- **Caveat de producción**: no usar en producción bajo ninguna circunstancia; sustituir por `lfm2.5-24b-a2b-moe-int4pack`.
- **Trazabilidad**: la model card indica que la página se revisó el 2026-12-12 contra los receipts en `open-source/gnosis/gnosis-ken/CORTEX.md` §5ep–§5ex.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/forkjoin-ai/lfm2.5-24b-a2b-moe-nf4
- Alternativa recomendada por el autor: `forkjoin-ai/lfm2.5-24b-a2b-moe-int4pack` (referenciada en la model card; no se proporciona URL directa)
- Licencia (monorepo de forkjoin-ai): https://github.com/forkjoin-ai/monorepo/blob/main/LICENSE
- Documento de auditoría citado en la model card: `open-source/gnosis/gnosis-ken/CORTEX.md` §5ep–§5ex (sin URL directa en la información proporcionada)
