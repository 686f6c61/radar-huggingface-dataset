# autinnn/qwen3-kv-transfer-mappers

## Resumen

`autinnn/qwen3-kv-transfer-mappers` es un repositorio de mappers de regresión ridge que traducen la caché KV de un modelo Qwen3 pequeno al formato de un modelo Qwen3 mas grande de la misma familia, permitiendo que el modelo mayor responda sin ejecutar su propia fase de prefill. El trabajo es una replicación y extensión de Heo et al., *Cross-Model KV Cache Transfer in LLM Families: A Closed-Form Linear Mapping for Prefill Reuse* (arXiv 2608.03893), implementada en el repositorio github.com/autinn/kv-transfer.

El repositorio cubre cinco pares de modelos: 0.6B→1.7B, 1.7B→4B, 4B→8B y 8B→32B, con variantes k=1 y k=8 (número de capas fuente usadas como predictoras). Cada mapper contiene una regresión ridge ajustada en forma cerrada por cada capa objetivo y cada cabeza KV, con las claves mapeadas tras eliminar y reaplicar RoPE para el modelo destino. El tamaño del repositorio es de 11,8 GB en fp32.

La relevancia practica es directa: en arquitecturas de serving con modelos en cascada o enrutado por dificultad, reutilizar el prefill de un modelo barato para alimentar a uno caro reduce el coste computacional de la fase de prefill, que suele dominar la latencia en contextos largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mappers de regresion ridge sobre caché KV de modelos Qwen3 (transformer) |
| Parametros totales | No aplica (no es un modelo de lenguaje; son matrices de mapeo). Tamanos por fichero: 0,24 GB (k=1) a 4,3 GB (k=8, 8B→32B) en fp32 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (depende del modelo Qwen3 subyacente) |
| Tipos de cuantizacion | No disponible (ficheros guardados en fp32 con `torch.save`) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | `torch.save` de `KVMapper.state_dict()` (dicts de Python; requiere `weights_only=False`) |

## Arquitectura y entrenamiento

Cada mapper es un conjunto de regresiones ridge en forma cerrada que proyectan la caché KV de las k capas fuente mas predictivas (seleccionadas por una sonda de una sola capa, con todos los 8 KV heads de cada capa fuente) hacia cada capa objetivo y cada cabeza KV del modelo destino. Las claves se mapean eliminando RoPE antes de la proyección y reaplicandolo con la configuración del modelo destino; los valores se mapean directamente. Claves y valores seleccionan sus capas fuente de forma independiente.

El ajuste usa 500 secuencias de 1.024 tokens de FineWeb-Edu (`sample-10BT`, seed 0), manteniendo cada cuarto token: 128.000 observaciones por cabeza. La regresión ridge se resuelve con λ = 0,01 escalado por la varianza media de las features, con intercepto sin penalizar, a partir de `XᵀX` y `XᵀY` acumulados en streaming. No hay RLHF, DPO ni entrenamiento supervisado de un modelo generativo: es un ajuste estadístico lineal sobre activaciones.

## Capacidades

- Traducción de caché KV entre modelos Qwen3 de distinto tamano dentro de la misma familia (0.6B→1.7B, 1.7B→4B, 4B→8B, 8B→32B).
- Reutilización de prefill: el modelo destino responde sin ejecutar su propia fase de prefill.
- Selección de capas fuente por sonda de una sola capa, con k configurable (k=1 o k=8 en los ficheros publicados).
- Manejo correcto de RoPE: eliminación en origen y reaplicación con la configuración del destino.
- Evaluación integrada mediante el script `scripts/07_eval_tasks.py` del repositorio `kv-transfer`.
- No es un modelo generativo: no genera texto, no hace tool calling, no soporta agentes ni capacidades multimodales por si mismo.

## Casos de uso

- Serving en cascada con enrutado por dificultad: un modelo Qwen3 pequeno procesa el prompt (prefill) y, si la consulta se deriva a un modelo mayor, el mapper traduce la caché KV para que el grande solo ejecute decode. Ahorra el prefill del modelo grande, que domina la latencia en contextos largos.
- Reducción de coste en APIs multi-modelo: en un pipeline donde el 0.6B filtra consultas faciles y el 1.7B o 4B atiende las dificiles, el mapper evita recalcular el prefill en el modelo mayor, reduciendo el consumo de GPU por petición.
- Experimentación académica en reutilización de caché: el repositorio permite reproducir y extender el trabajo de Heo et al. con pares Qwen3 concretos y evaluar la retención de calidad en HellaSwag.
- Sistemas de agentes con contexto largo: cuando un agente mantiene un historial extenso y cambia de modelo segun la tarea (por ejemplo, de 4B a 8B para razonamiento), el mapper permite conservar el contexto precalculado sin re-prefill.
- Evaluación de fidelidad de mapeo: los ficheros publicados incluyen R² held-out de claves y valores, utiles para decidir que par y que k usar antes de desplegar.
- Investigación en compresión y destilación de estado: los mappers sirven como linea base para comparar tecnicas alternativas de transferencia de estado entre modelos de una familia.
- Prototipado de infraestructura de inferencia: integrar `KVMapper` en un servidor de inferencia para medir el ahorro real de prefill frente a recalcular en el modelo destino.

## Benchmarks y rendimiento

Resultados de HellaSwag (acc_norm, 10.042 preguntas de validación, zero-shot) y R² held-out de claves y valores, segun la model card:

| Par | k | Tamano (fp32) | HellaSwag mapeado / standalone | Retencion | R² key / value |
|---|---:|---:|---:|---:|---:|
| 0.6B → 1.7B | 1 | 0,24 GB | 0,5384 / 0,6031 | 89,3 % | 0,643 / 0,534 |
| 0.6B → 1.7B | 8 | 1,9 GB | 0,5563 / 0,6031 | 92,2 % | 0,710 / 0,592 |
| 1.7B → 4B | 8 | 2,4 GB | 0,6325 / 0,6850 | 92,3 % | 0,707 / 0,574 |
| 4B → 8B | 8 | 2,4 GB | 0,7156 / 0,7494 | 95,5 % | 0,752 / 0,642 |
| 8B → 32B | 1 | 0,54 GB | 0,6737 / 0,8272 | 81,4 % | 0,582 / 0,414 |
| 8B → 32B | 8 | 4,3 GB | 0,7815 / 0,8272 | 94,5 % | 0,685 / 0,546 |

Los mappers 14B → 32B (97,8 % de retencion con k=8 segun los resultados del repositorio) no estan incluidos en este repositorio.

## Requisitos de hardware

- VRAM adicional para cargar el mapper: entre 0,24 GB (k=1, 0.6B→1.7B) y 4,3 GB (k=8, 8B→32B) en fp32, sumados a la VRAM del modelo destino.
- El modelo destino Qwen3 (0.6B a 32B) requiere su propia VRAM segun precision; el mapper no reduce ese requisito, solo el coste de la fase de prefill.
- GPU recomendadas: no disponibles en la informacion proporcionada. Para el par 8B→32B se necesita una GPU capaz de alojar Qwen3-32B mas 4,3 GB de mapper (por ejemplo, A100/H100 de 80 GB en fp16/bf16, o configuraciones multi-GPU).
- Cabe en consumer GPU para los pares pequenos (0.6B→1.7B y 1.7B→4B) si el modelo destino y el mapper caben en la VRAM disponible; los pares con 32B no caben en GPUs de consumo habituales.
- Opciones de despliegue: el repositorio `kv-transfer` usa PyTorch y `huggingface_hub`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | Este repositorio | Mappers de Heo et al. (paper base) | Re-prefill completo en el modelo destino |
|---|---|---|---|
| Tipo | Mappers ridge ajustados por par Qwen3 | Mappers de regresion lineal cerrada (paper) | Sin mapper; recalculo de prefill |
| Pares cubiertos | 0.6B→1.7B, 1.7B→4B, 4B→8B, 8B→32B | Familia del paper (no detallada aqui) | Cualquier modelo |
| Coste de prefill | Evitado en el modelo destino | Evitado en el modelo destino | Completo en el modelo destino |
| Retencion HellaSwag | 81,4 %–95,5 % segun par y k | No disponible | 100 % |
| Licencia | No disponible | No disponible | Depende del modelo |

No se dispone de datos de otros mappers comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los ficheros se guardan con `torch.save` y contienen diccionarios de Python; cargarlos requiere `weights_only=False`, lo que implica ejecucion de codigo arbitrario si el fichero es malicioso. Solo cargar ficheros de confianza.
- La retencion de calidad no es completa: en el peor caso publicado (8B→32B con k=1) la retencion en HellaSwag es del 81,4 %, con R² de valores de 0,414. No es apto para tareas donde se exija paridad exacta con el modelo destino.
- Solo funciona dentro de la familia Qwen3 y para los pares publicados; no hay mappers para 14B→32B en este repositorio.
- La licencia no esta disponible, por lo que no se puede confirmar el uso comercial.
- El ajuste se hizo sobre FineWeb-Edu en ingles; el comportamiento en otros idiomas o dominios no esta evaluado.
- El modelo destino debe cargar el mapper y ejecutar el pipeline del repositorio `kv-transfer`; no hay integracion documentada con servidores de inferencia estandar.
- Riesgo de alucinacion: no aplica directamente (no es un modelo generativo), pero una caché KV mal mapeada puede degradar la fidelidad de las respuestas del modelo destino.

## Enlaces

- Hugging Face: https://huggingface.co/autinnn/qwen3-kv-transfer-mappers
- Repositorio: https://github.com/autinn/kv-transfer
- Paper base: https://arxiv.org/html/2608.03893v1
- Dataset de calibracion: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Modelos base: https://huggingface.co/Qwen/Qwen3-0.6B, https://huggingface.co/Qwen/Qwen3-1.7B, https://huggingface.co/Qwen/Qwen3-4B, https://huggingface.co/Qwen/Qwen3-8B, https://huggingface.co/Qwen/Qwen3-32B
