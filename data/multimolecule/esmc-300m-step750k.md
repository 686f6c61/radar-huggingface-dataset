# multimolecule/esmc-300m-step750k

## Resumen

ESMC-300M-step750k es un modelo de lenguaje de proteinas de tipo encoder-only, publicado por el equipo MultiMolecule como implementacion no oficial de ESM Cambrian (ESMC) de Biohub. Concretamente, es el checkpoint intermedio de 300 millones de parametros de un estudio de escalado, capturado en el paso 750.000 de entrenamiento. Su proposito es aprender representaciones de secuencias de aminoacidos mediante modelado de lenguaje enmascarado (MLM), prediciendo tokens de aminoacidos ocultos a partir del contexto de la secuencia.

El modelo se distribuye en la libreria `multimolecule` con pesos en safetensors, bajo la tarea `fill-mask` orientada a proteinas. Con 332.945.317 parametros registrados en los metadatos del Hub y un tamano de repositorio de 2,7 GB, esta pensado para experimentacion academica e investigacion en biologia computacional (prediccion de estructura, anotacion funcional, diseno de proteinas) y no para uso comercial directo, dada su licencia AGPL-3.0.

Su relevancia actual reside en que permite reproducir las representaciones intermedias del modelo original de Biohub y disponer de un checkpoint de tamano contenido, utilizable en GPUs de una sola unidad, dentro de una familia que escala hasta 6.000 millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (familia ESM Cambrian) |
| Parametros totales | 332.945.317 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no aplica: secuencias de proteinas (alfabeto de aminoacidos); "idiomas" no disponibles |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (libreria `multimolecule`, framework PyTorch) |

Otros datos del repositorio: ID `multimolecule/esmc-300m-step750k`, modelo base `biohub/ESMC-300M-step750k`, pipeline `fill-mask`, token enmascarado `<mask>`, descargas 0 y likes 0 en el momento de la consulta, creado el 2026-12-28.

## Arquitectura y entrenamiento

El modelo es un encoder-only de proteinas: un transformer bidireccional entrenado de forma autosupervisada para predecir aminoacidos enmascarados (objetivo MLM), de modo que las representaciones internas capturan contexto estructural y funcional de la secuencia. Segun la model card, el equipo de MultiMolecule ha verificado que las representaciones intermedias producidas coinciden con las de la implementacion original de Biohub.

El entrenamiento se realizo sobre miles de millones de secuencias de proteinas, con los datasets citados en la ficha: `multimolecule/uniref`, `multimolecule/mgnify` y `multimolecule/jgi`. El checkpoint corresponde al paso 750.000 de un estudio de escalado; Biohub publico 14 checkpoints de dicho estudio. Este modelo es una reimplementacion no oficial del trabajo "Language Modeling Materializes a World Model of Protein Biology" (Candido, Hayes, Derry, Rao, Lin, Rives et al.), cuyo repositorio oficial es `Biohub/esm`. No se dispone de detalles sobre el numero exacto de tokens, la composicion porcentual del dataset ni sobre la existencia de fases de RLHF o DPO, que en un modelo MLM de proteinas no serian de aplicacion directa.

## Capacidades

- Prediccion de aminoacidos enmascarados (`fill-mask`) sobre secuencias de proteinas: el modelo rellena el token `<mask>` con la distribucion de aminoacidos mas probable dado el contexto.
- Extraccion de representaciones (embeddings) por token y de secuencia para tareas downstream de biologia computacional.
- Aplicable a clasificacion de secuencias, prediccion de propiedades funcionales y deteccion de variantes o mutaciones, mediante fine-tuning sobre los embeddings.
- Manejo del alfabeto ampliado de aminoacidos: en los ejemplos de la model card aparecen predicciones para `J` (leucina o isoleucina) y `U` (selenocisteina), ademas de los 20 aminoacidos estandar.
- Tarea especifica de proteina (`sequence_type: Protein`), no orientada a texto natural ni a instrucciones en lenguaje natural.
- No hay documentacion disponible sobre soporte de tool calling, agentes, razonamiento multi-paso, vision, audio, modo de pensamiento ni otras capacidades generativas.

## Casos de uso

- Anotacion y completado de secuencias de proteinas: dado un fragmento con un residuo desconocido o enmascarado, el modelo devuelve el ranking de aminoacidos candidatos, como ilustran los ejemplos de la model card (proteina prion, interleucina 10, Ebola, SARS, insulina, CDK2A, HPV16 E6).
- Prediccion del efecto de mutaciones: enmascarando la posicion de interes se obtiene la probabilidad de cada aminoacido; una mutacion cuya probabilidad es muy baja frente a la referencia puede priorizarse para validacion experimental.
- Extraccion de embeddings para clasificacion de familias proteicas: usando las representaciones del encoder como caracteristicas de entrada en un clasificador supervisado (por ejemplo, familia Pfam o localizacion subcelular).
- Prediccion de estructura de proteinas como componente de pipelines tipo ESMFold: las representaciones de un encoder ESM se emplean historicamente como entrada de modulos de prediccion estructural; este checkpoint de 300M permite experimentar a menor coste computacional.
- Fine-tuning en tareas de diseno y filtrado de proteinas: el modelo sirve de inicializacion para modelos que puntuan secuencias generadas por algoritmos de diseno, descartando candidatos con baja verosimilitud.
- Reproduccion de experimentos de escalado: al ser un checkpoint intermedio (750k pasos) de la familia ESMC, permite analizar la evolucion de las representaciones y comparar con los checkpoints de 250k, 500k y 1000k.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye ejemplos cualitativos del pipeline `fill-mask` con sus probabilidades por aminoacido (por ejemplo, para la insulina en la posicion enmascarada: L 0,428125, A 0,189031, G 0,13657, P 0,045756, V 0,040942).

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa: en torno a 1,4-1,6 GB solo para pesos en fp32 (333M parametros x 4 bytes), mas activaciones; con fp16/bf16, unos 0,7 GB de pesos. Con lotes pequeños y secuencias de longitud moderada, cabe holgadamente por debajo de 4 GB.
- GPU recomendadas: cualquier GPU profesional o de consumo con al menos 8 GB de VRAM; encaja sin problemas en una RTX 4090, RTX 3090, RTX 4080, A100, H100 o L4. Para secuencias muy largas conviene una GPU con mas memoria (A100 40/80 GB, H100).
- Cabe en GPU de consumo: si; con 0,7-1,6 GB de pesos en fp16/fp32, una RTX 3060 de 12 GB o incluso tarjetas de 6-8 GB son suficientes para inferencia con longitudes de secuencia usuales.
- Opciones de despliegue: inferencia en PyTorch con la libreria `multimolecule` (la libreria declarada en el repositorio). No hay en la informacion disponible variantes GGUF ni confirmacion de soporte en vLLM, llama.cpp, Ollama o TGI; al ser un encoder bidireccional y no un modelo causal, el soporte en esos motores es poco habitual.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| multimolecule/esmc-300m-step750k | 332.945.317 | no disponible | Protein MLM (fill-mask) | AGPL-3.0 | Hub, libreria `multimolecule` |
| multimolecule/esmc-300m | ~300M | no disponible | Protein MLM (fill-mask) | AGPL-3.0 | Hub |
| multimolecule/esmc-600m | ~600M | no disponible | Protein MLM (fill-mask) | AGPL-3.0 | Hub |
| multimolecule/esmc-6b | ~6B | no disponible | Protein MLM | AGPL-3.0 | Hub |
| biohub/ESMC-300M-step750k | 300M | no disponible | Protein MLM (original) | no disponible | Hub |

Nota: segun la model card, los checkpoints de 300M y 600M de 1.500.000 pasos tienen pesos distintos de los modelos `esmc-300m` y `esmc-600m`. No se dispone de datos de rendimiento comparativo entre variantes.

## Limitaciones y advertencias

- Es una implementacion no oficial: la model card ha sido redactada por MultiMolecule, no por el equipo que entreno ESMC, aunque se indica que las representaciones intermedias coinciden con la implementacion original.
- Licencia AGPL-3.0: impone obligaciones de copyleft incluso sobre el uso en red, lo que puede resultar inadecuado para productos comerciales cerrados.
- Modelo unicamente de proteinas: no procesa texto en lenguaje natural, codigo ni otros dominios; no hay capacidades de generacion autoregresiva, solo prediccion de tokens enmascarados.
- Riesgo de alucinacion en sentido biologico: la prediccion de aminoacidos es probabilistica y no constituye evidencia experimental; cualquier prediccion debe validarse con datos biologicos.
- Sesgos de datos: el rendimiento depende de la sobrerrepresentacion de familias proteicas en UniRef, MGnify y JGI; proteinas raras, de origen sintetico o con aminoacidos no canonicos pueden estar peor modeladas.
- No se documentan sesgos especificos ni evaluaciones de robustez en la informacion disponible.
- Longitud de contexto no documentada en la ficha; deben consultarse los hiperparametros de la configuracion del repositorio antes de usarlo con secuencias largas.
- Al ser un checkpoint intermedio de un estudio de escalado, puede obtener resultados inferiores a los checkpoints finales de la misma familia; use las variantes finales de 300M o 600M si busca el mejor rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/multimolecule/esmc-300m-step750k
- Modelo base: https://huggingface.co/biohub/ESMC-300M-step750k
- Variante esmc-6b: https://huggingface.co/multimolecule/esmc-6b
- Variante esmc-600m: https://huggingface.co/multimolecule/esmc-600m
- Variante esmc-300m: https://huggingface.co/multimolecule/esmc-300m
- Checkpoints de escalado: https://huggingface.co/multimolecule/esmc-6b-step250k, https://huggingface.co/multimolecule/esmc-6b-step500k, https://huggingface.co/multimolecule/esmc-6b-step750k, https://huggingface.co/multimolecule/esmc-6b-step1000k
- Paper citado (DOI): https://doi.org/10.64898/2026.06.03.729735
- Repositorio oficial de ESMC: https://github.com/Biohub/esm
- Datasets: https://huggingface.co/datasets/multimolecule/uniref, https://huggingface.co/datasets/multimolecule/mgnify, https://huggingface.co/datasets/multimolecule/jgi
