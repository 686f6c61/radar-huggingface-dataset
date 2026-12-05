# Kiriti-Ray/card-intent-qwen

## Resumen

Card Intent Qwen es un ajuste fino mediante LoRA del modelo Qwen2.5-0.5B-Instruct, desarrollado por Kiriti-Ray, especializado en clasificar mensajes cortos de soporte al cliente en ingles sobre tarjetas bancarias dentro de uno de ocho intents del dataset Banking77. El modelo resuelve un problema acotado de enrutamiento de intenciones: dada una consulta breve del usuario, devuelve la etiqueta de intent correcta de un conjunto cerrado de ocho categorias relacionadas con tarjetas (activacion, llegada, comisiones, retencion por cajero, compromiso, rechazo de pago, perdida o robo y pago pendiente).

Se trata de un modelo transformer decoder-only de 494 millones de parametros, con una ventana de contexto heredada de Qwen2.5 (no especificada en la informacion disponible para este ajuste), entrenado sobre 592 mensajes etiquetados y evaluado sobre 320 mensajes de test balanceados (40 por intent). El resultado principal es un salto de 40 puntos porcentuales en exactitud frente al modelo base en modo zero-shot: 93,44 % frente a 53,44 %, con cero salidas invalidas.

Su relevancia actual es doble: por un lado demuestra que un modelo pequeno (0,5 B) puede resolver una tarea de clasificacion cerrada con calidad cercana a la de un clasificador lexico clasico (TF-IDF + SVM lineal alcanzo 95,94 %), y por otro documenta de forma reproducible el proceso completo de ajuste en hardware de consumo Apple Silicon (M5 Max con 48 GB de memoria unificada), con tiempos de entrenamiento de 18,6 segundos para el bucle de entrenamiento y validacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con adaptadores LoRA fusionados en el checkpoint publicado |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors en el checkpoint fusionado; el adaptador se distribuye aparte en formato PEFT) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (checkpoint fusionado) y adaptador LoRA PEFT en el directorio `adapter/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only de 24 capas. El ajuste fino se realizo con LoRA sobre las proyecciones query y value de las 24 capas, entrenando 540.672 parametros, lo que supone un 0,109 % del modelo con adaptadores. Los pesos base permanecieron congelados durante el entrenamiento. El adaptador resultante se fusiono en un checkpoint unico para su publicacion, y tambien se distribuye por separado en el directorio `adapter/` para cargarse con PEFT.

El entrenamiento uso 592 mensajes etiquetados del dataset PolyAI/banking77, restringidos a ocho intents, y se ejecuto durante dos epocas (74 y 148 actualizaciones). La perdida de validacion por token objetivo bajo de 0,1347 tras la primera epoca a 0,0886 tras la segunda, y se selecciono la epoca 2 para el release. El bucle completo de entrenamiento y validacion tardo 18,6 segundos en un Apple M5 Max con 48 GB de memoria unificada, sin contar la carga del modelo ni la fusion y exportacion. La evaluacion empleo decodificacion greedy, un limite de 16 tokens de salida y coincidencia exacta de etiqueta tras recortar espacios; el prompt de sistema incluye la lista de las ocho etiquetas permitidas mediante la plantilla de chat de Qwen.

## Capacidades

- Clasificacion de intenciones de soporte al cliente en ingles dentro de un conjunto cerrado de ocho etiquetas de Banking77: `activate_my_card`, `card_arrival`, `card_payment_fee_charged`, `card_swallowed`, `compromised_card`, `declined_card_payment`, `lost_or_stolen_card` y `pending_card_payment`.
- Generacion de texto condicionada por prompt de sistema con lista de etiquetas permitidas, heredada de la capacidad base de Qwen2.5-0.5B-Instruct.
- Enrutamiento de mensajes cortos (una o dos frases) con alta precision: 299 de 320 aciertos en el test balanceado.
- Salidas siempre validas dentro del conjunto de etiquetas: cero salidas invalidas en la evaluacion del checkpoint fusionado.
- Soporte de ejecucion en Apple Metal, CUDA y CPU mediante seleccion automatica en el script `predict.py`.
- Capacidades multilingues limitadas al ingles segun la model card; no se documenta soporte de otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion proporcionada.

## Casos de uso

- Enrutamiento de tickets de soporte de tarjetas: el modelo recibe el primer mensaje del cliente y devuelve la etiqueta de intent para dirigirlo a la cola adecuada (activacion, perdida, retencion por cajero, etc.). Es adecuado porque la tarea es de clasificacion cerrada y el modelo alcanza 93,44 % de exactitud con cero salidas invalidas.
- Triaje previo a un agente conversacional: usar el modelo como clasificador ligero en la primera capa de un pipeline, antes de invocar un LLM mayor o un flujo de negocio especifico, reduciendo coste y latencia en el enrutamiento inicial.
- Deteccion de tarjetas comprometidas: el modelo paso de 1 acierto de 40 en zero-shot a 40 de 40 tras el ajuste en el intent `compromised_card`, por lo que es util para priorizar alertas de fraude en bandejas de atencion.
- Clasificacion de tarjetas retenidas por cajero: distingue `card_swallowed` de `lost_or_stolen_card`, un error frecuente del modelo base, lo que permite dirigir al cliente al protocolo correcto de recuperacion.
- Despliegue en local o en el borde: con 494 M de parametros y ejecucion en Apple Metal, CUDA o CPU, puede correr en portatiles y estaciones de trabajo sin GPU dedicada para prototipos o entornos con requisitos de privacidad.
- Base para ajustes en dominios adyacentes: el adaptador LoRA y el pipeline de entrenamiento (18,6 segundos en M5 Max) sirven como plantilla reproducible para clasificadores de intenciones en otros dominios con pocos datos etiquetados.
- Evaluacion comparativa de metodos: util para equipos que quieran contrastar un enfoque neuronal pequeno frente a un clasificador lexico (TF-IDF + SVM) antes de decidir la arquitectura de su enrutador.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 320 mensajes de test (40 por intent), con los mismos 592 mensajes de entrenamiento para los dos metodos supervisados:

| Metodo | Aciertos / 320 | Exactitud | Macro F1 | Salidas invalidas |
|---|---:|---:|---:|---:|
| Qwen2.5-0.5B-Instruct, zero-shot | 171 | 53,44 % | 0,528 | 8 |
| Qwen + LoRA, checkpoint fusionado | 299 | 93,44 % | 0,935 | 0 |
| TF-IDF + SVM lineal | 307 | 95,94 % | 0,960 | 0 |

Desglose por intent (aciertos sobre 40):

| Intent | Zero-shot Qwen | Qwen + LoRA | SVM lineal |
|---|---:|---:|---:|
| `activate_my_card` | 34 | 39 | 38 |
| `card_arrival` | 12 | 36 | 37 |
| `card_payment_fee_charged` | 35 | 38 | 39 |
| `card_swallowed` | 25 | 33 | 38 |
| `compromised_card` | 1 | 40 | 38 |
| `declined_card_payment` | 28 | 40 | 39 |
| `lost_or_stolen_card` | 10 | 36 | 39 |
| `pending_card_payment` | 26 | 37 | 39 |

Notas de evaluacion: decodificacion greedy, limite de 16 tokens, coincidencia exacta tras recorte de espacios. Con penalizacion de repeticion 1,1 (ajuste original) el zero-shot mantuvo 171/320 y el LoRA obtuvo 298/320. El experimento cubre una sola particion y una sola semilla de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 494 M de parametros en safetensors el checkpoint ocupa aproximadamente 1 GB en el repositorio, y en fp16 rondaria 1 GB de pesos mas overhead de activaciones y cache KV.
- GPU recomendadas: no se especifican en la informacion proporcionada; el autor documenta ejecucion en Apple M5 Max con 48 GB de memoria unificada y seleccion automatica de Metal, CUDA o CPU.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de 0,5 B, aunque no se aportan mediciones concretas para RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: transformers con PEFT para el adaptador, script `predict.py` del repositorio GitHub con seleccion de backend (Metal, CUDA, CPU), y compatibilidad declarada con text-generation-inference y endpoints compatibles segun los tags del repositorio. No se documenta soporte de vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles; el unico dato temporal es el entrenamiento (18,6 segundos para el bucle de dos epocas en M5 Max).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Exactitud en la tarea | Licencia | Disponibilidad |
|---|---|---:|---|---|---|---|
| Card Intent Qwen (este modelo) | 494 M | no disponible | LoRA sobre Qwen2.5-0.5B-Instruct | 93,44 % (299/320) | apache-2.0 | Hugging Face y GitHub |
| Qwen2.5-0.5B-Instruct (base) | 494 M | no disponible | LLM generativo zero-shot | 53,44 % (171/320) | apache-2.0 | Hugging Face |
| TF-IDF + SVM lineal (referencia del autor) | no aplica | no aplica | Clasificador lexico supervisado | 95,94 % (307/320) | no disponible | Repositorio GitHub del autor |

No se dispone de comparaciones con otros ajustes finos publicados sobre Banking77 en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo cubre ocho intents de Banking77; los mensajes fuera de ese conjunto no tienen una etiqueta valida asignada y el comportamiento no esta documentado.
- Entrenado y evaluado unicamente en ingles; no se garantiza calidad en otros idiomas.
- El experimento se limita a una sola particion y una sola semilla; la varianza entre ejecuciones no esta medida.
- El clasificador lexico TF-IDF + SVM supera al modelo en 2,5 puntos (95,94 % frente a 93,44 %) en este test, por lo que para esta tarea concreta un enfoque clasico puede ser preferible en coste y simplicidad.
- Error frecuente documentado: confundir una tarjeta retenida por el cajero (`card_swallowed`) con perdida o robada (`lost_or_stolen_card`), con seis casos en el test.
- Riesgo de alucinacion heredado del modelo base: aunque el prompt restringe las etiquetas, no hay garantia formal de que la salida pertenezca al conjunto permitido en entradas atipicas.
- No se documentan sesgos especificos; al ser un ajuste sobre datos de soporte bancario en ingles, puede reflejar sesgos de ese corpus.
- Licencia apache-2.0 permite uso comercial, pero no se aportan garantias ni evaluaciones de robustez en produccion.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, lo que indica escasa validacion externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kiriti-Ray/card-intent-qwen
- Release en GitHub: https://github.com/Kiriti96-Ray/card-intent-qwen/releases/tag/v1.0.0
- Repositorio GitHub: https://github.com/Kiriti96-Ray/card-intent-qwen
- Evaluaciones de Qwen (penalty 1.0): https://github.com/Kiriti96-Ray/card-intent-qwen/tree/main/results/penalty-1.0
- Evaluacion del SVM: https://github.com/Kiriti96-Ray/card-intent-qwen/blob/main/results/lexical.json
- Ejecucion zero-shot con penalty 1.1: https://github.com/Kiriti96-Ray/card-intent-qwen/blob/main/results/base.json
- Ejecucion LoRA con penalty 1.1: https://github.com/Kiriti96-Ray/card-intent-qwen/blob/main/results/finetuned.json
- Registro de entrenamiento: https://github.com/Kiriti96-Ray/card-intent-qwen/blob/main/results/training.json
- Mensajes de test de Banking77: https://github.com/PolyAI-LDN/task-specific-datasets/blob/57ec275d8078af65b7731c2a98be812d844a6d6b/banking_data/test.csv
- Dataset Banking77 en Hugging Face: https://huggingface.co/datasets/PolyAI/banking77
- Paper de Banking77 (arXiv:2003.04807): https://arxiv.org/abs/2003.04807
- Modelo base Qwen2.5-0.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
