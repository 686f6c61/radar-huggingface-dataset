# Hooshaai/bert-reap-moe-sst2

## Resumen

`bert-reap-moe-sst2` es un checkpoint derivado de `google-bert/bert-base-uncased` en el que se han sustituido los bloques de atencion softmax cuadratica de las 12 capas del transformer por un mecanismo denominado `reap_moe`, perteneciente a la libreria NeuralOps. El modelo se ha ajustado y evaluado sobre la tarea SST-2 del benchmark GLUE (clasificacion binaria de sentimiento en ingles) mediante un protocolo de destilacion de representaciones en cache, sin asignacion de VRAM para el modelo profesor. Lo publica Hooshaai (Mohammad Taha Majlesi) bajo licencia MIT.

Su relevancia es experimental y metodologica: propone una serializacion modular que almacena unicamente los pesos de atencion y la cabeza de clasificacion en FP16 (~55 MB), reconstruyendo el resto del BERT base congelado en tiempo de carga mediante codigo remoto (`trust_remote_code=True`). El autor reporta una precision del 91,74 % en la particion de validacion de SST-2, frente al 91,63 % del profesor `bert-base-uncased`, con un entrenamiento de 240 pasos y 49,5 s sobre una RTX 3090.

No es un modelo generativo ni un LLM: es un clasificador de secuencias de ~110 M de parametros base, en ingles, con ventana de contexto heredada de BERT (512 tokens). Su interes radica en evaluar mecanismos de atencion subcuadratica sobre una arquitectura estandar y en el formato de pesos reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base con atencion `reap_moe` (mecanismo subcuadratico, O(N) u O(N log N) segun el autor) en las 12 capas |
| Parametros totales | ~110 M (base `bert-base-uncased`); el repositorio almacena solo los pesos de atencion y la cabeza de clasificacion (~55 MB en FP16) |
| Parametros activos | no disponible (el autor etiqueta el mecanismo como `reap_moe`, pero no publica numero de expertos ni parametros activos) |
| Longitud de contexto | 512 tokens (heredada de `bert-base-uncased`; no se especifica otra en la model card) |
| Tipos de cuantizacion | no disponible (los pesos se publican en FP16; no se documentan variantes GGUF, INT8 ni INT4) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16), serializacion `attention_only_fp16` con codigo remoto `modeling_neuralops_bert.py` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (12 capas, 768 dimensiones ocultas, 12 cabezas de atencion, ~110 M de parametros) y reemplaza la atencion multi-cabeza softmax cuadratica por el mecanismo `reap_moe` de NeuralOps. El autor declara complejidad operativa efectiva O(N) u O(N log N) frente a O(N^2), aunque no se aportan detalles sobre el algoritmo interno, el numero de expertos ni la formulacion exacta del enrutado. Los pesos base de BERT permanecen congelados y se inicializan al cargar el modelo desde el Hub; solo se entrenan y distribuyen los parametros de atencion y la cabeza de clasificacion.

El entrenamiento sigue el NeuralOps Cached Representation Distillation Protocol: alineacion de representaciones ocultas en una primera etapa y ajuste con KL de logits mas entropia cruzada de la tarea en una segunda. Se ejecuto en 240 pasos, con una duracion total de 49,5 s, un throughput efectivo de 39 720,3 tokens/s y un pico de VRAM de 8365 MB sobre una NVIDIA GeForce RTX 3090 de 24 GB. El conjunto de datos es la tarea SST-2 de GLUE. No se documenta el numero total de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Clasificacion binaria de secuencias (sentimiento positivo/negativo) en ingles, con salida de logits por clase.
- Ajuste fino sobre SST-2 con precision reportada del 91,74 % en validacion.
- Inferencia mediante `AutoModelForSequenceClassification` de Transformers con `trust_remote_code=True`.
- Carga modular a traves de la API `neuralops.hub.bert_zoo.load_pretrained_bert` y de `load_surgeried_model`.
- No soporta generacion de texto, razonamiento multi-paso, tool calling, function calling ni uso como agente.
- No dispone de modo de razonamiento extendido ni de etiquetas think.
- No tiene capacidades multimodales (vision, audio) ni multilingues: solo ingles.
- No se documenta soporte de cuantizacion ni de despliegue en motores como llama.cpp, Ollama o vLLM.

## Casos de uso

- Analisis de sentimiento en resenas de producto o comentarios de usuarios en ingles: el modelo clasifica cada texto en positivo o negativo con una precision reportada del 91,74 % en SST-2, adecuada para filtrado y monitorizacion de opinion a escala.
- Moderacion de contenido basada en polaridad: permite etiquetar rapidamente grandes volumenes de mensajes cortos en ingles y priorizar los negativos para revision humana.
- Enrutamiento de tickets de soporte: como clasificador binario de tono, puede separar quejas de comentarios neutros o positivos antes de asignar el ticket a un agente.
- Experimentacion academica con atencion subcuadratica: sirve como punto de comparacion reproducible frente a BERT-base estandar para medir el efecto de `reap_moe` en tareas GLUE.
- Evaluacion de destilacion modular: el formato de pesos de ~55 MB permite estudiar protocolos de destilacion con representaciones en cache y sin VRAM del profesor en entornos de recursos limitados.
- Prototipado en CPU o GPU de gama baja: al cargar solo los pesos de atencion y reutilizar el BERT base congelado, el coste de almacenamiento y distribucion es reducido (~55 MB descargados, ~0,2 GB de repositorio).
- Pipeline de etiquetado automatico para construir datasets de sentimiento: puede preanotar corpus en ingles antes de una revision manual.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (particion de validacion de GLUE SST-2, 872 muestras de clasificacion binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`reap_moe`) | Modelo destilado post-KD | Delta |
|---|---|---|---|---|
| Precision GLUE SST-2 | 91,63 % | 91,63 % | 91,74 % | +0,11 % |
| Entropia cruzada de validacion | 0,2428 | no calibrada | 0,2696 | convergida |

Telemetria de entrenamiento reportada: 240 pasos, 49,5 s, 39 720,3 tokens/s, pico de 8365 MB de VRAM en RTX 3090. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otras tareas GLUE en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el pico durante el entrenamiento fue de 8365 MB en una RTX 3090 de 24 GB. Un BERT-base en FP16 con secuencias de 512 tokens suele requerir del orden de 1-2 GB en inferencia, pero el dato no esta confirmado por el autor.
- GPU recomendadas: el autor cita una NVIDIA GeForce RTX 3090 (24 GB, Ampere) como hardware de entrenamiento. No se especifican recomendaciones de GPU para inferencia.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 8 GB o mas; no se documenta en la model card.
- Opciones de despliegue: Transformers con `trust_remote_code=True` y la libreria NeuralOps (`neuralops.hub`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: solo se reporta throughput de entrenamiento (39 720,3 tokens/s); no hay cifras de latencia ni throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (validacion) | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-reap-moe-sst2` | ~110 M base, ~55 MB de pesos de atencion | 512 tokens | 91,74 % (autor) | MIT | safetensors FP16 + codigo remoto |
| `google-bert/bert-base-uncased` (profesor) | ~110 M | 512 tokens | 91,63 % (referencia del autor) | Apache 2.0 | safetensors / PyTorch |
| `textattack/bert-base-uncased-SST-2` | ~110 M | 512 tokens | no disponible en esta ficha | no disponible | safetensors / PyTorch |
| `distilbert-base-uncased-finetuned-sst-2-english` | ~66 M | 512 tokens | no disponible en esta ficha | Apache 2.0 | safetensors / PyTorch |

La comparativa se limita a los datos aportados por el autor; no se dispone de resultados verificados de terceros para los modelos alternativos en esta informacion.

## Limitaciones y advertencias

- Modelo exclusivamente en ingles; no se ha validado su comportamiento en otros idiomas.
- Tarea unica: clasificacion binaria de sentimiento (SST-2). No sirve para generacion, razonamiento, codigo ni preguntas y respuestas.
- La evaluacion se realiza solo sobre la particion de validacion de SST-2 (872 muestras); no se reportan resultados en test ni en otras tareas GLUE.
- La ganancia frente al profesor es de +0,11 puntos porcentuales, dentro del margen habitual de ruido en SST-2; no debe interpretarse como una mejora sustancial.
- La entropia cruzada empeora tras la destilacion (0,2696 frente a 0,2428), lo que sugiere menor calibracion de las probabilidades.
- Requiere `trust_remote_code=True` y ejecuta codigo remoto (`modeling_neuralops_bert.py`) al cargar el modelo: implica riesgo de seguridad y dependencia de la libreria NeuralOps.
- El mecanismo `reap_moe` no se describe en detalle; no hay paper, numero de expertos ni parametros activos publicados, lo que dificulta la reproducibilidad.
- El repositorio apunta a una organizacion distinta (`tahamajs`) en los ejemplos de codigo frente al ID publicado (`Hooshaai`), lo que puede causar errores en la carga si no se ajusta el identificador.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones de la licencia del modelo base `bert-base-uncased` (Apache 2.0) y de la libreria NeuralOps.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si existe riesgo de clasificaciones erroneas en textos fuera de dominio o con sarcasmo, negacion compleja o dominios distintos de resenas.
- No se documentan sesgos demograficos ni linguisticos del ajuste; al derivar de BERT-base en ingles, hereda los sesgos del corpus original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-reap-moe-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Libreria NeuralOps (GitHub): https://github.com/tahamajs/NeuralOps
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Benchmark GLUE: https://gluebenchmark.com/
