# ehzawad/Inkling-2-Mini-NVFP4-MXFP8-Lossless-GGUF

## Resumen

Inkling-2-Mini-NVFP4-MXFP8-Lossless-GGUF es una cuantizacion en formato GGUF del modelo multimodal Inkling-2-Mini, desarrollado originalmente por Thinking Machines. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con capacidad de vision, disenado para tareas de image-text-to-text, es decir, entrada conjunta de imagen y texto con generacion de texto. El autor de esta cuantizacion es el usuario ehzawad, que publica los pesos en formato GGUF optimizados para llama.cpp.

El modelo base cuenta con aproximadamente 26.070 millones de parametros totales, lo que lo situa en la gama media-alta de modelos MoE. La cuantizacion emplea una combinacion de formatos NVFP4 y MXFP8, tecnicas de cuantizacion de baja precision orientadas a reducir el peso del modelo manteniendo la fidelidad numerica. El autor la etiqueta como "lossless", aunque conviene tratar esa afirmacion con cautela, ya que toda cuantizacion introduce algun grado de perdida respecto al modelo original en precision completa.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal MoE de 26B parametros en entornos con llama.cpp, algo que con los pesos originales resultaria mucho mas costoso en memoria. La licencia Apache 2.0 facilita su adopcion comercial, si bien el acceso al repositorio esta restringido y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con capacidad de vision (image-text-to-text) |
| Parametros totales | 26.070.390.272 (aprox. 26,07B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 y MXFP8 (combinados), formato GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura Mixture of Experts con soporte multimodal, segun indican las etiquetas del repositorio (moe, vision, image-text-to-text). Los detalles concretos sobre el numero de expertos, la estrategia de enrutamiento, el numero de parametros activos por token y la composicion del dataset de entrenamiento no estan disponibles en la informacion proporcionada. Tampoco se especifica si el entrenamiento incluyo fases de RLHF o DPO, ni el numero de tokens utilizados.

La innovacion tecnica destacable de esta publicacion concreta es el esquema de cuantizacion combinado NVFP4/MXFP8. NVFP4 es un formato de coma flotante de 4 bits con escala por bloque, y MXFP8 es un formato de 8 bits con exponente compartido por microbloques. La combinacion de ambos busca preservar la precision en las capas mas sensibles mientras se comprime agresivamente el resto. El autor describe el resultado como "lossless", afirmacion que no viene acompanada de una evaluacion publica de perplejidad o de benchmarks que la respalde en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta conversational.
- Procesamiento de imagenes y texto combinados (pipeline image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y tareas de comprension multimodal.
- Arquitectura MoE, lo que en teoria permite un coste de computo por token inferior al de un modelo denso del mismo tamano total, aunque el dato de parametros activos no esta disponible.
- Compatibilidad con endpoints (etiqueta endpoints_compatible) y con el ecosistema llama.cpp.
- Soporte de tool calling, agentes o modo de razonamiento extendido: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el repositorio no declara idiomas.

## Casos de uso

- Descripcion automatica de imagenes en catalogos de producto: el modelo puede recibir una imagen y generar descripciones textuales estructuradas, aprovechando su pipeline image-text-to-text para automatizar el etiquetado de inventarios.
- Asistencia visual para accesibilidad: generacion de descripciones de imagenes para lectores de pantalla, ejecutable localmente mediante llama.cpp sin depender de APIs externas.
- Analisis de documentos escaneados: extraccion de informacion de facturas, formularios o capturas combinando entrada visual y textual, con la ventaja de que los datos no salen del entorno local.
- Chatbot multimodal de atencion al cliente: el modelo puede gestionar conversaciones donde el usuario adjunta capturas de pantalla o fotos de productos, manteniendo el contexto conversacional.
- Prototipado e investigacion en entornos con recursos limitados: al estar cuantizado en GGUF, permite experimentar con un MoE multimodal de 26B en estaciones de trabajo con una o dos GPU de consumo.
- Moderacion de contenido visual: clasificacion y descripcion de imagenes subidas por usuarios en plataformas, ejecutando el modelo en infraestructura propia gracias a la licencia Apache 2.0.
- Integracion en pipelines de CI/CD para pruebas de regresion visual: verificacion automatizada de capturas de interfaz comparando descripciones generadas por el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye tablas de MMLU, HumanEval, GSM8K ni metricas de calidad multimodal, ni comparaciones de perplejidad frente al modelo base sin cuantizar que respalden la afirmacion de cuantizacion "lossless".

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 22,9 GB en formato GGUF cuantizado, por lo que la inferencia completa requiere en torno a 24 GB de VRAM o memoria unificada, mas el espacio para el contexto y el cache KV.
- GPU recomendadas: una RTX 4090 (24 GB) o RTX 3090 (24 GB) podrian alojar el modelo al limite; para contexto largo o mayor comodidad se recomienda A100 40/80 GB, H100 o configuraciones multi-GPU.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas de VRAM, con margen ajustado; en GPUs de 16 GB probablemente requiera offload parcial a CPU.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio, llama-cpp-python); la etiqueta endpoints_compatible sugiere compatibilidad con servidores de inferencia tipo endpoint. vLLM y TGI no estan confirmados para este formato GGUF concreto.
- Latencia y throughput: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| Inkling-2-Mini (NVFP4/MXFP8 GGUF) | 26,07B (MoE) | no disponible | Imagen + texto | Apache 2.0 | GGUF |
| Inkling-2-Mini (base) | 26,07B (MoE) | no disponible | Imagen + texto | Apache 2.0 | safetensors |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la informacion proporcionada, ni de datos de rendimiento que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- El repositorio esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.
- La afirmacion de cuantizacion "lossless" no esta respaldada por evaluaciones publicadas; es esperable cierta degradacion respecto al modelo base, especialmente en tareas de razonamiento fino y percepcion visual.
- No se declaran idiomas soportados, por lo que el rendimiento en castellano no esta garantizado ni documentado.
- No se dispone de datos sobre sesgos, tasa de alucinacion ni evaluaciones de seguridad del modelo base.
- La longitud de contexto no esta especificada, lo que dificulta planificar despliegues con conversaciones largas o documentos extensos.
- Al ser un modelo multimodal, existe riesgo de alucinacion en la descripcion de imagenes, especialmente con contenido ambiguo o de baja calidad.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base original (thinkingmachines/Inkling-2-Mini) por si imponen restricciones adicionales.
- El numero de descargas (41) y la ausencia de likes indican una adopcion muy limitada; no hay validacion comunitaria extensa del funcionamiento de esta cuantizacion concreta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ehzawad/Inkling-2-Mini-NVFP4-MXFP8-Lossless-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada.
