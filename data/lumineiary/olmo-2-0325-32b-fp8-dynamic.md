# lumineiary/OLMo-2-0325-32B-FP8-Dynamic

## Resumen

OLMo-2-0325-32B-FP8-Dynamic es una version cuantizada en FP8 dinamico del modelo base allenai/OLMo-2-0325-32B de AI2 (Allen Institute for AI), publicada por el usuario lumineiary. Se trata de una cuantizacion post-entrenamiento de 8 bits con esquema `FP8_DYNAMIC` aplicada a todas las capas lineales salvo `lm_head`, generada con `llmcompressor==0.6.0` en formato `compressed-tensors` sobre safetensors.

El objetivo de la publicacion es facilitar el despliegue directo en una unica GPU de 48 GB (Ada o Hopper, como L40S o H100) mediante vLLM, evitando los OOM que produce la cuantizacion en linea del modelo original de 32B en bfloat16 y conservando la cache KV en bfloat16 completo. El repositorio ocupa 33,3 GB y se distribuye en 7 shards de safetensors.

Es relevante porque demuestra un flujo de cuantizacion reproducible con llm-compressor para modelos densos de ~32B parametros bajo licencia Apache 2.0, con instrucciones de carga directas para vLLM y parametros de muestreo concretos incluidos en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (OLMo-2, modelo base allenai/OLMo-2-0325-32B); detalles de atencion no disponibles en la informacion proporcionada |
| Parametros totales | 32.234.279.936 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada; el ejemplo de vLLM usa `max_model_len=2048` |
| Tipos de cuantizacion | FP8 dinamico (`FP8_DYNAMIC`) en capas lineales, con `lm_head` excluido; cache KV en bfloat16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con formato `compressed-tensors` (7 shards, ~31 GiB) |

## Arquitectura y entrenamiento

La ficha corresponde a una cuantizacion del modelo base allenai/OLMo-2-0325-32B de AI2, un transformer denso de 32.234.279.938 parametros. No se dispone en la informacion proporcionada de detalles sobre la arquitectura interna (tipo de atencion, capas, dimension oculta), los datos de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO en el modelo original.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion: se aplico `QuantizationModifier(targets="Linear", scheme="FP8_DYNAMIC", ignore=["lm_head"])` con `llmcompressor==0.6.0`, lo que reduce los pesos a ~31 GiB y permite cargar el modelo en vLLM con `dtype="bfloat16"` y `enable_prefix_caching=True`. La model card indica que el proceso preserva la calidad de prosa del modelo base y recomienda valores de muestreo de `temperature=1.10` y `top_p=0.95`.

## Capacidades

- Generacion de texto en ingles (la model card muestra un ejemplo de continuacion de prosa: "In 1983, Sony introduced").
- Razonamiento y generacion de codigo: capacidades esperables del modelo base OLMo-2-0325-32B, aunque no se detallan en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada; la model card menciona su uso en el proyecto Agentic HALO.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles; el modelo es exclusivamente de texto segun la informacion disponible.

## Casos de uso

- Servicio de generacion de texto en produccion con vLLM: el modelo se carga directamente con `LLM(model="lumineiary/OLMo-2-0325-32B-FP8-Dynamic", dtype="bfloat16")` en una GPU de 48 GB, sin necesidad de cuantizacion en linea ni de repartir el modelo entre varias GPU.
- Inferencia en una unica GPU L40S o H100: la cuantizacion FP8 reduce los pesos a ~31 GiB, lo que permite servir el modelo en hardware de 48 GB con `gpu_memory_utilization=0.84` y cache KV en bfloat16.
- Evaluacion comparativa de calidad de cuantizacion: util para investigadores que quieran medir el impacto de `FP8_DYNAMIC` frente al modelo base allenai/OLMo-2-0325-32B en tareas de prosa y generacion abierta.
- Integracion en pipelines agente: la model card indica su uso en el proyecto Agentic HALO (https://github.com/ashcx/agentic-halo), por lo que encaja en flujos de agentes que requieran un modelo denso de 32B con licencia permisiva.
- Uso en entornos con restricciones de memoria: al excluir `lm_head` de la cuantizacion y mantener la cache KV en bfloat16, el modelo es adecuado para despliegues donde se prioriza fidelidad de salida sobre ahorro maximo de memoria.
- Prototipado e investigacion academica: la licencia Apache 2.0 permite uso comercial y modificaciones, lo que facilita su inclusion en proyectos de investigacion y productos derivados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~31 GiB para los pesos cuantizados en FP8; la model card indica que cabe en una GPU de 48 GB con `gpu_memory_utilization=0.84` y cache KV en bfloat16.
- GPU recomendadas: NVIDIA L40S y H100 (Ada/Hopper de 48 GB), segun la model card. No se mencionan otras GPU.
- GPU de consumo: no disponible en la informacion proporcionada; con ~31 GiB de pesos no cabe en GPU de consumo de 24 GB sin cuantizacion adicional.
- Opciones de despliegue: vLLM es la opcion documentada (`library_name: vllm`); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lumineiary/OLMo-2-0325-32B-FP8-Dynamic | 32.234.279.936 | FP8 dinamico (~31 GiB) | No disponible (ejemplo con 2048) | Apache 2.0 | Hugging Face, vLLM |
| allenai/OLMo-2-0325-32B | 32.234.279.936 | bfloat16 (sin cuantizar) | No disponible | Apache 2.0 | Hugging Face, vLLM |
| Otras alternativas de ~32B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo entrenado sobre datos web, es esperable que herede sesgos del corpus del modelo base, aunque no se documentan.
- Riesgo de alucinacion: no cuantificado; la cuantizacion FP8 puede introducir degradacion adicional respecto al modelo base, no medida en la model card.
- Limitaciones de contexto o idioma: los idiomas soportados no estan documentados; el ejemplo de la model card es en ingles. La longitud de contexto del modelo base no se especifica y el ejemplo usa `max_model_len=2048`.
- Restricciones de licencia: Apache 2.0, permite uso comercial y modificaciones con atribucion y aviso de licencia.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia publica de uso o validacion independiente; la cuantizacion se realizo con `llmcompressor==0.6.0`, version concreta que conviene replicar para reproducibilidad; la model card no incluye evaluaciones de calidad frente al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/lumineiary/OLMo-2-0325-32B-FP8-Dynamic
- Modelo base: https://huggingface.co/allenai/OLMo-2-0325-32B
- Proyecto Agentic HALO: https://github.com/ashcx/agentic-halo
