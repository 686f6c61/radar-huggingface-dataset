# muni501/qwen4-blender-craft-r1-adapter

## Resumen

`muni501/qwen4-blender-craft-r1-adapter` es un adaptador LoRA de PEFT construido sobre el modelo base `Qwen/Qwen4-35B-A3B` (una arquitectura MoE de Qwen con 35.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura del identificador). Lo desarrolla el usuario muni501 y su proposito es especializar el modelo base en una unica tarea: emitir una llamada a la herramienta `execute_blender_code` del servidor Blender MCP a partir de una peticion de escena en ingles o en ruso.

El adaptador tiene rango 16, `lora_alpha=32`, `lora_dropout=0.0` y 10.895.360 parametros entrenables (42 MB), aplicados sobre los modulos `self_attn.{q_proj,v_proj,o_proj}` y `linear_attn.{in_proj_qkv,out_proj}`. Se entrenó sobre 550 filas (dos epocas) extraidas de un conjunto combinado de 648 filas (584 de entrenamiento / 64 de validacion; 120 filas de `blender-craft`; 371 en ingles / 277 en ruso) durante 16 pasos de optimizador con AdamW, learning rate 5e-5 coseno y semilla 274.

Es relevante ahora porque demuestra un flujo completo de especializacion de un modelo MoE grande para tool calling en un dominio muy concreto (automatizacion de Blender via MCP) con un coste de entrenamiento minimo, y porque publica tambien una version con la LoRA fusionada en BF16 (`muni501/qwen4-blender-craft-r1-baked`) para quien no quiera cargar un adaptador. El autor advierte explicitamente de que no es un fine-tune totalmente convergido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen4-35B-A3B (MoE, segun nomenclatura del modelo base) |
| Parametros totales | 10.895.360 parametros entrenables en el adaptador (42 MB); parametros totales del modelo base: no disponible en la informacion proporcionada (el identificador indica 35B) |
| Parametros activos | 3B segun el identificador `35B-A3B` del modelo base; no confirmado en la model card |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la version fusionada es BF16) |
| Idiomas soportados | en, ru |
| Licencia | apache-2.0 (pesos base y adaptador derivado); MIT para el fine-tune LoRA y los ejemplos SFT de blender-craft |
| Formato de pesos | safetensors (PEFT LoRA); version fusionada BF16 en `muni501/qwen4-blender-craft-r1-baked` |

## Arquitectura y entrenamiento

El adaptador es una LoRA de rango 16 con `lora_alpha=32` y sin dropout, aplicada sobre las proyecciones de atencion `q_proj`, `v_proj` y `o_proj` del bloque `self_attn`, y sobre `in_proj_qkv` y `out_proj` del bloque `linear_attn`. La presencia de `linear_attn` en los modulos objetivo indica que el modelo base combina atencion estandar con atencion lineal, aunque la model card no detalla la arquitectura completa del base.

El entrenamiento fue una ejecucion corta de validacion de pipeline: 16 pasos de optimizador, batch 8, AdamW con learning rate 5e-5 y scheduler coseno, semilla 274, sobre 550 filas de entrenamiento durante 2 epocas, extraidas de un conjunto combinado de 648 filas (584 train / 64 val). El conjunto incluye 120 filas de `blender-craft` y esta repartido en 371 filas en ingles y 277 en ruso. La perdida NLL sobre tokens del asistente en held-out paso de 0,3667 a 0,3032 en dev y de 0,2754 a 0,2268 en unseen. El autor indica explicitamente que no es un fine-tune totalmente convergido.

Las fuentes de datos son: 528 filas de Blender-MCP SFT de `Asilarkness/Qwen4-35B-A3B-Blender-MCP-LoRA` (420 de `training/examples.jsonl` y 108 de `round07/examples.json`), scripts de referencia verificados con Blender de `Asilarkness/blender-agent-sft`, y 120 filas sintetizadas de `blender-craft` procedentes de `giBiLatoR/3d-craft-skills` (MIT). El esquema de la herramienta `execute_blender_code` y el system prompt provienen de `ahujasid/blender-mcp`.

## Capacidades

- Generacion de una llamada a la herramienta `execute_blender_code` del servidor Blender MCP a partir de una peticion de escena en ingles o en ruso.
- Tool calling restringido a una unica herramienta: el adaptador esta entrenado para ese unico caso de uso, no para un conjunto general de herramientas.
- Soporte multilingue limitado a ingles y ruso, segun la model card.
- No se documentan capacidades de razonamiento multi-paso, agentes, vision, audio ni modo de pensamiento (etiquetas think) en la informacion disponible.
- La model card no describe capacidades generales de generacion de texto, codigo o matematicas mas alla del caso de uso de Blender.

## Casos de uso

- Automatizacion de escenas en Blender desde lenguaje natural: el modelo recibe una peticion de escena en ingles o ruso y emite la llamada `execute_blender_code` con el script correspondiente, que el servidor Blender MCP ejecuta sobre la escena abierta.
- Generacion de scripts de modelado procedural: util para crear objetos, materiales y luces mediante codigo Python de Blender a partir de descripciones breves, aprovechando las filas de `blender-craft` del conjunto de entrenamiento.
- Asistentes conversacionales integrados en Blender: al estar entrenado sobre el system prompt y el esquema de `ahujasid/blender-mcp`, puede insertarse en un flujo de agente que traduzca peticiones del usuario en acciones sobre la escena.
- Pipelines de creacion de contenido 3D en produccion: para equipos que generan variaciones de escenas de forma repetitiva, el adaptador evita tener que escribir a mano el script de Blender para cada variante.
- Evaluacion de tecnicas de especializacion: como referencia de un fine-tune LoRA de bajo coste (16 pasos, 550 filas) sobre un MoE grande para una tarea de tool calling muy acotada.
- Soporte bilingue en estudios de animacion o videojuegos con equipos en ingles y ruso: el adaptador cubre ambos idiomas en la misma tarea, sin necesidad de dos adaptadores separados.
- Despliegue ligero sobre el modelo base: al ser un adaptador de 42 MB, se puede cargar junto al base en el mismo servidor y activar o desactivar segun la tarea, sin duplicar los pesos del modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida NLL sobre tokens del asistente en held-out:

| Metrica | Antes | Despues |
|---|---|---|
| NLL dev (held-out) | 0,3667 | 0,3032 |
| NLL unseen (held-out) | 0,2754 | 0,2268 |

No hay datos de MMLU, HumanEval, GSM8K ni de evaluacion especifica de acierto en la llamada a la herramienta.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Depende del modelo base `Qwen/Qwen4-35B-A3B`, cuyos requisitos no se detallan en la model card; el adaptador en si ocupa 42 MB.
- GPU recomendadas: no disponible. El modelo base es un MoE de 35B totales / 3B activos segun el identificador, por lo que la inferencia depende de los pesos totales cargados.
- Cabe en GPU consumer: no disponible; no se indica si el modelo base cabe en una RTX 4090 u otras consumer.
- Opciones de despliegue: la model card solo documenta carga con `transformers` (`Qwen4MoeForConditionalGeneration`) y `peft` (`PeftModel.from_pretrained`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| muni501/qwen4-blender-craft-r1-adapter | 10.895.360 entrenables (LoRA r=16) sobre Qwen4-35B-A3B | no disponible | NLL dev 0,3032 / unseen 0,2268 | apache-2.0 (base y adaptador) / MIT (fine-tune) | Hugging Face, 0 descargas, 0 likes |
| muni501/qwen4-blender-craft-r1-baked | LoRA fusionada en BF16 sobre Qwen4-35B-A3B | no disponible | no disponible | apache-2.0 / MIT | Hugging Face |
| Asilarkness/Qwen4-35B-A3B-Blender-MCP-LoRA | LoRA sobre Qwen4-35B-A3B, fuente de 528 filas SFT | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni de contexto para establecer una comparativa de rendimiento entre estas alternativas.

## Limitaciones y advertencias

- El autor indica explicitamente que no es un fine-tune totalmente convergido: solo 16 pasos de optimizador y 550 filas de entrenamiento.
- El adaptador esta especializado en una unica herramienta (`execute_blender_code`); no debe esperarse tool calling general ni razonamiento multi-paso.
- Idiomas limitados a ingles y ruso; no hay soporte documentado para castellano ni otros idiomas.
- No se documentan sesgos conocidos ni tasas de alucinacion, pero el riesgo de generar scripts de Blender incorrectos existe al no haber evaluacion de acierto en la llamada a la herramienta.
- Restricciones de licencia: los pesos base y el adaptador derivado son Apache-2.0; el fine-tune LoRA y los ejemplos SFT de blender-craft son MIT; `3d-craft-skills` es MIT de giBiLatoR. Hay que revisar `NOTICE.md` para avisos de terceros.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 2026-12-27, por lo que no hay validacion de la comunidad.
- El tamanio del repo aparece como 0.0 GB en los metadatos de Hugging Face, lo que puede indicar que los pesos del adaptador no estan subidos o que el calculo de tamanio no se ha actualizado.
- La carga requiere `trust_remote_code=True` para el tokenizador de compatibilidad (`muni501/qwen4-blender-craft-r1-baked/tokenizer-compat`), lo que implica ejecutar codigo remoto.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/muni501/qwen4-blender-craft-r1-adapter
- Version fusionada BF16: https://huggingface.co/muni501/qwen4-blender-craft-r1-baked
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fuente de filas Blender-MCP SFT: https://huggingface.co/Asilarkness/Qwen4-35B-A3B-Blender-MCP-LoRA
- Dataset de scripts de referencia: https://huggingface.co/datasets/Asilarkness/blender-agent-sft
- Repositorio 3d-craft-skills: https://github.com/giBiLatoR/3d-craft-skills
- Servidor Blender MCP: https://github.com/ahujasid/blender-mcp
