# metafloor-ai/manifest-agent-2b-v0.7

## Resumen

manifest-agent-2b-v0.7 es un adaptador LoRA publicado por metafloor-ai sobre el modelo base Qwen/Qwen3.5-2B, orientado a tareas de agente en el dominio de la cadena de suministro. No es un modelo independiente: requiere cargar el modelo base Qwen3.5-2B (2.000 millones de parametros) y aplicar el adaptador PEFT de 125 MB (repositorio de 0,1 GB en total). Su proposito es convertir un modelo de 2B en un agente capaz de ejecutar tareas multi-paso con llamadas a herramientas, delegacion a especialistas y memoria persistente.

La relevancia del modelo reside en la mejora medida frente a su base: completa el 77,1 % de 297 tareas multi-paso retenidas (AGENT-297), frente al 1,0 % de Qwen3.5-2B y al 7,7 % de Qwen3.5-4B, un modelo del doble de tamano. El 99,8 % de sus llamadas a herramientas son validas y su F1 de enrutamiento a especialistas es del 98,9 %. Se entrenó con LoRA de rango 32 en 3,7 GPU-horas, lo que lo hace reproducible y barato de desplegar.

Es un modelo especializado, no generalista: en pruebas de finanzas (FIN-300) y senales (SIG-200) apenas mejora a la base (12,2 y 4,9 sobre 100), por lo que su uso tiene sentido exclusivamente en flujos de cadena de suministro con el conjunto de herramientas para el que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion lineal (hybrid linear attention), adaptador LoRA sobre Qwen3.5-2B |
| Parametros totales | 2B (modelo base Qwen3.5-2B); adaptador LoRA de 125 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenado en bf16; el adaptador es compatible con cuantizacion del base, no documentada) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere el modelo base en safetensors |
| Libreria | PEFT (peft 0.20.0), transformers 5.5.0 |
| Rango LoRA | 32 (alpha 32, dropout 0.05) |
| Modulos adaptados | q_proj, k_proj, v_proj, o_proj, in_proj_qkv, in_proj_z, out_proj, gate_proj, up_proj, down_proj |
| Tamano del repositorio | 0,1 GB |
| Fecha de creacion | 2026-12-16 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-2B, un transformer con atencion lineal en parte de sus capas (los modulos `in_proj_qkv`, `in_proj_z` y `out_proj` del adaptador corresponden a esa atencion lineal). Sobre esa base se aplica un LoRA de rango 32 y alpha 32 con dropout 0,05, que adapta las proyecciones de atencion, los modulos de atencion lineal y las proyecciones del MLP (gate, up y down). El entrenamiento se realizo en bf16 con kernels de flash-linear-attention y un total de 3,7 GPU-horas en una GPU alquilada de 24 GB o mas.

El proceso consta de dos etapas. La primera es SFT desde el modelo base con 47.329 filas (989 de desarrollo), 74,9 millones de tokens por epoca, una epoca, learning rate 1e-4 y 5.259 pasos: 12.977 ejecuciones de agente verificadas (uso de herramientas, orquestacion y memoria, la mitad con modo thinking activado), 4.871 registros de finanzas, 1.826 de senales y 28.644 filas de preguntas y respuestas de cadena de suministro (25 % de los tokens). La perdida de entrenamiento fue 1,192 y la de desarrollo 0,127. La segunda etapa es entrenamiento de preferencias con DPO, aunque la model card no detalla su configuracion ni sus datos.

El conjunto de herramientas con el que se entreno comprende: lectura (`get_sku`, `list_skus`, `get_inventory`, `get_supplier`, `list_open_orders`, `get_demand_history`, `get_lane_options`), calculo (`forecast_demand`, `safety_stock`, `days_of_cover`, `eoq`), accion (`place_po`, `expedite_po`), delegacion (`ask_specialist`) y memoria (`memory_write`, `memory_read`, `memory_list`). Otras herramientas no fueron probadas.

## Capacidades

- Ejecucion de tareas multi-paso de cadena de suministro con hasta 20 pasos y 512 tokens nuevos por paso (configuracion probada).
- Llamada a herramientas en formato Qwen3.5 (`<tool_call><function=...><parameter=...>`) con un 99,8 % de llamadas validas.
- Enrutamiento a especialistas (`ask_specialist`) con F1 del 98,9 %, frente al 43,1 % de la base.
- Memoria persistente: escritura, lectura y listado de hechos, con un 87,6 % de exito en tareas de memoria.
- Razonamiento multi-paso con modo thinking disponible, aunque la model card recomienda desactivarlo (puntua peor con thinking activado).
- Generacion de respuesta final estructurada en etiquetas `answer`.
- Capacidades multilingues: solo ingles.
- No dispone de vision, audio ni otras modalidades.

## Casos de uso

- Planificacion de compras: el agente consulta `get_demand_history`, calcula `forecast_demand`, `safety_stock` y `eoq`, y emite ordenes con `place_po`. Es adecuado porque encadena lectura, calculo y accion en un solo flujo con un 71,4 % de exito en tareas de uso de herramientas.
- Gestion de inventario y cobertura: con `get_inventory` y `days_of_cover` puede detectar SKUs bajo minimo y decidir si expide una orden con `expedite_po`, reduciendo el trabajo manual de revision diaria.
- Escalado a especialistas: ante una incidencia de proveedor o de transporte, el modelo delega con `ask_specialist` en el area correcta (F1 del 98,9 %), lo que permite construir un orquestador sobre varios subagentes especializados.
- Memoria de contexto de operaciones: con `memory_write` y `memory_read` puede recordar decisiones previas (proveedor preferido, restricciones de un SKU) entre pasos y entre sesiones, con un 87,6 % de exito en tareas de memoria.
- Automatizacion de seguimiento de ordenes abiertas: consulta `list_open_orders` y `get_lane_options` para priorizar expediciones y responder con una recomendacion final en etiquetas `answer`, integrable en un sistema de ticketing.
- Prototipado de agentes en local: al ser un LoRA de 125 MB sobre un base de 2B, permite experimentar con flujos de tool calling en una sola GPU de consumo antes de escalar a modelos mayores.
- Evaluacion de pipelines de agentes: sirve como referencia reproducible (3,7 GPU-horas de entrenamiento) para comparar estrategias de orquestacion y memoria en tareas de cadena de suministro.

## Benchmarks y rendimiento

Resultados publicados por el autor (escala 0-100; la ganancia es la diferencia media por item con IC del 95 % por bootstrap de 2.000 remuestreos):

| Test | Modelo base | Items | Base | Este modelo | Ganancia (IC 95 %) | Mejor / igual / peor que base |
|---|---|---|---|---|---|---|
| Tareas multi-paso (AGENT-297) | Qwen3.5-2B | 297 | 1,0 | 77,1 | +76,1 (+71,4 a +81,1) | 76 % / 24 % / 0 % |
| Tareas multi-paso (AGENT-297) | Qwen3.5-4B | 297 | 7,7 | 77,1 | +69,4 (+64,0 a +74,7) | 69 % / 31 % / 0 % |
| Finanzas (FIN-300) | Qwen3.5-2B | 300 | 11,3 | 12,2 | +0,9 (-2,0 a +4,0) | 20 % / 53 % / 27 % |
| Senales (SIG-200) | Qwen3.5-2B | 200 | 5,5 | 4,9 | -0,7 (-3,2 a +1,9) | 10 % / 71 % / 19 % |

Desglose por tipo de tarea en AGENT-297:

| Tipo de tarea | Tareas | Qwen3.5-2B base | Este modelo |
|---|---|---|---|
| Uso de herramientas (leer, calcular, actuar) | 119 | 2,5 % | 71,4 % |
| Orquestacion (elegir especialista) | 89 | 0,0 % | 74,2 % |
| Memoria (escribir, recuperar) | 89 | 0,0 % | 87,6 % |

Comparacion con la version anterior del propio autor (Manifest v0.6 2B, `manifest-orchestrator-2b`), emparejada por item:

| Test | Items | v0.6 | Este modelo | Diferencia (IC 95 %) |
|---|---|---|---|---|
| AGENT-297 | 297 | 1,7 | 77,1 | +75,4 (+70,4 a +80,1) |
| FIN-300 | 300 | 5,0 | 12,2 | +7,2 (+4,3 a +10,4) |
| SIG-200 | 200 | 5,4 | 4,9 | -0,5 (-3,5 a +2,6) |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 125 MB; el modelo base Qwen3.5-2B en bf16 requiere aproximadamente 4-5 GB de VRAM, mas la cache KV segun contexto. El entrenamiento se hizo en una GPU de 24 GB o mas.
- GPU recomendadas: cualquier GPU con 8 GB o mas para inferencia en bf16 del base; A100, H100 o L40S para mayor throughput y contextos largos.
- GPU de consumo: cabe en RTX 4090, RTX 4080, RTX 3090 y, con cuantizacion del base, en GPUs de 6-8 GB (la cuantizacion no esta documentada por el autor).
- Despliegue: via transformers 5.5.0 + peft 0.20.0 (procedimiento oficial), o fusionando el adaptador en el base y sirviendo con vLLM o TGI; llama.cpp/Ollama requeririan fusionar y convertir a GGUF, no probado por el autor.
- Latencia y throughput: no disponible. La configuracion probada usa `do_sample=False`, `max_new_tokens=512` por paso, hasta 20 pasos y parada en la etiqueta de cierre de `answer`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AGENT-297 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| manifest-agent-2b-v0.7 | 2B (LoRA) | No disponible | 77,1 | Apache 2.0 | Hugging Face |
| Qwen3.5-2B (base) | 2B | No disponible | 1,0 | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (base) | 4B | No disponible | 7,7 | Apache 2.0 | Hugging Face |
| manifest-orchestrator-2b (v0.6) | 2B (LoRA) | No disponible | 1,7 | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos del mismo autor y a los bases de Qwen3.5, unicos con resultados en el mismo conjunto AGENT-297. No hay datos de modelos de terceros en la informacion disponible.

## Limitaciones y advertencias

- Especializacion estrecha: fuera de las tareas de cadena de suministro para las que se entreno, el rendimiento es practicamente el del base (FIN-300: 12,2; SIG-200: 4,9), por lo que no debe usarse como modelo generalista.
- Solo ingles: no hay soporte multilingue documentado.
- Modo thinking: activarlo reduce la puntuacion; la model card recomienda ejecutarlo con thinking desactivado.
- Conjunto de herramientas cerrado: solo se probo con las 16 herramientas listadas; el comportamiento con otras herramientas es desconocido.
- Riesgo de alucinacion en llamadas a herramientas: aunque el 99,8 % son validas, existe un 0,2 % de llamadas invalidas y el modelo puede encadenar hasta 20 pasos, por lo que conviene validar argumentos en el orquestador.
- Acciones con efecto real: las herramientas `place_po` y `expedite_po` modifican estado; en produccion deben ir detras de una capa de aprobacion o simulacion.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5-2B tiene su propia licencia que debe verificarse por separado.
- Sin datos de cuantizacion, contexto maximo ni latencia: hay que validar estos extremos en el entorno de despliegue.
- Repositorio con muy poca traccion (4 descargas, 0 likes) y version v0.7: el proyecto esta en evolucion activa y la API puede cambiar entre versiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/metafloor-ai/manifest-agent-2b-v0.7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Version anterior citada: `manifest-orchestrator-2b` (Manifest v0.6 2B), repositorio no enlazado en la informacion disponible
- Paper, blog o demo: no disponible
