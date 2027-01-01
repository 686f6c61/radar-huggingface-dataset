# certen/DrC-Decision-8B

## Resumen

DrC-Decision-8B es un modelo neuro-simbolico orientado a la toma de decisiones desarrollado por certen, construido sobre el modelo base `mlx-community/Qwen3-8B-4bit` (una cuantizacion de 4 bits de Qwen3-8B optimizada para MLX). Su tarea principal no es la generacion abierta de texto, sino seleccionar una opcion dentro de un conjunto finito de alternativas bajo restricciones explicitas, o abstenerse cuando ninguna opcion cumple dichas restricciones.

El modelo combina un componente neuronal (el LLM base) con un componente simbolico de satisfaccion de restricciones (constraint satisfaction), lo que lo orienta a escenarios donde la respuesta debe ser verificable y acotada: enrutamiento, seleccion de politicas, filtrado de candidatos y decision bajo reglas. La etiqueta de pipeline en Hugging Face es `text-classification`, coherente con esta funcion de seleccion sobre un espacio discreto de salidas.

Es relevante ahora porque propone un patron distinto al de los agentes puramente generativos: en lugar de producir texto libre y confiar en post-procesado, integra la restriccion en la propia arquitectura de decision. El repo se publico a finales de 2026, tiene un volumen muy bajo de descargas (18) y 0 likes, y el checkpoint no es cargable con `mlx_lm.load`, sino que requiere el runtime especifico de DrC.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | neuro-simbolica (LLM Qwen3-8B cuantizado a 4 bits + modulo simbolico de satisfaccion de restricciones) |
| Parametros totales | no disponible (hereda el tamano de Qwen3-8B, ~8B, segun el modelo base; no se detalla el numero exacto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (el modelo base es `Qwen3-8B-4bit`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`drc_model.safetensors`) + `config.json` |

## Arquitectura y entrenamiento

DrC-Decision-8B parte de `mlx-community/Qwen3-8B-4bit`, una version de Qwen3-8B cuantizada a 4 bits para ejecucion con MLX en Apple Silicon. Sobre ese modelo base, el autor anade un componente simbolico de satisfaccion de restricciones que opera sobre la tarea de seleccionar una opcion de un conjunto finito, permitiendo la abstitencion (abstain) cuando ninguna opcion satisface las restricciones declaradas. Se trata, por tanto, de una arquitectura hibrida neuro-simbolica: el LLM interpreta la situacion y los candidatos, y el modulo simbolico impone las reglas.

La model card no proporciona detalles sobre el proceso de entrenamiento: no se indican tokens de entrenamiento, composicion del dataset, ni uso de RLHF o DPO. Tampoco se documenta como se integran las restricciones en el flujo de inferencia. El checkpoint incluye `config.json` y `drc_model.safetensors`, y requiere el runtime de DrC, lo que implica que la logica simbolica y la carga de pesos estan fuera de la libreria estandar `mlx_lm`.

## Capacidades

- Seleccion de una opcion dentro de un conjunto finito de candidatos bajo restricciones explicitas.
- Abstitencion: el modelo puede rechazar la seleccion cuando ninguna opcion cumple las restricciones.
- Representacion neuro-simbolica que combina interpretacion del LLM con verificacion simbolica de restricciones.
- Etiquetado como tarea de `text-classification`, orientado a salidas discretas mas que a texto libre.
- Ejecucion en Apple Silicon mediante la libreria MLX.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, capacidades multilingues, vision ni modo de razonamiento explicito.

## Casos de uso

- Enrutamiento de peticiones a politicas o endpoints: dada una peticion y un conjunto de politicas con reglas asociadas, el modelo selecciona la politica compatible o abstiene si ninguna lo es. Es adecuado porque la restriccion se verifica de forma simbolica.
- Filtrado de candidatos bajo reglas de negocio: seleccionar un proveedor, tarifa o configuracion de un conjunto finito que cumpla limites de presupuesto, SLA o pais.
- Clasificacion de casos con condiciones excluyentes: asignar un caso a una de varias categorias cuando existen reglas de incompatibilidad entre ellas.
- Validacion de asignaciones en planificacion: elegir entre turnos, recursos o maquinas cuando hay restricciones de disponibilidad y compatibilidad.
- Decision bajo incertidumbre con opcion de abstitencion: en modelos de scoring o revision, el modelo acepta, rechaza o selecciona una accion solo si se cumplen las restricciones.
- Sistemas de recomendacion sobre catalogos cerrados: seleccionar una opcion del catalogo que satisfaga filtros duros (edad minima, region, licencia) antes de la exposicion al usuario.
- Evaluacion de pruebas de seleccion multiple con reglas: elegir la respuesta que satisface un conjunto de condiciones verificables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Al estar cuantizado a 4 bits sobre un modelo de ~8B parametros, el peso aproximado se situaria en torno a 4-5 GB, aunque el dato no esta documentado.
- GPU recomendadas: Apple Silicon con soporte MLX (familia M1, M2, M3, M4). No se documenta soporte para GPU NVIDIA.
- Cabe en consumer GPU: el checkpoint esta disenado para MLX en Apple Silicon, por lo que no aplica el flujo estandar de CUDA; no hay datos de ejecucion en RTX 4090 ni similares.
- Opciones de despliegue: runtime de DrC para Apple Silicon. No es cargable con `mlx_lm.load`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DrC-Decision-8B | ~8B (base Qwen3-8B, 4 bits) | no disponible | neuro-simbolico, seleccion bajo restricciones | Apache 2.0 | Hugging Face, requiere runtime DrC |
| Qwen3-8B (base) | ~8B | no disponible en la informacion | LLM generativo generalista | Apache 2.0 | Hugging Face, amplio soporte |
| mlx-community/Qwen3-8B-4bit | ~8B (4 bits) | no disponible en la informacion | LLM generativo cuantizado para MLX | Apache 2.0 | Hugging Face, cargable con `mlx_lm` |

No se han identificado en la informacion disponible otros modelos neuro-simbolicos directamente comparables.

## Limitaciones y advertencias

- El checkpoint no es cargable con `mlx_lm.load`; requiere el runtime de DrC, lo que limita su portabilidad y su integracion en pipelines estandar.
- No se documentan sesgos conocidos.
- Riesgo de alucinacion: no evaluado publicamente; el componente simbolico acota la salida a un conjunto finito de opciones, pero no se detalla la garantia de que la interpretacion del LLM de las restricciones sea correcta.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache 2.0, permisiva para uso comercial, siempre que se respeten las obligaciones de atribucion correspondientes.
- Advertencias para produccion: repositorio con 18 descargas y 0 likes; ausencia de documentacion sobre entrenamiento, evaluacion y rendimiento; el autor no ha publicado datos de idiomas; actualizacion reciente (31 de diciembre de 2026), lo que sugiere un proyecto en fase temprana.

## Enlaces

- [Hugging Face: certen/DrC-Decision-8B](https://huggingface.co/certen/DrC-Decision-8B)
- [Modelo base: mlx-community/Qwen3-8B-4bit](https://huggingface.co/mlx-community/Qwen3-8B-4bit)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
