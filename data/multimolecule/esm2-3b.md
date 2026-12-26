# multimolecule/esm2-3b

## Resumen

ESM-2 3B es un modelo de lenguaje de proteinas de tipo encoder-only, entrenado con el objetivo de modelado de lenguaje enmascarado (MLM) sobre millones de secuencias de aminoacidos. Pertenece a la familia ESM-2 (Evolutionary-scale prediction of atomic-level protein structure with a language model), desarrollada originalmente por Zeming Lin, Halil Akin, Roshan Rao, Brian Hie y colaboradores, y esta ficha corresponde a una implementacion no oficial publicada por el equipo de MultiMolecule en Hugging Face.

El modelo aprende representaciones de proteinas prediciendo tokens de aminoacidos enmascarados a partir del contexto de la secuencia. Con 2.839.015.910 parametros (aproximadamente 3 mil millones), es una de las variantes grandes de la familia ESM-2, junto con versiones de 15B, 650M, 150M, 35M y 8M. Su relevancia actual reside en que permite extraer embeddings de alta calidad para tareas de biologia computacional, diseno de proteinas, prediccion de estructura y anotacion funcional, compitiendo con alternativas como ProtBERT o ProtT5.

Al estar empaquetado en la libreria `multimolecule` con pesos en `safetensors` y pipeline `fill-mask`, se presenta como una opcion practica para investigadores que quieren integrar modelos de proteinas en flujos de trabajo con la API de Transformers sin depender del repositorio original de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (bidireccional), estilo BERT/ESM |
| Parametros totales | 2.839.015.910 (aproximadamente 3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la model card esta truncada; la familia ESM-2 original usa hasta 1022 tokens) |
| Tipos de cuantizacion | No disponible (no se documenta en la informacion proporcionada) |
| Idiomas soportados | No aplica: modelo de secuencias de proteinas (lenguaje de aminoacidos) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

ESM-2 es un modelo encoder-only de tipo transformer bidireccional, disenado especificamente para secuencias de proteinas. A diferencia de los modelos de lenguaje de texto, opera sobre un vocabulario de aminoacidos (incluyendo simbolos especiales como `<mask>`) y aprende representaciones mediante prediccion de tokens enmascarados. La variante de 3B forma parte de una familia que escala en profundidad y anchura, con la version de 15B como tamano maximo.

El entrenamiento se realizo de forma autocontrolada sobre el dataset `multimolecule/uniref`, que recoge millones de secuencias de proteinas de UniRef (base de datos de UniProt). Al tratarse de un modelo de la familia ESM-2, la innovacion clave original fue el entrenamiento a escala evolutiva sobre un corpus masivo de proteinas, lo que permite capturar patrones estructurales y funcionales a partir de la coocurrencia de aminoacidos. La informacion proporcionada no detalla el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO (objetivos propios de modelos de texto y no de un MLM de proteinas); estos datos no estan disponibles en la model card de esta ficha.

Es importante senalar que esta version es una implementacion no oficial del equipo de MultiMolecule, y la propia model card advierte de que no se ha podido confirmar que las representaciones intermedias coincidan exactamente con la implementacion original de Meta (facebookresearch/esm).

## Capacidades

- Prediccion de aminoacidos enmascarados (fill-mask) en secuencias de proteinas.
- Extraccion de embeddings de proteina (representaciones por residuo y por secuencia) para tareas posteriores.
- Clasificacion de secuencias de proteinas (familia, funcion, localizacion) mediante cabezales derivados.
- Prediccion de propiedades estructurales y funcionales a partir de representaciones.
- Puntuacion de variantes y mutaciones mediante log-verosimilitudes.
- Soporte de tool calling / function calling: no aplica (modelo especifico de proteinas, no de chat ni agentes).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no aplica; el modelo opera sobre un lenguaje de aminoacidos.
- Capacidad especial: pipeline `fill-mask` con `mask_token` `<mask>` y etiquetas de salida correspondientes a aminoacidos.

## Casos de uso

- **Prediccion de variantes y mutagenesis computacional**: el modelo permite evaluar el efecto de un cambio de aminoacido comparando la probabilidad asignada a la secuencia mutada frente a la original; es adecuado porque captura dependencias de contexto preservadas en las proteinas naturales.
- **Anotacion funcional de proteinas**: usando los embeddings generados como entrada a un clasificador, se puede predecir familia, localizacion celular o funcion de una secuencia; la ventaja frente a modelos pequenos es la mayor fidelidad de las representaciones.
- **Extraccion de caracteristicas para pipeline de biologia computacional**: se puede usar como backbone congelado o fine-tuneado para tareas de clasificacion y regresion, integrandose en flujos con la libreria multimolecule y `transformers`.
- **Estimacion de plausibilidad de secuencias**: el modelo puede puntuar secuencias generadas por metodos de diseno de proteinas, sirviendo como filtro antes de la validacion experimental.
- **Prediccion de restricciones estructurales**: las representaciones bidireccionales permiten alimentar modelos de contacto y de prediccion de estructura, dado que capturan patrones de coevolucion de aminoacidos.
- **Investigacion en bioinformatica comparativa**: analisis de conservacion y variabilidad entre secuencias homologas, usando la probabilidad de cada posicion para medir probabilidad de mutacion.
- **Fine-tuning especifico de dominio**: ajuste sobre datasets de patogenos virales (como los ejemplos de la model card: prion, interleucina 10, ebolavirus, SARS-CoV, insulina) para tareas biomedicas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card proporcionada esta truncada (se corta en la tabla de especificaciones al inicio de la fila E) y no incluye datos de evaluacion comparativa como MMLU, HumanEval o GSM8K (que, por otra parte, no son aplicables a un modelo de proteinas). Tampoco se ofrecen metricas de perplejidad, exactitud en fill-mask ni resultados en tareas de prediccion de estructura.

## Requisitos de hardware

- **VRAM estimada para inferencia (FP16)**: aproximadamente 5,7 GB solo para pesos (2.839.015.910 parametros x 2 bytes), mas el overhead de activaciones y memoria de trabajo; en la practica se recomienda entre 8 y 12 GB de VRAM para secuencias cortas.
- **VRAM estimada en cuantizacion**: no disponible en la informacion proporcionada (no se documentan cuantizaciones GGUF ni int8/int4 para esta version).
- **GPU recomendadas**: NVIDIA A100, H100 o L40S para produccion y secuencias largas; RTX 4090 o RTX A6000 como alternativas de gama alta para investigacion.
- **Cabe en consumer GPU**: si, en GPUs con 8-16 GB de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090) para inferencia en FP16 con secuencias moderadas; en GPUs de 8 GB podria requerir precision reducida o procesar en lotes pequenos.
- **Opciones de despliegue**: la libreria `multimolecule` es la via oficial para esta ficha; tambien es posible usar `transformers` si la implementacion de arquitectura esta incluida en la version instalada. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (modelos encoder-only, no autoregresivos, no estan soportados por los motores de generacion habituales).
- **Latencia y throughput estimados**: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| multimolecule/esm2-3b (esta ficha) | 2.839.015.910 | No disponible | AGPL-3.0 | Hugging Face (implementacion no oficial) |
| multimolecule/esm2-15b | 15B | No disponible | No disponible en la informacion | Hugging Face |
| multimolecule/esm2-650m | 650M | No disponible | No disponible en la informacion | Hugging Face |
| multimolecule/esm2-150m | 150M | No disponible | No disponible en la informacion | Hugging Face |
| facebookresearch/esm (ESM-2 oficial, 3B) | 3B | 1022 tokens (version oficial) | No disponible en la informacion | GitHub oficial |

La comparativa mas natural es con las demas variantes de la propia familia ESM-2 en Multimolecule: la de 15B ofrece mayor capacidad pero exige mucho mas hardware, mientras que 650M, 150M, 35M y 8M son mas ligeras y adecuadas para entornos con menos recursos. Frente a la implementacion oficial de Meta en `facebookresearch/esm`, esta ficha es una reimplementacion no verificada respecto a la equivalencia de representaciones intermedias.

## Limitaciones y advertencias

- **Implementacion no oficial**: la model card advierte explicitamente de que el equipo de MultiMolecule no ha podido confirmar que las representaciones intermedias coincidan con la implementacion original de ESM-2.
- **Licencia AGPL-3.0**: licencia copyleft fuerte; su uso en servicios en red obliga a publicar el codigo fuente del servicio modificado. Es una restriccion importante para uso comercial sin asesoria legal.
- **Sesgos**: entrenado sobre UniRef; puede reflejar sesgos en la composicion de secuencias de la base de datos (dominancia de organismos modelo y proteinas bien estudiadas).
- **Riesgo de alucinacion**: como MLM, no genera texto libre, pero puede asignar probabilidades altas a aminoacidos plausibles en contextos poco representados en el entrenamiento.
- **Longitud de contexto**: no documentada en esta ficha; las secuencias largas pueden requerir truncamiento, y la version oficial de ESM-2 limita a 1022 tokens.
- **Idioma**: no aplica; el modelo no procesa texto en lenguaje natural, solo secuencias de aminoacidos.
- **Caveat para produccion**: al no estar documentadas cuantizaciones ni soporte en motores de generacion, el despliegue en produccion requiere investigacion adicional para optimizar latencia y memoria.
- **Datos incompletos**: la model card esta truncada; faltan hiperparametros de entrenamiento, numero de tokens y detalles de composicion del dataset.

## Enlaces

- Hugging Face: https://huggingface.co/multimolecule/esm2-3b
- Paper original: https://doi.org/10.1126/science.ade2574
- Repositorio oficial de ESM-2: https://github.com/facebookresearch/esm
- Variante de 15B: https://huggingface.co/multimolecule/esm2-15b
- Variante de 650M: https://huggingface.co/multimolecule/esm2-650m
- Variante de 150M: https://huggingface.co/multimolecule/esm2-150m
- Variante de 35M: https://huggingface.co/multimolecule/esm2-35m
- Variante de 8M: https://huggingface.co/multimolecule/esm2-8m
