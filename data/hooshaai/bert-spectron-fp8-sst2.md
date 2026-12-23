# Hooshaai/bert-spectron-fp8-sst2

## Resumen

`Hooshaai/bert-spectron-fp8-sst2` es un checkpoint derivado de `google-bert/bert-base-uncased` en el que los bloques de atencion softmax cuadratica de las 12 capas del transformer se han sustituido por el mecanismo `spectron_fp8`, perteneciente a la libreria NeuralOps (Attention Zoo). El modelo esta especializado en clasificacion binaria de sentimiento sobre la tarea SST-2 del benchmark GLUE y se distribuye como un conjunto modular de pesos de atencion y cabeza de clasificacion en FP16 de aproximadamente 55 MB, sin duplicar los pesos congelados del BERT base.

La relevancia tecnica del checkpoint reside en que demuestra que una atencion subcuadratica (complejidad efectiva O(N) u O(N log N)) puede destilarse desde el profesor BERT base hasta alcanzar un 86,01 % de accuracy en la particion de validacion de SST-2 (872 muestras), frente al 91,63 % del profesor y solo el 52,18 % del estudiante antes de la destilacion. El proceso se ejecuto en una unica NVIDIA GeForce RTX 3090 de 24 GB en 55,5 segundos y 112 pasos de optimizacion, con un pico de VRAM de 15.866 MB.

El modelo esta pensado para experimentacion en eficiencia de atencion y evaluacion de mecanismos subcuadraticos, no como un clasificador de sentimiento de proposito general listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT base (12 capas) con atencion subcuadratica `spectron_fp8` en sustitucion de la atencion softmax cuadratica |
| Parametros totales | 110 M (base `bert-base-uncased`); el repo solo almacena los pesos de atencion y la cabeza de clasificacion en FP16 (~55 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de `bert-base-uncased`, sin dato explicito en la model card) |
| Tipos de cuantizacion | No disponible; los pesos se serializan en FP16 (`attention_only_fp16`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`), carga modular sobre los pesos congelados de `bert-base-uncased` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (110 M de parametros, 12 capas, encoder bidireccional) y reemplaza en todas las capas el mecanismo de multi-head attention estandar por `spectron_fp8`, una atencion de escalado subcuadratico con complejidad operativa O(N) u O(N log N) frente a O(N^2). Los pesos base permanecen congelados y se inicializan en tiempo de carga desde el repositorio original; el repo solo distribuye los parametros de atencion destilados y la cabeza de clasificacion.

El entrenamiento sigue el protocolo NeuralOps Cached Representation Distillation: una primera etapa de alineamiento de subespacios ocultos y una segunda etapa de destilacion por divergencia KL sobre logits combinada con entropia cruzada de la tarea. La destilacion se realizo de forma offline con cache de representaciones del profesor, lo que elimino la necesidad de asignar VRAM al profesor durante el entrenamiento. Se ejecutaron 112 pasos de optimizacion en 55,5 segundos sobre una RTX 3090, con un throughput efectivo de 16.538,3 tokens/s y un pico de 15.866 MB de VRAM. El resultado es una recuperacion de +33,83 puntos porcentuales de accuracy respecto al estudiante sin destilar.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (etiquetas 0 = negativo, 1 = positivo) sobre la tarea SST-2 de GLUE.
- Clasificacion de secuencias de texto corto a medio, heredada de la cabeza de `AutoModelForSequenceClassification`.
- Inferencia con atencion subcuadratica, lo que reduce el coste asintotico en secuencias largas frente a BERT estandar.
- Carga modular: los pesos de atencion se aplican sobre `bert-base-uncased` mediante codigo remoto (`trust_remote_code=True`) o mediante la API `neuralops.hub.bert_zoo.load_pretrained_bert`.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso, vision ni audio.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Evaluacion comparativa de mecanismos de atencion subcuadratica: el checkpoint sirve como referencia reproducible para medir la perdida de accuracy al sustituir atencion cuadratica por `spectron_fp8` en un backbone BERT estandar, con una linea base clara (91,63 % profesor, 52,18 % estudiante sin destilar, 86,01 % destilado).
- Clasificacion de sentimiento en resenas cortas en ingles: con 86,01 % de accuracy en SST-2, es utilizable en prototipos de analisis de opinion sobre textos de una o dos frases, siempre que se acepte la brecha de ~5,6 puntos frente al BERT base.
- Investigacion en destilacion con cache offline: el protocolo NeuralOps permite reproducir el entrenamiento completo en una unica GPU consumer (RTX 3090) en menos de un minuto, lo que lo hace adecuado para experimentos academicos con recursos limitados.
- Banco de pruebas de serializacion modular de pesos: el formato `attention_only_fp16` (~55 MB) frente a los ~450 MB del BERT base completo permite estudiar estrategias de distribucion eficiente de checkpoints y adaptadores.
- Filtrado de comentarios o resenas en pipelines de datos: al ser un modelo de 110 M de parametros con pesos de atencion de 55 MB, puede desplegarse en entornos con memoria muy restringida para preetiquetar grandes volumenes de texto en ingles antes de un modelo mayor.
- Analisis de coste-eficiencia en atencion: permite medir empíricamente el trade-off entre complejidad subcuadratica y calidad en tareas de clasificacion, comparando latencia y memoria frente a `bert-base-uncased` en secuencias de distinta longitud.

## Benchmarks y rendimiento

Evaluacion sobre la particion de validacion de GLUE SST-2 (872 muestras de clasificacion binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`spectron_fp8`) | Modelo destilado | Delta |
|---|---:|---:|---:|---:|
| Accuracy GLUE SST-2 | 91,63 % | 52,18 % | 86,01 % | +33,83 % |
| Entropia cruzada de validacion | 0,2428 | Sin calibrar | 0,4375 | Convergido |

Telemetria de entrenamiento (Sharif HPC Cluster, RTX 3090 24 GB):

| Parametro | Valor |
|---|---|
| Duracion del entrenamiento | 55,5 s |
| Pasos de optimizacion | 112 |
| Throughput efectivo | 16.538,3 tokens/s |
| Pico de VRAM | 15.866 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo descarga ~55 MB de pesos de atencion y cabeza; en tiempo de ejecucion se cargan ademas los pesos congelados de `bert-base-uncased` (~440 MB en FP32), por lo que el pico de memoria ronda 1-2 GB segun lote y longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el entrenamiento de referencia se ejecuto en una NVIDIA GeForce RTX 3090 de 24 GB con un pico de 15.866 MB.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (GTX 1060 6 GB, RTX 2060, RTX 3060, RTX 4090) e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (via `AutoModelForSequenceClassification`), API `neuralops.hub.bert_zoo.load_pretrained_bert` y `neuralops.hub.load_surgeried_model`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se han publicado mediciones de latencia de inferencia; el unico dato de throughput disponible es el del entrenamiento (16.538,3 tokens/s en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-spectron-fp8-sst2` | 110 M (55 MB en repo) | No disponible | 86,01 % | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 tokens | 91,63 % (en esta evaluacion) | Apache 2.0 | Hugging Face, `transformers` estandar |
| Modelos de atencion subcuadratica comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de otros modelos de la misma categoria (BERT con atencion subcuadratica) en la informacion proporcionada.

## Limitaciones y advertencias

- Brecha de rendimiento: el modelo destilado pierde 5,62 puntos de accuracy frente al profesor `bert-base-uncased` en SST-2 (86,01 % frente a 91,63 %), por lo que no es equivalente al BERT base para tareas sensibles a la precision.
- Dominio limitado: esta entrenado y evaluado exclusivamente en SST-2 (clasificacion binaria de sentimiento en ingles); no se ha validado en otras tareas de GLUE ni en dominios distintos.
- Idioma: solo soporta ingles; su uso en castellano no esta respaldado por la model card.
- Dependencia de codigo remoto: la carga requiere `trust_remote_code=True` y el modulo `modeling_neuralops_bert.py`, lo que implica ejecutar codigo del autor y depender de la libreria NeuralOps; no es compatible con el flujo estandar de `transformers` sin ese shim.
- Pesos incompletos: el repositorio no contiene el modelo completo, sino solo los pesos de atencion y la cabeza; la carga reconstruye el resto desde `bert-base-uncased`, por lo que la inferencia falla si no hay acceso al modelo base.
- Riesgo de alucinacion: no aplica en sentido generativo (es un clasificador), pero si existe riesgo de clasificaciones erroneas en textos fuera de distribucion o con negaciones y sarcasmo.
- Sesgos: no se documentan analisis de sesgo; al heredar el backbone y los datos de `bert-base-uncased` y SST-2, es previsible que arrastre los sesgos de esos corpus.
- Madurez: el modelo tiene 48 descargas y 0 likes en Hugging Face, con fechas de creacion y actualizacion en 2026; no hay evidencia de uso en produccion ni de validacion independiente.
- Licencia MIT: permite uso comercial, pero la licencia del modelo base (`bert-base-uncased`, Apache 2.0) y la del codigo remoto de NeuralOps deben verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-spectron-fp8-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
