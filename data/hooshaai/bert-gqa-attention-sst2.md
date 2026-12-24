# Hooshaai/bert-gqa-attention-sst2

## Resumen

`Hooshaai/bert-gqa-attention-sst2` es un checkpoint derivado de `google-bert/bert-base-uncased` (110 M de parametros) en el que los bloques de atencion softmax cuadratica de las 12 capas del transformer se han sustituido por un mecanismo `gqa_attention` (Grouped Query Attention) de la libreria NeuralOps. El modelo se ha ajustado para clasificacion binaria de sentimiento en la tarea SST-2 del benchmark GLUE y se distribuye como pesos modulares: unicamente las matrices de atencion y la cabeza de clasificacion en FP16 (`attention_weights.safetensors`, unos 55 MB), mientras que los pesos congelados del BERT base se reconstruyen al cargar mediante codigo remoto.

Lo desarrolla Mohammad Taha Majlesi (Hoosha AI) dentro del proyecto "Subquadratic Attention Zoo" de NeuralOps. El problema que aborda es la reduccion de la complejidad computacional de la atencion (de O(N^2) a O(N) u O(N log N) efectivos) manteniendo la precision del modelo original mediante destilacion de representaciones en cache. Es relevante ahora porque propone una via practica de evaluar variantes de atencion subcuadratica sobre arquitecturas consolidadas como BERT, con un protocolo de destilacion que evita reservar VRAM para el modelo profesor.

Los datos publicados indican una accuracy de 91,40 % en la particion de validacion de SST-2 tras la destilacion, frente al 91,63 % del profesor `bert-base-uncased`, una caida de 0,23 puntos porcentuales. El modelo es solo para ingles, licencia MIT y pipeline `text-classification`. El repositorio tiene 35 descargas y 0 likes en el momento de redactar la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-Base con atencion GQA (`gqa_attention`) en las 12 capas, en lugar de MHA softmax cuadratica |
| Parametros totales | 110 M (base BERT-Base); el repo almacena solo pesos de atencion y cabeza (~55 MB en FP16) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (BERT-Base estandar soporta 512 tokens) |
| Tipos de cuantizacion | FP16 en el checkpoint publicado; no se mencionan otras cuantizaciones |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors modular (`attention_weights.safetensors`, FP16, ~55 MB); el repo completo ocupa 0,5 GB |
| Libreria de carga | neuralops (con shim para transformers via `trust_remote_code=True`) |
| Tarea | Clasificacion binaria de sentimiento (SST-2) |
| Modelo base | google-bert/bert-base-uncased |
| Dataset de entrenamiento/evaluacion | GLUE SST-2 |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased`, un transformer encoder de 12 capas y 110 M de parametros. En todas las capas se reemplaza la atencion multi-cabeza (MHA) estandar por `gqa_attention`, un esquema de Grouped Query Attention en el que varias cabezas de consulta comparten grupos de claves y valores. El autor declara complejidad operativa efectiva O(N) u O(N log N) frente a O(N^2) de MHA, si bien no se detallan los parametros concretos del mecanismo (numero de grupos, dimensiones) ni si se ha medido empíricamente la reduccion de coste.

El entrenamiento utiliza el "NeuralOps Cached Representation Distillation Protocol": las representaciones del profesor (BERT-Base original) se almacenan en disco para alinear al estudiante sin mantener el profesor en VRAM en tiempo de destilacion. El proceso se ejecuto en una NVIDIA GeForce RTX 3090 (24 GB) con 206 pasos de optimizacion en 48,2 segundos, a 35.013,4 tokens/s y con un pico de VRAM de 23.021 MB. La destilacion es en dos etapas: alineacion de representaciones ocultas en subespacios y, despues, KL sobre logits mas entropia cruzada de la tarea. El checkpoint final se evalua en la particion de validacion de SST-2 (872 ejemplos).

## Capacidades

- Clasificacion binaria de sentimiento en texto en ingles (etiquetas 0 = negativo, 1 = positivo) sobre frases o secuencias cortas, segun SST-2.
- Extraccion de representaciones internas de un encoder tipo BERT con atencion GQA (util como objeto de investigacion).
- Carga modular: solo se descargan los pesos de atencion y la cabeza; los pesos base se reconstruyen desde `bert-base-uncased`.
- Ejecucion con `AutoModelForSequenceClassification` de transformers (con `trust_remote_code=True`) y con la API `neuralops.hub.bert_zoo` / `load_surgeried_model`.
- No hay soporte documentado de generacion de texto, razonamiento multi-paso, tool calling, agentes, vision ni audio.
- Idiomas: solo ingles.

## Casos de uso

- Analisis de sentimiento en redes sociales y resenas de producto en ingles: el modelo clasifica frases cortas en positivas o negativas con un encoder de 110 M de parametros, lo que lo hace adecuado para procesar volumenes grandes en CPU o en una unica GPU consumer.
- Filtrado previo en pipelines de moderacion: como etapa clasificadora ligera sobre el texto en bruto antes de pasar a un modelo mas grande, aprovechando que el checkpoint pesa ~55 MB frente a los ~450 MB de BERT-Base completo.
- Investigacion en atencion subcuadratica: comparar la precision de `gqa_attention` frente a MHA softmax en una tarea estandar de GLUE (SST-2) con la misma base y el mismo protocolo de destilacion.
- Benchmark de infraestructura de destilacion: replicar el protocolo de destilacion en cache sobre una RTX 3090 o equivalente para validar metricas de VRAM pico, throughput y tiempo de entrenamiento declaradas por el autor.
- Clasificacion embebida o en el borde: el tamano reducido de los pesos modulares y la naturaleza encoder-only permiten desplegarlo en entornos con memoria limitada si se cuantiza a int8 o se ejecuta en CPU.
- Pruebas de concepto con la API `neuralops`: integrar el modelo via `load_pretrained_bert` o `load_surgeried_model` para validar el flujo de carga modular frente a la carga clasica de transformers.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card sobre la particion de validacion de GLUE SST-2 (872 ejemplos):

| Metrica | Profesor `bert-base-uncased` | Estudiante `gqa_attention` pre-KD | Modelo destilado | Delta |
|---|---:|---:|---:|---:|
| Accuracy SST-2 | 91,63 % | 91,63 % | 91,40 % | -0,23 pp |
| Entropia cruzada de validacion | 0,2428 | sin calibrar | 0,2868 | no aplica |

Telemetria de entrenamiento declarada (RTX 3090 24 GB):

| Metrica | Valor |
|---|---|
| Duracion | 48,2 s |
| Pasos de optimizacion | 206 |
| Throughput | 35.013,4 tokens/s |
| VRAM pico | 23.021 MB |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- El modelo completo requiere cargar la base `bert-base-uncased` (~110 M de parametros, ~440 MB en FP32, ~220 MB en FP16) mas los ~55 MB de pesos de atencion.
- Inferencia en FP32: aproximadamente 440-500 MB de VRAM/RAM; en FP16: aproximadamente 250-300 MB. Cabe holgadamente en cualquier GPU consumer (GTX 1060 6 GB, RTX 2060, RTX 3060, RTX 4090) y en CPU.
- Para el entrenamiento de destilacion descrito, el autor reporta un pico de 23.021 MB en una RTX 3090 (24 GB), lo que implica una GPU de al menos 24 GB si se replica el protocolo tal cual.
- Despliegue: la model card proporciona ejemplos para `transformers` (`AutoModelForSequenceClassification` con `trust_remote_code=True`) y para la API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). No hay informacion sobre soporte en vLLM, llama.cpp, Ollama o TGI; el hecho de que se distribuya como pesos modulares con codigo remoto sugiere que esos motores requeririan adaptacion previa.
- Latencia y throughput no estan medidos en inferencia; solo consta el throughput de entrenamiento (35.013,4 tokens/s en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Notas |
|---|---|---|---|---|---|
| `Hooshaai/bert-gqa-attention-sst2` | 110 M | no disponible | 91,40 % (validacion) | MIT | Atencion GQA destilada, pesos modulares de ~55 MB |
| `google-bert/bert-base-uncased` | 110 M | 512 | 91,63 % (profesor, mismo protocolo) | Apache-2.0 | MHA estandar, pesos completos ~440 MB |
| `textattack/bert-base-uncased-SST-2` | 110 M | 512 | no disponible (referencia habitual ~93 % en SST-2, no verificado en esta ficha) | Apache-2.0 | Checkpoint comunitario de clasificacion SST-2, MHA estandar |
| DistilBERT-Base (referencia cualitativa) | 66 M | 512 | inferior tipico a BERT-Base; sin dato concreto | Apache-2.0 | Modelo más ligero, no emplea GQA |

La comparativa se limita a los datos presentes: no hay resultados de `Hooshaai/bert-gqa-attention-sst2` en otros benchmarks ni en otros modelos aparte del profesor y la referencia al checkpoint comunitario.

## Limitaciones y advertencias

- Tarjeta de modelo incompleta: la descripcion se corta en la seccion de enlaces ("Benchmark Dataset: Hooshaai/ne..."), de modo que no se documentan hiperparametros del protocolo de destilacion, numero de grupos de `gqa_attention` ni la longitud de contexto efectiva.
- Sesgos: no se evalua sobre conjuntos distintos de SST-2; el modelo hereda los sesgos de `bert-base-uncased` y de SST-2 (resenas de peliculas en ingles).
- Solo ingles: cualquier uso en castellano u otros idiomas esta fuera del ambito entrenado y no se ha evaluado.
- Riesgo de alucinacion irrelevante en sentido estricto (es un clasificador), pero si puede emitir etiquetas erroneas con alta confianza en dominios fuera de distribucion.
- Licencia MIT: permite uso comercial, pero la base BERT original tiene licencia Apache-2.0 y el codigo remoto (`modeling_neuralops_bert.py`) se ejecuta con `trust_remote_code=True`, lo que conlleva revisar el codigo de terceros antes de desplegarlo en produccion.
- Checkpoint modular: el repositorio no contiene los pesos base y depende de la descarga de `bert-base-uncased` y de la libreria NeuralOps; sin esos componentes, la carga en `transformers` falla.
- Discrepancia de identificador: la model card muestra ejemplos con la organizacion `tahamajs`, mientras que el ID en Hugging Face es `Hooshaai/bert-gqa-attention-sst2`. Conviene verificar la carga con el ID actual.
- Solo se han publicado metricas en una particion de validacion (872 ejemplos) y un unico entrenamiento (206 pasos); no hay informacion sobre estabilidad, repetibilidad ni evaluacion en la particion de test.
- Uso en produccion desaconsejado sin evaluacion propia: el modelo es un artefacto de investigacion sobre atencion subcuadratica, no un clasificador afinado con validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-gqa-attention-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Organizacion en Hugging Face: https://huggingface.co/Hooshaai
- GitHub Hoosha AI: https://github.com/Hooshaai
- Libreria NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia ML de NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Blog de investigacion: https://hooshaai.substack.com/
- Dataset de benchmark: la referencia aparece truncada en la model card (`Hooshaai/ne...`) y no se puede enlazar completa
