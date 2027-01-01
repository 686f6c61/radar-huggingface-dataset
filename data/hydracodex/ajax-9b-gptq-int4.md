# HYDRACODEX/Ajax-9B-GPTQ-Int4

## Resumen

Ajax-9B-GPTQ-Int4 es la version cuantizada a 4 bits de Ajax-9B, un modelo de la familia Qwen3.5-9B (base_model: Qwen/Qwen3.5-9B) publicado por HYDRACODEX y afinado especificamente para tareas de agente y uso de herramientas (tool-use) orientadas al entorno Odysseus. El modelo procesa entradas de texto e imagen (pipeline image-text-to-text) y esta pensado para ejecutarse en GPU NVIDIA mediante GPTQ W4A16 con un adaptador LoRA obligatorio de 0,35 GB.

Su relevancia practica reside en la reduccion de huella de memoria: el repo ocupa 12,3 GB frente a los 19,3 GB de la version completa, con una perdida moderada en los benchmarks de agente reportados por el autor (GAIA 52,2 frente a 54,7; BrowseComp 35,3 frente a 31,0; WideSearch item F1 49,3 frente a 51,3). La model card lo declara como la version recomendada para tarjetas NVIDIA, con soporte de contexto largo (hasta 262144 tokens en la configuracion de vLLM indicada) y decodificacion especulativa mediante MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5-9B (el tag qwen3_5 y la referencia a gdn-prefill sugeririan componentes Gated DeltaNet, dato no confirmado en la model card) |
| Parametros totales | 9B nominales por nombre; recuento exacto no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262144 tokens en la configuracion recomendada (131072 tokens en tarjeta de 24 GB) |
| Tipos de cuantizacion | GPTQ W4A16, group size 128, con 74 capas sensibles mantenidas en 16 bits; KV cache en fp8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, compressed-tensors), con adaptador LoRA de 0,35 GB incluido y obligatorio |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de Qwen/Qwen3.5-9B realizada con GPTQ en formato W4A16, con tamano de grupo 128 y 74 capas consideradas sensibles preservadas en 16 bits para limitar la degradacion de calidad. Requiere siempre el adaptador LoRA incluido en el repositorio (0,35 GB), que se carga como modulo adicional (Ajax=ajax-adapter). La configuracion recomendada de vLLM utiliza backend de atencion TRITON_ATTN, backend de prefill triton para GDN, KV cache en fp8 y decodificacion especulativa con metodo MTP y 2 tokens especulativos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La model card indica unicamente que el modelo fue entrenado especificamente para las herramientas de Odysseus y que se desaconseja su uso en otras aplicaciones.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de entradas de texto e imagen (pipeline image-text-to-text).
- Uso de herramientas y function calling, con soporte de auto tool choice y parser qwen3_coder en vLLM.
- Ejecucion de tareas de agente: busqueda web (BrowseComp, WideSearch) y tareas generales de agente (GAIA).
- Razonamiento multi-paso orientado a flujos de herramientas.
- Contexto largo de hasta 262144 tokens con prefix caching.
- Decodificacion especulativa via MTP para reducir latencia.
- Integracion con el entorno Odysseus y su Ajax Router.

## Casos de uso

- Automatizacion de busqueda y sintesis web: el modelo esta evaluado en BrowseComp (35,3) y WideSearch (49,3 F1), por lo que encaja en agentes que navegan, extraen y resumen informacion de paginas con contexto largo.
- Agentes dentro de Odysseus: al estar entrenado para las herramientas de ese entorno, su caso principal es ejecutar tareas de agente con tool calling nativo en ese stack.
- Asistencia en escritorio virtual con vision: al aceptar image-text-to-text, puede interpretar capturas de pantalla y actuar sobre interfaces dentro de pipelines de agente.
- Despliegue de contexto largo en servidor: con 262144 tokens y prefix caching es adecuado para analisis de documentos extensos o historiales largos de conversacion.
- Servicio de API en una sola GPU de 24 GB: la configuracion con 131072 tokens y gpu-memory-utilization 0.90 permite servir el modelo en tarjetas como la RTX 4090 (no probado por el autor en una tarjeta real de 24 GB).
- Plataforma multi-cliente con LoRA dinamico: vLLM permite cargar el adaptador Ajax junto al modelo base mediante --enable-lora, util para servir varias variantes sobre la misma instancia.

## Benchmarks y rendimiento

| Benchmark | Ajox-9B GPTQ Int4 | Ajox-9B completa |
|---|---|---|
| GAIA | 52,2 | 54,7 |
| BrowseComp | 35,3 | 31,0 |
| WideSearch (item F1) | 49,3 | 51,3 |
| Tamano en disco | 11,9 GB | 19,3 GB |

Los datos proceden de la model card del autor. La version cuantizada mejora en BrowseComp y empeora ligeramente en GAIA y WideSearch. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K u otros benchmarks generales.

## Requisitos de hardware

- Huella del repo: 12,3 GB segun la ficha de Hugging Face; la model card indica 11,9 GB para la version cuantizada, mas el adaptador LoRA de 0,35 GB.
- VRAM estimada: no disponible de forma explicita; la configuracion recomendada usa --gpu-memory-utilization 0.80 con contexto de 262144 tokens, lo que implica una GPU sustancialmente mayor que 24 GB.
- Para tarjeta de 24 GB: el autor propone --max-model-len 131072 y --gpu-memory-utilization 0.90, indicando que no ha sido probado en una tarjeta real de 24 GB.
- GPU recomendadas: NVIDIA (la cuantizacion GPTQ es para tarjetas NVIDIA); modelos concretos como A100, H100 o RTX 4090 no se detallan en la informacion disponible.
- Despliegue: vLLM 0.36.0 es la opcion indicada (versiones anteriores pueden perder el prompt con el comando recomendado). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; se habilita decodificacion especulativa MTP con 2 tokens, backend TRITON_ATTN y KV cache fp8 para optimizar el rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GAIA | BrowseComp | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ajax-9B-GPTQ-Int4 | 9B (nominal), W4A16 | 262144 | 52,2 | 35,3 | Apache 2.0 | Hugging Face |
| Ajax-9B (completa) | 9B (nominal), 16 bits | no disponible | 54,7 | 31,0 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9B (nominal) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El autor desaconseja usar Ajax fuera de la aplicacion Odysseus: el modelo esta afinado para las herramientas de ese entorno y el rendimiento puede degradarse fuera de el.
- El adaptador LoRA incluido es obligatorio; cargar solo los pesos base no reproduce el comportamiento del modelo.
- Se requiere vLLM 0.36.0 segun el autor, porque versiones anteriores pueden perder el prompt con el comando recomendado.
- La configuracion para tarjetas de 24 GB no ha sido probada en hardware real de 24 GB.
- La cuantizacion W4A16 introduce una perdida medible frente a la version completa en GAIA (-2,5) y WideSearch (-2,0 F1), aunque mejora en BrowseComp.
- Los datos de parametros son nominales y el recuento de parametros no esta verificado.
- Riesgo de alucinacion: no se documenta en la model card; al tratarse de un modelo orientado a agentes de busqueda, conviene validar sus salidas en produccion.
- Idiomas soportados: no disponibles, por lo que no se garantiza un rendimiento multilingue.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Trazabilidad: la model card referencia recursos bajo la cuenta pewdsiepie mientras el repositorio se publica bajo HYDRACODEX; las descargas y likes son 0 en el momento de la consulta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HYDRACODEX/Ajax-9B-GPTQ-Int4
- Version completa Ajox-9B: https://huggingface.co/pewdsiepie/Ajax-9B
- Ajax Router: https://huggingface.co/pewdsiepie/Ajax-Router
- Repositorio Odysseus: https://github.com/odysseus-dev/odysseus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
