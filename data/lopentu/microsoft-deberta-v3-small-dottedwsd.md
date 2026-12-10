# lopentu/microsoft-deberta-v3-small-DottedWSD

## Resumen

microsoft-deberta-v3-small-DottedWSD es un ajuste fino (fine-tuning) del modelo microsoft/deberta-v3-small publicado por el usuario lopentu en Hugging Face. Se trata de un clasificador de texto orientado a una tarea muy concreta: la desambiguacion de sentidos (word sense disambiguation) sobre chino mandarin de Taiwan, combinando la asignacion de sentidos de Chinese Wordnet (CWN) con el etiquetado de polisemia regular (tipos "dot") en nombres propios. No es un modelo generativo, sino un encoder DeBERTa-v2 con una cabeza de clasificacion por token.

El checkpoint tiene 141.896.450 parametros (unos 142 millones) y un tamano de repositorio de 0,9 GB, lo que lo situa en la gama de modelos pequenos y desplegables en hardware modesto. La licencia es MIT, lo que permite uso comercial sin restricciones significativas. El modelo se distribuye como parte del ecosistema de la herramienta CwnSenseTagger, que gestiona la segmentacion y el etiquetado morfosintactico previo.

Su relevancia es acotada pero clara: cubre una necesidad linguistica especifica (sentidos de CWN y polisemia regular en nombres propios) con un rendimiento declarado de 0,9006 de accuracy y una perdida de validacion de 0,2385. No compite con los grandes modelos de lenguaje generalistas, sino que resuelve una subtarea de procesamiento del lenguaje natural chino con un coste computacional bajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder DeBERTa-v2 (fine-tuning de microsoft/deberta-v3-small) con cabeza de clasificacion de tokens |
| Parametros totales | 141.896.450 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende de la configuracion heredada de deberta-v3-small; no declarada en la model card) |
| Tipos de cuantizacion | no disponible (el autor recomienda bfloat16 o float32 en inferencia, no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | chino mandarin de Taiwan (texto de entrada); la model card no declara lista formal de idiomas |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Libreria | transformers 4.46.2 |
| Modelo base | microsoft/deberta-v3-small |
| Tarea (pipeline) | text-classification |
| Dataset de entrenamiento | no disponible (la model card indica "None dataset") |

## Arquitectura y entrenamiento

El modelo parte de microsoft/deberta-v3-small, un encoder de la familia DeBERTa-v2 que emplea atencion desenredada (disentangled attention) y una representacion relativa de posiciones mejorada. El ajuste fino anade una cabeza de clasificacion que asigna, para cada token, un sentido de Chinese Wordnet (`sense_id`), un tipo de polisemia regular (`RP:<type>`) en nombres propios, o `None` cuando no hay candidatos. La tarea combina por tanto desambiguacion de sentidos y etiquetado de polisemia regular (de ahi el sufijo "DottedWSD").

Los hiperparametros de entrenamiento declarados son: learning rate 5e-05, batch de entrenamiento de 64 con 8 pasos de acumulacion (batch efectivo de 512), 3 epocas, semilla 42, optimizador adamw_8bit con betas (0,9, 0,999) y epsilon 1e-08, scheduler coseno con warmup del 10 %. El entrenamiento se ejecuto con Transformers 4.46.2, PyTorch 2.5.0+cu121, Datasets 3.0.1 y Tokenizers 0.20.1. La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset, y no menciona fases de RLHF ni DPO (no procede en un encoder de clasificacion).

## Capacidades

- Clasificacion de texto a nivel de token para desambiguacion de sentidos de Chinese Wordnet (CWN) en chino mandarin de Taiwan.
- Asignacion de tipos de polisemia regular (tipos "dot") a nombres propios, devolviendo etiquetas del estilo `RP:<type>`.
- Integracion con la libreria CwnSenseTagger (version 1.0 o superior) para etiquetar texto crudo con segmentacion CKIP o texto ya segmentado y etiquetado morfosintacticamente.
- Inferencia en bfloat16 sobre GPU CUDA compatible (por defecto) o en float32 para reproducir la evaluacion del articulo.
- Interfaz de linea de comandos (`cwn-sense-tagger`) y API de Python (`DottedWsdTagger`).
- No soporta generacion de texto, razonamiento, codigo, vision, audio, tool calling ni agentes: es un encoder discriminativo.
- Capacidades multilingues: limitadas al chino de Taiwan segun la model card; no se declaran otros idiomas.

## Casos de uso

- Anotacion linguistica de corpus: el modelo permite etiquetar automaticamente corpus de chino mandarin de Taiwan con sentidos de CWN y tipos de polisemia regular, acelerando la construccion de recursos anotados que de otro modo requeririan anotacion manual.
- Investigacion en desambiguacion de sentidos: sirve como linea base reproducible para experimentos de WSD en chino, con el codigo de reproduccion disponible en el repositorio lopentu/dotted-wsd-public y el articulo de Chen, Lian y Hsieh (2026).
- Procesamiento de nombres propios en pipelines de PLN: la deteccion de polisemia regular en nombres propios es util en sistemas de extraccion de entidades y normalizacion de menciones, donde un mismo nombre puede referirse a entidades de tipos distintos.
- Enriquecimiento de bases de datos lexicas: el modelo puede poblar o validar entradas de Chinese Wordnet con sentidos asignados automaticamente sobre texto real, reduciendo el trabajo de curaduria.
- Analisis de texto para linguistas computacionales: permite estudiar la distribucion de sentidos y de polisemia regular en corpus de Taiwan sin necesidad de infraestructura de GPU de gran escala, dado el reducido tamano del modelo (142 M de parametros).
- Integracion en herramientas de diccionario o ensenanza de chino: un servicio que, dada una frase, devuelva el sentido concreto de cada palabra y su definicion, util para materiales didacticos o diccionarios electronicos.
- Preprocesamiento para tareas posteriores de PLN: la salida de sentidos puede alimentar sistemas de traduccion automatica, recuperacion de informacion o analisis de sentimiento que se beneficien de la desambiguacion lexica.

## Benchmarks y rendimiento

La model card declara los siguientes resultados en el conjunto de evaluacion durante el entrenamiento:

| Epoca | Paso | Perdida de entrenamiento | Perdida de validacion | Accuracy |
|---|---|---|---|---|
| 0,9997 | 770 | 0,2649 | 0,2550 | 0,8982 |
| 1,9994 | 1540 | 0,2300 | 0,2428 | 0,8981 |
| 2,9990 | 2310 | 0,2417 | 0,2385 | 0,9006 |

El model-index oficial no contiene resultados adicionales (`results: []`). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, y no procede compararlos porque el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: en float32, aproximadamente 0,57 GB solo para pesos (142 M de parametros x 4 bytes), mas activaciones y overhead; en bfloat16, unos 0,28 GB para pesos. En la practica, cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA y bfloat16 (por ejemplo, RTX 3090, RTX 4090, A100, H100) para el modo por defecto; tambien funciona en GPUs mas modestas en float32.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer modernas (GTX 1650 en adelante, con margen amplio).
- Opciones de despliegue: transformers (libreria nativa), text-embeddings-inference (tag `text-embeddings-inference` presente en el repo) y endpoints compatibles; la model card no menciona vLLM, llama.cpp, Ollama ni TGI para este checkpoint, aunque al ser un encoder pequeno es desplegable con herramientas estandar de transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera baja latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lopentu/microsoft-deberta-v3-small-DottedWSD | 141,9 M | no disponible | Clasificacion de sentidos CWN y polisemia regular | MIT | Hugging Face |
| microsoft/deberta-v3-small (modelo base) | ~141 M | no disponible | Encoder generalista (NLU) | MIT | Hugging Face |
| Modelos WSD chinos especializados | no disponible | no disponible | Desambiguacion de sentidos | no disponible | no disponible |

No se dispone de datos de rendimiento de alternativas comparables en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible. El modelo base microsoft/deberta-v3-small es el referente directo; cualquier comparacion con otros sistemas de WSD en chino requeriria consultar el articulo de Chen, Lian y Hsieh (2026).

## Limitaciones y advertencias

- Ambito linguistico restringido: el modelo esta entrenado para chino mandarin de Taiwan y sentidos de Chinese Wordnet; su uso fuera de ese dominio o idioma no esta respaldado por la model card.
- La model card esta generada automaticamente y carece de secciones sustantivas ("More information needed" en descripcion, usos previstos, datos de entrenamiento y limitaciones), lo que reduce la trazabilidad del ajuste.
- El dataset de entrenamiento no se declara ("None dataset"), por lo que no es posible evaluar la composicion, el sesgo ni la cobertura del mismo.
- Riesgo de alucinacion: al ser un clasificador discriminativo no genera texto libre, pero puede asignar sentidos incorrectos con alta confianza en palabras ambiguas o fuera de dominio; la propia model card advierte que el calculo en bfloat16 puede cambiar predicciones entre sentidos casi empatados, por lo que recomienda float32 para reproducir la evaluacion.
- Dependencia de la segmentacion y el etiquetado morfosintactico previos: la calidad de la salida depende de CKIP o del preprocesamiento aplicado al texto.
- Licencia MIT: permite uso comercial y modificacion con escasas restricciones, pero conviene conservar el aviso de copyright y verificar las licencias de las dependencias (CwnSenseTagger, CKIP) en produccion.
- Popularidad muy baja (29 descargas, 0 likes) y actualizacion reciente del repositorio (diciembre de 2026), lo que implica poca validacion externa por parte de la comunidad.
- No apto para tareas generativas, de razonamiento, codigo o vision; usarlo fuera de su tarea de clasificacion producira resultados sin sentido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lopentu/microsoft-deberta-v3-small-DottedWSD
- Modelo base: https://huggingface.co/microsoft/deberta-v3-small
- Repositorio CwnSenseTagger: https://github.com/lopentu/CwnSenseTagger
- Documentacion de CwnSenseTagger: https://lopentu.github.io/CwnSenseTagger/
- Codigo de reproduccion de experimentos: https://github.com/lopentu/dotted-wsd-public
- Articulo de referencia (Chen, Lian y Hsieh, 2026): https://doi.org/10.1017/nlp.2026.10033
