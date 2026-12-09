# aydinozturk/semerp-qwen4-fp8

## Resumen

semerp-qwen4-fp8 es un modelo derivado de Qwen4, concretamente de la variante Qwen4-35B-A3B, convertido al formato GGUF por el usuario aydinozturk mediante la herramienta Unsloth. El nombre del repositorio sugiere un modelo de arquitectura MoE (Mixture of Experts) con 35.000 millones de parametros totales y 3.000 millones de parametros activos por token, aunque los pesos publicados en safetensors suman 56.376.690.560 parametros, cifra que no coincide con la nomenclatura del archivo. Esta discrepancia no esta explicada en la informacion disponible.

El modelo se distribuye exclusivamente en formato GGUF cuantizado a Q8_0, dividido en dos fragmentos, y esta pensado para su uso con llama.cpp y llama-cli. El pipeline, los idiomas soportados y la licencia no estan declarados en la informacion proporcionada, lo que limita la evaluacion de su idoneidad para produccion. El repositorio no registra descargas ni interacciones, lo que indica que se trata de una publicacion reciente y sin validacion por parte de la comunidad.

La relevancia de esta ficha es acotada: se trata de una conversion de un modelo base de la familia Qwen en formato GGUF, util para despliegue local en CPU o GPU con llama.cpp, pero sin documentacion tecnica propia, sin benchmarks publicados y sin claridad sobre la licencia heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (segun nomenclatura A3B del archivo); detalles no disponibles |
| Parametros totales | 56.376.690.560 (safetensors); el nombre del archivo indica 35B-A3B |
| Parametros activos | 3B (segun nomenclatura A3B del nombre de archivo, no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unico publicado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (dos fragmentos Q8_0); repo de 60 GB |

## Arquitectura y entrenamiento

La informacion disponible solo permite afirmar que se trata de una conversion a GGUF de un modelo denominado Qwen4-35B-A3B-FP8, realizada con Unsloth. La nomenclatura "A3B" es habitual en modelos MoE para indicar parametros activos, y el sufijo "FP8" sugiere que el modelo original estaba cuantizado a 8 bits en punto flotante antes de la conversion a GGUF Q8_0. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO o decodificacion especulativa.

La discrepancia entre los 56.376 millones de parametros en safetensors y los 35B que sugiere el nombre del archivo no queda resuelta en la model card. Podria deberse a un error de nomenclatura, a la inclusion de capas adicionales o a un modelo base distinto del indicado. Esta ambiguedad debe tratarse como un riesgo tecnico hasta que el autor publique aclaraciones.

## Capacidades

- Generacion de texto conversacional, segun el tag "conversational" del repositorio.
- Compatibilidad con llama.cpp mediante llama-cli y con la opcion --jinja para plantillas de chat.
- Soporte de modelos multimodales mediante llama-mtmd-cli, segun la model card, aunque no se especifica que modalidades cubre este modelo concreto.
- Compatibilidad declarada con endpoints (tag "endpoints_compatible").
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, matematicas o codigo.

## Casos de uso

- Despliegue local en estaciones de trabajo: al estar en formato GGUF Q8_0, puede ejecutarse con llama.cpp en equipos con suficiente RAM o VRAM, sin necesidad de infraestructura cloud.
- Prototipado de asistentes conversacionales: el tag "conversational" y el soporte de plantillas Jinja permiten montar un chatbot basico de forma rapida con llama-cli.
- Evaluacion comparativa de cuantizaciones: al ser una conversion Q8_0, sirve como referencia de alta fidelidad frente a cuantizaciones menores (Q4_K_M, Q5_K_M) del mismo modelo base.
- Integracion en pipelines de inferencia con llama.cpp: la compatibilidad con endpoints permite exponer el modelo como servicio HTTP en entornos controlados.
- Experimentacion con modelos MoE en hardware de gama alta: si se confirma la arquitectura A3B, el coste por token seria bajo en comparacion con modelos densos del mismo tamano total.
- Pruebas de multimodalidad con llama-mtmd-cli: la model card menciona esta herramienta, por lo que el modelo podria emplearse en tareas que combinen texto e imagen, aunque no se detalla el alcance.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repo ocupa 60 GB en Q8_0; se necesita al menos esa cantidad de memoria unificada o combinada para cargar los dos fragmentos.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para carga completa en VRAM.
- Consumer GPU: no cabe en GPUs de 24 GB (RTX 4090) en Q8_0; seria necesario offloading a RAM del sistema o una cuantizacion menor no publicada.
- Opciones de despliegue: llama.cpp (llama-cli, llama-mtmd-cli, llama-server), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| semerp-qwen4-fp8 | 56,4B (safetensors) / 35B-A3B (nombre) | no disponible | no disponible | GGUF Q8_0 | Hugging Face |
| Qwen2.5-32B (referencia de la familia) | 32B denso | 128K | Apache 2.0 (segun version) | safetensors, GGUF | Hugging Face |
| Mixtral 8x7B | 46,7B totales / 12,9B activos | 32K | Apache 2.0 | safetensors, GGUF | Hugging Face |

La comparativa es orientativa: no se dispone de datos verificados sobre el modelo base Qwen4 ni sobre sus condiciones de licencia, por lo que la fila correspondiente a semerp-qwen4-fp8 queda incompleta.

## Limitaciones y advertencias

- Licencia no declarada: no puede confirmarse el uso comercial sin consultar la licencia del modelo Qwen4 original.
- Discrepancia de parametros entre el nombre del archivo (35B-A3B) y los safetensors (56,4B), sin explicacion del autor.
- Ausencia total de benchmarks, evaluaciones o documentacion tecnica propia.
- Repositorio sin descargas ni likes: no hay evidencia de validacion por la comunidad.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la falta de evaluacion publicada.
- Idiomas soportados no declarados; no puede garantizarse un rendimiento adecuado en castellano.
- Contexto maximo desconocido, lo que impide planificar casos de uso con documentos largos.
- El tag "gguf" junto con "fp8" en el nombre puede generar confusion sobre el formato real de los pesos; la model card confirma que la distribucion es GGUF Q8_0.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aydinozturk/semerp-qwen4-fp8
- Unsloth (herramienta de conversion): https://github.com/unslothai/unsloth
- llama.cpp: https://github.com/ggml-org/llama.cpp
