# Hooshaai/bert-full-attention-sst2

## Resumen

`Hooshaai/bert-full-attention-sst2` es un checkpoint derivado de `bert-base-uncased` en el que los bloques de atencion softmax cuadraticos de las 12 capas del transformer se han sustituido por el mecanismo `full_attention` de la libreria NeuralOps, con complejidad efectiva subcuadratica (O(N) u O(N log N)). Lo desarrolla Hooshaai (Mohammad Taha Majlesi) dentro del proyecto NeuralOps Attention Zoo, y esta especializado en clasificacion binaria de sentimiento sobre la tarea SST-2 del benchmark GLUE.

El modelo se presenta como un ejemplo de destilacion de representaciones en cache (NeuralOps Cached Representation Distillation Protocol), ejecutada en una unica NVIDIA GeForce RTX 3090 de 24 GB sin asignar VRAM al profesor en linea. El resultado declarado es una precision del 91,86 % en el split de validacion de SST-2, frente al 91,63 % del `bert-base-uncased` de referencia, con un incremento de +0,23 puntos porcentuales.

Su relevancia practica es doble: por un lado, demuestra que es viable sustituir la atencion cuadratica de un transformer preentrenado y recuperar (o superar ligeramente) el rendimiento del profesor en una tarea concreta; por otro, introduce una serializacion modular que almacena solo los pesos de atencion y la cabeza de clasificacion en FP16 (~55 MB), reconstruyendo los pesos base congelados de BERT en tiempo de carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base con atencion `full_attention` subcuadratica en las 12 capas |
| Parametros totales | ~110 M (heredados de `bert-base-uncased`); el repositorio solo serializa los parametros de atencion y la cabeza de clasificacion |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no se especifica en la model card; BERT-Base admite hasta 512 tokens de entrada) |
| Tipos de cuantizacion | FP16 para los pesos de atencion serializados; no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16, ~55 MB) mas pesos base congelados de `bert-base-uncased` cargados en tiempo de ejecucion |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (12 capas, ~110 M de parametros) y reemplaza en todas ellas la atencion multi-cabeza softmax estandar, de coste O(N^2), por el mecanismo `full_attention` de NeuralOps, con escalado efectivo O(N) u O(N log N). La serializacion es modular: el repositorio no reempaqueta los ~450 MB del BERT base, sino unicamente los pesos de atencion destilados y la cabeza de clasificacion en FP16 (~55 MB). Un shim de codigo remoto (`modeling_neuralops_bert.py`) inicializa los pesos base congelados desde `bert-base-uncased` y aplica encima los parametros destilados.

El entrenamiento sigue el protocolo NeuralOps Cached Representation Distillation, con alineacion offline de representaciones para evitar reservar VRAM al profesor. Se ejecuto en dos etapas: primero alineacion de subespacio de estados ocultos y despues KL sobre logits combinada con entropia cruzada de la tarea. Los datos son el split de entrenamiento de SST-2 dentro de GLUE. La telemetria declarada en una RTX 3090 de 24 GB es de 257 pasos de optimizacion, 47,2 s de entrenamiento, 44 578,5 tokens/s de throughput efectivo y un pico de 13 512 MB de VRAM.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) sobre texto en ingles, salida de 2 clases.
- Clasificacion de secuencias cortas y medias con el tokenizador WordPiece de `bert-base-uncased`.
- Extraccion de representaciones contextuales de las 12 capas, aprovechables para tareas derivadas.
- Inferencia en FP16 sobre GPU consumer, con huella de descarga reducida (~55 MB) gracias a la serializacion modular.
- Carga mediante `AutoModelForSequenceClassification` con `trust_remote_code=True` o mediante la API `load_pretrained_bert` / `load_surgeried_model` de NeuralOps.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento extendido; es un modelo discriminativo de una sola tarea.

## Casos de uso

- Analisis de sentimiento en resenas de producto: el modelo clasifica en positivo o negativo resenas en ingles con una precision reportada del 91,86 % en SST-2, adecuado para pipelines de moderacion o agregacion de opiniones a escala.
- Monitorizacion de redes sociales: permite puntuar en tiempo real menciones y comentarios en ingles, con inferencia en FP16 sobre una GPU consumer y un peso de descarga de ~55 MB que simplifica el despliegue en contenedores.
- Enrutamiento de tickets de soporte: clasificar el tono del mensaje entrante (queja frente a satisfaccion) para priorizar colas o activar respuestas humanas, usando la cabeza de clasificacion de dos clases directamente.
- Filtrado de resenas falsas o spam: como senal auxiliar de polaridad extrema en modelos de deteccion de anomalias, combinando la probabilidad de la clase positiva con heuristicas de longitud y repeticion.
- Investigacion sobre atencion subcuadratica: sirve como checkpoint de referencia para comparar mecanismos `full_attention` frente a atencion cuadratica estandar en tareas GLUE, con una linea base reproducible sobre SST-2.
- Destilacion y ajuste fino eficiente: al serializar solo los pesos de atencion y la cabeza, el modelo se puede reentrenar o adaptar a otras tareas de clasificacion en ingles sin duplicar los 450 MB del BERT base.
- Evaluacion educativa de tecnicas de destilacion: el protocolo de representaciones en cache y la telemetria publicada (257 pasos, 47,2 s, pico de 13,5 GB) permiten reproducir el flujo completo en una sola GPU de 24 GB.

## Benchmarks y rendimiento

Evaluacion declarada en el split de validacion de GLUE SST-2 (872 muestras de clasificacion binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`full_attention`) | Modelo destilado post-KD | Delta |
|---|---|---|---|---|
| Precision SST-2 | 91,63 % | 91,63 % | 91,86 % | +0,23 % |
| Entropia cruzada de validacion | 0,2428 | Sin calibrar | 0,3184 | Convergido |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en FP16 ocupa aproximadamente 220 MB de pesos (110 M de parametros), mas activaciones; cabe holgadamente en cualquier GPU con 4 GB o mas. La serializacion modular de ~55 MB reduce el almacenamiento en disco, no la VRAM en ejecucion, ya que los pesos base se reconstruyen en memoria.
- GPU recomendadas: cualquier GPU CUDA con soporte de Tensor Cores es suficiente; el autor uso una RTX 3090 de 24 GB para el entrenamiento, pero la inferencia funciona en RTX 3060, RTX 4060, T4, L4, A10, A100 o H100 sin aprovechar su capacidad completa.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas de VRAM, y tambien en CPU para lotes pequenos.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, la API de NeuralOps (`neuralops.hub`), y en general los servidores compatibles con modelos de `transformers` (TGI, TorchServe). No se documenta soporte de llama.cpp, Ollama ni vLLM para este checkpoint.
- Latencia y throughput: no se publican cifras de inferencia. En entrenamiento se reportan 44 578,5 tokens/s y 257 pasos en 47,2 s sobre RTX 3090 con un pico de 13 512 MB de VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (accuracy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-full-attention-sst2` | ~110 M (atencion serializada ~55 MB) | No disponible (hasta 512 en BERT-Base) | 91,86 % (validacion) | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` fine-tuned en SST-2 | ~110 M | 512 tokens | 91,63 % (referencia del autor) | Apache 2.0 | Hugging Face, `transformers` estandar |
| `textattack/bert-base-uncased-SST-2` | ~110 M | 512 tokens | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, `transformers` estandar |
| `distilbert-base-uncased-finetuned-sst-2-english` | ~66 M | 512 tokens | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, `transformers` estandar |

La comparativa se limita a modelos BERT de clasificacion de sentimiento en SST-2; no se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada, por lo que la unica comparacion numerica verificable es la del profesor declarada por el propio autor.

## Limitaciones y advertencias

- Solo ingles: el modelo esta entrenado y etiquetado para `en`; el rendimiento en otros idiomas no esta evaluado y previsiblemente sera pobre.
- Tarea unica: la cabeza de clasificacion esta ajustada a SST-2 (dos clases); no es un modelo generativo ni un encoder de proposito general listo para otras tareas sin reentrenamiento.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de clasificaciones erroneas en textos con sarcasmo, negaciones complejas o dominios muy alejados de resenas de cine.
- Sesgos: no se documenta analisis de sesgos; al heredar el preentrenamiento de `bert-base-uncased` y el dataset SST-2 (resenas de cine), es esperable sesgo de dominio y posible sesgo demografico no medido.
- Dependencia de codigo remoto: la carga requiere `trust_remote_code=True` y el shim `modeling_neuralops_bert.py`, lo que implica ejecutar codigo del autor y revisar su contenido antes de usarlo en produccion.
- Repositorio de baja adopcion: 51 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion independiente de los resultados declarados.
- Inconsistencia de identificadores: la model card menciona el repositorio `tahamajs/bert-full-attention-sst2` en los ejemplos de codigo, mientras que el ID real es `Hooshaai/bert-full-attention-sst2`; conviene verificar la ruta antes de integrarlo.
- Calibracion: la entropia cruzada de validacion del modelo destilado (0,3184) es peor que la del profesor (0,2428) pese a la mejora en accuracy, por lo que las probabilidades de salida pueden estar peor calibradas.
- Licencia MIT: permisiva para uso comercial, pero sin garantias; el cumplimiento de las licencias de los pesos base de BERT (Apache 2.0) debe verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-full-attention-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Dataset GLUE: https://huggingface.co/datasets/glue
