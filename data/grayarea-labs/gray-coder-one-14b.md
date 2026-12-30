# GrayArea-Labs/Gray-Coder-One-14B

## Resumen

Gray Coder One 14B es un ajuste fino (fine-tune) de Qwen2.5-Coder-14B-Instruct especializado en generar codigo para Qiskit 2.x, la version actual del SDK de computacion cuantica de IBM. Lo desarrolla Gray Area Labs y se publica en Hugging Face con pesos completos BF16 que incorporan ya fusionado el adaptador LoRA del que parte. El problema que aborda es concreto: los modelos de codigo generalistas, e incluso los especializados en Qiskit publicados anteriormente, generan API obsoletas correspondientes a Qiskit 2.0 y 2.1, por lo que el modelo se reentrena contra la version 2.4.2.

El modelo tiene 14.770.033.664 parametros, arquitectura transformer densa heredada de Qwen2, y se distribuye en formato safetensors con licencia Apache-2.0. El entrenamiento se realizo con aproximadamente 2,4 millones de tokens y unas 6 horas de GPU en 2 tarjetas RTX A6000, lo que ilustra un caso de uso realista de ajuste fino de bajo coste sobre una base abierta.

Su relevancia ahora es doble: por un lado ofrece una alternativa abierta y ligera a los modelos Quantum de IBM, con resultados declarados de 127 tareas resueltas sobre 265 en Qiskit HumanEval frente a 102 del modelo de IBM de 14B; por otro, documenta un pipeline transparente (SFT con LoRA mas rejection-sampling fine-tuning con pruebas ejecutables) que otros equipos pueden replicar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen2) |
| Parametros totales | 14.770.033.664 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible; pesos publicados en BF16 (puede cuantizarse a formatos habituales con herramientas externas) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-14B-Instruct, un transformer denso de Qwen2 para generacion de codigo. Sobre esa base se aplico un proceso de dos etapas. La primera consistio en supervised fine-tuning con un adaptador LoRA de rango 64 y alpha 128 sobre todas las proyecciones de atencion y MLP. La segunda etapa aplico una ronda de rejection-sampling fine-tuning: el modelo de la etapa 1 respondio 16 veces a cada problema de entrenamiento, se conservaron unicamente las respuestas que pasaban pruebas ejecutables en un sandbox sin red y un chequeo estatico del uso de la API de Qiskit, y con ese conjunto filtrado se entreno un adaptador nuevo desde el modelo Instruct. Los pesos publicados corresponden al checkpoint 100 de esa ejecucion (semilla 44), fusionado en la base.

Los datos de entrenamiento combinan datos de GrayDiscovery, datos sinteticos y datos en linea; no se publican. Se realizo un cribado de solapamiento contra Qiskit HumanEval y las suites internas de evaluacion, descartando los ejemplos marcados. El coste de computo fue de aproximadamente 2,4 millones de tokens de entrenamiento y unas 6 horas de GPU en 2 x RTX A6000, incluyendo el muestreo. La receta se ejecuto con tres semillas, que obtuvieron 120, 126 y 127 tareas resueltas; la publicada es la mejor de las tres.

## Capacidades

- Generacion de codigo Python especializada en Qiskit 2.x (circuitos, primitivas de simulacion como Sampler y Estimator, manejo de cuentas y transpilacion).
- Razonamiento de codigo y resolucion de problemas de programacion cuantica del estilo Qiskit HumanEval.
- Generacion de codigo Python general: el modelo conserva el rendimiento de la base en HumanEval+ y MBPP+.
- Formato conversacional con plantilla de chat (apply_chat_template) y soporte de mensajes de sistema para fijar rol de ingeniero cuantico.
- Capacidad de generar implementaciones autocontenidas con imports incluidos, segun el ejemplo de uso de la model card.
- Soporte de inferencia con transformers y con vLLM.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Prototipado de circuitos cuanticos: el modelo genera implementaciones completas de circuitos (por ejemplo, GHZ de 3 qubits con Sampler) que el desarrollador puede ejecutar directamente en Qiskit 2.4.2 sin reescribir la API obsoleta.
- Migracion de codigo de Qiskit 2.0/2.1 a 2.4: sirve como asistente para reescribir llamadas a primitivas y clases que cambiaron, dado su entrenamiento especifico contra la version actual.
- Asistente de desarrollo en IDE para equipos de computacion cuantica: con la plantilla de chat y un mensaje de sistema de ingeniero cuantico, se integra en flujos de autocompletado y generacion de tests.
- Generacion de codigo para simulacion local: al producir codigo autocontenido con imports, se puede pasar a un sandbox de pruebas antes de ejecutarlo, reduciendo el riesgo de rely on APIs inexistentes.
- Educacion y formacion en Qiskit: el modelo puede explicar y generar ejemplos canonico de uso de Sampler, Estimator y transpilacion para materiales docentes.
- Evaluacion comparativa interna de modelos de codigo cuantico: el repositorio GrayBench permita replicar el harness y usar el modelo como linea base al evaluar otros candidatos o ajustes propios.
- Generacion asistida de tests de ejecucion para problemas de programacion cuantica, aprovechando que el modelo fue entrenado con criterios de pasar pruebas ejecutables.

## Benchmarks y rendimiento

Resultados declarados por el autor en Qiskit HumanEval, evaluados con su harness GrayBench en un sandbox sin red con Qiskit 2.4.2, usando el mismo texto de tarea, system prompt y decodificacion greedy (max 1.536 tokens nuevos, repetition penalty 1.05):

| Modelo | Normal /134 | Hard /131 | Total /265 |
|---|---:|---:|---:|
| Qwen2.5-Coder-14B-Instruct (base) | 58 | 24 | 82 |
| IBM Qwen2.5-Coder-14B-Qiskit | 64 | 38 | 102 |
| IBM Mistral-Small-3.2-24B-Qiskit | 76 | 49 | 125 |
| Gray Coder One (este modelo) | 77 | 50 | 127 |

Notas de los resultados publicadas por el autor:

- Frente al modelo de IBM de 14B: +25 tareas (IC 95% agrupado por familia, +3,4 a +15,7 puntos porcentuales; p = 0,005; p ajustado por Holm = 0,010).
- Frente al modelo de IBM de 24B: +2 tareas, sin diferencia significativa (p = 0,92).
- Tres semillas de entrenamiento: 120, 126 y 127 tareas; la semilla publicada es la mejor, por lo que la media de las tres (124,3) es la estimacion mas justa (p = 0,003 frente al 14B de IBM).
- Sensibilidad a tests debiles: en las 183 tareas fuera de las familias de tests permisivos, con comprobaciones revisadas, la ventaja sobre el 14B de IBM es 86 frente a 76 y no es significativa (p = 0,18).
- Python general: HumanEval+ 86,0 y MBPP+ 74,3, frente a 87,2 y 73,5 del modelo base; ninguna diferencia es significativa.

Estos numeros provienen del harness del autor y no son comparables con los publicados en otras model cards. Los modelos de IBM se evaluaron en su orientacion a Qiskit 2.0 y 2.1, mientras que GrayBench usa Qiskit 2.4.2.

## Requisitos de hardware

- Pesos en BF16: unos 29,6 GB de repositorio; descarga e inferencia en FP16/BF16 requieren del orden de 28 a 30 GB de VRAM para los pesos, mas margen para el contexto y la cache KV.
- GPU recomendadas para BF16: NVIDIA A6000 (48 GB), A100 40/80 GB, H100, o dos GPUs consumer de gama alta en configuracion de tensor paralelo.
- GPU consumer: no cabe en una RTX 4090 de 24 GB en BF16; si es viable cuantizado a 4 u 8 bits con herramientas externas (no se publican cuantizaciones oficiales).
- Despliegue: transformers (ejemplo en la model card con device_map="auto") y vLLM (vllm serve GrayArea-Labs/Gray-Coder-One-14B).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Qiskit HumanEval (/265) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gray Coder One 14B | 14,77B | no disponible | 127 | Apache-2.0 | Hugging Face, pesos safetensors |
| IBM Qwen2.5-Coder-14B-Qiskit | ~14B | no disponible | 102 | no disponible en la informacion | Hugging Face (Qiskit) |
| IBM Mistral-Small-3.2-24B-Qiskit | ~24B | no disponible | 125 | no disponible en la informacion | Hugging Face (Qiskit) |
| Qwen2.5-Coder-14B-Instruct (base) | ~14B | no disponible | 82 | Apache-2.0 | Hugging Face (Qwen) |

## Limitaciones y advertencias

- Evaluado principalmente en Qiskit HumanEval; no se han medido resultados en otros benchmarks de programacion cuantica.
- Las cifras principales son pass@1 greedy con una sola muestra por tarea.
- La semilla publicada se eligio tras ver las puntuaciones de las tres, por lo que en produccion cabe esperar resultados cercanos a la media de 124,3 tareas.
- El codigo generado puede llamar a APIs que hayan cambiado o ejecutarse sin ser correcto; es necesario revisarlo y probarlo, especialmente antes de ejecutarlo en hardware cuantico real o servicios de pago.
- La ventaja sobre el modelo de IBM de 14B no es significativa cuando se excluyen las familias de tests permisivos (p = 0,18).
- Entrenado y etiquetado solo para ingles; el rendimiento en otros idiomas no esta evaluado.
- Los datos de entrenamiento no se han publicado, lo que limita la reproducibilidad completa de la receta.
- No se evaluo el riesgo de uso indebido.
- Los resultados no son comparables con las cifras publicadas en otras model cards debido a diferencias de harness y version de Qiskit.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GrayArea-Labs/Gray-Coder-One-14B
- Adaptador LoRA: https://huggingface.co/GrayArea-Labs/Gray-Coder-One-14B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct
- Modelo de IBM comparable: https://huggingface.co/Qiskit/Qwen2.5-Coder-14B-Qiskit
- Harness de evaluacion GrayBench: https://github.com/GrayArea-Labs/GrayBench
- Organizacion del autor: https://github.com/GrayArea-Labs
