# GrimSqueaker/ProteinJEPA-ESM2-150M-continued-MLM-JEPA

## Resumen

ProteinJEPA-ESM2-150M-continued-MLM-JEPA es un modelo de lenguaje de proteinas derivado de ESM2 150M (facebook/esm2_t30_150M_UR50D) mediante preentrenamiento continuado sobre UniRef50 durante 67.000 actualizaciones (semilla 42). Lo publica el usuario GrimSqueaker y acompana al articulo "ProteinJEPA: Latent prediction complements protein language model training" (ICLR 2027).

El modelo combina dos objetivos: enmascaramiento de lenguaje (MLM) sobre el 15% de las posiciones de la secuencia, y una tarea JEPA en la que la capa final predice el estado oculto de la capa 15 de un profesor de 30 capas que observa la secuencia sin enmascarar y cuyos pesos siguen una media movil del propio modelo. La innovacion principal es que la prediccion en espacio latente complementa el MLM y mejora la representacion de familias proteicas: en SCOPe-40, el recall@1 alcanza el 50,7% frente al 40,4% de una ejecucion MLM-only mas larga.

Con 148 millones de parametros, arquitectura transformer tipo ESM y salida de embeddings de residuo de 640 dimensiones, es un modelo ligero para extraccion de representaciones proteicas y tareas de fill-mask, con licencia MIT y pesos en safetensors compatibles con transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo ESM2 (30 capas, embeddings de residuo de 640 dimensiones) |
| Parametros totales | 148.140.634 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatibles con cuantizacion estandar de transformers) |
| Idiomas soportados | No aplica (secuencias de aminoacidos; idiomas no disponibles) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de ESM2 150M (esm2_t30_150M_UR50D), un transformer de 30 capas con embeddings de 640 dimensiones entrenado originalmente por Meta. El preentrenamiento continuado se realizo sobre UniRef50 durante 67.000 actualizaciones con semilla 42. El objetivo MLM enmascara el 15% de las posiciones y predice el aminoacido original.

Sobre ese objetivo se anade JEPA: la capa final del modelo predice el estado oculto de la capa 15 de un profesor de 30 capas. El profesor procesa la secuencia sin enmascarar y sus pesos se actualizan como media movil exponencial de los del estudiante, de modo que la prediccion se realiza en espacio latente en lugar de sobre tokens. El articulo asociado (ICLR 2027) defiende que esta prediccion latente complementa al MLM y mejora la calidad de las representaciones. No se detallan en la informacion disponible el numero total de tokens vistos, la composicion exacta del dataset ni el uso de RLHF o DPO.

## Capacidades

- Relleno de mascaras (fill-mask) sobre secuencias de aminoacidos: predice el residuo enmascarado en una proteina.
- Extraccion de embeddings de residuo (640 dimensiones) y de proteina completa mediante pooling (por ejemplo, media de residuos).
- Representacion de familias proteicas: el recall@1 en SCOPe-40 mide la recuperacion de la familia correcta a partir del embedding.
- Inferencia con transformers (AutoModelForMaskedLM y AutoTokenizer), probada con Transformers 5.5.0.
- No dispone de tool calling, capacidades de agente, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue no aplicable: la entrada son secuencias de proteinas en alfabeto de aminoacidos.

## Casos de uso

- Anotacion funcional por similitud: extraer el embedding medio de una proteina y buscar los vecinos mas cercanos en una base de datos de familias conocidas (SCOPe, UniProt) para sugerir su funcion; el recall@1 del 50,7% en SCOPe-40 lo hace adecuado como primer filtro.
- Prediccion de mutaciones y residuos criticos: usar fill-mask para evaluar que aminoacidos son plausibles en una posicion dada y priorizar experimentos de mutagenesis.
- Filtrado de secuencias en pipelines genomicos: generar embeddings para millones de secuencias cortas y agruparlas o detectar outliers antes de analisis costosos.
- Busqueda de homologos remotos: indexar embeddings de proteina y recuperar candidatos por distancia coseno cuando BLAST no encuentra coincidencias claras.
- Clasificacion supervisada con features congeladas: entrenar clasificadores ligeros (regresion logistica, MLP) sobre los embeddings para tareas como localizacion subcelular o termoestabilidad.
- Validacion de diseno de proteinas: comprobar la plausibilidad de secuencias generadas por modelos generativos midiendo su probabilidad bajo el MLM y su similitud con familias conocidas.
- Investigacion en representaciones proteicas: punto de partida para estudios comparativos entre objetivos MLM y JEPA en modelos de 150M.

## Benchmarks y rendimiento

| Metrica | ProteinJEPA (este checkpoint) | MLM-only (ejecucion mas larga) |
|---|---|---|
| SCOPe-40 recall@1 | 50,7% | 40,4% |

No se han publicado en la informacion disponible resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros no aplicables a este dominio).

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,6 GB de pesos mas activaciones; en fp16/bf16, alrededor de 0,3 GB.
- Cabe en cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090) y tambien en CPU para secuencias cortas.
- GPU recomendadas para procesamiento por lotes a gran escala: A100, H100 o L40S; para uso interactivo, cualquier RTX moderna.
- Opciones de despliegue: transformers (probado con 5.5.0), servidores compatibles con la API de transformers (endpoints_compatible), exportacion a ONNX o cuantizacion con herramientas estandar; no se documenta soporte especifico en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProteinJEPA-ESM2-150M (este) | 148M | No disponible | SCOPe-40 recall@1 50,7% | MIT | Hugging Face (GrimSqueaker) |
| facebook/esm2_t30_150M_UR50D | 150M | No disponible | No disponible en la informacion | MIT | Hugging Face (facebook) |
| Ejecucion MLM-only mas larga (mismo autor) | 148M | No disponible | SCOPe-40 recall@1 40,4% | MIT | No disponible |

No se dispone de datos de otros modelos comparables (por ejemplo, ESM2 650M o ProtBert) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: al entrenarse sobre UniRef50, hereda el sesgo de composicion de esa base de datos hacia proteinas bien estudiadas; familias poco representadas pueden obtener embeddings menos fiables.
- Riesgo de alucinacion: en fill-mask, el modelo puede asignar probabilidad alta a residuos plausibles pero incorrectos; no debe usarse como unica fuente para afirmar efectos funcionales de una mutacion.
- Contexto e idioma: la longitud maxima de contexto no esta documentada en la informacion disponible; para proteinas largas conviene verificar el limite del tokenizador ESM2 antes de procesar.
- Licencia MIT: permite uso comercial y modificacion con atribucion; no obstante, el modelo base ESM2 de Meta tambien es MIT, por lo que no se identifican restricciones adicionales.
- Caveat de produccion: el modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta; conviene validar su comportamiento en el dominio concreto antes de integrarlo en un pipeline critico.
- El modelo es de dominio proteico: no procesa texto natural ni codigo, y las tareas de generacion libre no son su proposito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GrimSqueaker/ProteinJEPA-ESM2-150M-continued-MLM-JEPA
- Modelo base ESM2 150M: https://huggingface.co/facebook/esm2_t30_150M_UR50D
- Articulo ICLR 2027 (OpenReview): https://openreview.net/forum?id=Y5mutDGK8R
- Preprint arXiv: https://arxiv.org/abs/2605.07554
- Coleccion ProteinJEPA: https://huggingface.co/collections/GrimSqueaker/proteinjepa-6b2a6a8332507f1fad7f201d
