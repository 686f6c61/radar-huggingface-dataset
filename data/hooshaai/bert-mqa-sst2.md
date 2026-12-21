# Hooshaai/bert-mqa-sst2

## Resumen

`Hooshaai/bert-mqa-sst2` es un checkpoint derivado de `bert-base-uncased` en el que los bloques de atencion softmax cuadratica de las 12 capas del transformer se han sustituido por el mecanismo `mqa` (multi-query attention) de la libreria NeuralOps. El modelo se ha entrenado y evaluado sobre la tarea SST-2 del benchmark GLUE (clasificacion binaria de sentimiento en ingles) mediante un protocolo de destilacion por representaciones en cache, sin asignar VRAM al modelo profesor.

La relevancia practica del checkpoint es doble: por un lado, sirve como sonda experimental de atencion subcuadratica (complejidad efectiva O(N) u O(N log N) frente a O(N^2)); por otro, su serializacion es modular y solo incluye los pesos de atencion y la cabeza de clasificacion en FP16 (~55 MB), reconstruyendo los pesos congelados del BERT base en tiempo de carga. El entrenamiento se ejecuto en una unica NVIDIA GeForce RTX 3090 de 24 GB durante 149,8 s y 184 pasos de optimizacion.

El resultado medido es modesto: la exactitud en SST-2 se queda en 50,92 % (frente al 91,63 % del profesor `bert-base-uncased`), lo que indica que la destilacion no ha convergido a un clasificador util. El modelo es, por tanto, una pieza de investigacion sobre eficiencia de atencion mas que un clasificador listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base con atencion `mqa` subcuadratica en las 12 capas |
| Parametros totales | ~110 M (BERT-base subyacente); solo ~55 MB de pesos de atencion y cabeza en FP16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de `bert-base-uncased`, 512 tokens, no confirmado en la ficha) |
| Tipos de cuantizacion | FP16 (formato nativo del checkpoint); no se documentan otras |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (solo atencion + cabeza), con shim remoto `modeling_neuralops_bert.py` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (12 capas, ~110 M de parametros) y reemplaza la atencion multi-cabeza estandar por el mecanismo `mqa` de NeuralOps, que reduce la complejidad operativa efectiva de O(N^2) a O(N) u O(N log N). Los pesos base de BERT permanecen congelados y se inicializan dinamicamente desde `bert-base-uncased` al cargar el checkpoint; el repositorio solo almacena los parametros de atencion entrenados y la cabeza de clasificacion en FP16 (~55 MB), lo que reduce el footprint de descarga frente a los ~450 MB del BERT completo.

El entrenamiento sigue el protocolo de destilacion de representaciones en cache de NeuralOps, en dos fases: alineacion de subespacio oculto (fase 1) y KL sobre logits mas entropia cruzada de la tarea (fase 2). Se ejecuto en una RTX 3090 de 24 GB con 184 pasos de optimizacion, 149,8 s de duracion, throughput efectivo de 10.060,9 tokens/s y un pico de VRAM de 5.825 MB, sin asignar VRAM al profesor gracias al cache offline de representaciones. La evaluacion se realizo sobre el split de validacion de SST-2 (872 muestras binarias).

## Capacidades

- Clasificacion binaria de sentimiento en ingles (etiquetas 0 = negativo, 1 = positivo).
- Clasificacion de secuencias de texto corto a nivel de frase.
- Inferencia con atencion subcuadratica (escalado O(N) u O(N log N)) apta para secuencias largas en terminos teoricos.
- Carga modular via `neuralops.hub.bert_zoo.load_pretrained_bert` o `AutoModelForSequenceClassification` con `trust_remote_code=True`.
- No soporta generacion de texto, tool calling, agentes, vision ni audio.
- Capacidad multilingue: no disponible (solo ingles).

## Casos de uso

- Sonda experimental de atencion subcuadratica: util para reproducir el protocolo de destilacion de NeuralOps y comparar `mqa` frente a MHA en tareas GLUE, dado que el checkpoint documenta exactamente hiperparametros, pasos y telemetria de hardware.
- Analisis de sentimiento en prototipos de investigacion: el modelo expone una cabeza de clasificacion binaria sobre SST-2 con la que se pueden construir pipelines de evaluacion de tecnicas de eficiencia sin reentrenar desde cero.
- Benchmark de destilacion sin VRAM de profesor: el protocolo de representaciones en cache permite reproducir experimentos en una unica GPU consumer de 24 GB, lo que lo hace adecuado para laboratorios con recursos limitados.
- Estudio de colapso de destilacion: con 50,92 % de exactitud (cerca del azar binario) y entropia cruzada de 0,7432, el checkpoint sirve como caso negativo para analizar por que una destilacion de 184 pasos no transfiere la señal del profesor.
- Integracion en pipelines de serializacion modular: el formato `attention_weights.safetensors` de ~55 MB es un ejemplo practico de despliegue de adaptadores de atencion sobre un BERT base congelado compartido entre varias tareas.
- Evaluacion comparativa de mecanismos de atencion en la zoo de NeuralOps: el checkpoint se puede emparejar con otras variantes (`mqa`, lineal, etc.) del mismo repositorio para trazar curvas de exactitud frente a coste computacional.

## Benchmarks y rendimiento

Evaluacion sobre el split de validacion de GLUE SST-2 (872 muestras binarias):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante `mqa` pre-KD | Modelo destilado post-KD | Delta |
|---|---|---|---|---|
| Exactitud SST-2 | 91,63 % | 50,92 % | 50,92 % | +0,00 % |
| Entropia cruzada de validacion | 0,2428 | no calibrada | 0,7432 | convergida |

Telemetria de entrenamiento (RTX 3090 24 GB): 149,8 s, 184 pasos, 10.060,9 tokens/s, pico de VRAM 5.825 MB.

## Requisitos de hardware

- VRAM de inferencia: el checkpoint descarga ~55 MB, pero al reconstruir el BERT base completo en FP16 se requiere aproximadamente 220-250 MB de pesos mas activaciones; en FP32, ~450 MB mas activaciones.
- GPU recomendadas: cualquier GPU consumer con >= 2 GB de VRAM es suficiente para inferencia; el entrenamiento documentado se ejecuto en una RTX 3090 de 24 GB con pico de 5.825 MB.
- Cabe en GPU consumer: si, en GTX 1650, RTX 3050, RTX 4090 y similares.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, API `neuralops.hub` (`load_pretrained_bert`, `load_surgeried_model`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se han publicado mediciones de inferencia; solo se conoce el throughput de entrenamiento (10.060,9 tokens/s en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-mqa-sst2` | ~110 M (55 MB en checkpoint) | no disponible | 50,92 % | MIT | Hugging Face |
| `bert-base-uncased` (profesor) | ~110 M | 512 | 91,63 % (segun la ficha) | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | ~110 M | 512 | no disponible en la informacion | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | ~66 M | 512 | no disponible en la informacion | Apache 2.0 | Hugging Face |

La comparativa se limita a la referencia del profesor que aparece en la propia model card; no se han publicado cifras de los modelos alternativos en la informacion disponible.

## Limitaciones y advertencias

- Exactitud de 50,92 % en SST-2, practicamente equivalente a un clasificador aleatorio binario: el modelo no es util como clasificador de sentimiento en produccion.
- La entropia cruzada de validacion (0,7432) indica una calibracion pobre frente al profesor (0,2428).
- Solo soporta ingles; no hay evaluacion multilingue.
- Requiere `trust_remote_code=True` y ejecucion de codigo remoto (`modeling_neuralops_bert.py`), lo que introduce una superficie de confianza adicional en produccion.
- Depende de la libreria NeuralOps para la carga modular; la compatibilidad con el ecosistema estandar de `transformers` no esta garantizada fuera del shim proporcionado.
- La longitud de contexto no esta documentada explicitamente en la ficha; se asume la de `bert-base-uncased` (512 tokens), sin confirmar.
- Licencia MIT permite uso comercial, pero el modelo base `bert-base-uncased` esta bajo Apache 2.0 y sus terminos aplican al uso derivado.
- No se han publicado mediciones de latencia, throughput de inferencia ni evaluaciones fuera de SST-2.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-mqa-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
