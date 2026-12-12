# ducvh5/wan21-a5b5x4c5-tf-fm-ln2-qt-fw-hd-item-wanneg

## Resumen

Este repositorio contiene un checkpoint experimental de ajuste fino (finetune) derivado de Wan2.1-T2V-1.3B-Diffusers, el modelo de generacion de video texto-a-video de 1.300 millones de parametros publicado por Alibaba Wan-AI. El autor, ducvh5, ha aplicado una modificacion estructural poco habitual sobre la arquitectura original: una reorganizacion de bloques descrita como "A5 → B5×4 → C5", con 15 bloques unicos y 30 bloques ejecutados, lo que sugiere una topologia recurrente en la que determinados bloques se reutilizan en el paso hacia delante. El tag "recurrent-transformer" refuerza esa interpretacion.

El modelo se presenta como un checkpoint de investigacion, no como un modelo de produccion. La model card es extremadamente escueta y esta dominada por abreviaturas sin definir (TF+FM, OV, QT, VB, FW-HD, WN), lo que dificulta reconstruir con precision el dataset y la receta de entrenamiento. El repositorio pesa 34,7 GB e incluye 10 pesos en formato EMA y no-EMA, con el ultimo estado guardado en `step0001500/state.pt`.

Es relevante ahora porque explora una via alternativa a la simple ampliacion de parametros en generacion de video: la reutilizacion de bloques para aumentar la profundidad efectiva sin incrementar el numero de pesos. No obstante, al no haber benchmarks publicados ni descargas, debe tratarse como material de experimentacion reproducible mas que como una alternativa lista para usar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente derivado de Wan2.1 (A5 → B5×4 → C5; 15 bloques unicos, 30 ejecutados) |
| Parametros totales | 1.300 millones (heredados del modelo base Wan2.1-T2V-1.3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de difusion texto-a-video, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors, checkpoints (`state.pt`) |
| Libreria | diffusers |
| Tamano del repositorio | 34,7 GB |
| Modelo base | Wan-AI/Wan2.1-T2V-1.3B-Diffusers |
| Tarea | text-to-video |

## Arquitectura y entrenamiento

El modelo parte de Wan2.1-T2V-1.3B, un transformer de difusion para generacion de video condicionado por texto. Sobre esa base, el autor aplica una reorganizacion de bloques denotada "A5 → B5×4 → C5": cinco bloques de entrada, un bloque intermedio repetido cuatro veces y cinco bloques de salida, lo que da 15 bloques unicos pero 30 ejecuciones efectivas en el paso hacia delante. La inicializacion descrita ("B copies teacher cycle 1, layers 11–15") indica que el bloque recurrente se inicializa copiando las capas 11 a 15 del modelo profesor, es decir, el Wan2.1 original.

El entrenamiento combina dos objetivos de perdida ("TF+FM"), presumiblemente teacher forcing y flow matching, con un schedule de ruido lognormal estandar (media 0, desviacion 1), shift de 2 y t = 1000σ. La descripcion de datos es criptica: "OV", "QT captions 50/50 VB/full", "OV/FW-HD 50/50 per item" y "dropout=WN" apuntan a una mezcla de datasets con proporciones fijas y algun tipo de dropout, pero las siglas no se definen en la model card, por lo que la composicion exacta y el numero de tokens o clips de entrenamiento no estan disponibles. El ultimo checkpoint corresponde al paso 1500.

## Capacidades

- Generacion de video a partir de prompts de texto, heredada del pipeline text-to-video de Wan2.1.
- Generacion condicionada por descripcion textual con resolucion y duracion no especificadas en la informacion disponible.
- Checkpoints en variantes EMA y no-EMA (10 pesos en el snapshot), utiles para comparar estabilidad de muestreo.
- No se documenta soporte de tool calling, function calling ni comportamiento agentico.
- No se documenta soporte multilingue explicito.
- No se documentan modos especiales como thinking, vision o audio.

## Casos de uso

- Investigacion sobre transformers recurrentes en difusion: el modelo permite estudiar si la reutilizacion de bloques (30 ejecuciones sobre 15 unicos) mantiene calidad frente al modelo base con menor coste de parametros, comparando muestras EMA y no-EMA.
- Reproduccion de experimentos de flow matching: la configuracion de ruido (lognormal, shift 2, t = 1000σ) y la perdida TF+FM estan documentadas lo suficiente para replicar el entrenamiento sobre el mismo modelo base.
- Generacion de clips de prototipo en pipelines de previsualizacion: al derivar de Wan2.1-T2V-1.3B, puede integrarse con la libreria diffusers para producir borradores de video a partir de guiones, siempre con validacion humana.
- Estudio de destilacion y inicializacion desde profesor: la copia de las capas 11–15 del profesor sirve como caso de analisis de transferencia de conocimiento entre profundidades.
- Benchmarking interno de arquitecturas recurrentes: util como linea base experimental frente a Wan2.1 sin modificar en tareas de coherencia temporal.
- Docencia y divulgacion: ejemplo practico de como se modifica un transformer de difusion existente para introducir recurrencia sin reentrenar desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repositorio ocupa 34,7 GB, lo que sugiere que cargar el conjunto completo de checkpoints requiere ese espacio en disco, mientras que una unica variante de pesos de 1,3B en precision completa rondaria los 5–6 GB y en fp16 unos 2,6–3 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible; por tamano del modelo base, una GPU con 16–24 GB de VRAM seria suficiente para una unica variante en fp16, aunque la generacion de video anade memoria para latentes temporales.
- Cabe en GPU de consumo: probablemente si en tarjetas de 16 GB o mas (RTX 4080, RTX 4090) para una sola variante de pesos, sujeto a verificacion.
- Opciones de despliegue: diffusers como libreria principal; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un modelo de difusion de video.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto / duracion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ducvh5/wan21-a5b5x4c5-... (este) | 1,3B (base) | text-to-video | no disponible | no disponible | Hugging Face, 0 descargas |
| Wan-AI/Wan2.1-T2V-1.3B-Diffusers | 1,3B | text-to-video | no disponible en esta ficha | no disponible en esta ficha | Hugging Face, modelo base publico |
| Otros modelos text-to-video de tamano similar | no disponible | text-to-video | no disponible | no disponible | no disponible |

La comparacion se limita al modelo base, ya que no se dispone de datos de benchmarks ni de especificaciones de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Model card extremadamente escueta y llena de abreviaturas sin definir (TF+FM, OV, QT, VB, FW-HD, WN), lo que impide auditar la composicion del dataset y la receta exacta.
- Sin benchmarks publicados ni descargas: no hay evidencia externa de calidad frente al modelo base.
- Licencia no disponible: no puede asumirse uso comercial; hay que verificar la licencia del modelo base Wan2.1 antes de cualquier despliegue.
- Riesgo de alucinacion visual y de incoherencia temporal inherente a los modelos de difusion de video, agravado por la falta de evaluacion.
- Posibles sesgos heredados de los datos de entrenamiento del modelo base y de los datasets no identificados del finetune.
- Arquitectura recurrente no estandar: puede requerir codigo personalizado para cargar los checkpoints en diffusers y no ser compatible con herramientas genericas.
- Checkpoint en el paso 1500 sin curva de validacion publicada: no se puede confirmar que sea el punto optimo.
- Repositorio de 34,7 GB con 10 variantes de pesos: coste de almacenamiento y de gestion considerable para experimentacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ducvh5/wan21-a5b5x4c5-tf-fm-ln2-qt-fw-hd-item-wanneg
- Modelo base: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B-Diffusers
