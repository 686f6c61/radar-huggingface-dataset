# Hooshaai/bert-lola-attention-sst2

## Resumen

`Hooshaai/bert-lola-attention-sst2` es un checkpoint destilado de `bert-base-uncased` (110 millones de parametros) en el que los bloques de atencion softmax cuadratica de las 12 capas del transformer se han sustituido por el mecanismo `lola_attention` de la libreria NeuralOps, de complejidad subcuadratica (O(N) u O(N log N)). El modelo esta especializado en clasificacion binaria de sentimiento sobre la tarea SST-2 del benchmark GLUE y se distribuye con licencia MIT.

Lo relevante del artefacto no es el rendimiento (82,68 % de accuracy en la particion de validacion de SST-2, frente al 91,63 % del profesor `bert-base-uncased`), sino el formato de serializacion: solo se publican los pesos de atencion y la cabeza de clasificacion en FP16 (`attention_weights.safetensors`, unos 55 MB), mientras que los pesos congelados del BERT base se reconstruyen en tiempo de carga mediante codigo remoto (`modeling_neuralops_bert.py`). El autor reporta un proceso de destilacion con protocolo de cache offline de representaciones ejecutado en una RTX 3090 de 24 GB en 51,9 segundos y 218 pasos de optimizacion.

El modelo esta pensado como demostracion reproducible de atencion subcuadratica aplicada a un transformer estandar, no como un clasificador de sentimiento listo para produccion: pierde casi 9 puntos de accuracy respecto al profesor y su ecosistema de carga depende de la libreria `neuralops` y de `trust_remote_code=True`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base con atencion `lola_attention` subcuadratica (O(N) u O(N log N)) en las 12 capas |
| Parametros totales | 110 millones (base `bert-base-uncased`); el repo solo almacena los pesos de atencion y la cabeza de clasificacion (~55 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de `bert-base-uncased`, 512 tokens, no confirmada en la model card) |
| Tipos de cuantizacion | No disponible; los pesos se publican en FP16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (FP16, `attention_weights.safetensors`); requiere descarga de los pesos base de `bert-base-uncased` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y reemplaza la atencion multi-cabeza softmax cuadratica por el mecanismo `lola_attention` en todas las capas. La model card declara una complejidad operativa efectiva de O(N) u O(N log N) frente a O(N^2) del MHA estandar, lo que en teoria permitiria secuencias mas largas con coste reducido, aunque no se aportan mediciones de throughput o memoria en secuencias largas que lo respalden.

El entrenamiento sigue el protocolo de destilacion de representaciones en cache de NeuralOps, en dos fases: alineamiento de subespacios ocultos (Stage 1) y destilacion por KL sobre logits mas entropia cruzada de la tarea (Stage 2). Se ejecuto en una NVIDIA GeForce RTX 3090 de 24 GB con 218 pasos de optimizacion, 51,9 segundos de duracion, 34.430,5 tokens/s de throughput efectivo y un pico de VRAM de 8.360 MB, sin asignar VRAM al profesor gracias al cache offline de representaciones. No se detallan hiperparametros, tamano de batch, tasa de aprendizaje ni composicion exacta del conjunto de destilacion mas alla de GLUE/SST-2.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (etiquetas 0 = negativo, 1 = positivo) sobre la tarea SST-2 de GLUE.
- Extraccion de representaciones contextuales de BERT-base para tareas de comprension de lenguaje, siempre que se use la atencion sustituida.
- Inferencia con la API estandar de Hugging Face Transformers (`AutoModelForSequenceClassification` con `trust_remote_code=True`) y con la API modular de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`).
- Carga modular de pesos: reconstruye el BERT base congelado y aplica encima los parametros de atencion destilados.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento: es un encoder de clasificacion.
- Capacidad multilingue: no disponible; solo ingles.

## Casos de uso

- Analisis de sentimiento en resenas o tuits en ingles: el modelo clasifica secuencias binariamente con un coste de descarga de 55 MB mas los pesos base, adecuado para prototipos y para entornos con ancho de banda limitado.
- Investigacion en atencion subcuadratica: sirve como punto de partida reproducible para comparar `lola_attention` frente a MHA estandar en tareas GLUE con el mismo presupuesto de entrenamiento.
- Docencia y divulgacion: el formato de pesos solo-atencion y el codigo remoto de reconstruccion permiten explicar destilacion y modularidad de checkpoints con un artefacto pequeno.
- Experimentos de destilacion con VRAM reducida: el protocolo de cache offline permite reproducir el entrenamiento en una GPU consumer de 24 GB, util para validar tecnicas de Knowledge Distillation sin acceso a clusters.
- Filtrado y enrutado de textos en pipelines de datos: como clasificador de polaridad de baja latencia en preprocesado de corpus en ingles, aceptando la perdida de precision frente a BERT-base.
- Base para fine-tuning ligero de otras tareas de clasificacion: al conservar la arquitectura BERT-base con atencion sustituida, se puede adaptar a tareas de clasificacion de secuencias con cabezas nuevas.

## Benchmarks y rendimiento

Evaluacion sobre la particion de validacion de GLUE SST-2 (872 muestras de clasificacion binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`lola_attention`) | Modelo destilado | Delta |
|---|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 53,67 % | 82,68 % | +29,01 % |
| Entropia cruzada de validacion | 0,2428 | Sin calibrar | 0,3921 | Convergido |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento reporto un pico de 8.360 MB en una RTX 3090. Para inferencia en FP16 con BERT-base (110 M de parametros) el requisito es del orden de 1-2 GB, aunque no esta medido en la model card.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para reproducir el entrenamiento (RTX 3090 24 GB fue la usada); para inferencia basta una GPU consumer de gama media o incluso CPU.
- Cabe en GPU consumer: si; el propio autor ejecuto el entrenamiento en una RTX 3090.
- Opciones de despliegue: Hugging Face Transformers con `trust_remote_code=True`; API modular de NeuralOps (`neuralops.hub`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y al ser un encoder de clasificacion no son el camino natural.
- Latencia y throughput: durante el entrenamiento se midieron 34.430,5 tokens/s en una RTX 3090; no hay cifras de latencia de inferencia publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-lola-attention-sst2` | 110 M (solo 55 MB publicados) | No disponible (base 512) | 82,68 % | MIT | Hugging Face, requiere `neuralops` y `trust_remote_code` |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 | 91,63 % (segun la model card) | Apache 2.0 | Hugging Face, Transformers estandar |
| `textattack/bert-base-uncased-SST-2` | 110 M | 512 | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, Transformers estandar |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, Transformers estandar |

La comparativa se limita a los datos aportados: el modelo destilado pierde 8,95 puntos de accuracy frente a su profesor y su ventaja es el tamano de descarga y la naturaleza subcuadratica de la atencion, no la precision.

## Limitaciones y advertencias

- Perdida de precision: 82,68 % frente al 91,63 % del profesor en SST-2; no es apto para produccion sin validacion adicional.
- Sesgos: no se documentan analisis de sesgo; al derivar de `bert-base-uncased` y entrenarse en SST-2, hereda los sesgos del corpus de resenas en ingles.
- Riesgo de alucinacion: no aplica como modelo generativo, pero si puede producir clasificaciones erroneas con alta confianza en dominios distintos al de SST-2.
- Idioma: solo ingles; no hay soporte multilingue declarado.
- Contexto: no se especifica la longitud maxima soportada tras el cambio de atencion; asumir 512 tokens es una extrapolacion de BERT-base, no un dato confirmado.
- Dependencia de codigo remoto: la carga exige `trust_remote_code=True` y la libreria `neuralops`, lo que implica ejecutar codigo del autor y revisar su procedencia antes de usarlo en entornos sensibles.
- Repositorio con muy poca traccion: 44 descargas y 0 likes en el momento de la consulta; sin validacion independiente de los resultados reportados.
- Nomenclatura inconsistente: la model card referencia el repositorio como `tahamajs/bert-lola-attention-sst2` mientras que el ID real es `Hooshaai/bert-lola-attention-sst2`; conviene verificar rutas al integrarlo.
- Licencia MIT: permite uso comercial, pero el modelo base `bert-base-uncased` tiene su propia licencia Apache 2.0 que debe respetarse al reconstruir los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-lola-attention-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Benchmark GLUE: https://gluebenchmark.com/
