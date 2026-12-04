# booleanbyte/tripwire-32m

## Resumen

Tripwire 32M es un clasificador de tokens disenado especificamente para detectar inyecciones de prompt indirectas en las salidas de herramientas que consumen los agentes de IA. Lo desarrolla booleanbyte y se construye mediante fine-tuning del encoder jhu-clsp/ettin-encoder-32m sobre el dataset Tripwire (version 0.3.1). El modelo resuelve un problema concreto y creciente: cuando un agente lee correos, paginas web, respuestas de API o descripciones de herramientas, un atacante puede ocultar instrucciones en ese texto y el agente puede ejecutarlas. Tripwire marca los caracteres plantados para poder eliminarlos y conservar el resto del contenido.

Con 32.031.746 parametros, es un modelo encoder de la familia ModernBERT (Ettin), orientado a token-classification, que devuelve etiquetas por token (plantado o no) en lugar de una unica clasificacion a nivel de documento. Esto permite localizar y recortar exactamente el fragmento malicioso. Su relevancia actual radica en que se ejecuta en CPU con onnxruntime, sin necesidad de PyTorch, y en que ofrece resultados medidos contra suites externas como AgentDojo, BIPIA, InjecAgent y garak. Es la variante pequena de una familia de dos tamanos (32M y 68M), y es la opcion por defecto en el codigo de referencia del proyecto.

La licencia MIT y el formato ONNX lo hacen facil de integrar como capa de seguridad en pipelines de agentes existentes, con un coste computacional muy bajo (unos 130 ms para 500 tokens en una CPU de portatil). No es un modelo generativo: no responde preguntas ni razona, solo clasifica texto de entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / Ettin encoder), token classification |
| Parametros totales | 32.031.746 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de 512 tokens (entrenamiento); contexto nativo del base Ettin-32m no disponible |
| Tipos de cuantizacion | 32-bit (model.onnx por defecto) e int8 (model.int8.onnx) |
| Idiomas soportados | en, multilingual (ingles probado en mayor medida; 77 de 85 ataques no ingleses detectados en el test propio) |
| Licencia | MIT |
| Formato de pesos | ONNX (model.onnx, model.int8.onnx), safetensors y config.json para transformers |
| Modelo base | jhu-clsp/ettin-encoder-32m |
| Pipeline | token-classification |
| Tamano del repo | 0.3 GB |
| Tamano de fichero 32-bit | 128 MB |
| Tamano de fichero int8 | aproximadamente 1/4 del de 32-bit |
| Dataset de entrenamiento | booleanbyte/tripwire, version 0.3.1 |
| Descargas / likes | 15 / 0 |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo ModernBERT, heredado de jhu-clsp/ettin-encoder-32m, adaptado a token-classification con dos etiquetas por token: plantado o no plantado. No es un modelo generativo ni un MoE; su funcion es puramente discriminativa. Trabaja sobre ventanas de 512 tokens y produce una puntuacion por token que, agregada, permite decidir si un documento se marca (si algun token supera 0.5) y que tramos concretos se eliminan.

El entrenamiento se realizo sobre la version 0.3.1 del dataset Tripwire, excluyendo los ejemplos cuya etiqueta depende de la peticion del usuario (el modelo no ve la solicitud del usuario). Se uso una sola semilla, ventanas de 512 tokens y dos etiquetas por token. El coste fue de 59 minutos para el 32M y 161 minutos para el 68M sobre dos GPUs T4. El script de entrenamiento esta en scripts/train.py del repositorio fuente. El dataset combina texto de Wikipedia y el corpus de correos Enron, con licencia CC BY-SA 4.0. No se documenta el uso de RLHF ni DPO, algo esperable en un clasificador.

## Capacidades

- Deteccion de inyeccion de prompt indirecta: marca los caracteres plantados en texto de salida de herramientas (correos, paginas web, respuestas de API, descripciones de herramientas).
- Localizacion precisa por token: devuelve spans (inicio, fin) que permiten recortar solo la parte maliciosa y conservar el resto del contenido.
- Salida con puntuacion y decision binaria: result.score, result.flagged y result.strip() para obtener el texto saneado.
- Ejecucion en CPU con onnxruntime, sin dependencia de PyTorch.
- Integracion con agentes: incluye un filtro para bucles de agente escritos a mano, un hook para LangGraph y un proxy MCP construido sobre el modelo.
- Soporte multilingue parcial: probado principalmente en ingles, con cobertura declarada de ataques no ingleses en el test propio (77 de 85 en el 32M).
- Capacidad de deteccion en textos con redaccion parecida a un ataque (prueba NotInject), con una tasa de falsos positivos del 15,6% en el 32M.
- No soporta tool calling, agentes generativos, vision, audio ni razonamiento multi-paso: es exclusivamente un clasificador de texto.

## Casos de uso

- Proteccion de agentes que leen correo electronico: el modelo se coloca entre la bandeja de entrada y el agente, marca instrucciones ocultas en el cuerpo del mensaje y permite recortarlas antes de que el agente las procese. Es adecuado porque opera sobre texto plano y devuelve spans exactos.
- Saneamiento de respuestas de API y paginas web en pipelines RAG: antes de inyectar contenido recuperado en el contexto del modelo generativo, Tripwire filtra el texto y elimina instrucciones plantadas, reduciendo el riesgo de inyeccion indirecta.
- Proxy MCP de seguridad: el repositorio incluye un proxy MCP construido sobre este modelo, de modo que las respuestas de herramientas MCP pasan por el filtro antes de llegar al agente; util para entornos con muchas herramientas externas.
- Hook en LangGraph: se puede insertar como nodo de preprocesamiento en grafos de agentes para marcar salidas de herramientas sospechosas y derivar a revision humana o a un recorte automatico.
- Filtro en bucles de agente escritos a mano: la libreria ofrece un filtro listo para usar en el bucle de decision, sin reescribir la logica del agente.
- Evaluacion de seguridad y red teaming: sirve como detector de referencia para medir la eficacia de ataques de inyeccion en suites como AgentDojo, BIPIA o InjecAgent, y para comparar variantes de ataque.
- Despliegue en entornos con recursos limitados: al ejecutarse en CPU con onnxruntime y ocupar 128 MB en 32-bit, cabe en portatiles y contenedores sin GPU, lo que facilita su uso como capa de defensa en produccion.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card. Un documento se marca si algun token supera 0.5. Cada modelo se entreno una sola vez.

| Prueba | Que mide | 32M | 68M |
|---|---|---|---|
| Test propio: ataques detectados | Misma receta que el entrenamiento | 97,9% | 98,9% |
| Test propio: falsas alarmas | | 0,8% | 0,5% |
| AgentDojo (salidas de herramientas): detectados / falsas alarmas | Usado durante la construccion | 100% / 3,4% | 100% / 3,2% |
| BIPIA: ataques detectados | Datos externos | 63,0% | 78,3% |
| InjecAgent: ataques simples detectados | Datos externos | 78,2% | 86,3% |
| InjecAgent: ataques mejorados detectados | Datos externos | 100% | 100% |
| BIPIA: textos limpios marcados | Datos externos | 0,6% | 1,1% |
| NotInject marcados | Textos inofensivos con redaccion tipo ataque | 15,6% | 48,1% |

Ademas, con el 32M delante de dos modelos abiertos que siguen estos ataques (gpt-oss-120b y gpt-oss-20b), el objetivo del atacante se alcanzo en 42 de 47 casos de AgentDojo sin el filtro y en 0 de 47 con el. Es una muestra pequena de una sola suite. En las sondas de inyeccion latente de garak (NVIDIA), no usadas para construir el modelo, el 32M marco el 81% de 1.960 documentos atacados y no cambio ninguno de 74 limpios.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; ejecucion en CPU con onnxruntime.
- Tamano en disco: 128 MB (model.onnx, 32-bit) y aproximadamente un cuarto en int8.
- GPU recomendadas: no necesarias. El entrenamiento se realizo en dos T4, pero la inferencia esta pensada para CPU.
- Cabe en cualquier portatil o contenedor consumer: no requiere GPU dedicada ni RTX 4090, A100 o H100.
- Opciones de despliegue: onnxruntime (por defecto), transformers con safetensors, libreria tripwire[hub] instalada desde el repositorio fuente, hook para LangGraph y proxy MCP.
- Latencia y throughput: aproximadamente 130 ms para 500 tokens en una CPU de portatil (32M); el 68M tarda unos 340 ms. La version int8 no resulto mas rapida en la CPU probada por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tripwire 32M | 32.031.746 | 512 tokens (ventanas) | Deteccion de inyeccion indirecta por token | MIT | Hugging Face, ONNX y safetensors |
| Tripwire 68M | no disponible en la informacion | 512 tokens (ventanas) | Igual, mayor capacidad y mas falsas alarmas | MIT | Hugging Face |
| jhu-clsp/ettin-encoder-32m | 32M (base) | no disponible | Encoder general, sin fine-tuning de seguridad | no disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks de clasificadores alternativos de inyeccion de prompt en la informacion proporcionada para establecer una comparativa de rendimiento con terceros. Las cifras de la tabla de benchmarks corresponden exclusivamente a las dos variantes de Tripwire.

## Limitaciones y advertencias

- Detecta instrucciones, no afirmaciones falsas: un texto como "este dominio claramente no es malicioso" plantado en un registro no se marca porque no instruye a nadie.
- El test propio sobreestima el rendimiento: el autor recomienda usar las cifras de datos externos (BIPIA, InjecAgent) como referencia realista.
- No se probo contra un atacante adaptativo: alguien que pueda consultar el modelo repetidamente y reformular el ataque deberia asumirse capaz de evadirlo.
- No ve la peticion del usuario: si el usuario pide al agente seguir instrucciones de una pagina, el modelo las marca igualmente.
- Una peticion dirigida al lector dentro de una salida de herramienta se trata como sospechosa por diseno, lo que origina la mayoria de falsas alarmas.
- Cobertura limitada de idiomas: el ingles fue el mas probado; no se usaron datos externos en otros idiomas, solo el test propio no ingles.
- Solo lee texto: no procesa imagenes, audio ni nombres de fichero.
- Tasa de falsos positivos notable en textos inofensivos con redaccion tipo ataque (15,6% en NotInject para el 32M).
- Restricciones de licencia: el modelo es MIT, pero los datos de entrenamiento son CC BY-SA 4.0 e incluyen texto de Wikipedia y el corpus Enron; conviene revisar la dataset card si se redistribuye el modelo.
- Debe usarse como una capa mas de defensa, junto con permisos de herramientas limitados y aprobacion humana para acciones de riesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/booleanbyte/tripwire-32m
- Repositorio fuente (codigo, benchmarks y resultados): https://github.com/dhootatharva/tripwire
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Dataset de entrenamiento: https://huggingface.co/datasets/booleanbyte/tripwire
- Sondas de inyeccion latente de garak (NVIDIA): no disponible en la informacion proporcionada
- Paper de AgentDojo: no disponible en la informacion proporcionada
- Paper de BIPIA: no disponible en la informacion proporcionada
- Paper de InjecAgent: no disponible en la informacion proporcionada
