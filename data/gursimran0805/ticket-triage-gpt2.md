# gursimran0805/ticket-triage-gpt2

## Resumen

Ticket triage es un modelo de clasificación de intenciones derivado de GPT-2 (124 millones de parámetros) y afinado sobre el conjunto de datos Banking77 de PolyAI para enrutar mensajes de soporte bancario en inglés entre 77 categorías. Lo desarrolla el usuario de Hugging Face gursimran0805 y está pensado para bandejas de entrada de atención al cliente que derivan a una persona los mensajes con baja confianza.

El modelo se distribuye como un único archivo ONNX de 94 MB con cuantización mixta (mayoría de pesos en 4 bits con una escala por cada 32 elementos, y tabla de palabras en 8 bits con una escala por palabra), de modo que puede ejecutarse en el navegador mediante onnxruntime-web. Sobre el conjunto de test de 3.080 mensajes de Banking77 alcanza un 93,0 % de accuracy y de macro F1, frente al 90,4 % de una línea base TF-IDF con regresión logística, y reduce los mensajes derivados a humanos del 9,4 % al 5,5 %.

Su relevancia es acotada pero práctica: demuestra que un GPT-2 cuantizado a 4 bits y empaquetado en ONNX puede superar a una línea base clásica en una tarea de clasificación de texto corta y desplegarse íntegramente en el cliente sin servidor de inferencia. El repositorio es pequeño (0,1 GB) y tiene licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT-2 con cabeza de clasificación (modelo base openai-community/gpt2) |
| Parametros totales | 124 millones (modelo base GPT-2); no disponible el recuento tras el afinado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Limitada por `maxTokens` definido en `triage.json`; el valor concreto no está disponible en la información proporcionada |
| Tipos de cuantizacion | Mixta: mayoría de pesos en 4 bits con una escala por cada 32 elementos; tabla de palabras en 8 bits con una escala por palabra |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (`classifier.onnx`, 94 MB); metadatos en `triage.json` |

## Arquitectura y entrenamiento

El modelo parte de GPT-2 de 124 millones de parámetros y se adapta a clasificación de secuencias produciendo logits sobre las 77 categorías de Banking77. La inferencia utiliza dos entradas: los identificadores de tokens (`ids`) y el índice de la última posición válida (`last`), de modo que el logit de esa posición se usa como puntuación de la categoría. Las puntuaciones se transforman en probabilidades mediante una temperatura almacenada en `triage.json`, y se aplica un umbral de confianza (`cutoff` = 0,6022) por debajo del cual el mensaje se deriva a un humano.

El entrenamiento consistió en un único ajuste fino sobre el conjunto Banking77 (3.080 mensajes de test, con 1.000 mensajes adicionales separados para elegir el umbral de derivación). No se documentan datos sobre número de tokens de entrenamiento, composición detallada del dataset, uso de RLHF o DPO ni innovaciones de decodificación especulativa. El autor indica explícitamente que se entrenó una sola vez, con una sola semilla y se evaluó en un único dataset.

## Capacidades

- Clasificación de intenciones en inglés para mensajes de soporte bancario, con 77 categorías de salida.
- Puntuación de confianza calibrada mediante temperatura y umbral de derivación a humano configurable a través de `triage.json`.
- Ejecución en navegador mediante onnxruntime-web, sin necesidad de servidor de inferencia.
- Ejecución en Python con onnxruntime y tokenizador GPT-2 estándar.
- Rechazo operativo por umbral: los mensajes por debajo de 0,6022 se enrutan a una persona en lugar de forzar una categoría.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso, multimodalidad ni generación de texto libre: es exclusivamente un clasificador.

## Casos de uso

- Enrutamiento de tickets en bandejas de soporte bancario: el modelo asigna cada mensaje a una de las 77 intenciones y la confianza permite derivar los casos dudosos a un agente humano, con un 5,5 % de derivaciones en el conjunto de test.
- Triaje en el navegador para formularios web: al ejecutarse con onnxruntime-web y pesar 94 MB, puede clasificar el mensaje en el cliente antes de enviarlo al backend, reduciendo la carga del servidor.
- Pre-clasificación en pipelines de atención al cliente: actúa como primera etapa que etiqueta el mensaje y permite dirigirlo a la cola o al equipo adecuado antes de un procesamiento posterior.
- Detección de intenciones para análisis de volumen: agregar los mensajes entrantes por categoría para construir informes de motivos de contacto sin necesidad de etiquetado manual.
- Prototipado rápido de sistemas de tickets: al ser un archivo ONNX de 94 MB con umbral configurable, permite validar un flujo de triaje en local antes de invertir en un modelo mayor.
- Filtrado previo en modelos de lenguaje: usar la categoría detectada y la confianza para decidir si un asistente generativo debe responder o si conviene escalar a un humano.
- Experimentación educativa con cuantización mixta: sirve como referencia reproducible de cómo aplicar 4 bits y 8 bits a un GPT-2 y medir el impacto en accuracy frente a TF-IDF.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre los 3.080 mensajes de test de Banking77, medidos con el archivo ONNX distribuido:

| Metrica | Baseline (TF-IDF + regresion logistica) | Este modelo |
|---|---|---|
| Accuracy | 90,4 % | 93,0 % |
| Macro F1 | 90,4 % | 93,0 % |
| Mensajes derivados a humano | 9,4 % | 5,5 % |
| Accuracy en mensajes resueltos sin humano | 95,3 % | 95,6 % |

El umbral de derivación (0,6022) se seleccionó previamente sobre 1.000 mensajes separados. La categoría más difícil es `declined_transfer`, con un 73 % de reconocimiento. De 40 mensajes fuera de dominio escritos para la comprobación, 2 se enrutaron incorrectamente. No hay datos de MMLU, HumanEval, GSM8K ni de otros benchmarks generales.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para el archivo ONNX de 94 MB, incluyendo buffers de ejecución; no se han publicado mediciones específicas de VRAM.
- Cabe en cualquier GPU de consumo, incluida una RTX 4090, y en CPU convencional; también en el navegador del cliente mediante onnxruntime-web.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime es suficiente, y la CPU es una opción viable por el tamaño del modelo.
- Opciones de despliegue: ONNX Runtime en Python, onnxruntime-web en navegador y onnxruntime-node; al no ser un formato GGUF ni un modelo generativo, vLLM, llama.cpp, Ollama y TGI no son las vías naturales de despliegue.
- Latencia y throughput: no disponibles. El tamaño de 94 MB y la cuantización a 4 bits sugieren ejecución en milisegundos por mensaje en CPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Banking77 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ticket-triage-gpt2 | 124 M (base GPT-2) | Limitado por `maxTokens` (valor no disponible) | 93,0 % accuracy, 93,0 % macro F1 | MIT | Hugging Face, ONNX 94 MB |
| Baseline TF-IDF + regresion logistica | No aplica | No aplica | 90,4 % accuracy, 90,4 % macro F1 | No disponible | Referencia del propio autor |
| GPT-2 base (openai-community/gpt2) | 124 M | 1.024 tokens | No disponible para Banking77 sin afinado | MIT | Hugging Face |

No hay datos publicados en la información proporcionada sobre otros clasificadores de Banking77 (por ejemplo, basados en BERT o en codificadores de frases) con los que comparar directamente.

## Limitaciones y advertencias

- Solo cubre mensajes bancarios en inglés; no se ha evaluado en otros idiomas ni en otros dominios.
- Fuerza siempre una de las 77 categorías aunque ninguna encaje: de 40 mensajes fuera de dominio, 2 se enrutaron mal.
- Confunde categorías similares; la peor es `declined_transfer`, con un 73 % de reconocimiento.
- Entrenado una sola vez, con una semilla y evaluado en un único conjunto: la variabilidad del resultado no está caracterizada.
- El autor advierte de que no debe usarse con clientes reales sin probarlo antes con sus propios mensajes.
- Los mensajes deben ser de una sola línea, reemplazando los saltos de línea por espacios, para ajustarse al formato de entrenamiento.
- Riesgo de alucinación no aplica como generador de texto, pero sí existe el riesgo de asignar una categoría incorrecta con alta confianza; la calibración de la temperatura y del umbral es crítica en producción.
- Restricciones de licencia: MIT para los pesos del modelo; el dataset Banking77 se publica bajo CC BY 4.0 y exige atribución.
- No se documentan sesgos demográficos ni evaluaciones de robustez frente a entradas adversarias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gursimran0805/ticket-triage-gpt2
- Repositorio de código, método y resultados: https://github.com/gursimran0880/ticket-triage
- Modelo base GPT-2: https://huggingface.co/openai-community/gpt2
- Dataset Banking77: https://huggingface.co/datasets/PolyAI/banking77
- Paper de referencia del dataset (Casanueva et al., 2020, "Efficient Intent Detection with Dual Sentence Encoders"): no disponible el enlace directo en la información proporcionada.
