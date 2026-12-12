# chanind-goodfire/baseline-saes

## Resumen

Baseline SAEs es una coleccion de autoencoders dispersos (sparse autoencoders, SAE) entrenados sobre las activaciones del bloque decodificador 12 del modelo google/gemma-2-2b. No es un modelo generativo, sino una herramienta de interpretabilidad que descompone las activaciones internas del modelo base en un conjunto de caracteristicas dispersas y potencialmente interpretables. Lo publica el usuario chanind-goodfire en Hugging Face bajo la libreria sae-lens.

El repositorio incluye dos variantes arquitectonicas: BatchTopK y Matryoshka BatchTopK. Ambas utilizan 16.384 latentes, un valor de k=100 en BatchTopK y una dimension de activacion de entrada de 2304, coherente con el tamano oculto de Gemma-2-2b. Los SAE se ofrecen en dos presupuestos de tokens de entrenamiento, 50M y 500M, y estan pensados como linea base reproducible para investigacion en interpretabilidad mecanicista.

La relevancia actual radica en que permiten analizar que representaciones internas aprende Gemma-2-2b con un modelo pequeno y ampliamente accesible, y en que las variantes Matryoshka permiten obtener anchos anidados de 4096 y 16384 latentes de un mismo entrenamiento, facilitando experimentos de granularidad variable sin reentrenar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse autoencoder sobre activaciones de Gemma-2-2b (bloque decodificador 12); variantes BatchTopK y Matryoshka BatchTopK |
| Parametros totales | 16.384 latentes, dimension de activacion de entrada 2304 (numero exacto de parametros no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica al SAE; el entrenamiento uso contexto de 1024 tokens del modelo base |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (sae_weights.safetensors, sparsity.safetensors) junto con cfg.json y training_config.json |

## Arquitectura y entrenamiento

Cada SAE proyecta las activaciones del bloque `model.layers.12` de Gemma-2-2b (dimension 2304) a un espacio latente de 16.384 dimensiones con una restriccion de dispersidad. En BatchTopK se seleccionan las k=100 activaciones latentes de mayor magnitud por token durante el entrenamiento; la variante Matryoshka BatchTopK anida anchos de 4096 y 16384 latentes, de modo que el prefijo de 4096 latentes constituye un SAE funcional por si mismo. El umbral de inferencia se aprende durante el entrenamiento, por lo que el L0 en inferencia puede diferir de la k de entrenamiento. SAELens exporta estos modelos entrenados con BatchTopK como SAE de inferencia JumpReLU, y la arquitectura de entrenamiento original queda registrada en los metadatos de `cfg.json`.

El entrenamiento usa el dataset streaming monology/pile-uncopyrighted, SAELens 6.51.1, semilla 0, contexto de 1024 tokens, lotes de 4096 tokens de activacion, ejecucion del modelo con autocasting en bfloat16 y parametros del SAE en float32. La tasa de aprendizaje es 3e-4: constante en las ejecuciones de 50M y con decaimiento en el ultimo 20% del entrenamiento en las de 500M. El recuento real de tokens puede superar ligeramente el presupuesto nominal en menos de 4096 tokens por el uso de lotes completos, y cada export registra el conteo efectivo en `training_config.json`.

## Capacidades

- Extraccion de caracteristicas interpretables de las activaciones internas de Gemma-2-2b en la capa 12.
- Analisis de dispersidad controlada mediante BatchTopK con k=100 y umbral de inferencia aprendido.
- Exploracion multiescala con Matryoshka: anchos anidados de 4096 y 16384 latentes.
- Compatibilidad con la libreria sae-lens para carga, inspeccion y evaluacion de caracteristicas.
- Reproducibilidad como linea base: semilla fija, configuracion registrada y dataset publico.
- No incluye generacion de texto, tool calling, agentes ni capacidades multimodales propias; depende enteramente del modelo base.

## Casos de uso

- Interpretabilidad mecanicista de Gemma-2-2b: cargar el SAE con `SAE.load_from_disk` y analizar que caracteristicas se activan ante prompts concretos en la capa 12, para estudiar representaciones semanticas y sintacticas del modelo.
- Investigacion de metodos de dispersidad: comparar BatchTopK frente a Matryoshka BatchTopK con la misma configuracion de latentes y datos para evaluar diferencias en calidad de reconstruccion y monosemanticidad.
- Estudios de escalado de presupuesto de entrenamiento: contrastar los SAE de 50M y 500M tokens para medir como mejora la calidad de las caracteristicas con mas datos.
- Analisis de granularidad variable: usar el ancho anidado de 4096 latentes para experimentos rapidos y el de 16384 para analisis detallados sin cambiar de entrenamiento.
- Deteccion de caracteristicas asociadas a sesgos o toxicidad: identificar latentes que se activan con contenido sensible y estudiar su influencia en el comportamiento del modelo base.
- Docencia y formacion: servir como ejemplo reproducible de entrenamiento de SAE con SAELens sobre un modelo pequeno y accesible en hardware de consumo.
- Base para tecnicas de steering o edicion de activaciones: usar las direcciones latentes aprendidas para experimentos de intervencion sobre el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el SAE tiene 2304 x 16384 pesos por matriz mas sesgos; con parametros en float32 ocupa del orden de cientos de MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM es suficiente para el SAE; para ejecutar Gemma-2-2b en paralelo y extraer activaciones se recomienda 16 GB o mas (RTX 4090, RTX 4080, A100, H100).
- Cabe en GPU consumer: si, incluidas RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: sae-lens con PyTorch; no aplica vLLM, llama.cpp, Ollama ni TGI porque no es un modelo generativo.
- Latencia y throughput: no disponibles; dependen del hardware y de la extraccion de activaciones del modelo base.
- Nota: el repositorio ocupa 3700,1 GB en total, pero cada export individual es mucho mas pequeno; conviene descargar solo el subdirectorio necesario con `allow_patterns`.

## Comparativa con modelos similares

| Modelo | Base | Latentes | k / dispersidad | Presupuesto de tokens | Licencia |
|---|---|---|---|---|---|
| Baseline SAEs (este) | Gemma-2-2b, capa 12 | 16.384 (Matryoshka 4096/16384) | k=100 BatchTopK | 50M y 500M | no disponible |
| Gemma Scope | Gemma-2-2b y 9b | Multiples anchos | Multiples metodos | No disponible en la informacion | Gemma Terms of Use (segun su publicacion) |
| SAE de codigo abierto genericos sobre Pile | Varios modelos pequenos | Variable | Variable | Variable | Variable |

La comparacion cuantitativa con alternativas no esta disponible en la informacion proporcionada. Gemma Scope es la referencia natural por compartir modelo base, pero no se dispone de datos de rendimiento comparables en esta ficha.

## Limitaciones y advertencias

- Solo cubre la capa 12 del bloque decodificador de Gemma-2-2b; no representa el comportamiento completo del modelo.
- Entrenado exclusivamente sobre monology/pile-uncopyrighted, por lo que las caracteristicas reflejan la distribucion de ese corpus y pueden no generalizar a otros dominios.
- El L0 de inferencia puede diferir de la k de entrenamiento por el umbral aprendido, lo que complica comparaciones directas de dispersidad.
- No se especifica licencia, lo que impide confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de usarlo en produccion.
- Los SAE no eliminan sesgos del modelo base ni garantizan interpretaciones correctas de las caracteristicas; las etiquetas de latentes son hipotesis que requieren validacion.
- El repositorio completo es muy grande (3700,1 GB); descargar todo sin filtrar por subdirectorio puede ser inviable.
- No hay datos publicados de benchmarks ni de calidad de reconstruccion en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/chanind-goodfire/baseline-saes
- Modelo base: https://huggingface.co/google/gemma-2-2b
- Dataset de entrenamiento: https://huggingface.co/datasets/monology/pile-uncopyrighted
- Libreria sae-lens: https://github.com/decoderesearch/SAELens
