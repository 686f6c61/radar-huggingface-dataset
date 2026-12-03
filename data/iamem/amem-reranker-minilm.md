# iamem/amem-reranker-minilm

## Resumen

amem-reranker-minilm es un cross-encoder pequeno (22,7 millones de parametros) desarrollado por el autor iamem para una funcion muy concreta: reordenar las memorias que la capa de memoria de un agente de programacion ha recuperado, de modo que el hecho que realmente responde al mensaje del desarrollador quede en primera posicion y que prompts vagos como "ok, adelante" no reciban ninguna memoria irrelevante. Deriva del modelo base cross-encoder/ms-marco-MiniLM-L6-v2 mediante fine-tuning sobre el dataset sintetico iamem/amem-memory-queries.

El modelo no es un generador de texto ni un LLM: es un reranker de tipo cross-encoder que puntua pares (consulta, memoria) y se integra en el pipeline de recuperacion de amem (agent memory, anchored to your code). Su relevancia actual reside en que aborda un problema especifico de los agentes de codigo con memoria persistente: la recuperacion inicial acierta a menudo pero ordena mal, y los prompts conversacionales sin contenido informativo pueden disparar inyecciones de contexto irrelevante. El reordenamiento eleva el top-1 del 32,6% al 68,8% en el test split del dataset de referencia.

Se distribuye con licencia Apache 2.0, en formatos safetensors y ONNX, con un tamano de repositorio de 0,2 GB y un coste de inferencia de aproximadamente 33 ms en CPU de portatil para puntuar 20 candidatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en BERT MiniLM (fine-tune de cross-encoder/ms-marco-MiniLM-L6-v2) |
| Parametros totales | 22.713.601 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos safetensors y ONNX) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

Se trata de un cross-encoder clasico sobre un transformer MiniLM de 22 millones de parametros. Recibe el par (consulta, memoria) de forma conjunta y produce una puntuacion de relevancia, en lugar de comparar embeddings independientes como haria un bi-encoder. La memoria se formatea como el texto del hecho seguido de la lista de ficheros asociados (`[files: path, path]`), que es el formato usado durante el entrenamiento.

El fine-tuning se realizo sobre el split de entrenamiento de iamem/amem-memory-queries: 268.612 pares (query, memory) procedentes de 180 proyectos sinteticos. Cada consulta incluye sus hechos correctos, negativos duros que el propio sistema amem habia rankeado alto y negativos aleatorios; los prompts vagos contribuyen solo con negativos. La perdida es entropia cruzada binaria con los positivos sobremuestreados (aproximadamente 1 de cada 10 pares es positivo). Se entreno 1 epoca, batch 64, learning rate 2e-5, longitud maxima 256, en Apple silicon durante unos 13 minutos. El codigo de generacion de datos, entrenamiento y evaluacion esta disponible en `tools/reranker-data` del repositorio de amem.

## Capacidades

- Reordenamiento (reranking) de pares consulta-memoria para agentes de codigo con memoria persistente.
- Puntuacion de relevancia mediante cross-encoder, con umbral de "decir nada" calibrado en -0,353.
- Supresion de memorias irrelevantes ante prompts vagos o conversacionales sin contenido informativo.
- Manejo de consultas de estilo sintoma (descripcion de un problema sin nombrar el fichero o la configuracion implicada).
- Integracion en pipelines de recuperacion existentes: recibe la lista top-20 de amem y la reordena.
- Compatibilidad con sentence-transformers (clase CrossEncoder) y con text-embeddings-inference.
- Exportacion ONNX para despliegue ligero.
- No soporta generacion de texto, tool calling, razonamiento multi-paso ni vision: su unica funcion es el ranking de texto.

## Casos de uso

- Memoria de agente de codigo en produccion: el modelo se coloca tras la recuperacion vectorial de amem para reordenar las 20 memorias candidatas y garantizar que el hecho que responde al mensaje del desarrollador aparezca primero, reduciendo el ruido inyectado en el contexto del LLM.
- Filtrado de prompts conversacionales: con el umbral de -0,353, respuestas como "ok, adelante" o "sigue" no reciben ninguna memoria, evitando que el agente cargue contexto irrelevante en cada turno de una sesion larga.
- Asistentes integrados en IDE con MCP: al exponerse como herramienta de ranking dentro de un servidor MCP, permite que el agente consulte la memoria del proyecto antes de responder sin penalizar la latencia (unos 33 ms en CPU para 20 candidatos).
- Depuracion de configuraciones y pipelines: para consultas del tipo "como ejecuto el entrenamiento en varias tarjetas a la vez", el modelo prioriza el hecho sobre `trainer=ddp` frente a memorias tangenciales sobre versionado de datasets.
- Onboarding de nuevos miembros del equipo: indexando decisiones tecnicas y convenciones del repositorio como memorias, el reranker devuelve primero la respuesta correcta ante preguntas en lenguaje natural sobre la arquitectura del proyecto.
- Despliegue en entornos sin GPU: al ocupar 91 MB y ejecutarse en CPU, encaja en estaciones de trabajo de desarrolladores, contenedores ligeros y entornos de CI donde no hay acelerador disponible.
- Evaluacion y monitorizacion de calidad de recuperacion: el umbral calibrado y las metricas top-1/top-3 permiten instrumentar alertas cuando la memoria del agente empieza a devolver resultados poco relevantes.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y la model card (no verificados de forma independiente). Metrica: para cada consulta, amem recupera sus 20 mejores memorias y el modelo las reordena; una consulta cuenta como acierto solo si el hecho correcto esta en esa lista y queda primero (top-1) o entre los tres primeros (top-3).

Test split de iamem/amem-memory-queries (10 proyectos no vistos en entrenamiento, 1.497 consultas, 80 prompts vagos):

| Modelo | Hecho correcto primero | En top 3 | Prompts vagos sin memoria |
|---|---|---|---|
| Recuperacion de amem sola | 32,6% | 52,1% | 96,3% (hook de prompt) |
| Base MS MARCO MiniLM sin fine-tune | 55,4% | 74,7% | 32,5% |
| **amem-reranker-minilm** | **68,8%** | **82,3%** | **98,8%** |

El techo teorico es del 87,6% (frecuencia con la que el hecho correcto aparece en el top-20 de amem).

Benchmark de recuperacion de amem (32 preguntas y 8 prompts vagos escritos a mano, nunca usados en entrenamiento):

| Modelo | Hecho correcto primero | En top 3 | Prompts vagos sin memoria |
|---|---|---|---|
| Recuperacion de amem sola | 81,3% | 93,8% | 100% (hook de prompt) |
| **amem-reranker-minilm** | **93,8%** | **100%** | **100%** |

Con el umbral de "decir nada" en -0,353, el 98,8% de los prompts vagos del test split no recibe memoria y el top-1 se situa en 67,3%.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32; el modelo pesa 91 MB en el formato usado para inferencia.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en CPU.
- Coste medido por el autor: aproximadamente 33 ms en CPU de portatil para puntuar 20 candidatos.
- Opciones de despliegue: sentence-transformers (CrossEncoder), ONNX Runtime, text-embeddings-inference (el modelo esta marcado como compatible con endpoints y TEI).
- No requiere GPU para uso interactivo; para lotes grandes conviene GPU por el paralelismo de batching.
- Throughput estimado: no disponible mas alla de la cifra de latencia por consulta publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 en test split amem | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| amem-reranker-minilm | 22,7 M | 256 tokens | 68,8% | Apache 2.0 | Hugging Face |
| cross-encoder/ms-marco-MiniLM-L6-v2 (base) | 22,7 M | 256 tokens | 55,4% | Apache 2.0 | Hugging Face |
| Recuperacion de amem sin reranker | no aplica | no aplica | 32,6% | no aplica | Integrado en amem |

El modelo base es la alternativa directa y comparte arquitectura y tamano; la diferencia esta en el fine-tune especifico para memorias de agente de codigo, que mejora el top-1 en 13,4 puntos y el top-3 en 7,6 puntos, y sobre todo en la capacidad de no devolver nada ante prompts vagos (98,8% frente a 32,5%). No se dispone de comparacion con otros rerankers genericos de mayor tamano en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos generados por modelos de lenguaje, lo que puede introducir sesgos y estilos propios de esos generadores.
- Solo soporta ingles; las consultas en castellano u otros idiomas no estan cubiertas.
- Solo puede reordenar lo que la recuperacion devuelve: si el hecho correcto no esta en el top-20 de amem, el reranker no puede encontrarlo (techo del 87,6% en el test split).
- Disenado para hechos cortos de ingenieria anclados a ficheros, no para documentos largos ni parrafos extensos; la longitud maxima es de 256 tokens.
- El umbral de -0,353 esta calibrado para el formato de memoria de amem; usarlo fuera de ese formato o con otro sistema de recuperacion requiere recalibracion.
- Las metricas publicadas son declaradas por el autor y no estan verificadas de forma independiente; el benchmark de recuperacion es pequeno (32 preguntas).
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y del dataset de entrenamiento.
- El numero de descargas (41) y likes (1) indica una adopcion todavia muy limitada, por lo que la validacion en produccion por terceros es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamem/amem-reranker-minilm
- Modelo base: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L6-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/iamem/amem-memory-queries
- Benchmark de recuperacion: https://huggingface.co/datasets/iamem/amem-retrieval-bench
- Repositorio de amem: https://github.com/sslugic/amem
- Codigo de datos y entrenamiento: https://github.com/sslugic/amem/tree/main/tools/reranker-data
- Sitio web de amem: https://getamem.com
- Demo de busqueda de amem: https://huggingface.co/spaces/7bunnies/amem-demo
