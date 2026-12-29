# ehsan0007/Sym2CWE-E5

## Resumen

Sym2CWE-E5 es un modelo de embeddings de frases de 768 dimensiones derivado de intfloat/e5-base (arquitectura BERT de 109,48 millones de parametros), desarrollado por Shamim Ehsan y colaboradores (Aritran Piplai, Marvin Weng, Monika Akbar y M. Shahriar Hossain). Su proposito es la recuperacion de debilidades CWE (Common Weakness Enumeration) a partir de descripciones de sintomas de ciberseguridad en ingles, formulada como una tarea de similitud semantica entre consulta y pasaje.

El modelo se entrenamiento mediante fine-tuning contrastivo jerarquico guiado por validacion, descrito en el articulo "Sym2CWE: Validation-Guided Hierarchical Contrastive Fine-Tuning for Symptom-to-Weakness Retrieval". El checkpoint publicado corresponde a una repeticion con semilla 42 del experimento original, orientada a afinar el ranking de debilidades CWE candidatas frente a un indice de 940 entradas CWE en Weaviate.

Es relevante porque aborda un cuello de botella practico en gestion de vulnerabilidades: mapear automaticamente sintomas observados (por ejemplo, trazas de error o descripciones de fallos) a debilidades conocidas, con un modelo pequeno (0,9 GB de repositorio) que puede desplegarse en hardware modesto. Su uso esta pensado para generar candidatos que un analista humano revisa, no como decision automatica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer), base intfloat/e5-base |
| Parametros totales | 109.482.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens en el ejemplo de uso nativo; 512 tokens en la ruta de evaluacion historica |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Dimension del embedding | 768 |
| Pooling | mean pooling con normalizacion (ejemplo nativo); masked mean pooling normalizado en evaluacion |
| Libreria | sentence-transformers |

## Arquitectura y entrenamiento

El modelo parte de intfloat/e5-base (revision `b533fe4636f4a2507c08ddab40644d20b0006d6a`) y conserva la arquitectura BERT encoder con pooling de media y embeddings de 768 dimensiones. El fine-tuning se realizo con MultipleNegativesRankingLoss durante cuatro epocas, batch size 16 por dispositivo, acumulacion de gradientes 2, learning rate 2e-5, warmup ratio 0.1 y precision FP16, sobre dos GPU RTX A6000, con un total de 288 actualizaciones del optimizador. La comunicacion entre dispositivos se implemento con copias directas de PyTorch y sumas de gradientes.

El conjunto de entrenamiento consta de 4.594 ejemplos: 2.294 pares CWE adyacentes dirigidos y 2.300 positivos adicionales seleccionados por similitud (distancias medidas entre 6 y 10). La semilla 42 se fijo antes del barajado y para el entrenamiento y muestreo. El benchmark limpio de CVE enlazado se uso unicamente para evaluacion de recuperacion, no como pares de entrenamiento. El ejemplo de uso nativo emplea prefijos "query:" y "passage:", limite de 256 tokens, mean pooling y normalizacion; la evaluacion historica uso una ruta separada de 512 tokens con prompts sin prefijos y masked mean pooling normalizado sobre 940 entradas CWE en Weaviate 1.26.4.

## Capacidades

- Generacion de embeddings de frases en ingles para similitud semantica y recuperacion.
- Mapeo de sintomas de ciberseguridad a descripciones de debilidades CWE.
- Recuperacion top-k mediante producto escalar de embeddings normalizados (cosine search exhaustivo verificado coincidente con los hits a 50).
- Soporte de prefijos de tarea "query:" y "passage:" en el ejemplo de uso nativo.
- Compatible con text-embeddings-inference y endpoints compatibles.
- Extraccion de caracteristicas (feature-extraction) mediante sentence-transformers.
- No dispone de generacion de texto, razonamiento generativo, tool calling, modo thinking, vision ni audio: es un modelo puramente de embeddings.

## Casos de uso

- Triage de vulnerabilidades en un SOC: dado un sintoma observado en logs o alertas (por ejemplo, un mensaje de error de desbordamiento de buffer), el modelo devuelve las CWE mas probables del indice de 940 entradas para que el analista las revise, reduciendo el tiempo de clasificacion manual.
- Enriquecimiento de tickets de soporte de seguridad: al recibir una incidencia descrita en lenguaje natural, se genera el embedding de la consulta y se recuperan las CWE candidatas para adjuntarlas al ticket y priorizar la respuesta.
- Construccion de bases de conocimiento de debilidades: indexar descripciones CWE en un motor vectorial (Weaviate, FAISS, pgvector) y usar el modelo para busqueda semantica entre sintomas y debilidades, con resultados medidos de Recall@50 del 63,87 % sobre 4.096 filas del benchmark limpio.
- Clasificacion de informes de bug bounty: mapear descripciones de hallazgos a CWE para categorizar y enrutar los informes hacia el equipo correspondiente antes de la validacion humana.
- Analisis de historial de CVE: generar embeddings de descripciones de CVE y agruparlas por debilidad subyacente para detectar patrones recurrentes en un dominio concreto (salud, energia o general).
- Filtrado previo en pipelines de analisis estatico: combinar las salidas de herramientas SAST con la recuperacion de CWE para asignar una etiqueta de debilidad candidata a cada hallazgo, siempre con revision humana posterior.
- Evaluacion comparativa de modelos de retrieval: servir como baseline de dominio especifico frente a modelos de embeddings generalistas en tareas de recuperacion de debilidades.

## Benchmarks y rendimiento

Resultados del benchmark limpio de CVE (ruta de evaluacion de 512 tokens, prompts sin prefijos, masked mean pooling normalizado, 940 entradas CWE en Weaviate 1.26.4; cada fila aporta una etiqueta gold y las 47 filas con etiqueta no disponible cuentan como fallo):

| Dominio | Filas | Hits@50 | Recall@50 |
|---|---:|---:|---:|
| Validacion general | 1.821 | 1.041 | 57,17 % |
| Salud | 1.424 | 1.051 | 73,81 % |
| Energia | 851 | 524 | 61,57 % |
| Todas las filas | 4.096 | 2.616 | 63,87 % |

Notas del autor: esta revision es un reentrenamiento; el 58,17 % general archivado pertenece al experimento original. Sobre 1.818 filas generales sin cambios, el archivo tenia 1.058 hits y esta revision 1.039. El benchmark general informo la seleccion de configuracion. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,45 GB en FP32 (109,48 M de parametros) y aproximadamente 0,25 GB en FP16, mas el overhead de activaciones y del indice vectorial.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente; el entrenamiento se realizo en dos RTX A6000. Para servir a escala se recomienda T4, L4, A10G o superiores.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta moderna (GTX 1650, RTX 3060, RTX 4090) y tambien en CPU para cargas moderadas.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (etiqueta `text-embeddings-inference` y `endpoints_compatible` en el Hub), y exportacion a ONNX u otros formatos compatibles con BERT no documentada en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El repositorio ocupa 0,9 GB, lo que incluye pesos y artefactos auxiliares.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Licencia | Enfoque |
|---|---:|---:|---:|---|---|
| Sym2CWE-E5 | 109,48 M | 256/512 tokens | 768 | no disponible | Embeddings de dominio ciberseguridad (sintoma a CWE) |
| intfloat/e5-base | 109,48 M | 512 tokens | 768 | MIT (segun el modelo base; no verificado en la informacion disponible) | Embeddings generalistas multilingues/ingles |
| Otros modelos de retrieval CWE | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base intfloat/e5-base es el punto de partida directo y la alternativa natural para comparar; Sym2CWE-E5 esta especializado en el dominio de ciberseguridad y reporta Recall@50 del 63,87 % sobre el benchmark limpio, mientras que no se dispone de cifras comparables del modelo base en la informacion proporcionada. No se conocen otros modelos de retrieval CWE comparables en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; el rendimiento varia por dominio (57,17 % en general frente a 73,81 % en salud y 61,57 % en energia).
- Riesgo de alucinacion: el modelo no genera texto, pero las sugerencias de recuperacion pueden ser incorrectas; el autor indica explicitamente que las sugerencias deben tratarse como candidatos para revision humana.
- Limitaciones de contexto e idioma: solo ingles; el ejemplo nativo usa 256 tokens y la evaluacion historica 512, por lo que descripciones largas pueden truncarse.
- Restricciones de licencia: la licencia no esta disponible en la informacion proporcionada, lo que impide confirmar el uso comercial; debe verificarse antes de produccion.
- Diferencia entre rutas: el ejemplo de uso nativo (256 tokens, prefijos, mean pooling) no se ha probado contra el indice de evaluacion (512 tokens, sin prefijos, masked mean pooling), por lo que los resultados pueden diferir.
- El benchmark general se uso para seleccionar la configuracion, lo que introduce riesgo de sobreajuste en esa cifra.
- La revision actual obtiene menos hits que la archivada en filas generales sin cambios (1.039 frente a 1.058), por lo que conviene evaluar ambas revisiones antes de elegir.
- Solo 33 descargas y 0 likes en el Hub: ecosistema de validacion limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ehsan0007/Sym2CWE-E5
- Repositorio GitHub y articulo: https://github.com/shm0007/Sym2CWE
- Dataset: https://huggingface.co/datasets/ehsan0007/Sym2CWE
- Revision del dataset del benchmark limpio: https://huggingface.co/datasets/ehsan0007/Sym2CWE/tree/237160373440e255f404a98403bac79f8a923acc
- Revision previa del modelo: https://huggingface.co/ehsan0007/Sym2CWE-E5/tree/741f7179cee27b1c8e0591e3869b87ea464571fd
- Modelo base: https://huggingface.co/intfloat/e5-base
