# jacob-valdez/tensorcode-chatbot-hotpot-001

## Resumen

Tensorcode-chatbot-hotpot-001 es un modelo de generación de texto a texto desarrollado por el usuario jacob-valdez, construido sobre google/flan-t5-small mediante la librería TensorCode. Se trata de un ajuste fino (fine-tuning) sobre 256 preguntas del conjunto de datos HotpotQA, en su configuración distractor, utilizando los pasajes de apoyo anotados (oracle) como evidencia de entrada. El modelo incorpora una arquitectura propietaria de TensorCode que añade un codificador de secuencia propio, un espacio de trabajo relacional con slots y un decodificador de lenguaje, partiendo de los pesos de FLAN-T5-small.

El modelo resuelve una tarea muy acotada: responder preguntas de dominio abierto cuando se le proporciona explícitamente la evidencia textual relevante. No aprende ni evalúa recuperación de información; la evidencia se selecciona de forma oracle. Con 81.426.816 parámetros totales y un tamaño de repositorio de 0,7 GB, es un modelo pequeño orientado a demostración y experimentación, no a producción general.

Su relevancia actual es limitada y de carácter experimental: sirve como ejemplo de integración de la librería TensorCode con un foundation model de la familia T5, y como banco de pruebas para medir la contribución de un espacio de trabajo de memoria relacional. Los propios resultados publicados indican que la mejora principal proviene del ajuste fino del modelo base y que la contribución del espacio de trabajo no se midió de forma fiable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TensorCode Chatbot: codificador de secuencia propio, espacio de trabajo relacional con slots y decodificador de lenguaje, inicializado desde google/flan-t5-small |
| Parametros totales | 81.426.816 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con máximo 512 tokens de entrada y 64 de salida) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un `Chatbot` de TensorCode compuesto por un codificador de secuencia propio, un espacio de trabajo relacional con 8 slots de memoria y 2 pasos de actualización, y un decodificador de lenguaje con cabeza LM no atada (untied LM head). Los pesos se inicializan desde google/flan-t5-small en la revisión `0fc9ddf78a1e988dac52e2dac162b0ede4fd74ab`. La revisión actual (`main`) introduce una actualización de memoria acotada (`memory_update: relative_rms_bounded`), que modifica el cómputo forward respecto a la revisión original y requiere TensorCode 0.4.0a4 (commit fuente `090ebc4`) o posterior. La compuerta de memoria evoluciona de 0,0100 a 0,0462 durante el entrenamiento; la escala residual es tanh(gate) multiplicada por la RMS nativa del codificador.

El entrenamiento se realizó con el script `examples/train_chatbot.py` en el commit `090ebc4`, con 3 épocas, batch de 4, AdamW (lr 3e-5 para el foundation y 1e-3 para workspace, proyección y compuerta), recorte de gradiente 1.0, semilla 7, máximo de 512 tokens de entrada y 64 de salida, y `memory_mode: contextualized_evidence`. Se usaron 256 preguntas de entrenamiento del split `train-00000-of-00002.parquet` de hotpotqa/hotpot_qa (revisión `1908d6afbbead072334abe2965f91bd2709910ab`, configuración distractor) y 64 preguntas de validación como conjunto held-out. Las pérdidas de entrenamiento por época fueron 0,7308, 0,5275 y 0,4226. El entrenamiento y la evaluación se ejecutaron en una NVIDIA GB10 (CUDA 13.0, torch 2.14.0) en 32,6 segundos. No se seleccionó checkpoint ni ejecución con datos held-out. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto a texto condicionada por evidencia: responde preguntas a partir de pasajes de apoyo proporcionados explícitamente en la entrada.
- Razonamiento extractivo sobre evidencia: el formato de entrada es `Question: {q}\nEvidence:\n{title}\n{all sentences}` por cada título de apoyo anotado, unidos por líneas en blanco.
- Respuesta a preguntas de tipo HotpotQA con respuesta corta (hasta 64 tokens nuevos en decodificación greedy).
- Dependencia fuerte de la evidencia: con toda la condicionamiento de evidencia a cero, el modelo colapsa a 0/64 en exact match, lo que confirma que la respuesta se apoya en el texto suministrado.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá del formato de evidencia multi-título.
- Capacidades multilingües: no disponibles; no se especifican idiomas.
- No se documentan capacidades especiales como modo thinking, visión o audio.

## Casos de uso

- Demostración de question answering con evidencia oracle: útil para ilustrar en un artículo o tutorial cómo se construye un pipeline de QA extractivo donde la recuperación se simula y se pasa el contexto directamente al modelo.
- Banco de pruebas de la librería TensorCode: permite validar la carga de checkpoints, la compatibilidad de revisiones y las comprobaciones de persistencia (208 tensores bit a bit iguales tras load y save/load).
- Evaluación de arquitecturas con memoria relacional: sirve para reproducir el experimento de comparar decodificación activa frente a workspace bypassed y medir si el espacio de trabajo aporta mejora.
- Prototipado de asistentes de documentación técnica: dado un fragmento de manual o FAQ pasado como evidencia, el modelo puede extraer una respuesta corta, aunque con calidad limitada por su tamaño y sus métricas (EM 0,4844).
- Investigación sobre sensibilidad a semillas en fine-tuning: los resultados publicados con semillas 7, 8, 9 y 10 permiten estudiar la varianza de métricas en conjuntos held-out pequeños.
- Experimentos educativos de ajuste fino sobre FLAN-T5-small: el repositorio incluye configuración exacta, hashes de datos y registro de intentos, lo que facilita la reproducibilidad en cursos o laboratorios.
- Pruebas de robustez ante ausencia de evidencia: el colapso documentado con evidencia a cero puede usarse como caso de estudio de dependencia contextual en sistemas de QA.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 64 preguntas held-out, con decodificación greedy (hasta 64 tokens nuevos) y normalización estilo SQuAD antes de exact match (EM) y token F1. CE es la entropía cruzada media con teacher forcing.

| Configuracion | EM | Token F1 | CE |
|---|---|---|---|
| Antes del fine-tuning (FLAN-T5-small + workspace aleatorio) | 27/64 (0,4219) | 0,5563 | 0,6201 |
| Esta revisión, tras entrenamiento | 31/64 (0,4844) | 0,6171 | 0,5819 |
| Esta revisión, workspace bypassed | 30/64 (0,4688) | 0,6067 | 0,5546 |
| Esta revisión, condicionamiento de evidencia a cero | 0/64 | 0,0000 | 5,6986 |
| Revisión original `d74b401`, tras entrenamiento | 30/64 (0,4688) | 0,6015 | 0,5702 |
| Revisión original `d74b401`, workspace bypassed | 30/64 (0,4688) | 0,6015 | 0,5643 |

Sensibilidad a semilla con la misma receta:

| Semilla | EM | F1 | Bypass EM | Bypass F1 |
|---|---|---|---|---|
| 7 (esta revisión) | 31/64 | 0,6171 | 30/64 | 0,6067 |
| 8 | 31/64 | 0,6348 | 29/64 | 0,5986 |
| 9 | 31/64 | 0,6278 | 30/64 | 0,6122 |
| 10 | 33/64 | 0,6432 | 33/64 | 0,6486 |

La model card indica que la contribución del workspace no se midió de forma fiable: activo y bypass difieren en 2 de 64 preguntas y la CE con teacher forcing es menor con el workspace desactivado en las cuatro semillas. La mayor parte de la ganancia sobre el modelo base proviene del fine-tuning de FLAN-T5.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 81,4 millones de parámetros, en fp32 los pesos ocupan aproximadamente 0,33 GB y en fp16 alrededor de 0,16 GB, más overhead de activaciones y del espacio de trabajo; cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA GB10; para inferencia basta una GPU consumer con al menos 2-4 GB de VRAM libre, aunque el dato no está publicado.
- Cabe en GPU consumer: sí, por tamaño de parámetros; no se especifican modelos concretos probados.
- Opciones de despliegue: la model card solo documenta carga mediante la librería TensorCode (versión 0.4.0a4 o posterior con la misma arquitectura). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato safetensors propietario de TensorCode probablemente no sea directamente compatible con esos runners.
- Latencia y throughput: no disponibles. El entrenamiento más la evaluación de 64 preguntas tardó 32,6 segundos en una GB10, pero no se desglosa la latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | EM (HotpotQA held-out) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tensorcode-chatbot-hotpot-001 | 81,4 M | no disponible (entrada de entrenamiento 512) | 31/64 (0,4844) | apache-2.0 | Hugging Face, requiere TensorCode 0.4.0a4+ |
| google/flan-t5-small (base) | 77 M aprox. | 512 | 27/64 (0,4219) con workspace aleatorio | apache-2.0 | Hugging Face, transformers |
| google/flan-t5-base | 248 M aprox. | 512 | no disponible | apache-2.0 | Hugging Face, transformers |

La comparación con flan-t5-small es la más directa porque es el modelo base; la cifra de 27/64 corresponde al modelo base con workspace aleatorio antes del fine-tuning, no a flan-t5-small sin modificar. No se dispone de resultados de flan-t5-base en el mismo conjunto held-out, por lo que la comparativa de rendimiento con alternativas de mayor tamaño queda como no disponible.

## Limitaciones y advertencias

- Modelo de demostración estrecha: solo demuestra question answering con evidencia suministrada; no muestra conversación general, recuperación, búsqueda multi-hop ni razonamiento autónomo.
- Evidencia oracle: la recuperación no se aprende ni se evalúa; el modelo asume que los pasajes relevantes ya están en la entrada.
- Contribución del workspace no demostrada: en las cuatro semillas la entropía cruzada con teacher forcing fue menor con el workspace desactivado, y la diferencia en EM (1 pregunta de 64) está dentro del ruido.
- Dependencia total de la evidencia: con el condicionamiento de evidencia a cero, el EM cae a 0/64 y la CE sube a 5,6986, lo que indica que sin contexto el modelo no responde.
- Riesgo de alucinación: no se documenta una evaluación específica; con métricas de EM de 0,48 y F1 de 0,62 sobre respuestas cortas, es esperable que genere respuestas incorrectas o inventadas cuando la evidencia sea ambigua.
- Sesgos conocidos: no se documentan análisis de sesgo; al derivar de FLAN-T5-small y de HotpotQA, hereda los sesgos de esos datos y del modelo base.
- Limitaciones de contexto e idioma: no se especifican idiomas soportados; el entrenamiento usa máximo 512 tokens de entrada, por lo que evidencias más largas requieren truncado.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el modelo base FLAN-T5-small también es apache-2.0; no se documentan restricciones adicionales.
- Compatibilidad frágil: la revisión `main` solo carga con TensorCode 0.4.0a4 (commit `090ebc4`) o posterior con la misma arquitectura; la revisión original `d74b401` solo carga con el commit `6607a8b`. Es necesario fijar el hash de commit para reproducibilidad.
- Sin selección de checkpoint: los pesos son los de la última época, sin validación held-out durante el entrenamiento.
- No determinismo bit a bit en CUDA: repeticiones del mismo comando difieren hasta 2e-4 por elemento, aunque las predicciones y métricas coinciden dentro de 1e-6.
- Conjunto de evaluación muy pequeño (64 preguntas), lo que limita la significación estadística de las diferencias reportadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jacob-valdez/tensorcode-chatbot-hotpot-001
- Modelo base: https://huggingface.co/google/flan-t5-small
- Dataset: https://huggingface.co/datasets/hotpotqa/hotpot_qa
- Repositorio de TensorCode: no disponible en la información proporcionada
- Paper de FLAN-T5: no disponible en la información proporcionada
- Paper de HotpotQA: no disponible en la información proporcionada
