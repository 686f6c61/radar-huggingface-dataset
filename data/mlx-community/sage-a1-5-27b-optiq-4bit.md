# mlx-community/Sage-A1.5-27B-OptiQ-4bit

## Resumen

Sage-A1.5-27B-OptiQ-4bit es una cuantizacion mixta de precision del modelo InternScience/Sage-A1.5-27B, publicada por la organizacion mlx-community en formato MLX para ejecucion local sobre Apple Silicon. El modelo de origen es un modelo multimodal (texto e imagen) derivado de Qwen3.8-27B, orientado a tareas cientificas que requieren varios pasos de investigacion, analisis y verificacion, con soporte de agentes y uso de herramientas.

La cuantizacion emplea el metodo OptiQ, que asigna anchos de bits por capa en funcion de su sensibilidad: 237 capas a 4 bits y 261 capas a 8 bits, con un total de 20,7 GB en disco. El paquete conserva tanto la cabeza de especulacion MTP (multi-token prediction, en `optiq/mtp.safetensors`) como el vision tower en bf16 (`optiq_vision.safetensors`), por lo que mantiene las capacidades de vision del modelo original.

Su relevancia radica en que permite ejecutar un modelo de 27.000 millones de parametros con capacidad multimodal y de agentes en equipos Apple Silicon sin depender de la nube ni de PyTorch, a traves de la libreria mlx-optiq, que ofrece carga directa con mlx-lm y un servidor compatible con las API de OpenAI y Anthropic. El repositorio fue creado el 29 de diciembre de 2026 y, en el momento de la consulta, no registraba descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de la familia Qwen3.5/Qwen3.8 (etiqueta `qwen3_5`), con cabeza MTP de especulacion y vision tower |
| Parametros totales | 27B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | OptiQ mixta: 237 capas a 4 bits y 261 capas a 8 bits; vision tower en bf16; KV cache de precision mixta (`kv_config.json`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repo de 20,7 GB en disco) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer densa de 27.000 millones de parametros de la familia Qwen3.8, segun las etiquetas del repositorio (`qwen3_5`, `qwen3.8`) y el modelo base declarado (Qwen/Qwen3.8-27B). Incorpora dos componentes adicionales relevantes: una cabeza de decodificacion especulativa MTP, que permite proponer varios tokens por paso para acelerar la generacion, y un vision tower en precision bf16 para el procesamiento de imagenes, lo que lo convierte en un modelo image-text-to-text.

La cuantizacion es el resultado de aplicar el metodo OptiQ de mlx-optiq, que elige el ancho de bits por capa en lugar de usar una precision uniforme. La asignacion de bits se reutilizo de Qwen3.8-27B-OptiQ-4bit, que comparte arquitectura y tamanos de capa, y no se volvio a medir sobre este modelo. La etiqueta "4bit" identifica a la familia de cuantizaciones, no a una media de bits. No se dispone de informacion detallada sobre el dataset de entrenamiento del modelo de origen, el numero de tokens empleados ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en formato image-text-to-text.
- Razonamiento cientifico multi-paso: el modelo de origen esta orientado a investigacion, analisis y verificacion.
- Capacidades de vision: acepta imagenes como entrada gracias al vision tower en bf16.
- Uso de herramientas (tool calling / function calling), segun las etiquetas `tool-use` y `agent`.
- Ejecucion de agentes y modos de verificacion, que la model card del modelo de origen documenta con subagentes.
- Cabeza de especulacion MTP para decodificacion especulativa y mayor velocidad de generacion.
- Servidor local compatible con las API de OpenAI y Anthropic mediante `optiq serve`.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente cientifico local para analisis de articulos y datos: el modelo puede recibir figuras o graficos junto con texto y encadenar pasos de analisis y verificacion, gracias a su orientacion cientifica y a la entrada multimodal.
- Revision de documentos tecnicos con imagenes: interpretacion de diagramas, tablas o capturas junto a texto explicativo, util en entornos con requisitos de privacidad donde no se puede enviar informacion a la nube.
- Automatizacion de agentes con tool use: integracion como backend de agentes que llaman a funciones externas mediante la API compatible con OpenAI que expone `optiq serve`.
- Prototipado de pipelines de IA en Mac: desarrolladores que necesitan probar prompts, herramientas y flujos de agentes en un portatil Apple Silicon antes de desplegar en servidores.
- Generacion y revision de codigo en local: modelos de la familia Qwen3.8 rinden especialmente bien en tareas de codigo; la cuantizacion permite ejecutarlo sin conexion en estaciones de trabajo Mac.
- Inferencia acelerada con decodificacion especulativa: la cabeza MTP incluida reduce la latencia en generaciones largas, adecuado para aplicaciones interactivas locales.
- Procesamiento de documentos con imagenes en flujos de trabajo internos: extraccion y comprension de content informativo en capturas o escaneos con privacidad total de los datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks propios en la informacion disponible. La model card incluye las metricas de la cuantizacion de la que se reutiliza la asignacion de bits (Qwen3.8-27B-OptiQ-4bit), medida sobre ese modelo, no sobre Sage-A1.5-27B-OptiQ-4bit:

| Metrica (Qwen3.8-27B-OptiQ-4bit) | Resultado |
|---|---:|
| MMLU (5-shot, 1000) | 84,1 % |
| GSM8K (3-shot CoT) | 96,1 % |
| IFEval (prompt-level, strict) | 77,1 % |
| BFCL-V3 simple (AST) | 93,5 % |
| HumanEval (pass@1) | 92,1 % |
| HashHop (recuperacion en contexto largo) | 85,0 % |
| Capability Score (media de 6) | 87,98 |

## Requisitos de hardware

- El repositorio ocupa 20,7 GB en disco; se necesita espacio libre equivalente mas el overhead de conversion y cache de KV.
- Disenado para Apple Silicon (chips M-series con memoria unificada). Con 24 GB de memoria unificada encaja justo; con 32 GB o mas queda margen para contexto largo y vision.
- No es un formato nativo de CUDA: la ejecucion en GPU NVIDIA o AMD requeriria convertir los pesos a otro formato (por ejemplo GGUF), lo que queda fuera del alcance de la model card.
- Despliegue: libreria mlx-optiq para carga y generacion, `mlx-lm` como backend de ejecucion y `optiq serve` como servidor compatible con OpenAI y Anthropic.
- Latencia y throughput estimados: no disponibles. La cabeza MTP permite decodificacion especulativa, pero no se han publicado cifras de rendimiento.
- Nota para LM Studio: su descargador aplana la carpeta `optiq/`, por lo que hay que devolver `mtp.safetensors` a esa carpeta para que se encuentre la cabeza de especulacion.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Vision | Licencia |
|---|---|---|---|---|---|
| Sage-A1.5-27B-OptiQ-4bit | 27B (no verificado) | MLX safetensors, mixta 4/8 bits | No disponible | Si (bf16) | Apache 2.0 |
| InternScience/Sage-A1.5-27B (origen) | 27B (no verificado) | Safetensors sin cuantizar | No disponible | Si | Apache 2.0 |
| Qwen3.8-27B-OptiQ-4bit | 27B (no verificado) | MLX safetensors, mixta 4/8 bits | No disponible | No disponible | Segun el modelo base |
| Qwen3.8-27B (base original) | 27B (no verificado) | Safetensors sin cuantizar | No disponible | No disponible | Segun el modelo base |

## Limitaciones y advertencias

- La cuantizacion mixta introduce degradacion de calidad frente al modelo de origen; no se han publicado medidas de esa degradacion sobre este modelo.
- La asignacion de bits por capa se reutilizo de otro modelo (Qwen3.8-27B-OptiQ-4bit) sin medirse de nuevo sobre Sage-A1.5-27B, lo que puede no ser optima para esta variante.
- Riesgo de alucinacion y sesgos propios de los modelos de lenguaje; no se dispone de informacion sobre sesgos evaluados ni sobre el dataset de entrenamiento.
- La longitud de contexto no esta indicada en la informacion disponible, lo que complica dimensionar usos con documentos largos.
- El modelo solo esta empaquetado para Apple Silicon via MLX; no funciona directamente en CUDA sin conversion.
- Licencia Apache 2.0 en este repositorio, pero las condiciones del modelo de origen deben verificarse en su model card.
- El repositorio creado el 29 de diciembre de 2026 no tiene descargas ni likes, por lo que no hay evidencia de comunidad de uso.
- El recuento de parametros no esta verificado; el tamano de pesos y la VRAM no deben inferirse solo de la etiqueta de 27B.

## Enlaces

- [Repositorio en Hugging Face de Sage-A1.5-27B-OptiQ-4bit](https://huggingface.co/mlx-community/Sage-A1.5-27B-OptiQ-4bit)
- [Modelo base: InternScience/Sage-A1.5-27B](https://huggingface.co/InternScience/Sage-A1.5-27B)
- [Modelo Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B)
- [Cuantizacion de referencia: Qwen3.8-27B-OptiQ-4bit](https://huggingface.co/mlx-community/Qwen3.8-27B-OptiQ-4bit)
- [Web del proyecto mlx-optiq](https://mlx-optiq.com)
- [Catalogo de cuantizaciones OptiQ](https://mlx-optiq.com/models)
- [Documentacion de mlx-optiq](https://mlx-optiq.com/docs/)
