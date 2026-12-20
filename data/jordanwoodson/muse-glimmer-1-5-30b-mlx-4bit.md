# jordanwoodson/Muse-Glimmer-1.5-30B-mlx-4bit

## Resumen

Muse-Glimmer-1.5-30B-mlx-4bit es una cuantizacion en 4 bits del modelo multimodal Muse-Glimmer-1.5-30B, desarrollado originalmente por meta-models, convertida al formato Apple MLX por el usuario jordanwoodson mediante la herramienta mlx-vlm 0.8.5. El modelo resuelve tareas de generacion de texto e imagen-texto-a-texto (pipeline image-text-to-text), lo que lo hace adecuado para aplicaciones conversacionales con entrada visual.

La cuantizacion reduce los pesos del modelo de lenguaje a 4 bits (group_size=64, modo affine, aproximadamente 4,50 bits por peso), manteniendo el codificador de vision y las capas de proyeccion en bfloat16 nativo. El resultado son 19,51 GB de pesos distribuidos en 4 shards, lo que permite ejecutar un modelo de 30.000 millones de parametros en equipos Apple Silicon con 32 GB o mas de memoria unificada.

Es relevante para desarrolladores que trabajan en el ecosistema Apple (MLX, LM Studio, mlx-lm) y necesitan un modelo multimodal de gran tamano con licencia Apache 2.0, sin depender de CUDA ni de GPUs dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | muse_glimmer (transformer multimodal, segun model_type) |
| Parametros totales | 30B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (group_size=64, mode=affine, ~4,50 bpw); existe version 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (4 shards, 19,51 GB) |

## Arquitectura y entrenamiento

El modelo base, meta-models/Muse-Glimmer-1.5-30B, emplea la arquitectura identificada como muse_glimmer, con configuracion RoPE de rope_theta=500000.0. Se trata de un modelo multimodal con un codificador de vision, un adaptador y capas de proyeccion que, en esta cuantizacion, permanecen en bfloat16 nativo, mientras que las capas del modelo de lenguaje se cuantizan a 4 bits con group_size=64 y modo affine.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card de esta cuantizacion no documenta innovaciones tecnicas adicionales del modelo base; remite a la model card original de meta-models para obtener esa documentacion.

## Capacidades

- Generacion de texto conversacional en formato chat, con plantilla de chat incluida en el modelo base.
- Procesamiento multimodal imagen-texto-a-texto (pipeline image-text-to-text): el modelo acepta imagenes junto con texto y genera respuestas.
- Conversacion multi-turno (tag conversational).
- Compatibilidad con mlx-vlm para inferencia multimodal y con mlx-lm para uso solo de texto.
- Compatibilidad con LM Studio (oMLX).
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, modo de razonamiento o capacidades multilingues especificas.

## Casos de uso

- Asistente visual en macOS: integracion en aplicaciones nativas de Apple Silicon mediante mlx-vlm para responder preguntas sobre imagenes (capturas, documentos escaneados, fotos) en local, sin enviar datos a la nube.
- Analisis de documentos con imagenes: el modelo puede recibir capturas o escaneos junto con instrucciones de texto para extraer y resumir informacion, aprovechando la precision bfloat16 del codificador de vision.
- Chatbot conversacional local: despliegue en LM Studio (oMLX) para conversaciones multi-turno en equipos con 32 GB o mas de memoria unificada, manteniendo los datos en el dispositivo.
- Prototipado de aplicaciones multimodales: uso de la API Python de mlx-vlm para iterar rapidamente en pipelines de vision-lenguaje durante el desarrollo.
- Generacion de texto en pipelines solo-texto: mediante mlx-lm, el modelo puede utilizarse como LLM conversacional en tareas de redaccion y resumen sin componente visual.
- Evaluacion comparativa de cuantizaciones: comparar esta version 4-bit con la 8-bit del mismo autor para medir el impacto de la cuantizacion en calidad y memoria en tareas de imagen-texto.
- Inferencia privada en portatiles Apple: ejecucion de un modelo de 30B en MacBook Pro o Mac Studio con 32 GB+ de memoria unificada, sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria recomendada: 32 GB o mas de memoria unificada (segun la model card), con pesos de 19,51 GB en 4 shards.
- Hardware objetivo: equipos Apple Silicon (MLX requiere macOS con chip M1/M2/M3/M4 o superior); no aplica a GPUs NVIDIA/AMD.
- Cabe en consumer hardware Apple: si, en configuraciones de 32 GB o mas de memoria unificada (MacBook Pro, Mac Studio, Mac mini con memoria ampliada).
- Opciones de despliegue: mlx-vlm (CLI y Python), LM Studio (oMLX), mlx-lm (solo texto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jordanwoodson/Muse-Glimmer-1.5-30B-mlx-4bit | 30B (no verificado) | no disponible | MLX 4-bit (19,51 GB) | apache-2.0 | Hugging Face (49 descargas) |
| jordanwoodson/Muse-Glimmer-1.5-30B-mlx-8bit | 30B (no verificado) | no disponible | MLX 8-bit | apache-2.0 | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B | 30B (no verificado) | no disponible | safetensors (original) | apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento para comparar la calidad entre estas variantes ni con modelos de otras familias.

## Limitaciones y advertencias

- La cuantizacion a 4 bits puede degradar la calidad de generacion respecto al modelo base en bfloat16; no hay benchmarks publicados que cuantifiquen esta perdida.
- El recuento de parametros de 30B no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Solo es ejecutable en el ecosistema Apple MLX; no hay versiones GGUF, vLLM o TGI documentadas para esta cuantizacion.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni limitaciones de contexto.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la model card del modelo base para terminos adicionales.
- Modelo con muy poca adopcion (49 descargas, 0 likes) y creado recientemente; no hay validacion comunitaria de su calidad.
- El codificador de vision permanece en bfloat16, por lo que el consumo de memoria no se reduce en esa parte del modelo.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/jordanwoodson/Muse-Glimmer-1.5-30B-mlx-4bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Version 8-bit: https://huggingface.co/jordanwoodson/Muse-Glimmer-1.5-30B-mlx-8bit
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
