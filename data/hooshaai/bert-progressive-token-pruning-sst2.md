# Hooshaai/bert-progressive-token-pruning-sst2

## Resumen

`bert-progressive-token-pruning-sst2` es un checkpoint de clasificación de sentimiento binario (tarea SST-2 de GLUE) construido sobre `google-bert/bert-base-uncased` (110 M de parámetros) en el que los bloques de atención softmax cuadrática de las 12 capas del transformer se han sustituido por el mecanismo `progressive_token_pruning` de la librería NeuralOps. El autor es Mohammad Taha Majlesi, publicado bajo la organización Hoosha AI en Hugging Face, con licencia MIT.

El modelo se ha destilado mediante el protocolo NeuralOps Cached Representation Distillation (alineamiento de representaciones offline, sin asignar VRAM al modelo profesor) sobre una NVIDIA GeForce RTX 3090 de 24 GB, en 176 pasos de optimización y 59,6 segundos de entrenamiento efectivo. El resultado es un clasificador que alcanza un 91,51 % de accuracy en la partición de validación de SST-2 (872 muestras), frente al 91,63 % del BERT-base profesor, es decir, una pérdida de 0,11 puntos porcentuales.

Su relevancia radica en dos aspectos: propone una alternativa subcuadrática (complejidad efectiva O(N) u O(N log N)) a la atención cuadrática estándar y emplea una serialización modular que solo almacena los pesos de atención y la cabeza de clasificación en FP16 (~55 MB), reconstruyendo los pesos base congelados de `bert-base-uncased` en tiempo de carga mediante código remoto (`trust_remote_code=True`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base con atención `progressive_token_pruning` (sustituye la atención softmax cuadrática en las 12 capas) |
| Parametros totales | 110 M (arquitectura base BERT-base); el repositorio solo serializa los pesos de atención y la cabeza de clasificación (~55 MB en FP16) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no se especifica en la model card; el límite del BERT-base subyacente es de 512 tokens) |
| Tipos de cuantizacion | No disponible; los pesos se publican en FP16 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, serialización `attention_only_fp16`) |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased`, un transformer encoder de 12 capas y 110 M de parámetros, y reemplaza en todas las capas el mecanismo de multi-head attention cuadrático por `progressive_token_pruning`, que según la model card reduce la complejidad operativa efectiva de O(N²) a O(N) u O(N log N) mediante la eliminación progresiva de tokens. Los pesos base permanecen congelados y se inicializan desde el repositorio original de BERT en el momento de la carga; el repositorio solo contiene los parámetros de atención entrenados y la cabeza de clasificación.

El entrenamiento se realizó con el protocolo NeuralOps Cached Representation Distillation en dos fases: una primera etapa de alineamiento de subespacios ocultos y una segunda etapa de destilación de logits con divergencia KL más entropía cruzada de la tarea. Se ejecutó sobre una RTX 3090 (24 GB) en 176 pasos, con un throughput efectivo de 24 172,8 tokens/s y un pico de VRAM de 7 934 MB, sin asignar VRAM al modelo profesor gracias al almacenamiento en caché offline de representaciones. El conjunto de evaluación y entrenamiento es SST-2 (GLUE), con 872 muestras en la partición de validación.

## Capacidades

- Clasificación binaria de sentimiento en inglés (etiquetas 0 = negativo, 1 = positivo) sobre la tarea SST-2.
- Evaluación de secuencias cortas o medianas de texto en inglés; el tokenizador es el de `bert-base-uncased`.
- Inferencia mediante `AutoModelForSequenceClassification` de Hugging Face Transformers con `trust_remote_code=True`, o mediante la API de alto nivel `neuralops.hub.bert_zoo.load_pretrained_bert` y `neuralops.hub.load_surgeried_model`.
- No dispone de generación de texto, razonamiento multi-paso, tool calling, capacidades de agente, visión ni audio: es un modelo exclusivamente de clasificación de secuencias.
- No se documenta soporte multilingüe: únicamente inglés.

## Casos de uso

- Análisis de sentimiento en reseñas de producto o comentarios de usuarios en inglés: el modelo devuelve una etiqueta binaria por secuencia y puede procesar lotes de cientos de textos cortos con muy poca huella de memoria (~55 MB de pesos más los pesos base congelados).
- Moderación de contenido basada en polaridad: integrado en un pipeline de preprocesado que filtre mensajes negativos antes de un clasificador más fino, aprovechando la baja latencia de un encoder de 110 M de parámetros.
- Clasificación de feedback en encuestas NPS: etiquetado automático de respuestas abiertas en inglés para agregar métricas de satisfacción por producto o canal.
- Enrutamiento de tickets de soporte: usar la polaridad como señal auxiliar para priorizar tickets negativos hacia colas de atención urgente.
- Monitorización de redes sociales: procesamiento por lotes de menciones en inglés para detectar picos de sentimiento negativo y disparar alertas.
- Evaluación comparativa de mecanismos de atención subcuadráticos: servir como punto de referencia reproducible (accuracy 91,51 % en SST-2) para investigar el compromiso entre eficiencia y precisión de `progressive_token_pruning` frente a atención cuadrática.
- Prototipado en entornos con VRAM limitada: al serializar solo los pesos de atención en FP16, el checkpoint se descarga en ~55 MB, lo que facilita pruebas rápidas en máquinas con recursos modestos.

## Benchmarks y rendimiento

Evaluación sobre la partición de validación de GLUE SST-2 (872 muestras binarias):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD | Modelo destilado |
|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 91,63 % | 91,51 % |
| Delta de accuracy | — | — | -0,11 % |
| Entropía cruzada de validación | 0,2428 | No calibrado | 0,2997 |

Telemetría de entrenamiento y destilación:

| Parametro | Valor |
|---|---|
| Hardware | NVIDIA GeForce RTX 3090 24 GB (Ampere) |
| Duracion del entrenamiento | 59,6 s |
| Pasos de optimizacion | 176 |
| Throughput efectivo | 24 172,8 tokens/s |
| Pico de VRAM | 7 934 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se documenta una cifra específica; el pico de VRAM durante el entrenamiento fue de 7 934 MB en una RTX 3090. En inferencia, un BERT-base en FP16 ocupa del orden de 220 MB de pesos, más los pesos de atención (~55 MB) y las activaciones.
- GPU recomendadas: cualquier GPU con al menos ~2 GB de VRAM para inferencia en FP16; la RTX 3090 de 24 GB es la GPU usada en el entrenamiento.
- Cabe en GPU de consumo: sí, en tarjetas consumer como RTX 3060, RTX 4070, RTX 4090, entre otras, con margen amplio.
- Opciones de despliegue: Hugging Face Transformers con `trust_remote_code=True`; API de NeuralOps (`neuralops.hub.bert_zoo.load_pretrained_bert` y `neuralops.hub.load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se documenta latencia de inferencia; el throughput de entrenamiento fue de 24 172,8 tokens/s en RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-progressive-token-pruning-sst2` | 110 M (base) | No disponible | 91,51 % | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` (profesor, fine-tune SST-2) | 110 M | 512 tokens | 91,63 % | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 tokens | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| `roberta-base` fine-tune SST-2 | 125 M | 512 tokens | No disponible en esta ficha | MIT | Hugging Face |

La comparativa se limita a modelos de la misma categoría (encoders BERT-base y alternativas de clasificación de sentimiento en inglés). Los datos de los modelos alternativos no provienen de la información proporcionada en esta ficha y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Solo inglés: el modelo está entrenado y evaluado únicamente en inglés; su rendimiento en otros idiomas no está caracterizado.
- Tarea única: es un clasificador binario de sentimiento (SST-2); no sirve para generación, pregunta-respuesta, NER ni otras tareas sin reentrenamiento.
- Dependencia de código remoto: la carga requiere `trust_remote_code=True` y el shim `modeling_neuralops_bert.py`, que inicializa los pesos base desde `bert-base-uncased`; conviene auditar el código antes de usarlo en producción.
- Dependencia de red o de pesos base: al serializar solo los pesos de atención (~55 MB), la inferencia necesita descargar o tener disponibles los pesos completos de `bert-base-uncased`.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas en textos ambiguos, irónicos o fuera de dominio; no se documentan métricas de calibración más allá de la entropía cruzada de validación (0,2997).
- Sesgos: no se documenta un análisis de sesgos; al heredar los pesos base de `bert-base-uncased` y entrenarse en SST-2 (reseñas de películas), puede presentar sesgos de dominio y de género o raza propios del corpus.
- Restricciones de licencia: MIT, permisiva para uso comercial, pero sujeta a la licencia de los pesos base de BERT (Apache 2.0) que se cargan en tiempo de ejecución.
- Caveat de producción: la model card cita el repositorio `tahamajs/bert-progressive-token-pruning-sst2` en los ejemplos de código, mientras que el ID real del repositorio es `Hooshaai/bert-progressive-token-pruning-sst2`; los ejemplos deben adaptarse al ID correcto.
- Madurez: el modelo tiene 41 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso extendido en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-progressive-token-pruning-sst2
- Repositorio NeuralOps (GitHub): https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps (MIT): https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- Modelo base: https://huggingface.co/bert-base-uncased
- Dataset GLUE: https://huggingface.co/datasets/glue
