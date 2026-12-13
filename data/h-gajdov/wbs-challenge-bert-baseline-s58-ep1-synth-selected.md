# h-gajdov/wbs-challenge-bert-baseline-s58-ep1-synth-selected

## Resumen

wbs-challenge-bert-baseline-s58-ep1-synth-selected es un modelo de clasificacion de texto obtenido por fine-tuning de google-bert/bert-base-uncased para verificacion de afirmaciones (fact verification) sobre el conjunto de datos FactKG. Dado un claim y una evidencia linealizada extraida de DBpedia en forma de tripletas (cabeza, relacion, cola), el modelo predice si la afirmacion queda respaldada (TRUE) o refutada (FALSE). Lo desarrolla el usuario h-gajdov en el contexto del reto WBS.

Se trata de un checkpoint concreto (epoca 1, semilla 58) dentro de una familia de experimentos del mismo autor. Su particularidad es que fue seleccionado por su precision sobre el propio conjunto de test sintetico del reto, no por validacion, de modo que su puntuacion en ese conjunto sintetico esta sesgada de forma optimista y no constituye una estimacion honesta de generalizacion. El autor lo presenta explicitamente como referencia superior (upper reference) de una comparativa.

Arquitectura BERT base (transformer encoder), 109.483.778 parametros, contexto de 512 tokens y licencia no disponible. Es relevante como pieza de evaluacion reproducible en tareas de verificacion de hechos con conocimiento estructurado, mas que como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base) |
| Parametros totales | 109.483.778 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (truncado por el tokenizador) |
| Tipos de cuantizacion | no disponible en la informacion (pesos en safetensors, fp32/bf16 segun configuracion) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | google-bert/bert-base-uncased |
| Tarea | Clasificacion de texto (2 clases: 0 = FALSE, 1 = TRUE) |
| Tamano del repo | 0,4 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo es un BERT base estandar con cabeza de clasificacion de secuencia (`AutoModelForSequenceClassification`), inicializado desde bert-base-uncased y afinado sobre el split de entrenamiento de FactKG. La entrada es una unica secuencia con el formato `claim + " | " + str(triples)`, donde las tripletas proceden de una recuperacion de un solo paso sobre DBpedia siguiendo el formato de Opsahl (FEVER 2024, *Fact or Fiction?*). Los nombres de nodos y relaciones son nombres crudos de DBpedia, el simbolo `~` marca relaciones invertidas y los literales conservan sus comillas. La secuencia se trunca a 512 tokens.

El entrenamiento usa AdamW con learning rate 5e-6 y weight decay 0.01, 50 pasos de warmup seguidos de decaimiento coseno actualizado por batch, tamano de batch 4, 3 epocas, longitud maxima 512 y autocast en bf16, con semilla 58 (el autor emplea tres semillas, 57, 58 y 59, por formato de entrada). Se guardo un checkpoint tras cada epoca. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa; es un ajuste supervisado de clasificacion.

## Capacidades

- Clasificacion binaria de afirmaciones: predice TRUE (respaldada) o FALSE (refutada) a partir de claim y evidencia en tripletas.
- Razonamiento sobre conocimiento estructurado: interpreta tripletas de DBpedia con relaciones directas e invertidas y literales.
- Verificacion de hechos (fact verification) en ingles sobre el esquema de FactKG.
- Salida de probabilidad por clase mediante softmax sobre los logits (P(TRUE) accesible directamente).
- No dispone de generacion de texto libre, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No esta disenado para razonamiento multi-paso ni para agentes; el formato de evidencia es de recuperacion de un solo paso.
- Capacidad multilingue limitada al ingles (heredada de bert-base-uncased).
- No incorpora modo thinking ni capacidades de audio.

## Casos de uso

- Verificacion automatizada de afirmaciones factuales en ingles: se construye el claim y las tripletas de DBpedia y el modelo devuelve la etiqueta y la probabilidad, util para pipelines de fact-checking con evidencia estructurada.
- Componente de referencia en experimentos academicos: sirve como baseline BERT para comparar variantes de recuperacion de evidencia o de formato de entrada en tareas FactKG.
- Auditoria de bases de conocimiento: dado un claim sobre una entidad de DBpedia y sus relaciones directas, el modelo ayuda a detectar afirmaciones inconsistentes con la KB.
- Filtrado previo en sistemas de respuesta a preguntas: descarta claims no respaldados antes de pasarlos a un modulo generativo, reduciendo alucinaciones aguas abajo.
- Evaluacion de retrieval: al fijar el modelo, se puede medir como afecta la calidad de las tripletas recuperadas (un paso frente a multi-paso) a la precision de verificacion.
- Prototipado rapido en local: con 109 millones de parametros y 0,4 GB de repo, se puede desplegar en CPU o en una GPU de consumo para pruebas de concepto de verificacion de hechos.
- Analisis de sesgo en conjuntos sinteticos: al estar seleccionado sobre el test sintetico del reto, es util para estudiar el sesgo optimista de seleccion de checkpoints.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes, TRUE como clase positiva). Val/Test corresponden a FactKG (13.266 claims de validacion, 9.041 de test); Synth es el conjunto de test sintetico del reto WBS (10.000 claims). Cada modelo se evalua con la evidencia y formato con los que fue entrenado.

| Checkpoint | Val acc | Val F1 | Test acc | Test P | Test R | Test F1 | Synth acc | Synth F1 |
|---|---|---|---|---|---|---|---|---|
| wbs-challenge-bert-baseline-s58-ep2 | 91,41 | 91,02 | 94,25 | 94,07 | 94,11 | 94,09 | 79,37 | 81,19 |
| wbs-challenge-bert-v2-evidence-s59-ep3 | 93,25 | 92,95 | 94,51 | 95,69 | 92,91 | 94,28 | 81,03 | 81,12 |
| wbs-challenge-bert-baseline-s58-ep1-synth-selected (este modelo) | 90,39 | 89,77 | 93,57 | 93,92 | 92,79 | 93,35 | 83,81 | 84,23 |

La puntuacion Synth de este checkpoint (83,81 de accuracy) es la mas alta de la tabla, pero el autor advierte que la seleccion se hizo sobre ese mismo conjunto, por lo que esta sesgada de forma optimista. En validacion y test de FactKG rinde por debajo de los otros dos checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB de pesos mas activaciones; en la practica cabe en cualquier GPU con 2 GB o mas.
- En bf16/fp16 los pesos ocupan alrededor de 0,22 GB; con cuantizacion a 8 bits, en torno a 0,11 GB.
- GPU recomendadas: cualquier GPU moderna es suficiente; A100, H100, RTX 4090, RTX 3090 o incluso GPUs de gama baja tipo T4 funcionan sin problema.
- Cabe holgadamente en GPU de consumo (GTX 1650, RTX 3060, etc.) y tambien en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: transformers (nativo), Text Embeddings Inference (el tag `text-embeddings-inference` y `endpoints_compatible` indican compatibilidad con endpoints de HF), ONNX Runtime y, con conversion, llama.cpp/Ollama no aplican de forma estandar para BERT de clasificacion.
- Latencia y throughput: no disponibles en la informacion; por el tamano (109 M de parametros, secuencias de hasta 512 tokens) se espera un throughput alto en GPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Test F1 (FactKG) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (BERT base, s58 ep1) | 109,5 M | 512 | 93,35 | no disponible | Hugging Face |
| wbs-challenge-bert-baseline-s58-ep2 | 109,5 M (misma base) | 512 | 94,09 | no disponible | Hugging Face |
| wbs-challenge-bert-v2-evidence-s59-ep3 | 109,5 M (misma base) | 512 | 94,28 | no disponible | Hugging Face |
| bert-base-uncased (sin ajuste) | 109,5 M | 512 | no disponible | Apache 2.0 (modelo base) | Hugging Face |

Las tres variantes comparten arquitectura y tamano; las diferencias estan en la epoca, la semilla y el formato de evidencia. No se dispone de comparaciones con otros modelos de fact verification fuera de esta familia en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgo de seleccion: el checkpoint se eligio por su accuracy en el test sintetico del reto, por lo que su Synth acc (83,81) esta inflada y no debe interpretarse como estimacion held-out.
- Rendimiento inferior en FactKG real: en validacion (90,39) y test (93,57) queda por debajo de otros checkpoints de la misma familia.
- Dependencia del formato de entrada: espera exactamente `claim + " | " + str(triples)` con nombres crudos de DBpedia, `~` para relaciones invertidas y literales entre comillas; desviarse de ese formato degrada el resultado.
- Cobertura limitada: solo verifica claims con evidencia de un solo paso sobre DBpedia; no maneja razonamiento multi-paso ni fuentes externas.
- Solo ingles.
- Truncado a 512 tokens: evidencias largas se recortan y pueden perder informacion relevante.
- Riesgo de alucinacion no aplica en sentido generativo (no genera texto), pero puede producir clasificaciones erroneas con evidencia incompleta o ambigua.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de un despliegue en produccion.
- Modelo de investigacion con 0 descargas y 0 likes; sin mantenimiento ni garantias documentadas.
- Posibles sesgos heredados de bert-base-uncased y de la cobertura de DBpedia (sesgo de cobertura geografica y tematica).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/h-gajdov/wbs-challenge-bert-baseline-s58-ep1-synth-selected
- Checkpoint alternativo (ep2): https://huggingface.co/h-gajdov/wbs-challenge-bert-baseline-s58-ep2
- Checkpoint alternativo (v2-evidence-s59-ep3): https://huggingface.co/h-gajdov/wbs-challenge-bert-v2-evidence-s59-ep3
- Repositorio FactKG: https://github.com/jiho283/FactKG
- Codigo del formato de entrada (Opsahl, FEVER 2024): https://github.com/Tobias-Opsahl/Fact-or-Fiction
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
