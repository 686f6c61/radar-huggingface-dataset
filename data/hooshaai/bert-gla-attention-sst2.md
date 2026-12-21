# Hooshaai/bert-gla-attention-sst2

## Resumen

`bert-gla-attention-sst2` es un checkpoint experimental de clasificacion de sentimiento binaria (SST-2) publicado por Hooshaai (Mohammad Taha Majlesi) que parte de `bert-base-uncased` y sustituye los bloques de atencion softmax cuadratica de sus 12 capas por un mecanismo denominado `gla_attention`, implementado en la libreria NeuralOps. El objetivo declarado es demostrar que se puede reemplazar la atencion cuadratica O(N^2) por una atencion subcuadratica O(N) u O(N log N) manteniendo la arquitectura base de BERT (110 millones de parametros) y el pipeline de clasificacion estandar de Hugging Face.

El modelo se entrena mediante un protocolo de destilacion de representaciones en cache ("Cached Representation Distillation"), con el `bert-base-uncased` original como profesor y sin asignar VRAM al profesor durante el entrenamiento. El resultado publicado es una precision del 49,89 % en la particion de validacion de SST-2 (872 muestras), frente al 91,63 % del profesor, con una mejora de +2,41 puntos tras la destilacion respecto al estudiante previo (47,48 %). Se distribuye unicamente con los pesos de atencion y la cabeza de clasificacion en FP16 (~55 MB), reconstruyendo el resto del modelo base en tiempo de carga mediante codigo remoto.

Su relevancia es fundamentalmente metodologica: sirve como banco de pruebas reproducible para investigar mecanismos de atencion subcuadraticos sobre un backbone conocido, no como un clasificador listo para produccion dado su nivel de precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-base con atencion `gla_attention` subcuadratica en las 12 capas |
| Parametros totales | 110 millones (heredados de `bert-base-uncased`; el repo solo almacena ~55 MB de pesos de atencion y cabeza) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (limitada por la posicion de BERT-base, 512 tokens, aunque no se especifica en la model card) |
| Tipos de cuantizacion | No disponible; los pesos se publican en FP16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16), carga con `trust_remote_code=True` |
| Libreria | neuralops |
| Pipeline | text-classification |
| Tarea / dataset | GLUE SST-2 (clasificacion binaria de sentimiento) |
| Tamano del repo | 0,5 GB |
| Descargas / likes | 62 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo conserva el esqueleto de `bert-base-uncased` (12 capas, 12 cabezas, 768 de dimension oculta, 110 M de parametros) pero reemplaza la atencion multi-cabeza softmax cuadratica por `gla_attention`, un mecanismo de la familia de atencion lineal/subcuadratica que, segun la model card, ofrece complejidad efectiva O(N) u O(N log N) frente a O(N^2). Los pesos base permanecen congelados y se inicializan desde `bert-base-uncased` al cargar el modelo; el repositorio solo contiene los parametros entrenados de atencion y la cabeza de clasificacion.

El entrenamiento se realizo con el protocolo NeuralOps Cached Representation Distillation en dos fases: alineacion de subespacio de estados ocultos (etapa 1) y destilacion por divergencia KL sobre logits combinada con entropia cruzada de la tarea (etapa 2). Se ejecuto en una NVIDIA GeForce RTX 3090 de 24 GB, con 21 pasos de optimizacion, 92,9 segundos de duracion, un throughput efectivo de 1851,6 tokens/s y un pico de VRAM de 23 021 MB. No se detalla el numero de tokens de entrenamiento ni la composicion del dataset mas alla de GLUE SST-2.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (etiquetas 0 = negativo, 1 = positivo).
- Clasificacion de secuencias cortas y medias compatible con el pipeline `text-classification` de Transformers.
- Carga modular mediante `trust_remote_code=True` y mediante la API `neuralops.hub.bert_zoo.load_pretrained_bert`.
- Integracion con la API universal `neuralops.hub.load_surgeried_model`.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento: es un encoder discriminativo.
- Multilingue: no; solo ingles.

## Casos de uso

- Investigacion en atencion subcuadratica: comparar `gla_attention` frente a softmax estandar sobre un backbone fijo (BERT-base) y medir el impacto en precision y coste computacional en tareas GLUE.
- Reproduccion de experimentos de destilacion: validar el protocolo Cached Representation Distillation con un caso de referencia publico (21 pasos, 92,9 s en RTX 3090) y comprobar la reproducibilidad de la mejora de +2,41 puntos.
- Prototipado de clasificadores de sentimiento de bajo coste: el repositorio de 55 MB de pesos permite iterar rapido en entornos con poco almacenamiento, aunque la precision actual (49,89 %) lo descarta para uso real.
- Banco de pruebas de codigo remoto: evaluar el shim `modeling_neuralops_bert.py` y la reconstruccion en carga de pesos congelados desde `bert-base-uncased`, util para disenar esquemas de serializacion eficiente de adaptadores.
- Docencia y formacion: ejemplo didactico de sustitucion de bloques de atencion y de evaluacion en GLUE SST-2 con metricas y telemetria de hardware publicadas.
- Base para fine-tuning posterior: al estar bajo licencia MIT y con pesos de atencion entrenables, puede servir como punto de partida para experimentos de destilacion adicionales o para incrementar el numero de pasos de optimizacion.

## Benchmarks y rendimiento

Evaluacion sobre la particion de validacion de GLUE SST-2 (872 muestras binarias):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`gla_attention`) | Modelo destilado | Delta |
|---|---|---|---|---|
| Precision GLUE SST-2 | 91,63 % | 47,48 % | 49,89 % | +2,41 % |
| Entropia cruzada de validacion | 0,2428 | Sin calibrar | 0,7052 | Convergido |

Telemetria de entrenamiento: 21 pasos de optimizacion, 92,9 s, 1851,6 tokens/s, pico de VRAM de 23 021 MB en una RTX 3090. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo reconstruido ronda los 110 M de parametros (~440 MB en FP32, ~220 MB en FP16); en la practica cabe en cualquier GPU consumer con 2 GB o mas.
- GPU recomendadas: cualquier GPU moderna; el autor uso una RTX 3090 (24 GB) para el entrenamiento, pero la inferencia es viable en GTX 1660, RTX 3060, RTX 4090, A100 o H100 sin problema.
- Cabe en GPU consumer: si, incluidas GPUs de gama de entrada y CPU.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification` y `trust_remote_code=True`; API de `neuralops.hub`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (es un encoder de clasificacion, no un modelo generativo).
- Latencia y throughput estimados: no disponibles para inferencia; en entrenamiento se reportan 1851,6 tokens/s en RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (validacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-gla-attention-sst2` | 110 M (55 MB publicados) | No disponible (base BERT: 512) | 49,89 % | MIT | Hugging Face, requiere `trust_remote_code` |
| `bert-base-uncased` (profesor) | 110 M | 512 | 91,63 % (segun la model card) | Apache 2.0 | Hugging Face, estandar |
| `textattack/bert-base-uncased-SST-2` | 110 M | 512 | ~92-93 % (referencia habitual en SST-2) | Apache 2.0 | Hugging Face, estandar |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | ~91 % (referencia habitual en SST-2) | Apache 2.0 | Hugging Face, estandar |

La comparativa muestra que el checkpoint de Hooshaai esta muy por debajo de los clasificadores BERT/DistilBERT estandar en SST-2; su interes es la arquitectura de atencion, no la precision.

## Limitaciones y advertencias

- Precision muy baja: 49,89 % en SST-2 equivale practicamente a un clasificador aleatorio binario; no debe usarse en produccion.
- Entrenamiento muy corto: solo 21 pasos de optimizacion, lo que sugiere una convergencia insuficiente y no un limite del mecanismo de atencion.
- Solo ingles y solo clasificacion binaria de sentimiento; no es un modelo generalista.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor (`modeling_neuralops_bert.py`) en el entorno local; conviene auditar dicho codigo antes de desplegarlo.
- Dependencia de la libreria `neuralops`, poco extendida; la carga mediante la API de NeuralOps puede romperse si cambia la interfaz.
- Los pesos publicados no son autocontenidos: dependen de descargar `bert-base-uncased` para reconstruir el modelo.
- Sesgos: no se documentan analisis de sesgo; al heredar el backbone de BERT-base y entrenarse solo en SST-2, es esperable el sesgo de dominio del dataset (resenas de cine).
- Riesgo de alucinacion: no aplica directamente (es un clasificador), pero si puede producir predicciones sobreconfiadas con logits mal calibrados (entropia cruzada de 0,7052).
- Licencia MIT: permite uso comercial, pero la precision actual lo hace inviable en produccion sin reentrenamiento.
- El README menciona identificadores `tahamajs/...` en los ejemplos de codigo, distintos del ID real `Hooshaai/bert-gla-attention-sst2`, lo que puede causar errores de carga si se copian literalmente.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-gla-attention-sst2
- Organizacion en Hugging Face: https://huggingface.co/Hooshaai
- Repositorio GitHub: https://github.com/Hooshaai
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Blog de investigacion: https://hooshaai.substack.com/
- Modelo base: https://huggingface.co/bert-base-uncased
- Dataset GLUE SST-2: https://huggingface.co/datasets/glue
