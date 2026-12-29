# multimolecule/esm2-3b

## Resumen

ESM-2 es un modelo de lenguaje de proteinas encoder-only desarrollado originalmente por Meta AI (repositorio facebookresearch/esm) y reempaquetado de forma no oficial por el equipo de MultiMolecule para su libreria `multimolecule`. Concretamente, `multimolecule/esm2-3b` es la variante de 3.000 millones de parametros (2.839.015.910 segun los metadatos del Hub) del modelo presentado en el articulo "Evolutionary-scale prediction of atomic-level protein structure with a language model" (Lin, Akin, Rao, Hie et al., Science, 2022).

El modelo resuelve un problema de modelado de lenguaje enmascarado (masked language modeling, MLM) sobre secuencias de aminoacidos: dado un contexto de residuos, predice los tokens enmascarados (etiqueta `<mask>`). Aunque su tarea directa es `fill-mask`, su valor principal es generar representaciones contextuales de proteinas que sirven como backbone para tareas downstream como prediccion de estructura, anotacion funcional, prediccion de variantes o diseno de proteinas.

Es relevante ahora porque MultiMolecule ha reimplementado y verificado los checkpoints de ESM-2 dentro de su ecosistema (PyTorch y safetensors), lo que facilita su uso en pipelines modernos de biologia computacional sin depender del codigo original. La ficha se publica como referencia tecnica de una variante de gran tamano (3B) en un repositorio con licencia AGPL-3.0 y un tamano de 11,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (ESM-2), segun la descripcion del modelo original |
| Parametros totales | 2.839.015.910 (aproximadamente 3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No aplica: modelo de secuencias de proteinas (aminoacidos), no de lenguaje natural |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

ESM-2 es un modelo transformer encoder-only entrenado de forma auto-supervisada sobre millones de secuencias de proteinas con objetivo de masked language modeling: el modelo predice los tokens de aminoacidos enmascarados a partir del contexto de la secuencia. La informacion disponible confirma que el checkpoint `multimolecule/esm2-3b` produce las mismas representaciones intermedias que la implementacion oficial de `facebookresearch/esm`, segun la verificacion del equipo MultiMolecule. La model card se interrumpe en la tabla de especificaciones de variantes (capas, tamano oculto, cabezas, tamano intermedio, FLOPs, MACs y maximo numero de tokens), por lo que esos datos concretos para la variante 3B no estan disponibles en la informacion proporcionada.

El conjunto de datos declarado es `multimolecule/uniref`, que corresponde al corpus UniRef empleado en el entrenamiento de ESM-2. No se dispone en la informacion proporcionada de detalles adicionales sobre numero de tokens, composicion del dataset, ni sobre si hubo fases de RLHF o DPO (en un modelo encoder-only de MLM no son de aplicacion habitual). Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Modelado de lenguaje enmascarado sobre secuencias de proteinas: predice aminoacidos en posiciones enmascaradas con la etiqueta `<mask>`.
- Generacion de representaciones contextuales por residuo y por secuencia, utiles como embedding de proteinas.
- Tarea de pipeline declarada: `fill-mask` con `sequence_type: Protein`.
- Los ejemplos de la model card muestran predicciones sobre proteinas reales: proteina prion (grupo sanguineo Kanno), interleucina 10, virus del Ebola Zaire, SARS coronavirus, insulina, inhibidor de quinasa dependiente de ciclina 2A y E6 del papilomavirus humano tipo 16.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no aplica (secuencias de aminoacidos).
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Prediccion de residuos faltantes o mutados: enmascarar una posicion de una secuencia de proteina y usar `fill-mask` para obtener la distribucion de aminoacidos probables; util en analisis de variantes y en validacion de anotaciones de secuencia.
- Anotacion funcional mediante embeddings: extraer representaciones por residuo o por secuencia y entrenar clasificadores ligeros para funciones enzimaticas, localizacion subcelular o familias de proteinas.
- Prediccion de estructura de proteinas: las representaciones del encoder alimentan cabezas de prediccion estructural, en linea con el articulo original de ESM-2 sobre prediccion a escala atomica.
- Filtrado y puntuacion de secuencias generadas: puntuar la verosimilitud de secuencias candidatas producidas por modelos generativos de proteinas para descartar disenos improbables antes de sintesis.
- Analisis de variantes patogenicas: comparar la probabilidad asignada por el modelo a la secuencia de referencia frente a la variante para priorizar mutaciones candidatas.
- Investigacion en biologia computacional: usar el modelo como backbone preentrenado para fine-tuning en tareas especificas de laboratorio con conjuntos de datos etiquetados.
- Agrupacion y busqueda de proteinas: usar los embeddings de secuencia como espacio de representacion para clustering o recuperacion de homologos funcionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card citada no incluye tablas de MMLU, HumanEval, GSM8K ni metricas especificas de tareas de proteinas; solo se muestran ejemplos cualitativos de `fill-mask` con puntuaciones de probabilidad para cada prediccion (por ejemplo, 0,934 para la prediccion "A" en la insulina enmascarada).

## Requisitos de hardware

- VRAM estimada para inferencia: con 2.839.015.910 parametros en precision completa (FP32) el peso ronda los 11,4 GB, coherente con el tamano del repositorio; en FP16/BF16 se estima aproximadamente 5,7 GB solo para pesos, mas memoria de activaciones y atencion.
- GPU recomendadas: por tamano, GPU de datacenter como A100 (40/80 GB) o H100 son las opciones naturales para inferencia y fine-tuning; para inferencia en mitad de precision, una GPU de 16-24 GB (por ejemplo, RTX 4090 o A10G) puede ser suficiente para lotes pequenos.
- Cabe en consumer GPU: en FP16/BF16 cabe teoricamente en GPUs de 16-24 GB para lotes pequenos; en FP32 no cabe en GPUs consumer de 24 GB sin offloading. No hay datos de cuantizacion documentados en la informacion proporcionada.
- Opciones de despliegue: el modelo usa la libreria `multimolecule` y pesos safetensors; no se documenta soporte de vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| multimolecule/esm2-3b | 3B (2,84B) | No disponible | fill-mask (proteinas) | AGPL-3.0 | Hugging Face Hub (53 descargas) |
| multimolecule/esm2-15b | 15B | No disponible | fill-mask (proteinas) | No disponible en la informacion | Hugging Face Hub |
| multimolecule/esm2-650m | 650M | No disponible | fill-mask (proteinas) | No disponible en la informacion | Hugging Face Hub |
| multimolecule/esm2-150m | 150M | No disponible | fill-mask (proteinas) | No disponible en la informacion | Hugging Face Hub |
| multimolecule/esm2-35m | 35M | No disponible | fill-mask (proteinas) | No disponible en la informacion | Hugging Face Hub |
| multimolecule/esm2-8m | 8M | No disponible | fill-mask (proteinas) | No disponible en la informacion | Hugging Face Hub |

La informacion proporcionada solo permite comparar con las otras variantes de la misma familia ESM-2 reempaquetadas por MultiMolecule; no hay datos de rendimiento comparativo ni de modelos de otras familias (por ejemplo, protBERT o AlphaFold-related) en el material disponible.

## Limitaciones y advertencias

- Reimplementacion no oficial: la model card indica explicitamente que es una implementacion UNOFFICIAL del modelo original y que la ha escrito el equipo MultiMolecule, no los autores de ESM-2. Aunque se confirma que las representaciones intermedias coinciden con la implementacion oficial, conviene validar en el pipeline propio.
- Licencia AGPL-3.0: es una licencia copyleft fuerte; el uso comercial y la distribucion como servicio pueden obligar a liberar el codigo que interactua con el modelo. Revisar implicaciones legales antes de produccion.
- Modelo especializado en proteinas: no procesa lenguaje natural, codigo ni imagenes; usarlo fuera de secuencias de aminoacidos no tiene sentido.
- Riesgo de predicciones no validas biologicamente: el `fill-mask` devuelve distribuciones probabilisticas sobre aminoacidos, no garantiza que la secuencia resultante sea viable; los ejemplos de la model card usan nomenclatura alternativa (por ejemplo, "J" como aminoacido ambiguo), lo que conviene tener en cuenta al interpretar salidas.
- Sesgos del dataset: entrenado sobre `multimolecule/uniref`; las proteinas poco representadas en UniRef pueden tener peor modelado.
- Longitud de contexto y datos de eficiencia no disponibles: no se han podido extraer de la informacion proporcionada, por lo que la planificacion de memoria para secuencias largas debe hacerse empíricamente.
- Adopcion limitada: 53 descargas y 0 likes en el Hub, lo que sugiere un modelo poco validado por la comunidad en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/multimolecule/esm2-3b
- Articulo de ESM-2 (Science): https://doi.org/10.1126/science.ade2574
- Repositorio oficial de ESM-2: https://github.com/facebookresearch/esm
- Variante 15B: https://huggingface.co/multimolecule/esm2-15b
- Variante 650M: https://huggingface.co/multimolecule/esm2-650m
- Variante 150M: https://huggingface.co/multimolecule/esm2-150m
- Variante 35M: https://huggingface.co/multimolecule/esm2-35m
- Variante 8M: https://huggingface.co/multimolecule/esm2-8m
