# cloudmark/cloudmark-voice-qwen3-14b-mlx

## Resumen

cloudmark-voice-qwen3-14b-mlx es la version cuantizada a 8 bits en formato MLX de cloudmark-voice-qwen3-14b, un ajuste fino del modelo base Qwen3-14B-Base orientado a parafrasis y transferencia de estilo. El autor, cloudmark, partio de un adaptador LoRA entrenado sobre 1.259 pares de texto, lo fusiono con el modelo base mediante merge_and_unload y convirtio el resultado a MLX con cuantizacion de 8 bits por peso, reduciendo el peso de 28 GB en 16 bits a aproximadamente 15 GB. El resultado se distribuye bajo licencia Apache 2.0 y esta pensado para ejecutarse en Apple silicon y cargarse con exo.

El modelo resuelve un problema concreto: reescribir un texto de origen manteniendo su contenido pero adoptando un estilo o registro determinado, mediante un formato de prompt basado en las etiquetas source_text y target_text. No es un modelo conversacional: la model card insiste en que se le debe proporcionar texto plano sin plantilla de chat. Con 14.768.307.200 parametros totales y una ventana de contexto heredada de Qwen3-14B-Base, es relevante para quienes necesitan parafrasear o transferir estilo en local sobre hardware Apple sin depender de servicios en la nube.

La ficha se basa exclusivamente en la informacion disponible en Hugging Face y en la model card del autor; los datos no publicados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-14B-Base), pesos en MLX |
| Parametros totales | 14.768.307.200 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits por peso (MLX, `-q --q-bits 8`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only derivado de Qwen3-14B-Base, con 14.768 millones de parametros. Sobre esa base se entreno un adaptador LoRA con 1.259 pares de texto (version 2, que sustituye a la primera) orientado a parafrasis y transferencia de estilo. El adaptador se fusiono con el modelo base mediante `PeftModel.from_pretrained(...).merge_and_unload()` y `save_pretrained`, generando un checkpoint de 28 GB en precision de 16 bits. Posteriormente se convirtio con `mlx_lm convert --q-bits 8`, obteniendo pesos de aproximadamente 15 GB.

No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas adicionales mas alla de la fusion de adaptador y la cuantizacion MLX. La model card remite a la pagina del adaptador para los datos de entrenamiento y los resultados.

## Capacidades

- Generacion de texto condicionada a un texto de origen, con salida delimitada por las etiquetas target_text.
- Parafrasis: reescritura de un texto manteniendo el contenido y variando la formulacion.
- Transferencia de estilo: adaptacion del registro o la voz del texto de origen al estilo aprendido del adaptador.
- Funcionamiento como modelo base: acepta texto plano sin plantilla de chat.
- Ejecucion en Apple silicon mediante MLX y carga con exo.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Parafrasis de documentacion tecnica: se introduce un parrafo de documentacion dentro de las etiquetas source_text y el modelo genera una reescritura en target_text, util para variar redacciones sin alterar el contenido tecnico.
- Transferencia de estilo editorial: para adaptar textos de un autor o publicacion a un registro concreto aprendido durante el ajuste fino, siempre revisando que los hechos se mantengan.
- Reescribir notas internas: conversion de borradores en texto con un tono uniforme antes de publicarlos en un wiki o repositorio interno.
- Generacion de variantes de texto en local: ejecucion sobre un Mac con Apple silicon para producir varias reformulaciones de un mismo texto sin enviar datos a servicios externos.
- Prototipado de pipelines de reescritura: integracion con `mlx_lm` y exo para experimentar con parafrasis en flujos de procesamiento de texto por lotes.
- Preparacion de material formativo: reformulacion de explicaciones tecnicas para adaptarlas a distintos niveles de audiencia, con verificacion manual de cifras y afirmaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Pesos en 8 bits de aproximadamente 15 GB; el checkpoint fusionado en 16 bits ocupa 28 GB.
- Requiere Apple silicon con MLX; no se documenta soporte para CUDA ni otras plataformas en esta version.
- VRAM/unified memory estimada: al menos 15 GB para cargar los pesos, con margen adicional para el contexto y la generacion (cifra exacta no disponible).
- GPU recomendadas: no disponibles; el modelo esta orientado a memoria unificada de Apple silicon.
- Despliegue: libreria `mlx` (`mlx_lm.load`, `mlx_lm.generate`) y exo; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| cloudmark-voice-qwen3-14b-mlx | 14.768 M | no disponible | MLX 8 bits | Apache 2.0 | Parafrasis y transferencia de estilo, solo Apple silicon |
| cloudmark-voice-qwen3-14b (adaptador) | sobre Qwen3-14B-Base | no disponible | adaptador LoRA | Apache 2.0 | Version sin fusionar ni cuantizar |
| Qwen3-14B-Base | 14.768 M (aproximado) | no disponible en esta ficha | safetensors | Apache 2.0 | Modelo base original, sin ajuste de estilo |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo altera hechos: la model card advierte explicitamente de que cambia datos y que hay que verificar cada cifra y afirmacion contra el texto de origen.
- No es un modelo de chat: no debe usarse con plantilla de chat; requiere el formato con etiquetas source_text y target_text.
- Restricciones de uso: no debe emplearse para evadir sistemas de integridad academica, autoria o procedencia, ni para presentar texto generado por maquina como propio o del autor.
- Riesgo de alucinacion en la reescritura, especialmente con cifras, nombres y afirmaciones tecnicas.
- Idiomas soportados no documentados; el comportamiento fuera del dominio de entrenamiento (1.259 pares) es incierto.
- Limitaciones de contexto no disponibles.
- Dependencia de Apple silicon y MLX: no hay version documentada para CUDA u otras plataformas.
- Sesgos conocidos: no documentados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cloudmark/cloudmark-voice-qwen3-14b-mlx
- Modelo base del ajuste: https://huggingface.co/cloudmark/cloudmark-voice-qwen3-14b
- Modelo base original: https://huggingface.co/Qwen/Qwen3-14B-Base
