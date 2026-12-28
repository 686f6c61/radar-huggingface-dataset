# multimolecule/esmc-300m-step500k

## Resumen

multimolecule/esmc-300m-step500k es un checkpoint de 300 millones de parametros del modelo de lenguaje de proteinas ESM Cambrian (ESMC), una implementacion no oficial del trabajo *Language Modeling Materializes a World Model of Protein Biology* de Biohub, publicada por el equipo de MultiMolecule. Es un encoder-only basado en transformer entrenado con objetivo de masked language modeling sobre secuencias de aminoacidos procedentes de UniRef, MGnify y JGI.

El modelo resuelve la tarea de fill-mask sobre secuencias de proteinas: predice el residuo aminoacidico enmascarado a partir del contexto de la cadena, lo que permite ademas obtener representaciones vectoriales de secuencias para tareas downstream. El checkpoint corresponde al paso 500.000 de un estudio de escalado que tambien incluye variantes de 600M y 6B y 14 checkpoints intermedios.

Su relevancia ahora es doble: por un lado, reproduce las representaciones intermedias originales segun confirmacion del equipo MultiMolecule, lo que valida el checkpoint como alternativa compatible; por otro, el aviso de licencia AGPL-3.0 y la condicion de implementacion no oficial exigen evaluacion legal antes de llevarlo a produccion. Con 332.945.317 parametros reales y 2,7 GB de repositorio, esta pensado para inferencia en GPU de consumo o servidores modestos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (familia ESM Cambrian / ESMC) |
| Parametros totales | 332.945.317 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de secuencias de proteinas, no de lenguaje natural) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (repo con PyTorch y safetensors) |

## Arquitectura y entrenamiento

ESMC es un modelo encoder-only de estilo transformer entrenado en regimen self-supervised con objetivo de masked language modeling: se enmascara un residuo aminoacidico y se predice a partir del contexto de la secuencia. El modelo base es biohub/ESMC-300M-step500k, del estudio de escalado de ESMC en Biohub, y este checkpoint corresponde exactamente al paso 500.000 de entrenamiento.

Los datos de entrenamiento declarados en la model card son multimolecule/uniref, multimolecule/mgnify y multimolecule/jgi, conjuntos masivos de secuencias de proteinas. La model card indica que el modelo fue entrenado sobre miles de millones de secuencias de proteinas de manera auto-supervisada y que aprende representaciones prediciendo tokens de aminoacidos enmascarados. No se detalla en la informacion disponible el numero exacto de tokens, la composicion porcentual del dataset ni si hubo fases de RLHF o DPO, algo previsiblemente innecesario en un encoder MLM.

La innovacion destacable es la reproducibilidad: MultiMolecule ha confirmado que este checkpoint produce las mismas representaciones intermedias que la implementacion original de Biohub, lo que permite usarlo con la libreria multimolecule como sustituto del repositorio oficial Biohub/esm. El token de mascara empleado es `<mask>`.

## Capacidades

- Prediccion de aminoacidos enmascarados en secuencias de proteinas (tarea fill-mask del pipeline).
- Generacion de representaciones intermedias de secuencias de proteinas para tareas downstream: clasificacion estructural, prediccion de variantes, anotacion funcional.
- Manejo de secuencias de proteinas de organismos muy diversos, con ejemplos en la model card de prion protein, interleucina 10, Zaire ebolavirus, SARS coronavirus, insulina, CDKN2A y HPV tipo 16 E6.
- Emision de distribuciones de probabilidad sobre el vocabulario de aminoacidos, incluyendo tokens especiales como `?`, `*` y `<null>` en posiciones ambiguas o no canonicas.
- No dispone de tool calling, capacidades de agente, vision, audio ni multilingue natural: su dominio es exclusivamente secuencial biotico.
- Compatible con la libreria `multimolecule` y el pipeline `fill-mask` de Hugging Face.

## Casos de uso

- Anotacion de secuencias de proteinas en pipelines bioinformaticos: enmascarar posiciones concretas y consultar la distribucion de probabilidad para detectar residuos anomalos o variantes funcionales en familias de proteinas.
- Exploracion de mutaciones y variantes: sustituir un residuo candidato por la mascara y comparar la puntuacion del residuo original frente a los alternativos, como atajo rapido de priorizacion en cribados virales o de proteinas humanas.
- Extraccion de embeddings para clasificadores downstream: usar las representaciones intermedias del encoder para alimentar modelos de prediccion de localizacion subcelular, estabilidad o interaccion proteina-proteina.
- Analisis filogenetico y de conservacion: cuantificar la probabilidad de cada residuo en posiciones homologas para detectar dominios conservados frente a regiones variables, con especial utilidad en virus (ejemplos de la model card como ebolavirus y SARS-CoV).
- Investigacion academica de escalado en biologia computacional: usar los checkpoints intermedios (250k a 1500k pasos) para estudiar la dinamica de aprendizaje de representaciones de proteinas como funcion del numero de pasos de entrenamiento.
- Prototipado con GPU de consumo: al tener ~333M de parametros, cabe en una RTX 3080/4070/4090 para experimentos de fill-mask y extraccion de embeddings sin infraestructura de cluster.
- Integracion en plataformas de analisis biologico de codigo abierto: al distribuirse con licencia AGPL-3.0, encaja en proyectos derivados que respeten esa licencia y publiquen sus modificaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni equivalentes biologicos (por ejemplo, perplejidad de enmascarado o evaluaciones de ProteinGym). Los unicos valores numericos publicados son las distribuciones de probabilidad de los widgets de ejemplo, como el 0.346583 para leucina en la posicion enmascarada de la prion protein o el 0.290177 para alanina en la interleucina 10, que no constituyen un benchmark sistematico.

## Requisitos de hardware

- VRAM estimada en fp32: ~1,3 GB solo para pesos (332.945.317 parametros a 4 bytes).
- VRAM estimada en fp16 o bf16: ~0,67 GB para pesos, mas activaciones y overhead de inferencia; en la practica entre 1 y 2 GB segun longitud de secuencia y tamano de batch.
- VRAM estimada en int8: ~0,33 GB para pesos; cuantizaciones de 4 bits no estan documentadas para este checkpoint y requeririan conversion adicional.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM efectiva. Encajan RTX 3060, 3080, 4070, 4090, A10, L4, A100 y H100; en GPU de consumo cabe con holgura.
- No cabe en microcontroladores ni en entornos sin GPU con la misma comodidad, aunque en CPU es viable para inferencia por lotes con las secuencias tipicas de 100 a 600 residuos.
- Opciones de despliegue: la libreria `multimolecule` es la via nativa; con transformers o vLLM/TGI se requeriria mapear la arquitectura ESMC; llama.cpp y GGUF no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponibles; la model card no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| multimolecule/esmc-300m-step500k | 332.945.317 | no disponible | AGPL-3.0 | Hugging Face, libreria multimolecule |
| multimolecule/esmc-300m | ~300M (variante publicada) | no disponible | no disponible en la informacion dada | Hugging Face |
| multimolecule/esmc-600m | ~600M | no disponible | no disponible en la informacion dada | Hugging Face |
| multimolecule/esmc-6b | ~6B | no disponible | no disponible en la informacion dada | Hugging Face |
| biohub/ESMC-300M-step500k | ~300M | no disponible | no disponible en la informacion dada | Modelo base oficial de Biohub |

La comparativa directa es con el resto de la familia ESMC: este checkpoint es identico en arquitectura y parametros al modelo base de Biohub, diferenciandose por el paso de entrenamiento (500k) y por estar empaquetado para la libreria multimolecule. Frente a esmc-300m (version final), la model card advierte que los pesos no son los mismos; frente a 600M y 6B, este checkpoint es mas ligero y cabe en GPU de consumo, a costa de menor capacidad representacional.

## Limitaciones y advertencias

- Implementacion no oficial: la model card advierte explicitamente de que se trata de una implementacion no oficial del trabajo de Biohub; el repositorio de referencia es Biohub/esm. Aunque MultiMolecule ha verificado paridad de representaciones intermedias, el soporte y la actualizacion corren a cargo del equipo publicador en Hugging Face.
- Licencia AGPL-3.0: es una licencia copyleft fuerte. Cualquier uso en produccion, servicio en red o distribucion derivada obliga a liberar el codigo fuente bajo la misma licencia y a ofrecer el codigo a los usuarios del servicio. Requiere revision legal antes de adoptarlo en productos comerciales.
- Modelo biotico, no de lenguaje natural: no soporta idiomas, no genera texto libre ni codigo y no permite tool calling ni razonamiento conversacional. Aplicar instrucciones de chat o agentes no tiene sentido con este checkpoint.
- Riesgo de alucinacion en el sentido biologico: la prediccion de residuos es estadistica y puede devolver aminoacidos plausibles pero biologicamente incorrectos en posiciones inciertas, como muestran los ejemplos con tokens especiales `?` y `*` en los widgets del ebolavirus y el HPV.
- Sesgo de datos: la composicion del dataset no esta detallada; cualquier sesgo hacia organismos mayoritariamente secuenciados (bacterias, virus humanos comunes) es probable pero no cuantificado en la informacion disponible.
- Datos de evaluacion ausentes: no hay benchmarks publicados, por lo que no se puede cuantificar la calidad frente a alternativas como ESM-2 o la version final esmc-300m.
- Contexto maximo no especificado: se desconoce la longitud maxima de secuencia soportada; secuencias muy largas pueden requerir truncado o segmentacion.
- Formato y cuantizaciones no documentadas: no se describen GGUF, AWQ, GPTQ ni variantes cuantizadas del checkpoint, lo que limita despliegues fuera de PyTorch/safetensors.
- Cero descargas y cero likes en el momento de la consulta: el checkpoint acaba de publicarse (creado el 2026-12-28), por lo que la validacion por parte de la comunidad es todavia inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/multimolecule/esmc-300m-step500k
- Modelo base: https://huggingface.co/biohub/ESMC-300M-step500k
- Repositorio oficial ESMC (Biohub): https://github.com/Biohub/esm
- Paper: https://doi.org/10.64898/2026.06.03.729735
- Variante 300M: https://huggingface.co/multimolecule/esmc-300m
- Variante 600M: https://huggingface.co/multimolecule/esmc-600m
- Variante 6B: https://huggingface.co/multimolecule/esmc-6b
- Checkpoint 6B paso 250k: https://huggingface.co/multimolecule/esmc-6b-step250k
- Checkpoint 6B paso 500k: https://huggingface.co/multimolecule/esmc-6b-step500k
- Checkpoint 6B paso 750k: https://huggingface.co/multimolecule/esmc-6b-step750k
- Checkpoint 6B paso 1000k: https://huggingface.co/multimolecule/esmc-6b-step1000k
- Dataset UniRef (multimolecule): https://huggingface.co/datasets/multimolecule/uniref
- Dataset MGnify (multimolecule): https://huggingface.co/datasets/multimolecule/mgnify
- Dataset JGI (multimolecule): https://huggingface.co/datasets/multimolecule/jgi
