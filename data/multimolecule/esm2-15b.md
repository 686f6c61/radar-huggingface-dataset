# multimolecule/esm2-15b

## Resumen

ESM-2 es un modelo de lenguaje de proteinas de tipo encoder-only, disenado por Meta AI (Facebook Research) y entrenado de forma auto-supervisada sobre millones de secuencias de proteinas mediante un objetivo de modelado de lenguaje enmascarado (MLM). Esta ficha documenta la implementacion no oficial de la variante de 15.000 millones de parametros publicada por el equipo MultiMolecule en Hugging Face, con pesos en formato safetensors y libreria `multimolecule`.

El modelo resuelve el problema de obtener representaciones vectoriales densas de secuencias de aminoacidos que capturan informacion evolutiva y estructural util para tareas de biologia computacional: prediccion de estructura, anotacion funcional, diseno de proteinas y clasificacion de variantes. Su relevancia radica en que es una de las escalas mas grandes disponibles de ESM-2 (15B), lo que permite extraer representaciones de mayor calidad que las variantes de 650M o 3B, a costa de un coste computacional muy elevado.

La model card advierte explicitamente de que MultiMolecule no puede confirmar que las representaciones intermedias producidas coincidan con las de la implementacion oficial de `facebookresearch/esm`, por lo que conviene validar los resultados frente al repositorio original antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (familia ESM-2) |
| Parametros totales | 15.129.120.742 (15B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (la model card no especifica el maximo de tokens) |
| Tipos de cuantizacion | no disponible (repositorio en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no aplica: modelo de secuencias de aminoacidos, no de lenguaje natural |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

Arquitectura transformer de tipo encoder-only entrenada con objetivo de modelado de lenguaje enmascarado sobre secuencias de proteinas: el modelo predice el token de aminoacido enmascarado (`<mask>`) a partir del contexto de la secuencia. La model card no detalla el numero de capas, dimension oculta, cabezas de atencion ni el numero total de tokens de entrenamiento de esta variante concreta; la tabla de especificacion por variante aparece truncada en la informacion disponible.

El entrenamiento se realizo de forma auto-supervisada sobre el conjunto `multimolecule/uniref` (UniRef), segun los metadatos de la model card. Segun el articulo original de ESM-2 (Lin et al., *Science*, 2023), el modelo aprende representaciones de proteinas a escala evolutiva que permiten prediccion de estructura atomica. No se documentan en la informacion disponible detalles sobre RLHF, DPO ni tecnicas de decodificacion especulativa, que no aplican a un encoder MLM. El modelo emplea el token de mascara `<mask>` y la libreria `multimolecule` para su carga e inferencia.

## Capacidades

- Relleno de mascaras (fill-mask) en secuencias de proteinas: dado un contexto de aminoacidos con un residuo enmascarado, devuelve distribuciones de probabilidad sobre los aminoacidos posibles.
- Extraccion de representaciones (embeddings) de secuencias de proteinas para tareas posteriores de biologia computacional.
- Modelado de lenguaje enmascarado sobre secuencias de aminoacidos con token de mascara `<mask>`.
- Prediccion de residuos probables segun contexto evolutivo, util para anotacion y analisis de mutaciones.
- Capacidad multilingue: no aplica; el dominio es exclusivamente secuencias de proteinas.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible (no son capacidades propias de un encoder MLM de proteinas).
- Capacidades multimodales (vision, audio): no disponible.

## Casos de uso

- Prediccion de estructura de proteinas: usar las representaciones del modelo como entrada a cabezas de prediccion estructural afines a ESMFold, aprovechando que la variante de 15B captura senales evolutivas de mayor fidelidad que los modelos de 650M o 3B.
- Anotacion funcional de proteinas: extraer embeddings de secuencias y entrenar clasificadores ligeros para asignar familias o funciones a proteinas no caracterizadas.
- Analisis de variantes y mutaciones: enmascarar un residuo concreto y consultar la distribucion de probabilidad para estimar si una mutacion es probable segun el contexto evolutivo de la secuencia.
- Diseno computacional de proteinas: puntuar secuencias candidatas generadas por metodos de diseno mediante la probabilidad del modelo bajo MLM.
- Investigacion en biologia estructural: generar representaciones para clustering de secuencias homologas y analisis de relaciones evolutivas a gran escala.
- Filtrado de secuencias en pipelines metagenomicos: usar las probabilidades del modelo para descartar secuencias atipicas o mal anotadas antes de fases posteriores de analisis.
- Base para modelos afinados aguas abajo: servir de punto de partida para fine-tuning en tareas especificas de laboratorio cuando no se dispone de datos suficientes para entrenar desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye ejemplos cualitativos de fill-mask (por ejemplo, proteina prion con puntuacion de 0.865 para el aminoacido A en la mascara, o insulina con 0.979 para A), pero no tablas comparativas con metricas como MMLU, HumanEval o GSM8K, que no aplican a un modelo de proteinas. Tampoco se proporcionan resultados de benchmarks estandar de biologia computacional (por ejemplo, pLDDT en prediccion estructural) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 60,5 GB solo de pesos (tamano del repositorio documentado), mas activaciones, por lo que se recomiendan GPU con al menos 80 GB como A100 80GB o H100.
- En fp16 o bf16: alrededor de 30 GB de pesos, exploitable en A100 40GB/80GB, H100 o L40S; puede requerir tecnicas de offload de CPU si se dispone de menos VRAM.
- Cuantizacion a 8 bits: aproximadamente 15 GB de pesos; cuantizacion a 4 bits: en torno a 7,5-8 GB, lo que permitiria teoricamente ejecucion en GPU consumer de 16-24 GB como RTX 4090, aunque no se documentan pesos cuantizados oficiales en el repositorio.
- En consumer GPU: con fp16 no cabe en RTX 4090 (24 GB) sin offload ni cuantizacion; una GPU de 24 GB puede resultar insuficiente para la variante de 15B en precision media. Las variantes 650M, 150M, 35M y 8M de la misma familia son las opciones adecuadas para GPU consumer.
- Opciones de despliegue: libreria `multimolecule` (documentada en la model card) y PyTorch; no se documentan despliegues especificos con vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada. Dado el tamano de 15B y la necesidad de atencion cuadratica sobre secuencias largas, se esperan tiempos de inferencia elevados en comparacion con las variantes menores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| multimolecule/esm2-15b | 15B | no disponible | AGPL-3.0 | Hugging Face (repo de 60,5 GB) | Implementacion no oficial de ESM-2 |
| multimolecule/esm2-3b | 3B | no disponible | no disponible en la info | Hugging Face | Misma familia, menor escala |
| multimolecule/esm2-650m | 650M | no disponible | no disponible en la info | Hugging Face | Version mas extendida de ESM-2 |
| facebookresearch/esm (oficial) | incluye variantes hasta 15B | no disponible | no disponible en la info | GitHub oficial | Repositorio de referencia de Meta AI |

La comparativa se limita a variantes de la misma familia; no se dispone en la informacion proporcionada de modelos comparables de otros autores (por ejemplo, ProtBert o ProGen) con datos que permitan una comparacion rigurosa. No se detallan metricas de rendimiento para ninguna de las variantes.

## Limitaciones y advertencias

- Implementacion no oficial: la propia model card advierte de que el equipo MultiMolecule no puede confirmar que las representaciones intermedias coincidan con las de la implementacion oficial de `facebookresearch/esm`; conviene validar frente al repositorio original.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte, relevantes si el modelo se integra en software distribuido o en servicios en red; puede no ser adecuada para uso comercial cerrado sin revision legal.
- Sesgos conocidos: el modelo se entrena sobre UniRef, por lo que su rendimiento puede estar sesgado hacia secuencias y organismos sobrerrepresentados en esa base de datos.
- Riesgo de alucinacion: en el contexto de fill-mask, el modelo puede asignar probabilidades altas a aminoacidos plausibles pero incorrectos en contextos poco representados o con dominios proteicos raros.
- Limitaciones de contexto: la longitud maxima de secuencia no esta documentada en la informacion disponible; los ejemplos de la model card muestran secuencias de hasta varios centenares de residuos, pero no se especifica el limite oficial.
- No apto para lenguaje natural: las capacidades de texto, codigo, tool calling o agentes no aplican a este modelo.
- Coste computacional elevado: 15B parametros y un repositorio de 60,5 GB hacen inviable el despliegue en infraestructura consumer sin cuantizacion ni offload, y la cuantizacion no esta documentada oficialmente.
- Sin datos de benchmarks: no hay metricas publicadas en la informacion disponible para estimar su mejora frente a variantes como 3B o 650M en tareas concretas.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/multimolecule/esm2-15b
- Variantes de la familia ESM-2 en MultiMolecule: https://huggingface.co/multimolecule/esm2-3b, https://huggingface.co/multimolecule/esm2-650m, https://huggingface.co/multimolecule/esm2-150m, https://huggingface.co/multimolecule/esm2-35m, https://huggingface.co/multimolecule/esm2-8m
- Repositorio oficial de ESM-2 (Meta AI): https://github.com/facebookresearch/esm
- Articulo original de ESM-2 (Lin et al., *Science*, 2023): https://doi.org/10.1126/science.ade2574
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/multimolecule/uniref
