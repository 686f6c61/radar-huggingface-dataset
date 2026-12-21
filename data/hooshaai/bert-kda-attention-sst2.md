# Hooshaai/bert-kda-attention-sst2

## Resumen

`Hooshaai/bert-kda-attention-sst2` es un checkpoint derivado de `google-bert/bert-base-uncased` (110 M de parametros) en el que los bloques de atencion softmax cuadratica de las 12 capas del transformer se han sustituido por el mecanismo `kda_attention` de la libreria NeuralOps, con complejidad efectiva subcuadratica (O(N) u O(N log N)) frente al O(N^2) de la atencion multi-cabeza estandar. El modelo esta especializado en clasificacion binaria de sentimiento (tarea SST-2 de GLUE) y se distribuye como un adaptador modular de solo atencion y cabeza de clasificacion en FP16, de aproximadamente 55 MB, que se reconstruye sobre los pesos congelados de BERT-Base en tiempo de carga.

El entrenamiento se realizo mediante el protocolo de destilacion de representaciones en cache de NeuralOps (sin asignacion de VRAM para el profesor, con alineacion offline de representaciones) sobre una NVIDIA GeForce RTX 3090 de 24 GB, en 138 pasos de optimizacion y 50,1 segundos, con un throughput efectivo de 22 582,4 tokens por segundo y un pico de VRAM de 14 485 MB. El resultado es un modelo que alcanza un 78,56 % de accuracy en la particion de validacion de SST-2, frente al 91,63 % del profesor `bert-base-uncased` original y al 52,98 % del estudiante antes de la destilacion.

Su relevancia radica en que demuestra un flujo de trabajo reproducible para sustituir atencion cuadratica por variantes subcuadraticas en un transformer preentrenado y recuperar buena parte del rendimiento perdido mediante destilacion, con un coste de almacenamiento y computo muy reducido. Es un artefacto de investigacion experimental, no un modelo de produccion: la caida de 13,07 puntos porcentuales respecto al profesor y el uso de codigo remoto (`trust_remote_code=True`) son advertencias importantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base (12 capas, 110 M) con atencion `kda_attention` subcuadratica en lugar de MHA softmax |
| Parametros totales | 110 M (modelo base `bert-base-uncased`); los pesos publicados en el repo son solo de atencion y cabeza de clasificacion (~55 MB en FP16) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de BERT-Base, 512 tokens como maximo posicional) |
| Tipos de cuantizacion | No disponible; los pesos se publican en FP16 (`attention_weights.safetensors`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors en FP16, serializacion modular de solo atencion (`attention_weights.safetensors`) |
| Libreria | `neuralops` (con shim de codigo remoto para `transformers`) |
| Tamano del repositorio | 0,5 GB |
| Tarea (pipeline) | `text-classification` (clasificacion binaria de sentimiento) |
| Modelo base | `google-bert/bert-base-uncased` |
| Dataset de evaluacion | GLUE / SST-2 |

## Arquitectura y entrenamiento

La arquitectura es un encoder BERT-Base de 12 capas y 110 M de parametros en el que se han reemplazado todos los bloques de atencion multi-cabeza softmax por el mecanismo `kda_attention` de NeuralOps, con escalado subcuadratico declarado de O(N) u O(N log N). El resto de componentes (embeddings, capas feed-forward, normalizacion y cabeza de clasificacion) se mantienen sobre los pesos congelados de `bert-base-uncased`, que no se redistribuyen: el repositorio almacena unicamente los parametros de atencion destilados y la cabeza de tarea en `attention_weights.safetensors` (FP16, ~55 MB). En la carga, el codigo remoto (`modeling_neuralops_bert.py`) inicializa los pesos base congelados desde `bert-base-uncased` y aplica encima los parametros de atencion destilados.

El entrenamiento sigue el protocolo NeuralOps Cached Representation Distillation, que cachea offline las representaciones del profesor para evitar asignar VRAM al modelo docente durante la destilacion. Se ejecuto en una RTX 3090 de 24 GB con 138 pasos de optimizacion en dos fases: una primera etapa de alineacion de subespacios en las representaciones ocultas y una segunda etapa de divergencia KL sobre logits combinada con entropia cruzada de la tarea. La duracion total fue de 50,1 segundos con un throughput efectivo de 22 582,4 tokens por segundo y un pico de VRAM de 14 485 MB. La evaluacion se realizo sobre la particion de validacion de SST-2 (872 muestras de clasificacion binaria).

## Capacidades

- Clasificacion binaria de sentimiento en ingles (etiquetas 0 = negativo, 1 = positivo) sobre la tarea SST-2.
- Codificacion de secuencias con atencion subcuadratica `kda_attention`, pensada para reducir el coste computacional frente a la atencion cuadratica estandar.
- Carga modular de pesos: el shim de codigo remoto reconstruye el modelo completo a partir de los pesos congelados de `bert-base-uncased` mas los pesos de atencion destilados.
- Integracion con `transformers` mediante `AutoModelForSequenceClassification` con `trust_remote_code=True`, y con la API de alto nivel `neuralops.hub` (`load_surgeried_model` / `load_pretrained_bert`).
- No dispone de generacion de texto, razonamiento multi-paso, tool calling, capacidades de agente, vision ni audio: es un clasificador de secuencias.
- Soporte multilingue: solo ingles.

## Casos de uso

- Clasificacion de sentimiento en resenas y comentarios en ingles: el modelo devuelve directamente una etiqueta binaria (positivo/negativo) sobre textos cortos, adecuado para analisis de opinion a escala con coste de inferencia bajo.
- Filtrado previo de contenido en pipelines de datos: puede etiquetar rapidamente grandes volumenes de texto en ingles para separar tono positivo y negativo antes de un procesamiento posterior mas costoso.
- Monitorizacion de reputacion en redes sociales: clasificacion de menciones y publicaciones en ingles para construir series temporales de sentimiento por marca o producto.
- Investigacion sobre atencion subcuadratica: el checkpoint sirve como referencia reproducible para comparar `kda_attention` frente a atencion softmax estandar en una tarea GLUE concreta.
- Destilacion y adaptacion eficiente: el formato de solo atencion (~55 MB) permite distribuir y experimentar con variantes de atencion sin replicar los 450 MB del modelo base.
- Prototipado de sistemas de analisis de encuestas: clasificacion de respuestas abiertas en ingles en encuestas de satisfaccion, con la advertencia de que la precision es inferior a la del BERT-Base original.
- Banco de pruebas de carga modular en `neuralops`: validacion de la API `load_surgeried_model` y del flujo de reconstruccion de pesos en entornos de investigacion.

## Benchmarks y rendimiento

Evaluacion publicada en la particion de validacion de GLUE SST-2 (872 muestras binarias):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`kda_attention`) | Modelo destilado post-KD | Delta |
|---|---|---|---|---|
| Accuracy GLUE SST-2 | 91,63 % | 52,98 % | 78,56 % | +25,57 % |
| Entropia cruzada de validacion | 0,2428 | No calibrada | 0,6813 | Convergida |

Telemetria de entrenamiento (cluster HPC Sharif, RTX 3090 24 GB):

| Metrica | Valor |
|---|---|
| Duracion del entrenamiento | 50,1 s |
| Pasos de optimizacion | 138 |
| Throughput efectivo | 22 582,4 tokens/s |
| Pico de VRAM | 14 485 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo reconstruido ocupa aproximadamente 110 M de parametros; en FP16 rondaria los 220-250 MB de pesos mas activaciones, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para inferencia en FP16; el entrenamiento documentado se realizo en una NVIDIA GeForce RTX 3090 de 24 GB con un pico de 14 485 MB.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; API de NeuralOps (`load_surgeried_model`, `load_pretrained_bert`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato modular de solo atencion con codigo remoto complica su uso en servidores de inferencia estandar.
- Latencia y throughput: no se publican cifras de latencia de inferencia; el unico dato de throughput disponible es el de entrenamiento (22 582,4 tokens/s en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-kda-attention-sst2` | 110 M (solo ~55 MB publicados) | No disponible (heredado de BERT-Base) | 78,56 % | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 tokens | 91,63 % (en esta evaluacion) | Apache 2.0 | Hugging Face, `transformers` estandar |
| BERT-Base fine-tuned en SST-2 (referencia habitual) | 110 M | 512 tokens | ~92-93 % en la literatura | Apache 2.0 | Multiples checkpoints en Hugging Face |

El modelo destilado con `kda_attention` queda 13,07 puntos porcentuales por debajo del profesor en SST-2, a cambio de una atencion de complejidad subcuadratica y un artefacto de pesos mucho mas pequeno. No se dispone de datos comparativos con otras implementaciones de atencion subcuadratica (por ejemplo, variantes lineales de BERT) en la informacion proporcionada.

## Limitaciones y advertencias

- Caida de rendimiento significativa: 78,56 % frente al 91,63 % del profesor en SST-2; no es adecuado para produccion sin una evaluacion adicional en el dominio objetivo.
- Solo ingles: el modelo esta entrenado y evaluado unicamente en ingles.
- Tarea unica: clasificacion binaria de sentimiento; no genera texto ni resuelve otras tareas.
- Requiere `trust_remote_code=True` y la libreria `neuralops`, lo que implica ejecutar codigo remoto y anade una dependencia no estandar para despliegues.
- Los pesos publicados son solo de atencion y cabeza de clasificacion; la carga depende de descargar `bert-base-uncased` desde Hugging Face, por lo que no es un artefacto completamente autocontenido.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificaciones erroneas en textos ambiguos, sarcasticos o fuera de dominio, agravado por la brecha respecto al profesor.
- Sesgos: no se documenta analisis de sesgos; al heredar el preentrenamiento de `bert-base-uncased`, es previsible que arrastre los sesgos del corpus original.
- Licencia MIT para el artefacto publicado, pero el modelo base `bert-base-uncased` tiene licencia Apache 2.0, que debe respetarse al redistribuir el modelo reconstruido.
- El modelo es un experimento de investigacion (0 likes, 36 descargas en el momento de la consulta) sin validacion externa ni soporte documentado.
- No se documenta la longitud de contexto efectiva tras el cambio de mecanismo de atencion ni el comportamiento en secuencias cercanas al limite de 512 tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-kda-attention-sst2
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- Repositorio GitHub de NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia MIT de NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Modelo base: https://huggingface.co/bert-base-uncased
- Dataset GLUE: https://huggingface.co/datasets/glue
- Dataset SST-2: https://huggingface.co/datasets/sst2
