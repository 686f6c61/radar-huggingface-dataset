# KiungYang/tmlr-reviewer-qwen3.5-4b-v6-checkpoints

## Resumen

tmlr-reviewer Qwen3.5-4B v6 es un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3.5-4B desarrollado por el usuario KiungYang, entrenado con GRPO (Group Relative Policy Optimization) sobre 1.000 articulos de TMLR (Transactions on Machine Learning Research) para generar revisiones de solidez ("soundness reviews") dentro de un bucle de agente que utiliza herramientas. El modelo resuelve una tarea muy concreta: evaluar la solidez metodologica de articulos cientificos y producir puntos criticos que coincidan con las referencias de revisores de TMLR, medido mediante Macro F1.

Este repositorio concreto no contiene un unico modelo, sino un conjunto de checkpoints intermedios del entrenamiento GRPO (cada carpeta `checkpoints/step-XXX/` incluye unicamente ficheros de inferencia: safetensors, config, generation config, tokenizer, chat template y processor config). El modelo final seleccionado es el step 160, publicado tambien junto al bucle de agente en el repositorio `KiungYang/tmlr-reviewer-qwen3.5-4b-v6`. El modelo tiene 4.000 millones de parametros (segun el nombre del modelo base) y procesa entradas de imagen y texto, lo que resulta relevante para revisar articulos que incluyen figuras.

La relevancia actual radica en que demuestra un caso de uso especializado de agentes con tool calling aplicado a revision cientifica automatizada, con una mejora medible sobre el modelo base (F1 +0,026 en test, con intervalo de confianza bootstrap del 95% de [+0,004, +0,049]).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-4B; detalles internos no disponibles) |
| Parametros totales | 4B (segun denominacion del modelo base; no se detalla en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con enlace a la licencia del modelo base) |
| Formato de pesos | safetensors (solo ficheros de inferencia: safetensors, config, generation config, tokenizer, chat template, processor config) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un modelo multimodal de tipo image-text-to-text con 4.000 millones de parametros. Sobre esa base se aplica un ajuste fino con GRPO (Group Relative Policy Optimization), un algoritmo de aprendizaje por refuerzo que optimiza recompensas grupales, en este caso orientadas a la coincidencia entre los puntos de solidez generados y los puntos de referencia de revisores de TMLR.

El entrenamiento se realizo sobre 1.000 articulos de TMLR y el modelo se ejecuta dentro de un bucle de agente con uso de herramientas (tool-using agent loop), lo que implica que el modelo interactua con herramientas externas para producir la revision. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si hubo etapas adicionales de RLHF o DPO. El repositorio publica checkpoints intermedios (pasos 10 a 199 en intervalos de 10, con subidas en orden 199, 160, 50, 100, 120, 140, 180 y el resto), todos ellos sin estados de optimizador, scheduler, RNG ni trainer, es decir, solo pesos de inferencia.

## Capacidades

- Generacion de texto orientada a revision cientifica: produce puntos de solidez ("soundness points") sobre articulos de TMLR.
- Procesamiento multimodal de entrada imagen-texto: puede recibir figuras o imagenes junto con texto, segun el pipeline `image-text-to-text` declarado.
- Soporte de tool calling / function calling dentro de un bucle de agente, segun la model card ("tool-using agent loop").
- Razonamiento multi-paso implicito en el bucle de agente que orquesta la revision.
- Capacidades multilingues: no disponibles (idiomas no declarados en la model card).
- Capacidades especiales: no se mencionan modos de razonamiento adicionales, vision avanzada, audio ni otras modalidades distintas de imagen-texto.

## Casos de uso

- Revision automatizada de articulos cientificos: el modelo puede ejecutarse dentro del bucle de agente del repositorio `KiungYang/tmlr-reviewer-qwen3.5-4b-v6` (carpeta `demo/`) apuntando a un checkpoint de este repositorio para generar puntos de solidez sobre un articulo de TMLR, comparables a los de revisores humanos.
- Asistencia a revisores humanos: generar borradores de puntos criticos sobre la solidez metodologica de un manuscrito antes de la revision formal, aprovechando la mejora de F1 sobre el modelo base (+0,026 en test).
- Analisis de articulos con figuras: gracias a su pipeline image-text-to-text, puede incorporar figuras y graficos del articulo al proceso de revision.
- Evaluacion comparativa de checkpoints: este repositorio permite seleccionar entre distintos pasos de entrenamiento (por ejemplo, step 160 con F1 test medio 0,336 frente a step 50 con F1 dev 0,275) para estudiar la dinamica del entrenamiento GRPO.
- Investigacion sobre agentes con herramientas: el modelo sirve como caso de estudio para analizar como el ajuste con GRPO afecta al comportamiento de un agente que usa herramientas en una tarea de evaluacion estructurada.
- Generacion de datasets de revision sintetica: los puntos de solidez generados pueden usarse como datos de partida para entrenar o evaluar otros sistemas de revision cientifica, siempre que se valide su calidad con un juez o revisor humano.

## Benchmarks y rendimiento

Macro F1 de los puntos de solidez generados frente a puntos de referencia de TMLR (juez emparejado; revision invalida = 0). Conjunto dev: 100 articulos; conjunto test: 99 articulos.

| Checkpoint | Dev F1 | Test F1 |
|---|---|---|
| Base (Qwen3.5-4B) | 0,300 | 0,306 / 0,314 (2 ejecuciones, media 0,310) |
| Step 50 | 0,275 | no evaluado |
| Step 140 | 0,342 | no evaluado |
| Step 159 (no publicado aqui; solo referencia) | 0,352 | 0,358 (re-puntuado: 0,356) |
| Step 160 (final) | 0,340 | 0,329 / 0,342 (2 ejecuciones, media 0,336) |
| Step 180 | 0,340 | no evaluado |
| Step 199 (ultimo paso) | 0,305 | no evaluado |

En test, la diferencia step 160 menos base sobre las medias de 2 ejecuciones es F1 +0,026 (IC bootstrap pareado del 95% [+0,004, +0,049]); step 160 gana en 60 articulos, empata en 1 y pierde en 38. Los pasos sin puntuacion no fueron evaluados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general para un modelo de 4B en safetensors (fp16/bf16), se requeririan aproximadamente 8-10 GB de VRAM solo para pesos, mas el coste de la ventana de contexto y del procesador multimodal; esta cifra es una estimacion orientativa no confirmada por el autor.
- GPU recomendadas: no disponible. Por tamano, cabria en GPUs consumer de gama alta (por ejemplo, RTX 4090 de 24 GB) y en GPUs de datacenter (A100, H100) para mayor throughput; no hay datos del autor que lo confirmen.
- Cabe en consumer GPU: probablemente si en GPUs con 8-12 GB o mas segun cuantizacion, pero no se publican cuantizaciones ni requisitos oficiales.
- Opciones de despliegue: transformers (libreria declarada); el repositorio incluye processor config y chat template, compatibles con endpoints. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tmlr-reviewer Qwen3.5-4B v6 step 160 | 4B | no disponible | Macro F1 test 0,336 (media de 2 ejecuciones) | Apache 2.0 | Hugging Face (este repo y repo del agente) |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | Macro F1 test 0,310 (media de 2 ejecuciones) | Apache 2.0 | Hugging Face |
| tmlr-reviewer Qwen3.5-4B v6 step 159 (referencia) | 4B | no disponible | Macro F1 test 0,358 (re-puntuado 0,356) | Apache 2.0 | No publicado en este repo |

No se dispone de datos de otros modelos comparables de revision cientifica en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos generativos; la evaluacion descarta revisiones invalidas con puntuacion 0, lo que sugiere que el modelo puede producir salidas no validas en algunos casos.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan declarados; el entrenamiento se realizo sobre articulos de TMLR (en ingles), por lo que el rendimiento fuera de ese dominio o idioma no esta garantizado.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, con enlace a la licencia del modelo base Qwen/Qwen3.5-4B; conviene revisar los terminos del modelo base.
- Caveats para produccion: el modelo esta especializado en una unica tarea (revision de solidez de articulos TMLR) y debe ejecutarse dentro del bucle de agente del repositorio `KiungYang/tmlr-reviewer-qwen3.5-4b-v6`; no es un modelo de proposito general. Los checkpoints publicados son solo de inferencia (sin estados de entrenamiento), por lo que no permiten reanudar el entrenamiento. El repositorio ocupa 181,6 GB por la acumulacion de checkpoints, lo que puede dificultar su descarga y despliegue. No se han publicado requisitos de hardware ni cuantizaciones.

## Enlaces

- Repositorio de checkpoints (este modelo): https://huggingface.co/KiungYang/tmlr-reviewer-qwen3.5-4b-v6-checkpoints
- Repositorio del modelo final y bucle de agente: https://huggingface.co/KiungYang/tmlr-reviewer-qwen3.5-4b-v6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
