# flintglass/PrismJMESPath-4B-GGUF

## Resumen

PrismJMESPath-4B-GGUF es la distribucion en formato GGUF de PrismJMESPath-4B, un modelo de lenguaje de 4.000 millones de parametros desarrollado por flintglass y especializado en la generacion de expresiones JMESPath, el lenguaje de consulta JSON utilizado por la AWS CLI y otros servicios de Amazon Web Services. El modelo parte de una base de 4B parametros ajustada mediante fine-tuning sobre el corpus flintglass/PrismJMESPath-Hard-Corpus, y esta pensado para tareas de automatizacion DevOps donde se requiere construir filtros y proyecciones JMESPath correctos a partir de descripciones en lenguaje natural.

La relevancia de esta ficha radica en que se trata de un modelo de nicho, muy pequeno (4B), con licencia Apache-2.0 y cuantizaciones listas para llama.cpp y Ollama, lo que permite ejecutarlo en hardware de consumo. Segun la model card, alcanza un 81,00 % de All-3-Payload Pass@1 en el corpus Hard-Corpus, lo que representa una mejora de +80,60 puntos porcentuales frente al modelo base, con un 93,60 % de expresiones JMESPath validas. No se dispone de informacion sobre arquitectura interna, longitud de contexto ni datos de entrenamiento mas alla de lo indicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de 4B parametros; no se especifica si es transformer denso o MoE) |
| Parametros totales | 4B (segun el nombre del modelo; no se detalla el desglose) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base original en formato no especificado |

## Arquitectura y entrenamiento

No se ha publicado informacion detallada sobre la arquitectura interna del modelo en la documentacion disponible. Se sabe que PrismJMESPath-4B-GGUF es una conversion a GGUF del modelo flintglass/PrismJMESPath-4B, que a su vez es un fine-tuning de un modelo base de 4B parametros (no se identifica cual). El ajuste se realizo sobre el dataset flintglass/PrismJMESPath-Hard-Corpus, orientado a generar expresiones JMESPath correctas a partir de descripciones de tareas.

La model card reporta que el fine-tuning eleva el All-3-Payload Pass@1 del 0,40 % (base) al 81,00 %, con un 93,60 % de expresiones JMESPath validas. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o decodificacion especulativa. La innovacion principal es la especializacion vertical en un lenguaje de consulta concreto (JMESPath) dentro del ecosistema AWS.

## Capacidades

- Generacion de expresiones JMESPath a partir de descripciones en lenguaje natural.
- Validacion implicita de sintaxis JMESPath (93,60 % de expresiones validas segun la model card).
- Generacion de texto en ingles orientada a tareas DevOps y AWS CLI.
- Soporte de tool calling / function calling: no disponible (no se menciona).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se menciona).
- Capacidades multilingues: limitadas al ingles segun la etiqueta `language: en`.
- Capacidades especiales: especializacion en JMESPath y AWS CLI; no se mencionan modos de pensamiento, vision ni audio.

## Casos de uso

- Generacion de filtros JMESPath para AWS CLI: el modelo traduce descripciones como "obtener el ID de todas las instancias en ejecucion" a una expresion JMESPath valida, reduciendo el tiempo de escritura manual de consultas en scripts de automatizacion.
- Automatizacion de pipelines DevOps: integrado en scripts de CI/CD que consultan salidas JSON de AWS CLI (`aws ec2 describe-instances`, `aws s3api list-buckets`, etc.) y necesitan proyectar o filtrar campos de forma dinamica.
- Asistentes de linea de comandos: embebido en herramientas CLI o plugins de shell que sugieren expresiones JMESPath al usuario a partir de lenguaje natural, aprovechando su tamano reducido (2,55 GB en Q4_K_M) para ejecucion local.
- Generacion de consultas en herramientas de infraestructura como codigo: util para producir queries JMESPath dentro de plantillas de Terraform, Ansible o scripts de aprovisionamiento que procesan respuestas JSON de AWS.
- Educacion y documentacion tecnica: el modelo puede generar ejemplos de expresiones JMESPath para documentacion interna o tutoriales, con la ventaja de estar especializado en el dominio y no requerir prompts extensos.
- Procesamiento de respuestas JSON en agentes locales: al ser un modelo de 4B cuantizado, puede desplegarse en estaciones de trabajo de desarrolladores para transformar salidas JSON de APIs en tiempo real sin depender de servicios en la nube.

## Benchmarks y rendimiento

| Benchmark | PrismJMESPath-4B (fine-tuned) | Modelo base | Diferencia |
|---|---|---|---|
| All-3-Payload Pass@1 (Hard-Corpus) | 81,00 % | 0,40 % | +80,60 pts |
| Valid JMESPath | 93,60 % | no disponible | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q4_K_M (2,55 GB): aproximadamente 3-4 GB de VRAM con contexto moderado.
  - Q5_K_M (2,88 GB): aproximadamente 3,5-4,5 GB de VRAM.
  - Q8_0 (4,17 GB): aproximadamente 5-6 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090); tambien cabe en GPUs de datacenter (A100, H100) aunque el modelo es demasiado pequeno para aprovecharlas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 6 GB o mas de VRAM; tambien puede ejecutarse en CPU via llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/flintglass/PrismJMESPath-4B-GGUF:Q4_K_M`), y cualquier runtime compatible con GGUF. No se menciona soporte para vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismJMESPath-4B-GGUF | 4B | no disponible | JMESPath / AWS CLI | Apache-2.0 | GGUF en HF |
| Modelos generalistas de 3-4B (p. ej. Llama 3.2 3B, Qwen2.5 3B) | 3-4B | 8K-128K (segun modelo) | Generales | Licencias variables (Llama Community, Apache-2.0, etc.) | Multiples formatos |
| Modelos especializados en codigo de 7B+ | 7B+ | variable | Codigo general | variable | Multiples formatos |

No se dispone de datos comparativos publicados especificos frente a alternativas en la tarea JMESPath. La ventaja diferencial de PrismJMESPath-4B-GGUF es su especializacion vertical en JMESPath y su licencia Apache-2.0 permisiva, junto con su tamano reducido para despliegue local.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo esta entrenado exclusivamente en ingles y en un dominio muy concreto (JMESPath/AWS), por lo que su comportamiento fuera de ese dominio no esta caracterizado.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar expresiones JMESPath sintacticamente validas pero semanticamente incorrectas; la model card reporta un 93,60 % de expresiones validas, lo que implica que aproximadamente un 6,4 % pueden ser invalidas.
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no esta documentada, lo que dificulta planificar tareas con entradas largas.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial, con atribucion y aviso de cambios.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad; conviene evaluar su rendimiento en el dominio propio antes de desplegarlo. No se proporcionan detalles sobre el modelo base ni sobre el proceso de entrenamiento, lo que limita la auditabilidad.
- No se menciona soporte de tool calling, agentes ni razonamiento multi-paso, por lo que no debe asumirse su uso en flujos agenticos complejos sin validacion previa.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/PrismJMESPath-4B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismJMESPath-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismJMESPath-Hard-Corpus
