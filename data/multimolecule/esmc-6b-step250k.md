# multimolecule/esmc-6b-step250k

## Resumen

ESMC-6B-step250k es un checkpoint intermedio del estudio de escalado de ESM Cambrian (ESMC), un modelo de lenguaje de proteinas encoder-only de 6.351.866.917 parametros entrenado con objetivo de masked language modeling (MLM) sobre miles de millones de secuencias proteicas. El modelo original lo desarrolla Biohub (equipo de Alexander Rives, Roshan Rao, Zeming Lin y otros), y esta ficha corresponde a una reimplementacion no oficial publicada por el equipo de MultiMolecule, que ha verificado que las representaciones intermedias coinciden con la implementacion original.

La relevancia de este checkpoint concreto es que se trata de una instantanea intermedia (250.000 pasos de entrenamiento) del modelo de 6B dentro del estudio de escalado de ESMC, lo que permite analizar el comportamiento del modelo a lo largo del entrenamiento y comparar curvas de aprendizaje por tamano. El modelo resuelve la tarea de fill-mask sobre secuencias de aminoacidos y genera embeddings de proteinas reutilizables para tareas descendentes como prediccion de estructura, anotacion funcional o diseno de variantes.

El repositorio ocupa 50,8 GB en el Hub, se distribuye en formato safetensors junto con pesos de PyTorch, y usa la libreria `multimolecule`. La licencia es AGPL-3.0, lo que condiciona su uso en productos derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-only transformer (protein language model, tipo ESM) |
| Parametros totales | 6.351.866.917 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors y PyTorch; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | no disponible (el modelo opera sobre secuencias de proteinas, no sobre lenguaje natural) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y PyTorch (repo de 50,8 GB) |

## Arquitectura y entrenamiento

ESMC es un modelo de lenguaje de proteinas encoder-only, es decir, un transformer bidireccional entrenado de forma auto-supervisada con objective de masked language modeling: se enmascara un token de aminoacido con `<mask>` y el modelo predice el residuo a partir del contexto de la secuencia. El vocabulario incluye los aminoacidos estandar y tokens especiales; en los ejemplos de la model card aparecen predicciones con residuos como `J` (leucina o isoleucina) y `*` (codon de parada).

El checkpoint corresponde al paso 250.000 del estudio de escalado de ESMC a 6B de parametros. Los centros de datos declarados en la model card son `multimolecule/uniref`, `multimolecule/mgnify` y `multimolecule/jgi`, es decir, agregados publicos de secuencias proteicas (UniRef, MGnify y JGI). La model card no detalla el numero de tokens vistos, la composicion exacta del dataset, ni si se aplicaron fases de RLHF, DPO o ajuste supervisado. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o attention linear; la citada verificacion por parte de MultiMolecule indica que las representaciones intermedias coinciden con la implementacion oficial de Biohub.

## Capacidades

- Prediccion de tokens enmascarados (fill-mask) sobre secuencias de proteinas.
- Generacion de representaciones intermedias por residuo y por secuencia, utiles como features para tareas descendentes.
- Modelado de contexto de proteinas mediante atencion bidireccional.
- Probabilidad y ranking de variantes aminoacidicas puntuales (puntaciones de sustituccion, de interes en diseno y analisis de variantes).
- Ejemplos de la model card cubren proteins humanas y virales: proteina prion (grupo sanguineo Kanno), interleucina 10, Zaire ebolavirus, SARS coronavirus, insulina, CDKN2A y E6 del virus del papiloma humano tipo 16.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Anotacion funcional de proteinas: extraer embeddings de residuo y de secuencia para alimentar clasificadores de familia funcional, localizacion subcelular o union a ligandos, aprovechando las representaciones preentrenadas del modelo.
- Priorizacion de variantes en estudios geneticos: usar las puntuaciones de verosimilitud de la secuencia mutante frente a la nativa para ordenar variantes de efecto desconocido en genes candidatos.
- Analisis de patogenicidad de mutaciones virales: los ejemplos de SARS-CoV, ebolavirus y VPH-16 en la model card muestran el uso para predecir el impacto de sustituciones en epitopos y proteinas virales.
- Prediccion de estructura como feature extractor: combinar los embeddings de ESMC con cabezas de prediccion o con modelos estructurales para introducir informacion evolutiva en pipelines de plegamiento.
- Diseno de proteinas mediante fill-mask: enmascarar posiciones de una secuencia parental y muestrear sustituciones candidatas para cribado in silico antes de sintesis.
- Investigacion de escalado y ablaciones: al ser un checkpoint intermedio del estudio de 6B, sirve para comparar rendimiento frente a los checkpoints de 500k, 750k y 1000k pasos en una misma tarea de evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos cuantitativos de rendimiento que aparecen en la model card son las probabilidades de los ejemplos de fill-mask, por ejemplo: en insulina, la posicion enmascarada se predice como alanina con 0,871326 de probabilidad; en CDKN2A, como alanina con 0,472252; en la proteina prion, como leucina con 0,369068. No hay MMLU, HumanEval, GSM8K ni metricas de evaluacion proteica (como MMP, PPL o accuracy en tareas descendentes).

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): aproximadamente 12,7 GB solo de pesos (2 bytes por parametro), mas activaciones y cache de atencion; en la practica, del orden de 16-24 GB para secuencias cortas y mas para secuencias proteicas largas.
- VRAM estimada en fp32: aproximadamente 25,4 GB de pesos, fuera del alcance de GPUs de consumo.
- En cuantizacion de 8 bits se situaria en torno a 6-7 GB de pesos y en 4 bits en torno a 3-4 GB, aunque la model card no publica cuantizaciones oficiales ni resultados de calidad para ellas.
- GPU recomendadas: A100 40GB/80GB, H100 o H200 para inferencia en precision completa con secuencias largas; RTX 4090 (24 GB) es la consumer GPU mas realista para bf16 con lotes pequenos.
- Consumer GPU: cabe en RTX 4090 (24 GB) en bf16 y en GPUs de 16 GB solo con cuantizacion. No cabe en GPUs de 8 GB sin cuantizacion agresiva.
- Opciones de despliegue: la libreria nativa es `multimolecule` con `pipeline_tag: fill-mask`; al ser un modelo encoder-only, el camino natural es inferencia PyTorch/Hugging Face Transformers. vLLM, llama.cpp, Ollama y TGI no estan documentados para este checkpoint en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| multimolecule/esmc-6b-step250k | 6.351.866.917 | no disponible | MLM de proteinas (fill-mask) | AGPL-3.0 | Hub (MultiMolecule), checkpoint intermedio |
| multimolecule/esmc-6b | no disponible en esta ficha | no disponible | MLM de proteinas | AGPL-3.0 segun la model card | Hub (MultiMolecule) |
| multimolecule/esmc-600m | no disponible en esta ficha | no disponible | MLM de proteinas | AGPL-3.0 segun la model card | Hub (MultiMolecule) |
| multimolecule/esmc-300m | no disponible en esta ficha | no disponible | MLM de proteinas | AGPL-3.0 segun la model card | Hub (MultiMolecule) |
| biohub/ESMC-6B-step250k | no disponible en esta ficha | no disponible | MLM de proteinas | no disponible en esta ficha | Hub (Biohub), modelo base oficial |

Las alternativas de la misma familia son los otros checkpoints del estudio de escalado de ESMC (500k, 750k, 1000k pasos) y los modelos de 300M y 600M. La model card advierte que los checkpoints de 300M y 600M a 1.500.000 pasos tienen pesos distintos de los modelos esmc-300m y esmc-600m publicados aparte.

## Limitaciones y advertencias

- Checkpoint intermedio: es el paso 250.000 de un estudio de escalado, no necesariamente la version final de mejor calidad; para produccion conviene evaluar los checkpoints posteriores.
- Licencia AGPL-3.0: impone obligaciones de copyleft que afectan a la distribucion de obras derivadas y al uso en servicios de red en determinados casos; requiere revision legal antes de uso comercial.
- Implementacion no oficial: la model card la publica el equipo de MultiMolecule, no Biohub. Aunque MultiMolecule afirma haber verificado la equivalencia de representaciones intermedias, no es una publicacion oficial del autor original.
- Dominio restringido: modela secuencias de proteinas y no lenguaje natural; cualquier uso fuera de bioinformatica (generacion de texto, codigo, agentes) no esta soportado.
- Riesgo de alucinacion en el sentido de predicciones de residuos con probabilidades mal calibradas, especialmente en posiciones poco conservadas o en proteinas fuera de la distribucion de UniRef, MGnify y JGI.
- Sin documentacion de contexto maximo ni de las limitaciones de longitud de secuencia, lo que complica planificar el despliegue con proteinas largas.
- Sesgos de los datos de entrenamiento: la composicion de UniRef, MGnify y JGI esta sesgada hacia organismos y familias mejor secuenciados, lo que puede degradar el rendimiento en proteinas poco representadas.
- No se documentan cuantizaciones oficiales ni metricas de rendimiento en tareas descendentes, con lo que no es posible fijar expectativas cuantitativas de calidad.
- Tamano del repo de 50,8 GB: requiere almacenamiento y ancho de banda considerables para su descarga y versionado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/multimolecule/esmc-6b-step250k
- Modelo base oficial: https://huggingface.co/biohub/ESMC-6B-step250k
- Variante esmc-6b: https://huggingface.co/multimolecule/esmc-6b
- Variante esmc-600m: https://huggingface.co/multimolecule/esmc-600m
- Variante esmc-300m: https://huggingface.co/multimolecule/esmc-300m
- Checkpoint 500k: https://huggingface.co/multimolecule/esmc-6b-step500k
- Checkpoint 750k: https://huggingface.co/multimolecule/esmc-6b-step750k
- Checkpoint 1000k: https://huggingface.co/multimolecule/esmc-6b-step1000k
- Repositorio oficial de ESMC (Biohub): https://github.com/Biohub/esm
- Paper: Language Modeling Materializes a World Model of Protein Biology: https://doi.org/10.64898/2026.06.03.729735
