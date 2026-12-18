# Duckets/NemoChonk-Nano-95B-A7B-MLX-MTP

## Resumen

NemoChonk-Nano-95B-A7B-MLX-MTP es un checkpoint complementario de decodificacion especulativa (drafter MTP, multi-token prediction) para el modelo NemoChonk-Nano-95B-A7B-MLX-MXFP4, una cuantizacion en formato MLX del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview desarrollado por Mistral AI en colaboracion con los socios de la Nemotron Coalition. No es un modelo autonomo: se carga junto al modelo objetivo en mlx-vlm para acelerar la generacion mediante decodificacion especulativa.

El repositorio, publicado por el usuario Duckets, extrae la cabeza MTP nativa de una capa (profundidad 3, tamano de bloque 4) de los pesos oficiales consolidados y la empaqueta en el formato `mistral5_mtp` que espera mlx-vlm. El objetivo declarado es reducir la latencia de inferencia en Apple Silicon sin perdida de calidad: la salida en modo greedy es identica byte a byte a la decodificacion estandar.

Su relevancia es practica: permite a desarrolladores que ejecutan el modelo objetivo en Mac con MLX aprovechar la decodificacion especulativa con una tasa de aceptacion medida de aproximadamente 2,2 tokens aceptados por ronda (41,4 % de tokens redactados aceptados), sin necesidad de entrenar ni ajustar un drafter propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza MTP (multi-token prediction) de 1 capa, tipo `mistral5_mtp`, con shortcut MoE y expertos enrutados en MXFP4; pesos densos en BF16 |
| Parametros totales | 582.391.296 (segun metadatos del Hub; corresponde al drafter, no al modelo objetivo de 95B) |
| Parametros activos | No disponible (el modelo base es A7B, pero el drafter no detalla activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP4 (expertos enrutados, formato empaquetado nativo) y BF16 (pesos densos) |
| Idiomas soportados | No disponibles |
| Licencia | mistral-5-ecosystem-open-weight (licencia "other" en el Hub) |
| Formato de pesos | safetensors, libreria mlx (29 tensores de drafter, 1,74 GiB) |

## Arquitectura y entrenamiento

El checkpoint no se entrena: se extrae de los pesos oficiales consolidados de mistralai/NemoChonk-Nano-95B-A7B-Preview mediante la herramienta `Mistral5MTPSplitter` de mlx-vlm. Del total de 2.081 tensores MTP del modelo original (`mtp_layers.*`, `mtp_norm*`, `mtp_linear`), se conservan 29 tensores que conforman el drafter en formato `mistral5_mtp`, con `block_size: 4` y profundidad 3. Los expertos enrutados mantienen el formato MXFP4 empaquetado bit a bit identico al del modelo objetivo, mientras que los pesos densos se almacenan en BF16.

La separacion en un repositorio propio responde a una restriccion tecnica del cargador de mlx-vlm: el repositorio objetivo valida estrictamente los pesos, por lo que los tensores MTP no pueden residir dentro de sus shards. Este es el esquema estandar de drafter complementario de mlx-vlm. No se dispone de informacion sobre datos de entrenamiento, composicion del dataset ni procesos de RLHF o DPO, ya que el drafter hereda la cabeza MTP del modelo base sin reentrenamiento adicional.

## Capacidades

- Decodificacion especulativa como drafter MTP para el modelo objetivo NemoChonk-Nano-95B-A7B-MLX-MXFP4 en mlx-vlm.
- Redaccion de borradores de hasta 4 tokens por bloque (profundidad 3, tamano de bloque 4).
- Preservacion de la salida del modelo objetivo: en modo greedy (`temperature 0`) la generacion es identica byte a byte a la decodificacion sin drafter.
- Soporte de inferencia multimodal indirecta, ya que el modelo objetivo es texto + vision y el drafter se integra en el mismo pipeline mlx-vlm.
- No soporta tool calling, agentes ni capacidades multilingues por si mismo: esas funciones dependen del modelo objetivo.
- No es un modelo de generacion autonomo; no puede usarse sin el checkpoint objetivo.

## Casos de uso

- Aceleracion de inferencia local en Mac: ejecutar el modelo objetivo de 95B con decodificacion especulativa en Apple Silicon (probado en un Mac Studio M5 Max con 128 GB) para reducir la latencia por token en tareas de generacion de texto largo.
- Asistentes de codigo en escritorio: integrar el par drafter + objetivo en un IDE local para autocompletado y generacion de codigo con menor tiempo de respuesta, aprovechando que la salida greedy es identica a la decodificacion estandar.
- Procesamiento de documentos con vision: al ser el objetivo un modelo texto + vision, el drafter acelera pipelines de descripcion de imagenes o extraccion de informacion de documentos en entornos MLX sin GPU dedicada.
- Evaluacion comparativa de decodificacion especulativa: usar este checkpoint como referencia para medir tasas de aceptacion y throughput frente a otras estrategias de drafter en mlx-vlm.
- Investigacion sobre MTP en modelos MoE: analizar el comportamiento de una cabeza MTP de una capa con shortcut MoE y expertos MXFP4 en un modelo de 95B con 7B activos.
- Despliegue en entornos con memoria unificada: aprovechar el formato MXFP4 del objetivo y el drafter de 1,74 GiB para servir el modelo en equipos Apple con memoria unificada alta, donde una cuantizacion tradicional no cabria.
- Prototipado de aplicaciones conversacionales multirronda: el modelo objetivo gestiona el dialogo y el drafter reduce el coste de generacion en respuestas largas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento reportados por el autor son de la decodificacion especulativa en un Mac Studio (M5 Max, 128 GB):

| Metrica | Valor |
|---|---|
| Tokens aceptados por ronda | ~2,2 |
| Borradores aceptados por ronda | 1,22 |
| Porcentaje de tokens redactados aceptados | 41,4 % |
| Longitud media de borrador | 2,95 |
| Rondas medidas | 63 |
| Fidelidad en modo greedy | Identica byte a byte a la decodificacion estandar |

## Requisitos de hardware

- VRAM estimada para el drafter: 1,74 GiB de pesos (29 tensores) mas overhead de ejecucion; el modelo objetivo MXFP4 requiere memoria adicional no detallada en la informacion disponible.
- GPU recomendadas: Apple Silicon con memoria unificada; el autor lo verifico en un Mac Studio M5 Max con 128 GB. No hay datos para GPUs NVIDIA (A100, H100, RTX 4090), ya que el formato es MLX.
- Cabe en consumer GPU: no disponible para GPU discretas; en Apple Silicon depende del modelo objetivo, no del drafter.
- Opciones de despliegue: mlx-vlm con soporte de la implementacion `mistral5` y drafter MTP (PR #3013 de Blaizzy/mlx-vlm), invocando `mlx_vlm.generate` con `--draft-model` y `--draft-kind mtp`.
- Latencia y throughput estimados: no se reportan valores absolutos de tokens por segundo; solo la tasa de aceptacion de ~2,2 tokens aceptados por ronda.

## Comparativa con modelos similares

No se dispone de informacion sobre drafters MTP comparables en el material proporcionado. La unica referencia directa es el propio modelo objetivo y su variante cuantizada:

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Duckets/NemoChonk-Nano-95B-A7B-MLX-MTP | Drafter MTP (companion) | 582 M (29 tensores) | No disponible | mistral-5-ecosystem-open-weight | Hugging Face, MLX |
| Duckets/NemoChonk-Nano-95B-A7B-MLX-MXFP4 | Modelo objetivo cuantizado | No disponible | No disponible | mistral-5-ecosystem-open-weight | Hugging Face, MLX |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | Modelo base | 95B totales, A7B activos | No disponible | mistral-5-ecosystem-open-weight | Hugging Face |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el checkpoint objetivo Duckets/NemoChonk-Nano-95B-A7B-MLX-MXFP4 y un build de mlx-vlm con soporte `mistral5` y MTP (PR #3013).
- Dependencia de hardware y software: solo funciona en el ecosistema MLX (Apple Silicon); no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Contexto e idiomas no documentados en la informacion disponible; cualquier limitacion al respecto hereda del modelo base.
- Licencia "mistral-5-ecosystem-open-weight" con condiciones no detalladas en la informacion proporcionada; revisar LICENSE.md antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria independiente de los resultados reportados.
- Riesgo de alucinacion y sesgos: no evaluados para este drafter; al ser lossless en modo greedy, la calidad final es la del modelo objetivo, pero no se aportan datos de evaluacion de sesgos.
- Las metricas de aceptacion provienen de una unica prueba local con un prompt de muestra y 63 rondas; la tasa puede variar segun la tarea y el dominio.

## Enlaces

- Hugging Face: https://huggingface.co/Duckets/NemoChonk-Nano-95B-A7B-MLX-MTP
- Modelo objetivo: https://huggingface.co/Duckets/NemoChonk-Nano-95B-A7B-MLX-MXFP4
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- PR de mlx-vlm con soporte MTP: https://github.com/Blaizzy/mlx-vlm/pull/3013
- Licencia: LICENSE.md en el repositorio de Hugging Face
