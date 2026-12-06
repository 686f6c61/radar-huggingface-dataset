# MohamedSayed112/sst2-distilbert-full-ft

## Resumen

El modelo `MohamedSayed112/sst2-distilbert-full-ft` es un ajuste fino completo de DistilBERT (`distilbert-base-uncased`) para clasificacion binaria de sentimiento (negativo/positivo) sobre el subconjunto SST-2 del benchmark GLUE. Lo desarrolla el usuario de Hugging Face MohamedSayed112 y esta pensado como referencia de linea base frente a tecnicas de ajuste eficiente de parametros (PEFT/LoRA), ya que el autor publica en paralelo una variante LoRA sobre la misma tarea y dataset.

Tecnicamente es un transformer encoder de tipo DistilBERT, destilado de BERT-base, con 66.955.010 parametros (el 100 % entrenables en este ajuste) y una longitud maxima de secuencia de 128 tokens durante el entrenamiento. No es un modelo generativo ni conversacional: es un clasificador de secuencia que devuelve una etiqueta y una puntuacion de confianza.

Su relevancia es practica y acotada: sirve como componente ligero de analisis de sentimiento en ingles, como ejemplo reproducible de ajuste fino completo sobre GLUE y como punto de comparacion cuantitativo (accuracy 0,9197 en validacion) frente a alternativas PEFT. El repositorio ocupa 0,3 GB y se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas, destilado de BERT-base) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | ingles (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

DistilBERT es un transformer encoder de 6 capas obtenido por destilacion de conocimiento de BERT-base, con aproximadamente la mitad de parametros del modelo profesor y una reduccion estimada del 40 % en coste de inferencia respecto a BERT-base. En este caso se ha realizado un ajuste fino completo (no PEFT) de todos los parametros sobre la tarea de clasificacion binaria de sentimiento, anadiendo una cabeza de clasificacion con `num_labels=2`.

La configuracion de entrenamiento documentada es: 3 epocas, batch size 16, learning rate 2e-5, weight decay 0,01, longitud maxima de secuencia 128 y semilla 42. El dataset es el split `train` de `nyu-mll/glue` (subconjunto `sst2`), con evaluacion sobre el split `validation`. No se documenta el numero total de tokens de entrenamiento, la composicion exacta del dataset ni el uso de tecnicas de RLHF/DPO (no aplicables a una tarea de clasificacion). Tampoco se describen innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Clasificacion binaria de sentimiento en texto corto en ingles: devuelve etiqueta negativa (0) o positiva (1) con puntuacion de confianza.
- Analisis de sentimiento a nivel de frase o resena breve, con un maximo practico de 128 tokens por entrada.
- Uso como extractor de caracteristicas de texto (representaciones contextuales de DistilBERT) si se elimina o reemplaza la cabeza de clasificacion.
- Integracion directa con el pipeline `text-classification` de Transformers.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No soporta tool calling, function calling ni razonamiento multi-paso ni comportamiento agentico.
- Capacidad multilingue: no disponible; el modelo esta entrenado solo en ingles.

## Casos de uso

- Moderacion de resenas de producto: clasificar automaticamente resenas cortas de comercio electronico como positivas o negativas para enrutar las negativas a atencion al cliente, aprovechando la baja latencia del modelo de 66 millones de parametros.
- Monitorizacion de reputacion en redes sociales: procesar en lote miles de mensajes cortos (por debajo de 128 tokens) y agregar la polaridad por marca o periodo temporal.
- Etiquetado previo en pipelines de datos: preanotar grandes volumenes de texto en ingles para reducir el coste de anotacion humana antes de una revision manual.
- Linea base en experimentos de NLP: servir como referencia de rendimiento para comparar tecnicas de ajuste eficiente de parametros (LoRA, adapters, prefix tuning) sobre la misma tarea y dataset.
- Filtrado de encuestas de satisfaccion: clasificar respuestas abiertas breves de formularios y calcular la proporcion de sentimiento negativo por segmento.
- Componente de senal auxiliar en un sistema mayor: usar la puntuacion de sentimiento como feature adicional en un modelo de ranking o de recomendacion de contenidos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el split de validacion de SST-2 (GLUE):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9197 |
| Precision (clase positiva) | 0,9137 |
| Recall (clase positiva) | 0,9302 |
| Macro F1 | 0,9197 |

Matriz de confusion en validacion:

| | Predicho negativo | Predicho positivo |
|---|---|---|
| Real negativo | 389 | 39 |
| Real positivo | 31 | 413 |

Nota: las metricas se calculan sobre el split de validacion porque las etiquetas de test de SST-2 no son publicas en GLUE. No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,27 GB solo para pesos, mas activaciones y overhead del runtime; en la practica cabe en cualquier GPU consumer con 2 GB o mas.
- En fp16 o bf16 el peso del modelo ronda los 134 MB; en cuantizacion int8, unos 67 MB (estimaciones teoricas a partir del numero de parametros, no publicadas por el autor).
- GPU recomendadas: no requiere GPU dedicada; es viable en CPU para cargas moderadas. En GPU, cualquier modelo desde una GTX 1650 o RTX 3050 en adelante es suficiente; A100 o H100 no aportan ventaja significativa para este tamano.
- Cabe en GPU consumer y en entornos de bajos recursos, incluidos dispositivos de borde con runtime adecuado.
- Opciones de despliegue: `transformers` con `pipeline`, TorchScript/ONNX Runtime para optimizacion, y servidores de inferencia como TGI o vLLM (aunque el beneficio de estos ultimos es limitado para un encoder de este tamano). No se documentan conversiones a GGUF ni integracion con Ollama o llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera latencia de milisegundos por muestra en GPU y throughput alto en batching, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sst2-distilbert-full-ft (este modelo) | 66,9 M | 128 tokens | Clasificacion de sentimiento binaria (SST-2) | Apache 2.0 | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | 67 M (aprox.) | 512 tokens (arquitectura) | Clasificacion de sentimiento binaria (SST-2) | Apache 2.0 | Hugging Face |
| sst2-distilbert-LoRA (mismo autor) | 66,9 M totales, subconjunto entrenable via LoRA | 128 tokens | Clasificacion de sentimiento binaria (SST-2) | no disponible | Hugging Face |
| BERT-base-uncased fine-tuned en SST-2 | 110 M (aprox.) | 512 tokens (arquitectura) | Clasificacion de sentimiento binaria (SST-2) | Apache 2.0 | Hugging Face |

No se dispone de resultados de benchmarks de los modelos comparados en la informacion proporcionada, por lo que no se incluye comparacion numerica de rendimiento. La comparativa con la variante LoRA del mismo autor es la mas directa, al compartir tarea, dataset y configuracion de evaluacion.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; no debe usarse con textos en otros idiomas sin un ajuste previo.
- Dominio restringido a resenas de pelicula cortas; puede degradarse en textos de otros dominios (legal, medico, tecnico) o en documentos largos.
- Longitud maxima de 128 tokens: los textos mas largos se truncan, con perdida de informacion y posible sesgo en la clasificacion.
- Riesgo de error en sarcasmo, ironia, negaciones complejas y lenguaje figurado, habitual en modelos de sentimiento entrenados en SST-2.
- Riesgo de alucinacion no aplica en sentido estricto (no genera texto), pero si de clasificaciones erroneas con alta confianza.
- Sesgos conocidos: no documentados por el autor; al heredar de `distilbert-base-uncased`, puede reflejar sesgos presentes en el corpus de preentrenamiento (BookCorpus y Wikipedia en ingles).
- Solo se han publicado metricas sobre validacion, no sobre test, por lo que la generalizacion real no esta verificada de forma independiente.
- Licencia Apache 2.0: permite uso comercial y modificacion, con obligacion de conservar el aviso de licencia y el archivo NOTICE si existe.
- Para produccion, conviene validar el modelo con datos propios del dominio antes de desplegarlo y considerar el reentrenamiento si la distribucion del texto difiere de SST-2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MohamedSayed112/sst2-distilbert-full-ft
- Variante LoRA del mismo autor: https://huggingface.co/MohamedSayed112/sst2-distilbert-LoRA
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset GLUE (subconjunto SST-2): https://huggingface.co/datasets/nyu-mll/glue
