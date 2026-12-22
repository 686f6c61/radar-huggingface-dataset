# mlx-community/Muse-Glimmer-1.5-30B-oQ4e

## Resumen

Muse-Glimmer-1.5-30B-oQ4e es una cuantizacion mixta de precision del modelo multimodal Muse-Glimmer-1.5-30B, publicada por la organizacion mlx-community para su ejecucion en el framework MLX de Apple (Apple Silicon). El checkpoint combina pesos en 4, 5 y 6 bits con grupos de 64 y una fraccion en BF16, lo que da una media efectiva de 5,523 bits por peso y reduce el almacenamiento total a 19,147 GiB (20,558 GB) frente a los aproximadamente 60 GB que ocuparia el modelo en BF16.

El modelo original tiene 29,777 mil millones de parametros logicos, de los cuales 27,855B corresponden al modelo de lenguaje y 1,922B a un componente de vision, lo que confirma que se trata de un modelo multimodal con entrada de imagen. La cuantizacion ha sido generada con oQ (oMLX v0.8.7), una herramienta de cuantizacion de precision mixta que asigna mas bits a las capas mas sensibles y menos a las demas.

Su relevancia radica en que permite ejecutar un modelo de casi 30B parametros con vision en equipos Apple Silicon con memoria unificada, algo inviable en BF16 para la mayoria de configuraciones de consumo. La ficha se limita a los datos disponibles en el repositorio; no se ha publicado informacion sobre arquitectura interna, datos de entrenamiento, benchmarks ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal con componente de lenguaje y componente de vision) |
| Parametros totales | 29,777B (27,855B lenguaje + 1,922B vision) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precision mixta oQ: affine 4-bit grupo 64 (70,019% de los pesos), affine 5-bit grupo 64 (18,983%), affine 6-bit grupo 64 (4,539%) y BF16 (6,459%); media efectiva de 5,523 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors para MLX (libreria mlx) |
| Tamano del repositorio | 20,6 GB (19,147 GiB de pesos) |
| Herramienta de cuantizacion | oQ / oMLX v0.8.7 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo original: no se especifica si emplea transformer denso, mezcla de expertos, atencion lineal u otra variante, ni el numero de capas, cabezas de atencion o dimension del estado oculto. Lo unico deducible del desglose de almacenamiento es que el checkpoint contiene dos componentes diferenciados: un modelo de lenguaje de 27,855B de parametros logicos y un codificador o modulo de vision de 1,922B, lo que indica capacidad de procesamiento de imagenes junto con texto.

Tampoco hay datos sobre el entrenamiento: numero de tokens, composicion del dataset, uso de RLHF, DPO u otras tecnicas de alineacion, ni innovaciones tecnicas como decodificacion especulativa o modos de razonamiento. La unica informacion tecnica concreta es el esquema de cuantizacion: oQ asigna 4 bits a la mayoria de los pesos (20,849B), 5 bits a 5,652B, 6 bits a 1,352B y mantiene 1,923B en BF16, presumiblemente capas sensibles como embeddings, normas o cabezas de salida. El componente de vision se almacena integramente en BF16 (3,580 GiB), lo que sugiere que no se cuantizo para preservar la calidad de las representaciones visuales.

## Capacidades

- Generacion de texto en el componente de lenguaje, con un total de 27,855B de parametros logicos.
- Procesamiento de imagenes: el checkpoint incluye un modulo de vision de 1,922B de parametros, por lo que se espera soporte de entrada multimodal (imagen y texto), aunque la model card no detalla las tareas concretas.
- Razonamiento, codigo y matematicas: no disponible; no hay informacion publicada sobre estas capacidades.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; no se listan idiomas soportados.
- Modo de razonamiento (thinking mode): no disponible.
- Ejecucion nativa en Apple Silicon mediante MLX, con pesos preparados para inferencia en memoria unificada.

## Casos de uso

- Asistente multimodal local en Mac: el modelo puede ejecutarse en un Mac con Apple Silicon y memoria unificada suficiente (el checkpoint ocupa 19,147 GiB), permitiendo conversaciones con imagenes sin enviar datos a la nube, algo relevante para entornos con requisitos de privacidad.
- Prototipado de aplicaciones de vision y lenguaje en escritorio: desarrolladores que quieran integrar descripcion de imagenes o preguntas sobre capturas en apps nativas de macOS pueden usar MLX como backend sin depender de APIs externas.
- Investigacion sobre cuantizacion de precision mixta: el checkpoint sirve como caso de estudio de oQ, con un desglose publico de bits por componente que permite comparar calidad frente a cuantizaciones uniformes de 4 bits.
- Evaluacion offline en entornos sin GPU: equipos con Mac Studio o MacBook Pro de gama alta pueden desplegar el modelo para tareas de analisis de documentos con imagenes en entornos air-gapped.
- Generacion de texto en local para flujos de trabajo personales: con 27,855B de parametros en el componente de lenguaje, el modelo es adecuado para redaccion y resumen en local, siempre que la memoria disponible lo permita.
- Benchmarking de inferencia en MLX: el checkpoint permite medir throughput y latencia de un modelo de ~30B cuantizado a 5,523 bits/peso en distintos chips Apple (M2 Max, M3 Max, M4 Max), dato util para planificar despliegues.
- Base para fine-tuning ligero con LoRA en MLX: al estar en formato MLX y safetensors, puede adaptarse con tecnicas de ajuste eficiente en memoria unificada, aunque no hay confirmacion del autor sobre soporte de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la distribucion de bits y el almacenamiento; no incluye MMLU, HumanEval, GSM8K ni evaluaciones multimodales.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos ocupan 19,147 GiB (20,558 GB). Con overhead de KV cache y buffers de inferencia, se recomienda al menos 24 GB de memoria unificada para contexto corto y 32 GB o mas para contextos largos; el contexto maximo no esta publicado.
- GPU recomendadas: chips Apple Silicon con memoria unificada de 32 GB o superior (M2 Max, M3 Max, M4 Max, M2 Ultra, M3 Ultra). No es ejecutable en GPUs NVIDIA o AMD mediante MLX.
- Cabe en consumer GPU: si, en equipos Apple Silicon de gama alta; no en GPUs de consumo con 8-16 GB de VRAM, ya que el checkpoint supera los 19 GiB.
- Opciones de despliegue: MLX (libreria nativa del checkpoint), mlx-lm para el componente de lenguaje y mlx-vlm si se confirma soporte multimodal; no hay versiones GGUF, vLLM ni TGI publicadas en este repositorio.
- Latencia y throughput estimados: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de informacion suficiente para una comparativa rigurosa: no hay datos de benchmarks, contexto, licencia ni arquitectura del modelo original, y no se identifican en la informacion proporcionada modelos comparables de la misma familia o tamano.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-oQ4e | 29,777B (27,855B LM + 1,922B vision) | no disponible | no disponible | MLX safetensors, 5,523 bits/peso | Cuantizacion oQ de precision mixta |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No se identifican en la informacion disponible |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible consultar la licencia del modelo original Muse-Glimmer-1.5-30B antes de cualquier despliegue en produccion.
- Sesgos conocidos: no disponible; no hay documentacion sobre sesgos del modelo base ni sobre el efecto de la cuantizacion en ellos.
- Riesgo de alucinacion: no cuantificado; al tratarse de un modelo de lenguaje de gran tamano sin datos de evaluacion publicados, se debe asumir riesgo de alucinacion y validar salidas en aplicaciones criticas.
- Limitaciones de contexto e idioma: no disponible; se desconoce la ventana de contexto maxima y los idiomas soportados.
- Efecto de la cuantizacion: la precision mixta de 5,523 bits/peso puede degradar tareas sensibles (matematicas, codigo, vision fina) respecto al modelo en BF16; no hay evaluaciones comparativas publicadas.
- Restriccion de plataforma: el checkpoint esta en formato MLX y solo es ejecutable en Apple Silicon; no hay conversion oficial a GGUF ni soporte para CUDA.
- Requisito de memoria: con 19,147 GiB de pesos, no cabe en GPUs de consumo con menos de 24 GB de VRAM.
- Model card escasa: no se documentan arquitectura, datos de entrenamiento, capacidades multimodales concretas ni instrucciones de uso; el pipeline aparece como no disponible.
- Fecha de creacion del repositorio: 19 de diciembre de 2026, segun los metadatos; verificar la vigencia y posibles actualizaciones del checkpoint.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlx-community/Muse-Glimmer-1.5-30B-oQ4e
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
- Framework MLX de Apple: no se incluye enlace en la informacion disponible
- Modelo base Muse-Glimmer-1.5-30B: no se incluye enlace en la informacion disponible
- Paper, blog o demo: no disponible
