# ishaanamahajan/paper-triage-minilm-embeddings

## Resumen

`ishaanamahajan/paper-triage-minilm-embeddings` es un repositorio de embeddings de frases para triaje de articulos cientificos, publicado por el usuario ishaanamahajan. No se trata de un modelo nuevo: es una exportacion sin modificaciones de `sentence-transformers/all-MiniLM-L6-v2`, distribuida en formato ONNX cuantizado a 8 bits (aproximadamente 23 MB) para su uso con transformers.js 3.8.1. La model card describe el papel del modelo dentro de una aplicacion de triaje de papers, no un entrenamiento propio.

El modelo resuelve un problema concreto: calcular similitud semantica entre la descripcion de interes de un visitante y el catalogo de articulos, tanto en el navegador como en tiempo de construccion, compartiendo un mismo espacio vectorial. Su relevancia practica esta en el tamano reducido (apto para ejecucion en CPU de portatil o movil via Web Worker) y en la licencia Apache-2.0, que facilita su integracion comercial.

La arquitectura subyacente es MiniLM (transformer encoder), con embeddings de 384 dimensiones y un limite de entrenamiento de 256 tokens. El repositorio no aporta pesos nuevos ni ajuste fino: la innovacion esta en el pipeline de uso (pooling de medias, normalizacion L2, cuantizacion int8 con escala por vector y calibracion de similitudes), no en el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (MiniLM, base `all-MiniLM-L6-v2`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (limite de entrenamiento del modelo base) |
| Tipos de cuantizacion | ONNX 8 bits (aproximadamente 23 MB); exportacion de referencia `Xenova/all-MiniLM-L6-v2` |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (transformers.js); vectores de catalogo en int8 con escala por vector (388 bytes por paper) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer MiniLM sin modificaciones respecto a `sentence-transformers/all-MiniLM-L6-v2`. La model card indica explicitamente que el modelo "no se modifica ni se ajusta con fine-tuning": el autor solo documenta el uso. La generacion de embeddings se realiza con mean pooling y normalizacion L2, tanto sobre el texto de catalogo (`"title. abstract"`, primeros 2.000 caracteres) como sobre el perfil del visitante (descripcion, foco, palabras clave y temas excluidos).

No se aportan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO, porque el autor no entrena el modelo. La innovacion tecnica descrita es de ingenieria de despliegue: exportacion ONNX cuantizada a 8 bits para transformers.js 3.8.1, almacenamiento de vectores en int8 con escala por vector y verificacion de integridad mediante SHA-256 del shard de papers. Ademas, se define una calibracion fija de similitudes coseno a [0, 1]: 0,15 a 0 y 0,50 a 1 para documentos, y 0,12 a 0 y 0,45 a 1 para frases cortas, con agrupacion de casi duplicados a partir de coseno 0,72. Como respaldo, la aplicacion usa un espacio TF-IDF con su propia calibracion hasta que el modelo termina de descargarse.

## Capacidades

- Generacion de embeddings de frases y similitud semantica (pipeline `feature-extraction` / `sentence-similarity`).
- Busqueda semantica sobre textos cortos en ingles, como titulos y abstracts.
- Calculo de similitud coseno en el navegador mediante transformers.js y Web Workers.
- Ejecucion en CPU de portatil o telefono, sin GPU, gracias a la cuantizacion de 8 bits.
- Uso en tiempo de construccion para precalcular vectores de catalogo y en tiempo de visita para el perfil del usuario, en un mismo espacio vectorial.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.
- Capacidad multilingue: no, solo ingles.

## Casos de uso

- Triaje de articulos cientificos en el navegador: el modelo embebe la descripcion de interes del visitante y la compara con el catalogo precalculado, permitiendo filtrar papers sin enviar datos a un servidor.
- Recomendacion de literatura por perfil de investigacion: las similitudes coseno alimentan cuatro de las siete caracteristicas del ranker (investigacion, foco, palabra clave mas cercana y tema excluido), lo que permite ordenar resultados con criterios combinados.
- Busqueda semantica en aplicaciones web estaticas: al ejecutarse con transformers.js, se integra en sitios sin backend de inferencia y con un coste de descarga de aproximadamente 23 MB.
- Deduplicacion y agrupacion de casi duplicados: la agrupacion con coseno mayor o igual a 0,72 sirve para consolidar papers repetidos o versiones muy similares en el catalogo.
- Filtrado de temas excluidos: el modelo permite puntuar y descartar articulos que se parecen a los temas que el usuario ha marcado como no relevantes.
- Prototipado rapido de sistemas de recomendacion en CPU: sirve como base para validar pipelines de embeddings y calibracion antes de invertir en modelos de mayor dimension o de dominio cientifico.
- Aplicaciones moviles o de bajo consumo: la cuantizacion de 8 bits y el tamano reducido permiten ejecutar la inferencia en dispositivos sin acelerador dedicado.

## Benchmarks y rendimiento

La model card incluye una evaluacion del ranker completo, no del modelo de embeddings de forma aislada. Sobre etiquetas manuales (good = Read), el ranker completo alcanza AP 1,00, 0,83 y 1,00 con MiniLM frente a 1,00, 0,78 y 0,83 con TF-IDF en los dominios Cancer immunotherapy, Climate adaptation y RAG & LLM evaluation.

| Dominio | AP con MiniLM | AP con TF-IDF |
|---|---|---|
| Cancer immunotherapy | 1,00 | 1,00 |
| Climate adaptation | 0,83 | 0,78 |
| RAG & LLM evaluation | 1,00 | 0,83 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MTEB) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el caso de uso documentado, que es inferencia en CPU; el modelo ONNX de 8 bits ocupa aproximadamente 23 MB en disco.
- GPU recomendadas: no se especifican; el diseno esta pensado para CPU de portatil o telefono.
- Cabe en GPU de consumo: si, aunque el caso documentado no la requiere; cualquier GPU con unos pocos cientos de MB libres puede alojar el modelo cuantizado.
- Opciones de despliegue: transformers.js 3.8.1 (navegador y Node.js); el modelo base es compatible con sentence-transformers, pero la exportacion ONNX de referencia es `Xenova/all-MiniLM-L6-v2`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension de embedding | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| paper-triage-minilm-embeddings | no disponible (base MiniLM) | 384 | 256 tokens | Apache-2.0 | Hugging Face, ONNX 8 bits |
| sentence-transformers/all-MiniLM-L6-v2 | no disponible | 384 | 256 tokens | Apache-2.0 | Hugging Face, ampliamente usado |
| Xenova/all-MiniLM-L6-v2 | no disponible | 384 | 256 tokens | Apache-2.0 | Hugging Face, ONNX |
| SPECTER2 | no disponible | no disponible | no disponible | no disponible | No disponible como build ONNX pequeno para transformers.js, segun la model card |

La model card senala que los modelos de embeddings de 768 dimensiones triplicarian los vectores del catalogo y la descarga inicial con ganancias modestas en abstracts cortos, y que SPECTER2 requiere pooling personalizado y no esta disponible como build ONNX cuantizado para transformers.js.

## Limitaciones y advertencias

- Solo ingles: no hay soporte multilingue.
- Los inputs se truncan por el tokenizer (limite de 256 tokens), por lo que los abstracts largos se representan principalmente por su primera parte.
- Entrenamiento de dominio general: la terminologia muy especializada puede quedar peor representada que con modelos de dominio cientifico.
- Hereda los sesgos de los datos de entrenamiento del modelo original; la model card remite a la tarjeta de `sentence-transformers/all-MiniLM-L6-v2`.
- No es un modelo generativo: no produce texto, codigo ni razonamiento; solo embeddings.
- La calibracion de similitudes (0,15-0,50 para documentos y 0,12-0,45 para frases) es especifica de este catalogo y no debe trasladarse sin recalibrar.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de la exportacion ONNX de la que depende.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/ishaanamahajan/paper-triage-minilm-embeddings
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Exportacion ONNX de referencia: https://huggingface.co/Xenova/all-MiniLM-L6-v2
- transformers.js: https://github.com/huggingface/transformers.js
- Informe de evaluacion del proyecto: https://github.com/srivathsanb14/research-paper-triage/blob/main/docs/evaluation/report.md
- Repositorio del proyecto: https://github.com/srivathsanb14/research-paper-triage
