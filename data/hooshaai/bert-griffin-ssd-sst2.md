# Hooshaai/bert-griffin-ssd-sst2

## Resumen

`bert-griffin-ssd-sst2` es un checkpoint de clasificacion de secuencias derivado de `bert-base-uncased` (110 millones de parametros) en el que los 12 bloques de atencion softmax cuadratica se han sustituido por el mecanismo `griffin_ssd` de la libreria NeuralOps. Lo publica la organizacion Hoosha AI (Mohammad Taha Majlesi) y esta afinado para la tarea SST-2 del benchmark GLUE, es decir, analisis de sentimiento binario en ingles.

El interes del modelo es arquitectonico: propone una atencion subcuadratica de complejidad efectiva O(N) u O(N log N) frente a la O(N^2) del multi-head attention estandar, manteniendo el resto del esqueleto BERT congelado. El ajuste se realizo mediante destilacion de representaciones en cache (protocolo Cached Representation Distillation de NeuralOps), sin asignar VRAM al modelo profesor durante el entrenamiento.

La relevancia practica es limitada pero clara: sirve como referencia reproducible de que una sustitucion modular de atencion puede recuperar casi todo el rendimiento del profesor (91,40 % frente a 91,63 % de accuracy en SST-2) con un checkpoint de solo unos 55 MB de pesos de atencion y cabeza de clasificacion en FP16, en lugar de replicar los pesos completos de BERT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base con atencion `griffin_ssd` subcuadratica en las 12 capas |
| Parametros totales | 110 M (base `bert-base-uncased`); los pesos entrenados y serializados son solo los de atencion y cabeza de clasificacion (~55 MB en FP16) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (heredada de `bert-base-uncased`, no se especifica en la model card) |
| Tipos de cuantizacion | No disponible; los pesos se publican en FP16 (`attention_only_fp16`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, FP16) con codigo remoto (`modeling_neuralops_bert.py`) |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y reemplaza en todas las capas el multi-head attention cuadratico por `griffin_ssd`, un mecanismo de atencion subcuadratica con coste efectivo O(N) u O(N log N). El resto de la red (embeddings, capas feed-forward, normalizacion) permanece congelado y se inicializa desde el checkpoint original de BERT en tiempo de carga; el repositorio solo almacena los parametros de atencion y la cabeza de clasificacion.

El entrenamiento se ejecuto en un cluster HPC (Sharif HPC Cluster) sobre una NVIDIA GeForce RTX 3090 de 24 GB, con 170 pasos de optimizacion en 49,6 segundos y un throughput efectivo de 28.051,6 tokens/s, alcanzando un pico de 10.859 MB de VRAM. La destilacion tiene dos fases: alineacion de subespacios ocultos y, despues, KL sobre logits mas entropia cruzada de la tarea. El profesor se evaluo de forma offline con representaciones en cache, de modo que no consumio VRAM adicional durante el ajuste. No se indica el numero de tokens de entrenamiento empleados.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (tarea SST-2 de GLUE), con salida de logits de dos clases (0 = negativo, 1 = positivo).
- Codificacion de secuencias con atencion subcuadratica, lo que reduce el coste asintotico frente a BERT estandar en secuencias largas.
- Carga modular: los pesos de atencion se aplican sobre el BERT base congelado mediante codigo remoto (`trust_remote_code=True`) o mediante la API `load_pretrained_bert` de NeuralOps.
- Integracion con el ecosistema `transformers` como `AutoModelForSequenceClassification`.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento extendido: es exclusivamente un clasificador de secuencias.

## Casos de uso

- Analisis de sentimiento de resenas de producto en ingles: el modelo devuelve directamente una etiqueta binaria con una accuracy de 91,40 % en la validacion de SST-2, suficiente para enrutar comentarios positivos y negativos en un pipeline de moderacion o de customer insights.
- Monitorizacion de menciones en redes sociales: al ser un checkpoint de ~55 MB sobre BERT base, se puede desplegar en CPU para clasificar volúmenes altos de textos cortos en ingles con latencia baja y coste minimo.
- Filtrado previo en pipelines de datos: clasificar pares o frases como positivas o negativas antes de alimentar un modelo mayor, reduciendo el numero de llamadas a modelos generativos costosos.
- Linea base de investigacion en atencion subcuadratica: sirve como punto de comparacion reproducible para medir la perdida de precision al sustituir el attention cuadratico por variantes O(N) u O(N log N).
- Experimentos de destilacion con representaciones en cache: el protocolo descrito (170 pasos, 49,6 s en una RTX 3090) permite reproducir el flujo completo en una unica GPU de consumo.
- Validacion de integracion de la libreria NeuralOps: util para probar la carga modular de pesos de atencion (`load_pretrained_bert` y `load_surgeried_model`) antes de adoptar la libreria en proyectos propios.
- Clasificacion de encuestas de satisfaccion o tickets de soporte en ingles: como paso de etiquetado automatico en un sistema de triaje, siempre que el dominio no se aleje demasiado del genero de SST-2.

## Benchmarks y rendimiento

Evaluacion sobre el split de validacion de GLUE SST-2 (872 muestras de clasificacion binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`griffin_ssd`) | Modelo destilado | Delta |
|---|---:|---:|---:|---:|
| Accuracy SST-2 | 91,63 % | 88,99 % | 91,40 % | +2,41 % |
| Entropia cruzada de validacion | 0,2428 | No calibrado | 0,2570 | No aplica |

Telemetria de entrenamiento: 170 pasos, 49,6 s, 28.051,6 tokens/s, pico de 10.859 MB de VRAM en una RTX 3090 de 24 GB. No se publican resultados de MMLU, HumanEval, GSM8K ni de otras tareas de GLUE.

## Requisitos de hardware

- VRAM de inferencia: no se especifica en la model card; con 110 M de parametros en FP16 el peso completo del modelo ronda los 220 MB, mas activaciones y cache de atencion.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para inferencia en lotes pequenos; el entrenamiento documentado se hizo en una NVIDIA GeForce RTX 3090 (24 GB) con un pico de 10.859 MB.
- GPU de consumo: cabe sin problema en tarjetas consumer como RTX 3060, RTX 4060, RTX 4070 o RTX 4090, y tambien en CPU para inferencia por lotes.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, la API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`) y, en principio, exportacion a ONNX o cuantizacion dinamica con PyTorch; no hay confirmacion de soporte en vLLM, llama.cpp u Ollama porque el mecanismo `griffin_ssd` requiere codigo remoto.
- Latencia y throughput: no hay mediciones de inferencia publicadas; solo se documenta el throughput de entrenamiento (28.051,6 tokens/s en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-griffin-ssd-sst2` | 110 M (base BERT) | No disponible | 91,40 % | MIT | Hugging Face, requiere `trust_remote_code` |
| `bert-base-uncased` (profesor) | 110 M | 512 tokens | 91,63 % en este benchmark | Apache 2.0 | Hugging Face, `transformers` estandar |
| BERT-Base afinado en SST-2 (referencias habituales) | 110 M | 512 tokens | ~92-93 % en la literatura | Apache 2.0 | Hugging Face |
| `griffin_ssd` sin destilar (pre-KD) | 110 M | No disponible | 88,99 % | MIT | Incluido en el mismo repositorio |

La comparativa muestra que la sustitucion de atencion cuesta 0,23 puntos de accuracy respecto al profesor en SST-2, y que el modelo no supera a los BERT-Base afinados convencionales; su ventaja es la complejidad subcuadratica y el tamano reducido del checkpoint modular. No se dispone de comparativas con otros mecanismos subcuadraticos como Mamba, RWKV o Linear Attention en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: al heredar el corpus y los pesos congelados de `bert-base-uncased`, arrastra los sesgos demograficos y de dominio del ingles de Wikipedia y BookCorpus; la model card no documenta evaluaciones de robustez ni de sesgo.
- Alucinacion: no aplica en sentido generativo, pero si existe riesgo de clasificaciones erroneas en dominios alejados de SST-2, especialmente en textos sarcasticos, negaciones complejas o jerga.
- Cobertura linguistica: solo ingles; no hay soporte multilingue.
- Contexto: la model card no especifica la longitud maxima soportada tras el cambio de atencion; conviene asumir el limite de 512 tokens de BERT-Base salvo verificacion.
- Licencia: MIT, permisiva para uso comercial, pero el codigo remoto (`modeling_neuralops_bert.py`) se ejecuta con `trust_remote_code=True`, lo que implica confiar en codigo del autor y revisarlo antes de desplegarlo en produccion.
- Dependencia de codigo externo: la carga depende de la libreria NeuralOps y de descargar `bert-base-uncased` en tiempo de ejecucion; el repositorio no contiene los pesos completos del modelo base.
- Nomenclatura: la model card menciona el identificador `tahamajs/bert-griffin-ssd-sst2` en los ejemplos de codigo, mientras que el repositorio publicado es `Hooshaai/bert-griffin-ssd-sst2`; hay que ajustar el identificador en los scripts.
- Validacion limitada: solo hay resultados en el split de validacion de SST-2 (872 muestras), sin test oficial ni evaluacion en otras tareas de GLUE.
- Repositorio muy reciente y con poca traccion (39 descargas, 0 likes en el momento de la consulta); no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-griffin-ssd-sst2
- Organizacion Hoosha AI: https://huggingface.co/Hooshaai
- Repositorio GitHub de NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia MIT de NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Modelo base: https://huggingface.co/bert-base-uncased
