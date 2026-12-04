# aybarsbaksoy/bert-large-uncased-mrpc-part1

## Resumen

`aybarsbaksoy/bert-large-uncased-mrpc-part1` es un clasificador de pares de frases en ingles obtenido mediante fine-tuning de `google-bert/bert-large-uncased` sobre el corpus MRPC (Microsoft Research Paraphrase Corpus) distribuido a traves de GLUE. Lo desarrolla el usuario aybarsbaksoy como parte de un ejercicio academico de comparacion controlada de configuraciones de entrenamiento, y resuelve una tarea binaria muy concreta: decidir si dos frases son parafrasis entre si (etiqueta 1) o no (etiqueta 0).

Arquitectonicamente es un BERT-large estandar con cabeza de clasificacion de secuencias (`BertForSequenceClassification`), que usa la representacion pooled del token `[CLS]` y una capa lineal de dos clases. El checkpoint contiene 335.143.938 parametros en precision float32 y se distribuye en formato Safetensors, con un tamano de repositorio de 1,3 GB. No incorpora innovaciones arquitectonicas: es un transformer encoder bidireccional clasico de 24 capas.

Su relevancia es limitada y de nicho: sirve como referencia reproducible de fine-tuning de BERT-large en MRPC, con registros completos de seleccion de checkpoint, historial de entrenamiento y evaluacion en test. No es un modelo de proposito general ni compite con los LLM actuales; su interes esta en la trazabilidad experimental y en su utilidad como componente ligero de similitud semantica en pipelines en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional (BERT-large), `BertForSequenceClassification` con pooled `[CLS]` y cabeza lineal de 2 clases |
| Parametros totales | 335.143.938 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens en entrenamiento e inferencia recomendada (incluye ambas frases y tokens especiales); el tokenizer guardado declara un maximo general de 512 |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en float32; no se documentan variantes GGUF, INT8 ni otras) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (modelo base y checkpoint); el acceso y uso del dataset MRPC queda sujeto a los terminos del propio dataset |
| Formato de pesos | Safetensors (float32) |

## Arquitectura y entrenamiento

El modelo es un BERT-large uncased: un transformer encoder de 24 capas con atencion multi-cabeza completa, preentrenado originalmente por Google con enmascaramiento de tokens y prediccion de siguiente frase, y afinado aqui para clasificacion de pares. La entrada se construye con tokenizacion WordPiece en minusculas, truncado y padding fijo a 128 tokens, y la salida pasa por una cabeza lineal de dos clases sobre el vector `[CLS]`. La revision del modelo base usada es `6da4b6a26a1877e173fca3225479512db81a5e5b`.

El fine-tuning se realizo sobre el split oficial de entrenamiento de MRPC (3.668 pares de frases), con batch size 32, learning rate 2e-5, dropout de clasificador 0.1, dropout de atencion y de capas ocultas 0.1, fused AdamW con weight decay 0.01, clipping de gradiente a norma 1 y schedule lineal con 10% de warmup sobre 460 pasos planificados. Se ejecutaron cuatro epocas y la seleccion se hizo por accuracy de validacion (con desempate por menor perdida de validacion y luego por ID lexicografico del trial); el checkpoint seleccionado corresponde a la epoca 3. Se compararon nueve configuraciones controladas y el test se evaluo despues de la seleccion, sin usarse para ajuste. Los registros de perdida y predicciones se obtuvieron con autocast BF16 y atencion SDPA en una NVIDIA A100, por lo que otras GPUs, tamanos de batch o inferencia en float32 pueden producir diferencias numericas menores.

No hay innovaciones tecnicas destacables: no se emplea decodificacion especulativa, atencion lineal, mezcla de expertos ni tecnicas de RLHF/DPO. El valor del repositorio esta en la reproducibilidad: incluye `reproduce.py`, `assignment2_authentic.py`, `study_config.json`, manifiestos de datos y assets, hashes en `checksums.json` y el entorno resuelto (Python 3.11.7, PyTorch 2.5.1+cu121, Transformers 4.57.3).

## Capacidades

- Clasificacion binaria de pares de frases en ingles: predice `0 = not_paraphrase` y `1 = paraphrase`.
- Deteccion de similitud semantica entre dos oraciones cortas (hasta 128 tokens en total, incluyendo tokens especiales).
- Inferencia estandar con las clases de Transformers (`AutoModelForSequenceClassification`, `AutoTokenizer`), sin codigo personalizado.
- Compatible con `text-embeddings-inference` y con endpoints de Hugging Face segun los tags del repositorio.
- No soporta generacion de texto, razonamiento multi-paso, codigo, matematicas, vision ni audio.
- No soporta tool calling ni function calling.
- No dispone de modo de razonamiento explicito ni etiquetas think.
- Capacidad multilingue: no; solo ingles.

## Casos de uso

- Deduplicacion de noticias y titulares: dado un par de frases de un feed informativo en ingles, el modelo indica si expresan la misma informacion, lo que permite agrupar articulos duplicados antes de indexarlos. Es adecuado porque MRPC se compone precisamente de pares de noticias.
- Filtrado de preguntas frecuentes en soporte: comparar la consulta del usuario con las preguntas canonicas del FAQ y marcar coincidencia semantica para redirigir al articulo correcto, reduciendo el coste frente a un LLM generativo.
- Deteccion de reformulaciones en control de calidad de traducciones: comprobar si dos versiones de una misma frase en ingles son equivalentes, util en revisiones editoriales o en pipelines de parafraseo.
- Etiquetado de datos para entrenamiento: usar el clasificador como anotador automatico de pares parafraseados y no parafraseados, con revision humana posterior, para ampliar datasets de similitud semantica.
- Moderacion de duplicados en foros o comentarios: detectar respuestas repetidas o reformuladas en un hilo y agruparlas o colapsarlas.
- Componente de recuperacion en busqueda semantica ligera: puntuar pares consulta-documento cortos como senal de re-ranking sobre candidatos ya recuperados por un indice vectorial, con coste de inferencia muy bajo en GPU consumer.
- Evaluacion academica y reproduccion de experimentos: servir de referencia reproducible de fine-tuning de BERT-large en MRPC, con scripts y registros completos para comparar configuraciones de entrenamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (metrica no verificada de forma independiente, `verified: false`):

| Split | Ejemplos | Correctos | Accuracy | Perdida media de entropia cruzada |
|---|---:|---:|---:|---:|
| Validacion | 408 | 354 | 86,7647% | 0,4231823002 |
| Test | 1.725 | 1.431 | 82,9565% | 0,4912417690 |

El resultado de test coincide con el declarado en el `model-index` del repositorio (accuracy 0,8295652173913044 en GLUE MRPC, split test). No se han publicado en la informacion disponible resultados de otros benchmarks como MMLU, HumanEval o GSM8K, ni comparaciones numericas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 1,3-1,5 GB solo para pesos (335 M de parametros), mas activaciones y overhead del runtime; en la practica, menos de 3 GB con batch pequeno.
- VRAM estimada en BF16/FP16: alrededor de 0,7 GB para pesos, mas activaciones; cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor uso una NVIDIA A100 para el entrenamiento, pero para inferencia bastan RTX 3060, RTX 4060, RTX 4090, T4, L4, A10 o superiores.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas de los ultimos anos, e incluso en CPU para volumenes moderados.
- Opciones de despliegue: Transformers con `attn_implementation="sdpa"`, Text Embeddings Inference (tag `text-embeddings-inference`), endpoints de Hugging Face; no se documentan pesos GGUF, por lo que llama.cpp u Ollama requeririan conversion previa no incluida en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un encoder de 335 M de parametros con secuencias de 128 tokens, se espera un throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Accuracy MRPC (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| aybarsbaksoy/bert-large-uncased-mrpc-part1 | 335 M | 128 tokens (recomendado) | Clasificacion de pares (parafrasis) | 82,96% (declarado por el autor) | Apache 2.0 | Hugging Face |
| google-bert/bert-large-uncased | 335 M | 512 tokens | Modelo base preentrenado, sin cabeza de clasificacion | no aplica sin fine-tuning | Apache 2.0 | Hugging Face |
| TextAttack/bert-base-uncased-MRPC | 110 M | 128-512 tokens | Clasificacion de pares (parafrasis) | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

La comparacion con `TextAttack/bert-base-uncased-MRPC` se incluye por categoria y tarea, pero no se dispone de sus metricas en la informacion proporcionada, por lo que no se puede establecer una comparacion numerica directa. Frente al BERT-large base, la diferencia es la cabeza de clasificacion afinada y el objetivo especifico de MRPC.

## Limitaciones y advertencias

- Modelo experimental de uso academico: el autor lo describe explicitamente como un clasificador de parafrasis en ingles para la evaluacion de MRPC del ejercicio, no como un modelo de produccion general.
- Dominio restringido: MRPC contiene principalmente pares de frases de noticias; no se ha establecido el rendimiento en otros dominios, idiomas o textos sustancialmente mas largos.
- Truncado a 128 tokens: las frases largas pueden perder informacion y producir predicciones poco fiables; el tokenizer guardado declara un maximo de 512, por lo que hay que fijar explicitamente 128 si se quiere replicar el entrenamiento.
- Sesgos heredados: el modelo arrastra los sesgos del preentrenamiento de BERT y de los datos de fine-tuning de MRPC.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero una prediccion de parafrasis no implica que ninguna de las dos frases sea factualmente correcta.
- Licencia: el modelo base y el checkpoint son Apache 2.0, lo que permite uso comercial; el acceso y uso del dataset MRPC quedan sujetos a los terminos del propio dataset.
- Reproducibilidad numerica condicionada: los resultados registrados dependen de BF16 con SDPA en A100 y de un entorno concreto; otras GPUs, tamanos de batch o inferencia en float32 pueden dar valores ligeramente distintos.
- Sin soporte multilingue ni de tareas generativas: no debe usarse para traduccion, resumen, codigo ni dialogo.
- Sin datos de cuantizacion ni de despliegue en llama.cpp u Ollama: habria que convertir los pesos, y no se garantiza la equivalencia numerica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aybarsbaksoy/bert-large-uncased-mrpc-part1
- Modelo base: https://huggingface.co/google-bert/bert-large-uncased
- Dataset GLUE MRPC: https://huggingface.co/datasets/nyu-mll/glue
- Paper de BERT: https://arxiv.org/abs/1810.04805
- Paper de GLUE: https://arxiv.org/abs/1804.07461
