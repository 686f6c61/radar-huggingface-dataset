# Hooshaai/bert-salt-attention-sst2

## Resumen

`Hooshaai/bert-salt-attention-sst2` es un checkpoint derivado de `bert-base-uncased` (110 M de parametros) en el que los bloques de atencion softmax cuadraticos de las 12 capas del transformer se han sustituido por el mecanismo `salt_attention` de la libreria NeuralOps, de complejidad subcuadratica (O(N) u O(N log N) segun el autor). El modelo se ha afinado para clasificacion binaria de sentimiento en la tarea SST-2 del benchmark GLUE y se distribuye como un adaptador de atencion y cabeza de clasificacion en FP16 de unos 55 MB, no como el modelo completo.

La relevancia practica del repositorio es metodologica: documenta un protocolo de destilacion de representaciones en cache (sin asignar VRAM al modelo profesor) ejecutado en una unica RTX 3090 de 24 GB durante 58 segundos y 248 pasos de optimizacion, con un salto de precision del 53,67 % (estudiante sin destilar) al 80,73 % tras la destilacion. El modelo base congelado se reconstruye en tiempo de carga desde `bert-base-uncased`, por lo que el repositorio actua como demostracion de serializacion modular de pesos de atencion.

Se trata de un artefacto de investigacion con 45 descargas y sin likes en el momento de la consulta, orientado a validar mecanismos de atencion eficiente en tareas de clasificacion, no a un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base con atencion `salt_attention` subcuadratica en las 12 capas |
| Parametros totales | 110 M (modelo base `bert-base-uncased`); el repositorio solo almacena pesos de atencion y cabeza de clasificacion |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base BERT admite 512 tokens; la model card no especifica el limite del mecanismo `salt_attention`) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, FP16, ~55 MB); requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased`, un encoder transformer de 12 capas y 110 M de parametros, y reemplaza la atencion multi-cabeza estandar (coste O(N^2)) por `salt_attention`, un mecanismo de atencion subcuadratica con coste efectivo O(N) u O(N log N). Los pesos del backbone BERT permanecen congelados: el repositorio solo contiene los parametros de atencion entrenados y la cabeza de clasificacion de secuencia, y el codigo remoto (`modeling_neuralops_bert.py`) inicializa el backbone desde `bert-base-uncased` y aplica encima los pesos destilados.

El entrenamiento sigue el protocolo de destilacion de representaciones en cache de NeuralOps, en dos fases: alineacion de subespacio oculto (etapa 1) y destilacion por divergencia KL sobre logits mas entropia cruzada de la tarea (etapa 2). Se ejecuto en una NVIDIA GeForce RTX 3090 de 24 GB con 248 pasos de optimizacion, 58 segundos de duracion, un throughput efectivo de 35 047,4 tokens/s y un pico de VRAM de 7361 MB. El profesor (`bert-base-uncased` afinado) no ocupa VRAM durante el entrenamiento porque sus representaciones se sirven desde cache offline.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) en ingles, tarea SST-2 de GLUE.
- Clasificacion de secuencias cortas con arquitectura encoder, sin generacion de texto.
- Atencion subcuadratica teoricamente ventajosa en secuencias largas, aunque no se aportan mediciones de escalado con la longitud.
- Soporte de `tool calling` y de agentes: no disponible (modelo de clasificacion, no instruct).
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales: ninguna adicional (sin modo thinking, vision ni audio).

## Casos de uso

- Analisis de sentimiento en resenas de producto o comentarios de usuarios en ingles: el modelo devuelve una etiqueta binaria por secuencia y puede integrarse como paso de preprocesado en pipelines de analitica de opinion.
- Filtrado de toxicidad o polaridad en moderacion de contenidos: al ser un clasificador ligero de 55 MB de adaptador, puede desplegarse en CPU para prefiltrar comentarios antes de modelos mayores.
- Investigacion sobre atencion eficiente: sirve como referencia reproducible para comparar `salt_attention` frente a atencion cuadratica en la misma tarea y con el mismo backbone congelado.
- Validacion de protocolos de destilacion: el par de metricas pre-KD (53,67 %) y post-KD (80,73 %) permite evaluar tecnicas de alineacion de representaciones sin coste de VRAM del profesor.
- Clasificacion de encuestas y feedback en lote: el bajo peso del checkpoint facilita procesar grandes volumenes de frases cortas en entornos con recursos limitados.
- Prototipado de pipelines de clasificacion con la API de NeuralOps (`load_pretrained_bert` / `load_surgeried_model`) para reconstruir modelos modulares sobre BERT-base sin duplicar pesos.

## Benchmarks y rendimiento

Evaluacion sobre el split de validacion de GLUE SST-2 (872 muestras de clasificacion binaria), segun la model card:

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`salt_attention`) | Modelo destilado |
|---|---|---|---|
| Precision SST-2 | 91,63 % | 53,67 % | 80,73 % |
| Entropia cruzada de validacion | 0,2428 | No calibrada | 0,4645 |
| Delta de precision | - | - | +27,06 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa ~55 MB en FP16; sumando el backbone `bert-base-uncased` reconstruido (~440 MB en FP32, ~220 MB en FP16) el modelo completo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el entrenamiento documentado se ejecuto en una RTX 3090 de 24 GB con un pico de 7361 MB.
- Cabe en GPU consumer: si, incluidas GTX 1060, RTX 2060, RTX 3060 y superiores; tambien en CPU.
- Opciones de despliegue: Hugging Face Transformers con `AutoModelForSequenceClassification` y `trust_remote_code=True`, o la API de NeuralOps (`neuralops.hub.bert_zoo.load_pretrained_bert`, `neuralops.hub.load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: durante el entrenamiento se registro un throughput efectivo de 35 047,4 tokens/s en RTX 3090; no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (precision) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-salt-attention-sst2` | 110 M (backbone) + adaptador de 55 MB | No disponible | 80,73 % | MIT | Hugging Face, requiere `trust_remote_code` |
| `bert-base-uncased` afinado en SST-2 (profesor de referencia) | 110 M | 512 tokens | 91,63 % | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 tokens | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

El modelo destilado queda 10,9 puntos por debajo del profesor BERT-base en la misma tarea, a cambio de un mecanismo de atencion subcuadratico y de un artefacto de 55 MB. No se dispone de datos comparativos de escalado con la longitud de secuencia frente a atencion cuadratica.

## Limitaciones y advertencias

- Precision de 80,73 % en SST-2, muy inferior al 91,63 % del profesor; no es adecuado para produccion sin un afinado adicional.
- Entropia cruzada de validacion de 0,4645 frente a 0,2428 del profesor, indicio de menor calibracion de las probabilidades.
- Solo ingles y solo clasificacion binaria de sentimiento; no soporta generacion ni otras tareas GLUE.
- Requiere `trust_remote_code=True` y ejecucion de codigo remoto (`modeling_neuralops_bert.py`), lo que implica revisar el codigo antes de desplegarlo en entornos de produccion.
- Dependencia de la reconstruccion en tiempo de carga del backbone `bert-base-uncased`; si el repositorio base cambia o no esta disponible, la carga falla.
- La ventaja subcuadratica es teorica en la documentacion: no se aportan mediciones de memoria o latencia frente a atencion cuadratica a distintas longitudes de secuencia.
- Repositorio con muy poca traccion (45 descargas, 0 likes) y sin validacion externa; tratar como artefacto de investigacion.
- Licencia MIT en el repositorio, pero el backbone subyacente `bert-base-uncased` se distribuye bajo Apache 2.0; verificar el cumplimiento de ambas al redistribuir.
- Riesgo de alucinacion no aplica en sentido estricto (clasificador), pero si de errores de clasificacion en dominios distintos de resenas.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-salt-attention-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Libreria NeuralOps (GitHub): https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
