# hanzoai/zen-designer-235b-a22b-instruct

## Resumen

Zen Designer 235B-A22B Instruct es un modelo de lenguaje y vision (vision-language) especializado en generacion de diseno, sintesis de interfaces y critica visual, desarrollado por Hanzo AI, Inc. junto con Zoo Labs Foundation dentro de la suite Zen LM. Esta ficha corresponde a la edicion Hanzo (hanzoai/zen-designer-235b-a22b-instruct), un finetune derivado del checkpoint canonico zenlm/zen-designer-235b-a22b-instruct y distribuido para Hanzo Cloud, api.hanzo.ai y hanzo-engine.

El modelo emplea una arquitectura Mixture-of-Experts (MoE) con 235.670.022.896 parametros totales y, segun la nomenclatura A22B, aproximadamente 22.000 millones de parametros activos por token, lo que reduce el coste computacional frente a un modelo denso del mismo tamano. Su tarea principal es visual-question-answering con enfasis en diseno: interpretacion de capturas, maquetas y layouts, generacion de especificaciones de interfaz, critica visual y OCR.

Es relevante porque combina modalidad multimodal (texto e imagen) con un checkpoint instruct orientado a generacion directa, sin el modo de razonamiento multi-paso que ofrece la variante Thinking del mismo modelo. Se publica bajo licencia Apache-2.0, con idiomas soportados en y zh. No hay datos publicados de benchmarks ni de longitud de contexto en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal; detalles internos no disponibles |
| Parametros totales | 235.670.022.896 |
| Parametros activos | No disponible (la nomenclatura A22B sugiere ~22B activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en este repositorio (existe un repo GGUF separado: zenlm/zen-designer-gguf) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamano del repo: 471,3 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE multimodal con backbone de vision-language para la tarea visual-question-answering. El tag multimodal y la pipeline visual-question-answering confirman que procesa pares imagen-texto y devuelve respuestas textuales. El numero total de parametros (235,67 mil millones) y la nomenclatura A22B indican una arquitectura dispersa con un subconjunto de expertos activados en cada paso, aunque la informacion disponible no detalla el numero de expertos, la dimension oculta ni el numero de capas.

Esta edicion es un finetune (base_model_relation: finetune) sobre el checkpoint canonico de Zen LM orientado a instrucciones para generacion de diseno directa. La model card no proporciona el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Existe una variante Thinking con plantilla de razonamiento dedicada, y una version GGUF cuantizada para ejecucion local, pero no se publican detalles adicionales del proceso de entrenamiento en la informacion disponible.

## Capacidades

- Generacion de diseno e interfaces: sintesis de UI y layouts a partir de instrucciones.
- Critica visual: analisis y evaluacion de maquetas, capturas y disenos existentes.
- OCR: extraccion de texto presente en imagenes.
- Visual question answering: respuestas a preguntas sobre imagenes en ingles y chino.
- Seguimiento de instrucciones (checkpoint instruct) con salida directa, sin razonamiento multi-paso.
- Soporte multilingue limitado a ingles y chino.
- No se documenta soporte de tool calling, function calling, agentes, ni modos de thinking en esta variante.

## Casos de uso

- Revision de disenos de aplicacion: el modelo analiza capturas y maquetas y ofrece critica visual concreta sobre jerarquia, espaciado y legibilidad, adecuado por su especializacion en diseno y su modalidad imagen-texto.
- Generacion de especificaciones de interfaz: convierte una descripcion o una imagen de referencia en especificaciones textuales de layout y componentes para implementar en front-end.
- Extraccion de texto en disenos y documentos visuales: OCR integrado en pipelines de digitalizacion de capturas, wireframes o documentos escaneados en ingles o chino.
- Asistente de diseno en productos SaaS: integrado en un editor para responder consultas sobre imagenes subidas por el usuario, dado el soporte visual-question-answering.
- Evaluacion automatica de calidad visual en QA: comparacion y descripcion de capturas de pantalla dentro de pipelines de pruebas para detectar regresiones de UI.
- Documentacion tecnica multimodal: generacion de descripciones y anotaciones de imagenes para guias o tutoriales en mercados angloparlantes y sinofonos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Pesos completos en safetensors: 471,3 GB en disco, lo que implica inferencia en fp16/bf16 sobre multiples GPUs de gran memoria.
- VRAM estimada: no disponible de forma explicita; con 235,67B de parametros totales, la carga en precision completa excede con holgura las GPUs de consumo y requiere nodos multi-GPU (por ejemplo, varios H100 o A100 de 80 GB).
- GPU recomendadas: H100 o A100 de 80 GB en configuraciones multi-GPU para el checkpoint completo; no cabe en RTX 4090 con estos pesos.
- Opciones de despliegue: transformers (libreria indicada en el repo); existe un repositorio GGUF para runtimes locales como llama.cpp u Ollama, aunque no se detalla la cuantizacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Rendimiento |
|---|---|---|---|---|---|
| Zen Designer 235B-A22B Instruct (esta edicion) | 235,67B totales (A22B) | No disponible | Imagen-texto (diseno, OCR) | Apache-2.0 | No disponible |
| Zen Designer 235B-A22B Thinking | No disponible | No disponible | Imagen-texto con razonamiento | Apache-2.0 | No disponible |
| Zen Designer 235B-A22B GGUF | No disponible | No disponible | Cuantizado para local | Apache-2.0 | No disponible |

No se dispone de datos de modelos comparables externos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un modelo especializado en diseno y con idiomas limitados a en y zh, puede tener un sesgo de dominio visual hacia esos contextos.
- Riesgo de alucinacion: propio de modelos generativos; en OCR y extraccion de texto conviene validar la salida.
- Limitaciones de idioma: solo ingles y chino; no hay soporte declarado de otros idiomas, incluido el castellano.
- Promocion y traccion: el repositorio figura con 0 descargas y 0 likes en el momento de la ficha, por lo que no hay evidencia publica de adopcion ni validacion comunitaria.
- Longitud de contexto no especificada: limita la planificacion de uso en tareas con documentos o imagenes multiples prolongados.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificaciones; revisar LICENSE y NOTICE del repositorio y, si procede, las condiciones de la distribucion Hanzo Cloud.
- Para produccion, contar con interaccion con herramientas o agentes: esta variante no documenta tool calling ni razonamiento multi-paso; valorar la variante Thinking.

## Enlaces

- Repositorio Hugging Face (edicion Hanzo): https://huggingface.co/hanzoai/zen-designer-235b-a22b-instruct
- Repositorio canonico: https://huggingface.co/zenlm/zen-designer-235b-a22b-instruct
- Variante Thinking: https://huggingface.co/zenlm/zen-designer-235b-a22b-thinking
- Version GGUF: https://huggingface.co/zenlm/zen-designer-gguf
- Coleccion Zen Designer: https://huggingface.co/collections/zenlm/zen-designer-interfaces-and-visual-design
- Zen LM: https://zenlm.io
- Documentacion: https://docs.zenlm.io
- Blog: https://blog.zenlm.io
- Papers: https://papers.zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
