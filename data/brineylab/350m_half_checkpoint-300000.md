# brineylab/350M_half_checkpoint-300000

## Resumen

El modelo `brineylab/350M_half_checkpoint-300000` es un modelo de lenguaje de proteinas de la familia ESM-2, especializado en secuencias de anticuerpos (antibody language model o AbLM). Lo desarrolla el laboratorio brineylab en el contexto de un estudio sobre leyes de escalado (scaling laws) aplicadas a modelos de lenguaje de anticuerpos. El objetivo del trabajo es determinar como escalan estos modelos al aumentar el tamano del modelo y la cantidad de datos disponibles, y el resultado principal del preprint es que el escalado efectivo exige equilibrar ambos factores para evitar rendimientos decrecientes.

Este checkpoint concreto corresponde a un modelo de 350M de parametros entrenado sobre la mitad del dataset de secuencias de anticuerpos emparejadas (824.363 pares) y detenido en el paso de entrenamiento 300.000. Forma parte de una coleccion de 15 modelos que cubren cinco tamanos (de 8M a 650M de parametros) y tres escalas de datos. La relevancia practica esta en el dominio: los modelos de lenguaje de proteinas permiten enmascarar y predecir residuos de aminoacidos, lo que habilita tareas de diseno, anotacion y clasificacion de anticuerpos con aplicaciones directas en descubrimiento terapeutico.

La arquitectura es un transformer ESM-2 estandar con 32 capas, dimension oculta de 960 y 20 cabezas de atencion, con 355.562.402 parametros reales segun los pesos en safetensors. La tarea principal es fill-mask sobre secuencias de aminoacidos, con soporte para fine-tuning en clasificacion de secuencias. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ESM-2 (encoder, 32 capas, hidden size 960, 20 cabezas de atencion) |
| Parametros totales | 355.562.402 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 320 tokens (longitud de entrenamiento; entradas rellenadas o truncadas a 320) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje natural; opera sobre secuencias de aminoacidos) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ESM-2 (encoder transformer con atencion bidireccional) en su variante de 350M de parametros: 32 capas, dimension oculta de 960 y 20 cabezas de atencion. Se inicializa sobre ESM-2 y se entrena con objetivo de enmascaramiento de tokens (masked language modeling) sobre secuencias de aminoacidos de anticuerpos emparejados de forma nativa. La entrada sigue un formato especifico: cadena pesada, dos tokens de separacion de clase y cadena ligera, con relleno o truncado a 320 tokens durante el entrenamiento.

El entrenamiento utiliza la mitad del dataset del estudio, con 824.363 pares de secuencias de anticuerpos, y este checkpoint corresponde al paso 300.000. El trabajo completo entrena 15 modelos cruzando cinco tamanos (8M a 650M) con tres escalas de datos (aproximadamente 1,6M de secuencias en total). No se documentan en la informacion disponible fases de RLHF ni DPO, lo cual es coherente con un modelo de representacion de proteinas y no un modelo generativo conversacional. La innovacion principal del trabajo es metodologica: caracterizar como interactuan tamano de modelo y volumen de datos en el rendimiento de AbLMs.

## Capacidades

- Prediccion de tokens enmascarados (fill-mask) sobre secuencias de aminoacidos de anticuerpos.
- Modelado de pares cadena pesada-cadena ligera mediante el separador de dos tokens de clase.
- Generacion de representaciones (embeddings) de secuencias de anticuerpos utiles para tareas posteriores.
- Fine-tuning para clasificacion de secuencias (por ejemplo, especificidad y clasificacion de pares, segun el paper), con la posibilidad de congelar el modelo base.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues en el sentido de lenguaje natural.
- No dispone de modo de razonamiento (thinking) ni de vision ni audio.

## Casos de uso

- Anotacion de residuos en repertorios de anticuerpos: enmascarar posiciones concretas de una secuencia y usar las probabilidades del modelo para inferir el aminoacido mas probable, ayudando a identificar posiciones funcionalmente relevantes.
- Priorizacion de variantes en descubrimiento de anticuerpos: calcular la verosimilitud de secuencias candidatas bajo el modelo para descartar variantes improbables antes de sintesis y ensayo experimental.
- Clasificacion de especificidad: hacer fine-tuning con `EsmForSequenceClassification` con el modelo base congelado para predecir propiedades como especificidad de union a partir de pares pesada-ligera.
- Clasificacion de pares de cadenas: entrenar un cabezal de clasificacion sobre el formato pesada-separador-ligera para discriminar emparejamientos correctos frente a incorrectos.
- Generacion de embeddings para agrupamiento y busqueda: extraer representaciones de secuencias para clustering de repertorios, deteccion de familias o busqueda de vecinos en espacios de secuencia.
- Filtrado previo en pipelines de diseno computacional: usar el modelo como scoring intermedio en flujos que combinan generadores de secuencias con filtros basados en modelos de proteinas.
- Estudio de escalado y ablaciones: servir como punto de referencia de 350M con dataset mitad para comparar frente a los otros 14 modelos de la coleccion en experimentos de scaling laws.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al preprint en bioRxiv y a la tabla S1 del paper para los resultados del estudio; no se incluyen cifras concretas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,4 GB solo de pesos, mas activaciones y overhead; en la practica, entre 2 y 4 GB.
- VRAM estimada en FP16/BF16: alrededor de 0,7 GB de pesos, con un total tipico de 1,5 a 3 GB incluyendo activaciones.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en precision reducida; A100, H100 o RTX 4090 sobran para este tamano y son utiles para fine-tuning con lotes mayores.
- Cabe en GPU de consumo: si, practicamente cualquier GPU consumer moderna (RTX 3060 en adelante); tambien es viable en CPU para inferencia puntual.
- Opciones de despliegue: transformers (carga directa con `EsmForMaskedLM`), y en general cualquier stack compatible con modelos de la familia ESM. No se documentan en la informacion disponible integraciones especificas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; con 355M de parametros y contexto de 320 tokens, la inferencia por secuencia es ligera en GPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| brineylab/350M_half_checkpoint-300000 | 355,6M | 320 tokens | Fill-mask en anticuerpos | MIT | Hugging Face |
| ESM-2 350M (base) | ~350M | No disponible en esta informacion | Fill-mask en proteinas generales | No disponible en esta informacion | Hugging Face |
| Otros modelos de la coleccion AbLMs (8M-650M) | 8M a 650M | 320 tokens | Fill-mask en anticuerpos | MIT | Hugging Face y Zenodo |

La comparacion mas directa es con el ESM-2 base del que parte y con los otros 14 modelos de la propia coleccion AbLMs Scaling Laws, que permiten comparar el efecto del tamano y del volumen de datos bajo el mismo protocolo. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio restringido: el modelo solo opera sobre secuencias de aminoacidos de anticuerpos; no es un modelo de lenguaje natural ni un asistente conversacional.
- Longitud de contexto limitada: el entrenamiento usa 320 tokens, por lo que secuencias mas largas se truncan y pueden perder informacion relevante.
- Riesgo de predicciones plausibles pero incorrectas: como modelo probabilistico de secuencias, puede asignar alta probabilidad a variantes no funcionales; sus salidas deben validarse experimentalmente.
- Sesgos de datos: entrenado sobre un dataset concreto de pares de anticuerpos; puede no representar bien repertorios de especies, familias o formatos poco presentes en los datos.
- Sin datos publicados de benchmarks en la informacion disponible, lo que dificulta la comparacion objetiva frente a alternativas.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones de los datos de entrenamiento publicados en Zenodo antes de usos productivos.
- No se documentan garantias de calibracion ni evaluaciones de robustez frente a secuencias fuera de distribucion.
- Estado del checkpoint: es un punto intermedio del entrenamiento (paso 300.000), no necesariamente el mejor checkpoint del estudio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brineylab/350M_half_checkpoint-300000
- Coleccion AbLMs Scaling Laws: https://huggingface.co/collections/brineylab/ablms-scaling-laws-6824e4beaabf4b16107cac4f
- Preprint en bioRxiv: https://doi.org/10.1101/2025.09.02.673765
- Datasets y modelos en Zenodo: https://doi.org/10.5281/zenodo.15447078
- Codigo en GitHub: https://github.com/brineylab/AbLMs-scaling-laws
- Paper de ESM-2: https://www.science.org/doi/10.1126/science.ade2574
