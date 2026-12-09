# Endlinc/LLaVA-SpaceSGG

## Resumen

LLaVA-SpaceSGG es un ajuste fino (fine-tuning) del modelo multimodal LLaVA-1.5-13B, desarrollado por el usuario Endlinc, orientado a la generacion de grafos de escena (scene graph generation, SGG) a partir de imagenes. El modelo parte de la arquitectura LLaVA (un encoder visual CLIP conectado a un LLM Llama de 13.000 millones de parametros) y se reentrena para la tarea de producir representaciones estructuradas de objetos y sus relaciones espaciales en una escena, en lugar de la respuesta conversacional generica del LLaVA original.

El modelo se publica como baseline asociado al articulo arXiv 2412.06322, que aborda la generacion de grafos de escena con modelos multimodales de gran escala. Su relevancia radica en que demuestra que un VLM generico de 13B puede adaptarse a una tarea de vision estructurada (deteccion de objetos, predicados de relacion y atributos) manteniendo el pipeline de LLaVA, lo que facilita su integracion en herramientas existentes.

El repositorio tiene un tamano de 26,7 GB en formato safetensors y un conteo de 13.350.839.296 parametros, coherente con el LLaVA-1.5-13B base. La licencia es Apache 2.0 y el unico idioma declarado es el ingles. El numero de descargas (41) y de likes (0) indica que es un modelo de investigacion de nicho, no un modelo de produccion ampliamente validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA (encoder visual CLIP + LLM Llama), variante llava_llama |
| Parametros totales | 13.350.839.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LLaVA-1.5-13B: un encoder visual tipo CLIP ViT que proyecta las caracteristicas de la imagen a un espacio de embeddings que se concatenan con los tokens de texto y se introducen en un LLM Llama de 13B. La variante declarada en los tags es `llava_llama`, y el modelo base es `liuhaotian/llava-v1.5-13b`, sobre el que se aplica un ajuste fino supervisado para la tarea de generacion de grafos de escena.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se especifican innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La informacion disponible se limita a la referencia del articulo (arXiv 2412.06322) y al repositorio de codigo en GitHub, donde presumiblemente se documenta el procedimiento de entrenamiento y los datos empleados.

## Capacidades

- Generacion de grafos de escena: produce representaciones estructuradas de objetos, atributos y relaciones espaciales a partir de imagenes.
- Respuesta a preguntas visuales (visual question answering): pipeline declarado `visual-question-answering`.
- Procesamiento de imagenes y texto conjuntamente mediante el encoder visual y el LLM.
- Capacidad de seguir instrucciones en formato conversacional heredada de LLaVA-1.5.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking, vision adicional o audio: no disponible.

## Casos de uso

- Generacion de grafos de escena para anotacion automatica: el modelo puede producir tripletas objeto-relacion-objeto sobre imagenes, util para preetiquetar datasets de vision por computador y reducir el coste de anotacion manual.
- Analisis de escenas en robotica: la representacion estructurada de relaciones espaciales entre objetos permite a un sistema robotico razonar sobre la disposicion del entorno a partir de una imagen.
- Indexado y busqueda visual estructurada: los grafos de escena generados pueden almacenarse en una base de datos y consultarse por relaciones (por ejemplo, "persona sentada sobre silla") en sistemas de recuperacion de imagenes.
- Investigacion en vision-lenguaje: sirve como baseline reproducible para comparar metodos de SGG sobre arquitecturas VLM de 13B, tal como indica su proposito en el articulo asociado.
- Moderacion y descripcion de contenido visual: la extraccion de relaciones entre objetos facilita la generacion de descripciones detalladas y auditables de una imagen.
- Asistencia a personas con discapacidad visual: la descripcion estructurada de objetos y sus relaciones espaciales puede alimentar interfaces de narracion de escenas.
- Analisis de imagenes en entornos industriales o de vigilancia: deteccion de relaciones entre objetos y personas en escenas controladas para tareas de monitorizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16): aproximadamente 27 GB solo para los pesos, mas el overhead del encoder visual y las activaciones; se recomienda un minimo de 32 GB.
- GPU recomendadas para fp16: A100 40 GB, H100 80 GB, A6000 48 GB.
- En cuantizacion de 8 bits: aproximadamente 14-16 GB de VRAM, viable en RTX 4090 (24 GB) y RTX 3090 (24 GB).
- En cuantizacion de 4 bits: aproximadamente 8-10 GB de VRAM, viable en RTX 4070 Ti (12 GB) o superiores.
- Cabe en GPU de consumo con cuantizacion (RTX 4090, RTX 3090, RTX 4080 en 4 bits).
- Opciones de despliegue: al ser un modelo LLaVA, es compatible con frameworks de inferencia para VLMs como vLLM (con soporte LLaVA), llama.cpp (si se generan pesos GGUF), Ollama (previa conversion) y Hugging Face Transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LLaVA-SpaceSGG | 13,35B | no disponible | Scene graph generation | Apache 2.0 | Hugging Face |
| LLaVA-1.5-13B (base) | 13B | no disponible | VQA general | Apache 2.0 | Hugging Face |
| LLaVA-1.5-7B | 7B | no disponible | VQA general | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y a la variante de 7B del mismo linaje, ya que no se dispone de datos de rendimiento especificos de LLaVA-SpaceSGG frente a otros modelos de SGG. No se dispone de informacion sobre benchmarks comparativos.

## Limitaciones y advertencias

- Modelo de investigacion con muy pocas descargas (41) y sin validacion comunitaria amplia; no se recomienda para produccion sin evaluacion propia.
- Solo declara soporte de ingles; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion inherente a los modelos de lenguaje: puede generar relaciones u objetos inexistentes en la imagen.
- No se documentan sesgos conocidos, pero al derivar de LLaVA-1.5-13B hereda los sesgos de sus datos de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base LLaVA-1.5-13B tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- No se especifican limitaciones de contexto ni de resolucion de imagen en la model card.
- La fecha de creacion del repositorio (2026-11-28) y la ausencia de documentacion detallada sugieren que se trata de un artefacto de investigacion sin mantenimiento garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/Endlinc/LLaVA-SpaceSGG
- Articulo: https://arxiv.org/abs/2412.06322v1
- Codigo: https://github.com/Endlinc/LLaVA-SpaceSGG
- Modelo base: https://huggingface.co/liuhaotian/llava-v1.5-13b
