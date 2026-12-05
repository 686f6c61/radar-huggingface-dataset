# Catmeow233/TLC-Research

## Resumen

TLC-2B Base es un modelo de lenguaje causal bilingue (chino e ingles) desarrollado por el usuario Catmeow233, entrenado desde inicializacion aleatoria y publicado como checkpoint de investigacion. Se trata de un modelo con arquitectura de mezcla de expertos (MoE) en la que cada idioma dispone de un experto dedicado: el modelo almacena dos conjuntos de expertos SwiGLU y selecciona uno de ellos en funcion del prompt, de modo que cada pasada activa aproximadamente la mitad de los parametros totales. El checkpoint publicado corresponde a un "preview" de 1.000 millones de posiciones objetivo de entrenamiento (500 millones en chino y 500 millones en ingles), y el autor anuncia que hay un continuado de entrenamiento de 5.700 millones de tokens en curso.

El modelo tiene 2.021.754.880 parametros totales y 1.153.533.952 parametros activos por ruta, con 24 capas, anchura 2.048, 16 cabezas de consulta y 4 cabezas KV, y un vocabulario compartido de 16.384 tokens. Es un modelo base de preentrenamiento, sin ajuste por instrucciones ni alineamiento, por lo que su utilidad practica es la reproduccion de experimentos de entrenamiento en una sola GPU y el estudio de aislamiento de expertos y enrutado.

Su relevancia actual es fundamentalmente metodologica: documenta de forma transparente el coste de entrenamiento (11,6 horas de actualizacion en una RTX 5090, 24,6 GiB de pico de memoria), las curvas de perdida por idioma y las limitaciones de generacion del checkpoint, lo que lo convierte en un artefacto util para investigacion sobre MoE de bajo presupuesto mas que para despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal con mezcla de expertos por idioma (dos expertos SwiGLU almacenados, uno activo por pasada); incluye router CREST y calibrador de salida SPARC |
| Parametros totales | 2.021.754.880 (sin contar tabla de enrutado ni calibrador de salida) |
| Parametros activos | 1.153.533.952 por ruta (sin contar tabla de enrutado ni calibrador de salida) |
| Longitud de contexto | 1.024 tokens (limite indicado para generacion por lotes: prompt mas continuacion) |
| Tipos de cuantizacion | No se documentan cuantizaciones oficiales; pesos de matriz en BF16 y tensores de RMSNorm, frecuencias rotatorias, enrutado y calibracion en FP32; soporta carga en FP32 para CPU |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors, con codigo Python propio (`custom_code`, requiere `trust_remote_code`) |

Otros datos tecnicos: 24 capas, dimension de modelo 2.048, 16 cabezas de atencion y 4 cabezas KV (GQA), dimension intermedia de los expertos SwiGLU de 5.888, vocabulario de 16.384 tokens con embeddings de entrada y salida compartidos, tamano del repositorio de 4,1 GB.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only causal con atencion de cabezas KV agrupadas (16 cabezas de consulta, 4 KV) y capas SwiGLU. La innovacion estructural es el esquema de expertos por idioma: se almacenan dos conjuntos completos de expertos (chino e ingles) y cada pasada ejecuta solo uno. La seleccion la realiza un router denominado CREST, que examina hasta los primeros 32 tokens no de relleno del prompt y mantiene la eleccion durante toda la generacion; tambien es posible forzar el experto con el argumento `expert_id` (0 para chino, 1 para ingles). La salida pasa por un calibrador llamado SPARC, que puede desactivarse con `apply_sparc=False` para obtener los logits crudos del decoder.

El entrenamiento se realizo en una unica RTX 5090 en tres fases: 500 millones de posiciones de entrenamiento conjunto alternando chino e ingles, seguido del congelado del tronco y 250 millones adicionales para cada experto linguistico por separado. Las matrices se optimizaron con Muon y los embeddings y parametros de normalizacion con AdamW durante la fase conjunta. El total de actualizaciones fue de 11,601 horas, que ascienden a 13,004 horas contando evaluacion, checkpoints y recuperaciones, con un pico de memoria asignada de 24,569 GiB. El autor reporta que, en un experimento de control independiente de 20 millones de parametros con el mismo optimizador, una alternativa densa con Muon y almacenamiento compartido obtuvo menor NLL en ambos paneles linguisticos, lo que acota las conclusiones que pueden extraerse de la arquitectura de expertos separados.

## Capacidades

- Generacion de texto por continuacion de prompt (modelo base, no ajustado a instrucciones) en chino e ingles.
- Enrutado automatico por idioma del prompt mediante CREST, con posibilidad de forzar el experto manualmente.
- Entrenamiento y evaluacion reproducibles en una sola GPU de consumo, con recetas y curvas de perdida publicadas.
- Soporte de calculo de perdida sobre etiquetas con enrutado ciego, limitado a los tokens posteriores a los primeros 32 tokens validos.
- Generacion por lotes con relleno a la izquierda dentro del limite de 1.024 tokens.
- Inferencia en CPU en FP32 y en GPU con precision mixta sellada (BF16 para matrices, FP32 para normalizacion y enrutado).
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento explicito; no se documenta ninguna de estas funciones.
- Capacidad multilingue limitada estrictamente a chino e ingles.

## Casos de uso

- Reproduccion de experimentos de entrenamiento en una sola GPU: el paquete incluye receta, hiperparametros y tiempos medidos (11,6 horas de actualizacion en una RTX 5090), lo que permite replicar el pipeline completo con un presupuesto de hardware muy bajo.
- Estudio de aislamiento de expertos en arquitecturas MoE: el modelo permite comparar el comportamiento con enrutado automatico (CREST) frente a experto forzado (`expert_id`), util para investigar sesgos de enrutado y calidad por idioma.
- Investigacion sobre calibracion de salida: la posibilidad de activar o desactivar SPARC permite medir el efecto de un calibrador de logits sobre la perplejidad y la generacion sin reentrenar.
- Benchmarking de tecnicas de enrutado: sirve como banco de pruebas controlado para comparar politicas de seleccion de experto (por prefijo, por idioma detectado, aleatoria) sobre paneles de evaluacion fijos en chino e ingles.
- Docencia y formacion en LLM: el modelo y su documentacion tecnica permiten ilustrar el ciclo completo de preentrenamiento, evaluacion con NLL y analisis de repetitividad en un entorno de un solo nodo.
- Analisis de degeneracion en decodificacion: los indices de repeticion publicados (70,6 % en greedy y 47,1 % en nucleus para chino; 82,7 % y 30,2 % para ingles) lo hacen util como caso de estudio de fallos de generacion en modelos base pequenos.
- No es adecuado para atencion al cliente, generacion de codigo en produccion ni tareas de agente, dado que es un modelo base sin alineamiento y con alta repeticion documentada.

## Benchmarks y rendimiento

El autor publica unicamente perdida (NLL en nat por token objetivo) sobre paneles internos de 64 documentos por idioma, con prefijo de 32 tokens y 97 tokens objetivo puntuados:

| Checkpoint | NLL chino | NLL ingles | Enrutado ciego (aciertos chino / ingles) |
|---|---:|---:|---|
| 250M | 3,79998 | 3,55608 | 64/64 · 64/64 |
| 500M | 3,41512 | 3,23744 | 64/64 · 64/64 |
| 750M | 3,10931 | 3,23744 | 64/64 · 64/64 |
| 1B (publicado) | 3,10931 | 3,03038 | 64/64 · 64/64 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint completo ocupa 4,1 GB en el repositorio; con pesos BF16 y tensores auxiliares en FP32, la inferencia cabe holgadamente en GPUs de 8 GB o mas. El entrenamiento reportado uso un pico de 24,569 GiB en una RTX 5090.
- GPU recomendadas: RTX 5090 para entrenamiento (unica GPU usada por el autor); para inferencia basta una GPU de consumo con al menos 8 GB, como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: si, en toda la gama RTX xx60 en adelante y en GPUs de 8 GB o mas.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (entorno validado con PyTorch 2.11.0, Transformers 5.18.0, Tokenizers 0.23.2 y Safetensors 0.8.0); inferencia en CPU en FP32. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el uso de codigo propio hace improbable su integracion directa sin adaptacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| TLC-2B Base (este modelo) | 2,02B totales / 1,15B activos | 1.024 tokens | zh, en | MIT | Base sin instrucciones; MoE por idioma; benchmarks estandar no publicados |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables de alternativas en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa fiable con modelos de la misma categoria; cualquier comparacion con modelos base bilingues de tamano similar requeriria ejecutar los mismos paneles de evaluacion, que el autor no ha publicado para terceros.

## Limitaciones y advertencias

- Es un modelo base de preentrenamiento sin ajuste por instrucciones ni alineamiento; no sigue instrucciones de forma fiable.
- Repeticion elevada documentada: 70,6 % de cuadruplas repetidas en decodificacion greedy y 47,1 % en nucleus sampling para chino; 82,7 % y 30,2 % respectivamente para ingles, sobre 16 prompts por idioma y hasta 128 tokens nuevos.
- Errores factuales y aritmeticos reconocidos por el autor en evaluaciones de generacion a pequena escala.
- Ventana de contexto muy limitada (1.024 tokens en generacion por lotes), insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo soporta chino e ingles; no hay cobertura de otras lenguas.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo Python propio del autor; debe auditarse antes de usarlo en entornos sensibles.
- El checkpoint corresponde a un preview de 1.000 millones de posiciones de entrenamiento; el autor anuncia un continuado de 5.700 millones de tokens, por lo que los resultados actuales no representan el estado final del proyecto.
- El propio autor reporta que, en un control con modelo denso de 20 millones de parametros, la alternativa densa obtuvo mejor NLL en ambos idiomas, lo que limita las conclusiones sobre la eficacia de la separacion de expertos.
- La licencia MIT permite uso comercial, pero la calidad del modelo y la ausencia de alineamiento hacen desaconsejable su uso en produccion sin evaluacion adicional.
- El repositorio no tiene descargas ni valoraciones, y las busquedas web no arrojan informacion independiente sobre el modelo; no existe validacion externa de sus metricas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Catmeow233/TLC-Research
- Borrador tecnico citado en la model card: https://huggingface.co/Catmeow233/TLC-Research/blob/main/TECHNICAL_DRAFT.md
- Licencia: https://huggingface.co/Catmeow233/TLC-Research/blob/main/LICENSE
- No se han encontrado otros enlaces relevantes (papers, blogs, repositorios o demos) en la busqueda web disponible.
