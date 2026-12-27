# dubu-stack/Ling-3.3-flash-DUBU

## Resumen

Ling-3.3-flash-DUBU es una cuantización nativa en formato `.dubu` del modelo base `inclusionAI/Ling-3.3-flash`, publicada por el usuario `dubu-stack`. El modelo original es un Mixture-of-Experts (MoE) híbrido con arquitectura `bailing_moe_v3_vl`, 564,01 B de parámetros de texto y soporte de visión indicado por el tag de arquitectura. Esta variante está pensada para servir el modelo en un clúster de dos nodos con paralelismo tensorial (TP=2) sobre hardware tipo Strix Halo de 128 GB por nodo, usando transporte USB4-RDMA.

El paquete se distribuye en dos shards de exactamente 105.145.725.301 bytes (97,92 GiB) cada uno, con un presupuesto objetivo de 100 GiB por rank. La cuantización se realizó con el comando `dubu quantize --size 200gb-2node --recipe budget` (TP=2, RTN plano, sin block-ldlq ni imatrix), con un promedio de 2,98 bits por peso (bpw) y una mezcla de formatos dominada por `dq2` (31,4 %) y `dq3` (65,6 %).

La relevancia de esta ficha es acotada: se trata de una cuantización de terceros con 0 descargas y 1 like en el momento de la consulta, no de un modelo nuevo. Su interés reside en el formato de empaquetado (`.dubu`), la librería `dubu` y el perfil de despliegue TP=2 sobre USB4-RDMA, que permiten ejecutar un modelo de 564 B en dos nodos de memoria unificada en lugar de un clúster de GPUs de datacenter.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida KDA/CSA (`bailing_moe_v3_vl`), según la model card; el tag incluye `_vl`, lo que sugiere capacidad de visión |
| Parametros totales | 564,01 B (parámetros de texto del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens en la configuración de ejemplo (`--ctx 32768`); la longitud máxima nativa del modelo base no se indica |
| Tipos de cuantizacion | `.dubu` con mezcla de `dq2` (31,4 %), `dq3` (65,6 %), `dq3x` (0,6 %), `dq4` (2,2 %), `q8_0` (0,1 %) y `f32` (0,1 %); media de 2,98 bpw; KV cache en `q8` |
| Idiomas soportados | no disponible |
| Licencia | MIT (declarada en los metadatos; el árbol fijado del modelo base no incluye archivo `LICENSE` propio) |
| Formato de pesos | `.dubu` (dos shards: `rank0-of-2.dubu` y `rank1-of-2.dubu`), verificables con SHA256SUMS |

Otras especificaciones del paquete:

| Parametro | Valor |
|---|---|
| Tamano del repo | 210,3 GB |
| Tamano por shard | 105.145.725.301 bytes (97,92 GiB) |
| Tamano de KV cache | 191.102.976 bytes (182,25 MiB) a `ctx=32768` con `q8` |
| Libreria | `dubu` |
| Modelo base | `inclusionAI/Ling-3.3-flash` (commit `dc830a57e4d00d675978946b7a48f33115a6af6c`) |
| Relacion con el base | `quantized` |
| Perfil de despliegue | `200gb-2node` (TP=2, USB4-RDMA, dos nodos de 128 GB) |

## Arquitectura y entrenamiento

La model card describe el modelo base como una MoE híbrida KDA/CSA con 564,01 B de parámetros de texto. El tag `bailing_moe_v3_vl` apunta a la familia de arquitecturas MoE de la serie Bailing/Ling, con la variante multimodal (`vl`). No se detallan en la información disponible el número de expertos, los parámetros activos por token, la composición del dataset, el número de tokens de entrenamiento ni si hubo etapas de RLHF o DPO.

La cuantización sí está documentada con precisión: se generó con `dubu quantize --size 200gb-2node --recipe budget` con TP=2 y cuantización RTN (round-to-nearest) sin refinamiento por block-ldlq ni matriz de importancia (`--imatrix`). El resultado son dos shards de 97,92 GiB con 2,98 bpw medios y una distribución de formatos escalonada (`dq2`/`dq3` mayoritarios, `dq3x`/`dq4` residuales y trazas de `q8_0`/`f32` en capas sensibles). La ausencia de imatrix y de block-ldlq implica que no hubo calibración por capa basada en activaciones, por lo que la degradación en capas sensibles puede ser mayor que en cuantizaciones calibradas.

## Capacidades

- Generación de texto en pipeline `text-generation`.
- Razonamiento: la configuración de ejemplo activa el flag `--reasoning` en el servidor; la model card no detalla el mecanismo ni menciona etiquetas think.
- Capacidad multimodal probable (visión) por el tag `bailing_moe_v3_vl`, aunque la model card no la describe ni la interfaz `dubu` muestreada la expone explícitamente.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; el campo de idiomas del repo está vacío.
- Capacidades especiales: cuantización nativa con KV cache en `q8` y ejecución en clúster TP=2 con transporte USB4-RDMA.

## Casos de uso

- Servicio local de un modelo de 564 B en dos nodos de memoria unificada: el paquete está diseñado para repartir los pesos entre dos máquinas de 128 GB (Strix Halo) con USB4-RDMA, lo que permite desplegar un modelo de este tamaño sin GPUs de datacenter.
- Inferencia con contexto de hasta 32.768 tokens: el perfil `200gb-2node` reserva 182,25 MiB de KV cache en `q8` a esa longitud, adecuado para tareas de documentos largos y conversaciones multi-turno.
- Prototipado de pipelines de razonamiento: el flag `--reasoning` del servidor permite activar el modo de razonamiento del modelo para tareas de análisis o resolución de problemas.
- Evaluación comparativa de cuantizaciones: al estar cuantizado con RTN plano y 2,98 bpw sin imatrix, sirve como referencia para medir la pérdida de calidad frente a cuantizaciones calibradas del mismo modelo base.
- Pruebas de integración de la librería `dubu`: el paquete documenta el flujo `dubu pull` + `dubu serve`/`cluster worker`, útil para validar despliegues TP=2 en entornos de laboratorio.
- Investigación sobre transporte de pesos en clúster: la configuración USB4-RDMA con `world_size=2` y checksums SHA256 publicados facilita reproducir experimentos de serving distribuido en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones comparativas entre el modelo base y esta cuantización. Tampoco se publican mediciones de latencia o throughput para el perfil `200gb-2node`.

## Requisitos de hardware

- VRAM/memoria: dos nodos de 128 GB de memoria unificada (tipo Strix Halo), con un objetivo de 100 GiB por rank. Cada shard ocupa 97,92 GiB, más 182,25 MiB de KV cache a `ctx=32768` con `q8`.
- GPU recomendadas: no aplica en el sentido habitual; el perfil apunta a nodos con 128 GB de memoria unificada y transporte USB4-RDMA entre ellos.
- ¿Cabe en consumer GPU? No en una sola GPU de consumo: el paquete completo son 210,3 GB en disco y 195,84 GiB en memoria repartidos en dos máquinas.
- Opciones de despliegue: exclusivamente la librería `dubu` con `dubu serve` (rank 0) y `dubu cluster worker` (rank 1), `cluster.mode=tp`, `cluster.transport=usb4-rdma`, `cluster.world_size=2`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de rendimiento ni de modelos comparables del mismo orden de magnitud. La única comparación documentada es con el modelo base `inclusionAI/Ling-3.3-flash`, del que este paquete es una cuantización a 2,98 bpw.

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dubu-stack/Ling-3.3-flash-DUBU | 564,01 B (texto) | 32.768 en la config de ejemplo | `.dubu` (TP=2, 2,98 bpw) | MIT | 0 descargas, 1 like |
| inclusionAI/Ling-3.3-flash | 564,01 B (texto) | no disponible | pesos upstream (no especificado) | MIT (metadatos) | modelo base en Hugging Face |

## Limitaciones y advertencias

- Es una cuantización de terceros, no el modelo oficial: no hay evaluación publicada de la degradación de calidad a 2,98 bpw.
- La cuantización se hizo con RTN plano, sin block-ldlq ni imatrix, lo que reduce el control sobre capas sensibles.
- Requiere hardware y software muy específicos: dos nodos de 128 GB con USB4-RDMA y la librería `dubu`; no hay soporte documentado para runtimes estándar.
- El campo de idiomas está vacío y la model card no documenta cobertura lingüística; no se puede asumir buen rendimiento en castellano.
- La capacidad de visión es inferida del tag `bailing_moe_v3_vl`; la model card no la describe ni la interfaz de ejemplo la expone.
- La licencia MIT se deduce de los metadatos: el árbol fijado del modelo base no contiene archivo `LICENSE`, y la propia model card recomienda revisar los términos upstream antes de usar o redistribuir.
- Riesgo de alucinación, sesgos conocidos y limitaciones de contexto: no disponible en la información proporcionada.
- No hay benchmarks ni mediciones de latencia, por lo que no se puede validar su idoneidad en producción.
- La popularidad del repo es mínima (0 descargas, 1 like) y la fecha de creación y actualización es la misma (27 de diciembre de 2026), lo que sugiere un paquete recién publicado y no contrastado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/dubu-stack/Ling-3.3-flash-DUBU
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Árbol fijado del modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash/tree/dc830a57e4d00d675978946b7a48f33115a6af6c
- Checksums: https://huggingface.co/dubu-stack/Ling-3.3-flash-DUBU/blob/main/SHA256SUMS
