# Hooshaai/bert-nystrom-attention-sst2

## Resumen

`Hooshaai/bert-nystrom-attention-sst2` es un checkpoint de clasificacion de secuencias en ingles derivado de `bert-base-uncased` (110 M de parametros) en el que los bloques de atencion softmax cuadratica de las 12 capas del transformer se han sustituido por el mecanismo `nystrom_attention` de la libreria NeuralOps, con complejidad efectiva subcuadratica (O(N) u O(N log N) frente a O(N^2)). El modelo se ha ajustado y destilado sobre la tarea SST-2 del benchmark GLUE para clasificacion binaria de sentimiento (negativo/positivo).

El checkpoint se distribuye en un formato modular poco habitual: solo se serializan los pesos de atencion y la cabeza de clasificacion en FP16 (`attention_weights.safetensors`, unos 55 MB), mientras que los pesos congelados del BERT base se inicializan en tiempo de carga desde `bert-base-uncased` mediante codigo remoto (`modeling_neuralops_bert.py`). El proceso de destilacion se ejecuto en una unica NVIDIA GeForce RTX 3090 de 24 GB en 49,6 s y 221 pasos de optimizacion, con un pico de 7854 MB de VRAM.

Su relevancia es fundamentalmente metodologica: sirve como referencia reproducible de como sustituir atencion cuadratica por una aproximacion de Nystrom en un transformer estandar y medir el coste en calidad (caida de 3,90 puntos de exactitud frente al profesor BERT-base, de 91,63 % a 87,73 % en la validacion de SST-2) a cambio de una complejidad asintotica menor en secuencias largas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-base (12 capas) con atencion Nystrom en lugar de softmax cuadratica |
| Parametros totales | 110 M (heredados de `bert-base-uncased`); el repo solo almacena los pesos de atencion y la cabeza de clasificacion (~55 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; se hereda la de `bert-base-uncased` (512 tokens) |
| Tipos de cuantizacion | FP16 en los pesos de atencion serializados; no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, FP16, carga modular con `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased`, un transformer encoder de 12 capas y 110 M de parametros, y reemplaza en todas las capas el mecanismo de multi-head attention estandar por `nystrom_attention`, una aproximacion de bajo rango basada en el metodo de Nystrom que reduce la complejidad computacional de O(N^2) a O(N) u O(N log N). Los pesos base de BERT permanecen congelados; el repositorio almacena unicamente los parametros de atencion entrenados y la cabeza de clasificacion, que se aplican sobre el modelo base en el momento de la carga.

El entrenamiento sigue el protocolo "NeuralOps Cached Representation Distillation", con alineamiento de representaciones en dos etapas: primero una alineacion de subespacio oculto y despues una combinacion de divergencia KL sobre logits y entropia cruzada de la tarea. La destilacion se hizo desde el profesor `bert-base-uncased` ajustado en SST-2, con las representaciones del profesor cacheadas de forma offline para evitar reservar VRAM del profesor durante el entrenamiento. Se ejecutaron 221 pasos de optimizacion en 49,6 s sobre una RTX 3090 (24 GB), con un throughput efectivo de 36 507,5 tokens/s y un pico de 7854 MB de VRAM. El conjunto de evaluacion es la particion de validacion de SST-2 (872 muestras de clasificacion binaria).

## Capacidades

- Clasificacion binaria de sentimiento en ingles (etiquetas 0 = negativo, 1 = positivo) sobre la tarea SST-2 de GLUE.
- Clasificacion de secuencias cortas y medias de texto en ingles, con la ventana de contexto heredada de BERT-base (hasta 512 tokens).
- Inferencia con atencion subcuadratica, adecuada para secuencias largas donde el coste cuadratico de la atencion estandar resulta prohibitivo.
- Carga modular: reconstruye el modelo completo a partir de los pesos base de BERT y los pesos de atencion destilados.
- No soporta generacion de texto, tool calling, razonamiento multi-paso ni capacidades de agente: es un encoder de clasificacion, no un modelo generativo.
- No dispone de modo de razonamiento explicito ni de capacidades multimodales (vision, audio).

## Casos de uso

- Analisis de sentimiento en resenas de producto o comentarios de usuarios en ingles: el modelo clasifica cada texto como positivo o negativo con una exactitud de 87,73 % en la validacion de SST-2, suficiente para monitorizacion de opinion a escala con coste de inferencia bajo.
- Filtrado y moderacion de contenido en pipelines de ingestion: al ser un encoder de 110 M de parametros con pesos de atencion de 55 MB, puede desplegarse en CPU o en GPUs de gama media para prefiltrar textos por polaridad antes de etapas mas costosas.
- Clasificacion de tickets de soporte por tono (cliente satisfecho frente a cliente insatisfecho): se integra como paso previo al enrutado a agentes humanos o a colas de escalado.
- Investigacion sobre atencion subcuadratica: sirve como punto de partida reproducible para comparar mecanismos de atencion eficiente (Nystrom frente a softmax estandar) manteniendo fija la arquitectura base y el protocolo de destilacion.
- Evaluacion de tecnicas de destilacion con cache offline de representaciones: el checkpoint documenta el protocolo completo (dos etapas, 221 pasos, metricas de VRAM y throughput) y permite replicar el experimento en hardware de consumo.
- Benchmarking de librerias de atencion eficiente: al aislar los pesos de atencion en un fichero safetensors de 55 MB, facilita pruebas de carga, latencia y memoria en distintos backends sin arrastrar el modelo completo.
- Clasificacion de polaridad en encuestas abiertas o formularios: con textos cortos en ingles, el modelo ofrece una linea base ligera frente a soluciones basadas en LLM generativos.

## Benchmarks y rendimiento

Evaluacion sobre la particion de validacion de GLUE SST-2 (872 muestras binarias):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`nystrom_attention`) | Modelo destilado | Delta |
|---|---:|---:|---:|---:|
| Exactitud SST-2 | 91,63 % | 81,42 % | 87,73 % | +6,31 % |
| Entropia cruzada de validacion | 0,2428 | No calibrada | 0,3874 | Convergida |

Telemetria de entrenamiento (cluster HPC Sharif, RTX 3090 24 GB):

| Metrica | Valor |
|---|---|
| Duracion del entrenamiento | 49,6 s |
| Pasos de optimizacion | 221 |
| Throughput efectivo | 36 507,5 tokens/s |
| VRAM pico | 7854 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en FP32 ocupa aproximadamente 440 MB (110 M de parametros); en FP16, unos 220 MB. Los pesos de atencion descargados son solo ~55 MB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre es suficiente; el entrenamiento documentado se ejecuto en una NVIDIA GeForce RTX 3090 (24 GB) con un pico de 7854 MB.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification` y `trust_remote_code=True`; API de alto nivel `neuralops.hub.bert_zoo.load_pretrained_bert` o `neuralops.hub.load_surgeried_model`. No se documentan exportaciones a GGUF, ONNX ni soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no se publican cifras de latencia de inferencia; el unico dato de throughput disponible es el de entrenamiento (36 507,5 tokens/s en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-nystrom-attention-sst2` | 110 M (atencion destilada, ~55 MB) | 512 (heredado de BERT-base) | 87,73 % (validacion) | MIT | Hugging Face, carga con `trust_remote_code` |
| `bert-base-uncased` ajustado en SST-2 (profesor) | 110 M | 512 | 91,63 % (validacion) | Apache 2.0 (modelo base) | Hugging Face, `transformers` estandar |
| BERT-base con atencion softmax cuadratica (referencia) | 110 M | 512 | No disponible en esta informacion | Apache 2.0 | Hugging Face |

La comparativa se limita al profesor documentado en la propia model card; no se dispone de datos de otros modelos con atencion subcuadratica en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan analisis de sesgo; al heredar el vocabulario y los pesos congelados de `bert-base-uncased`, es previsible que arrastre los sesgos del corpus de preentrenamiento original (ingles, principalmente web).
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el modelo puede producir clasificaciones erroneas con confianza alta en textos ambiguos, sarcasticos o fuera de dominio; la entropia cruzada de validacion (0,3874) es notablemente superior a la del profesor (0,2428), lo que indica menor calibracion.
- Limitaciones de contexto e idioma: solo ingles y ventana de 512 tokens heredada de BERT-base; no se ha validado en otros idiomas ni en secuencias mas largas, donde el beneficio teorico de la atencion Nystrom seria mayor.
- Restricciones de licencia: licencia MIT para el checkpoint; el modelo base `bert-base-uncased` tiene su propia licencia (Apache 2.0), que debe respetarse al redistribuir.
- Caveats para produccion: requiere `trust_remote_code=True` y ejecuta codigo remoto (`modeling_neuralops_bert.py`) en la carga, lo que implica una revision de seguridad del codigo antes de desplegarlo; ademas, la carga depende de descargar `bert-base-uncased` para reconstruir el modelo completo. La caida de 3,90 puntos de exactitud frente al profesor debe tenerse en cuenta si la aplicacion exige precision cercana al estado del arte.
- El checkpoint se ha evaluado unicamente en la validacion de SST-2 (872 muestras); no hay evidencia de generalizacion a otras tareas de GLUE ni a dominios distintos.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-nystrom-attention-sst2
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- Repositorio NeuralOps en GitHub: https://github.com/tahamajs/NeuralOps
- Licencia MIT de NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com
- Modelo base: https://huggingface.co/bert-base-uncased
