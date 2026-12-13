# 336labs/Qwen3.5-4B-TurboRUA-RL

## Resumen

Qwen3.5-4B-TurboRUA-RL es un modelo de visión-lenguaje de 4B parámetros desarrollado por 336labs como checkpoint final del proyecto TurboRUA. Se trata de un agente robótico "tool-free": controla un brazo robot directamente a partir de imágenes de cámara, sin pila de percepción externa ni primitivas de movimiento predefinidas. En cada turno lee el estado del robot y dos imágenes (vista de agente y muñeca), razona y emite una única acción en JSON.

El modelo parte de Qwen/Qwen3.5-4B, se afina primero con SFT sobre el dataset TurboRUA-Data y después con RL online en el simulador LIBERO hasta el paso global 85. Su relevancia radica en que iguala el rendimiento de agentes mucho mayores (74,7% en LIBERO frente a 74,4% de PEAR de 27B) con una latencia de 8,62 s por acción en una RTX 5090, 3,6 veces más rápida que PEAR (31,02 s).

La arquitectura subyacente es la de Qwen3.5 (transformer multimodal con torre de visión), con pesos de visión y parámetros `A_log` en FP32 y el resto en BF16. El entrenamiento total requirió solo 344 horas-GPU A100 en un nodo de 8×A100: 8 horas de SFT y 35 horas de RL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (vision-lenguaje) |
| Parametros totales | 4.539.265.536 (4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 con vision y `A_log` en FP32) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal basado en Qwen3.5-4B con torre de visión para procesar las imágenes `[agentview]` y `[wrist]`. El entrenamiento se estructura en dos fases: primero SFT sobre el dataset TurboRUA-Data (fine-tuning desde Qwen/Qwen3.5-4B), y después RL online dentro del simulador LIBERO partiendo de la época 4 del checkpoint SFT. El checkpoint publicado corresponde al paso global 85 del RL. El entrenamiento completo consumió 344 horas-GPU A100 en un único nodo de 8×A100.

La innovación principal es el enfoque "tool-free": el modelo no invoca herramientas de percepción ni primitivas de movimiento, sino que traduce directamente imágenes y estado del robot a una acción discreta expresada como cambio de cada magnitud (posición del brazo en cm, orientación en rad, apertura de pinza en cm). El export conserva los pesos de visión y los parámetros `A_log` en FP32 para reproducir la precisión de los rollouts de entrenamiento; el resto va en BF16. La configuración desactiva MTP y excluye sus pesos y el estado del optimizador. El `chat_template.jinja` incluido mantiene el razonamiento de todos los turnos previos del asistente en contexto, igual que durante el entrenamiento.

## Capacidades

- Control de brazo robot a partir de imágenes de cámara, sin pila de percepción externa.
- Razonamiento multimodal por turno: lee estado JSON del robot y dos imágenes, razona y emite una acción.
- Generación de acciones estructuradas en JSON con el cambio de cada magnitud (brazo y pinza).
- Razonamiento multi-turno: cada episodio es una conversación con historial de razonamiento preservado.
- Comprensión de instrucciones de tarea en lenguaje natural (en inglés).
- Ejecución de tareas de manipulación en el simulador LIBERO (spatial, object, goal, long).
- Robustez ante perturbaciones no vistas (LIBERO-Plus) y paráfrasis de objetos (LIBERO-Para).
- No soporta tool calling ni function calling externo por diseño (agente tool-free).
- Capacidades generales de texto, código o matemáticas no documentadas en la información disponible.

## Casos de uso

- Investigación en agentes robóticos tool-free: sirve como referencia reproducible para estudiar cómo un VLM de 4B puede controlar un brazo sin pila de percepción, partiendo del repositorio TurboRUA y del simulador LIBERO.
- Evaluación comparativa de políticas robóticas: permite medir éxito y latencia frente a agentes mayores como PEAR (27B) en los mismos benchmarks (LIBERO, LIBERO-Plus, LIBERO-Para) con un coste de inferencia mucho menor.
- Prototipado rápido en simulación: al requerir solo una RTX 5090 para 8,62 s por acción, es viable iterar políticas en estaciones de trabajo con una sola GPU consumer de gama alta.
- Estudio de robustez ante perturbaciones: el checkpoint RL mejora en LIBERO-Plus (68,9%) y LIBERO-Para (63,3%), lo que lo hace útil para analizar generalización ante cambios de iluminación, cámara u objetos.
- Base para fine-tuning en dominios robóticos concretos: al ser apache-2.0 y partir de Qwen3.5-4B, se puede reentrenar con SFT/RL sobre nuevos entornos y tareas.
- Docencia y divulgación: su formato de conversación explícito (estado JSON + imágenes + acción JSON) facilita explicar el bucle percepción-razonamiento-acción de un agente VLM.
- Despliegue en entornos con presupuesto de latencia ajustado: 8,62 s por acción en una RTX 5090 lo sitúa por debajo de los 31,02 s de PEAR, relevante en bucles de control de baja frecuencia.

## Benchmarks y rendimiento

Resultados de tasa de éxito (%) sin herramientas externas. LIBERO usa los 2.000 episodios; LIBERO-Plus su subconjunto de 280 episodios con perturbaciones no vistas; LIBERO-Para su conjunto de paráfrasis de objetos. La latencia es el tiempo medio por acción en una RTX 5090.

| Modelo | Spatial | Object | Goal | Long | LIBERO | LIBERO-Plus | LIBERO-Para | Latencia (s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| PEAR (27B) | 85,8 | 97,0 | 61,4 | 53,2 | 74,4 | 63,9 | 60,2 | 31,02 |
| TurboRUA-SFT | 87,6 | 95,2 | 63,2 | 43,0 | 72,3 | 66,4 | 58,3 | 11,79 |
| TurboRUA-RL (este modelo) | 86,0 | 95,4 | 66,0 | 51,2 | 74,7 | 68,9 | 63,3 | 8,62 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4B parámetros en BF16 se sitúa en torno a 9-10 GB de pesos, más overhead de activaciones y visión (estimación orientativa, no publicada por el autor).
- GPU recomendadas: RTX 5090 para la latencia reportada (8,62 s por acción); A100 para entrenamiento (344 horas-GPU en 8×A100).
- Cabe en GPU consumer: sí, en RTX 5090 y previsiblemente en GPUs con 16 GB o más en BF16; cuantizaciones no publicadas.
- Opciones de despliegue: transformers (validado con Transformers 5.10.4, `AutoModelForImageTextToText` y `AutoProcessor`); otras opciones (vLLM, llama.cpp, Ollama, TGI) no documentadas en la información disponible.
- Latencia: 8,62 s por acción en una RTX 5090 (media); throughput no disponible.
- Nota de precisión: mantener el módulo de visión y `A_log` en FP32 en el backend de inferencia para reproducir la precisión de los rollouts de entrenamiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | LIBERO | LIBERO-Plus | LIBERO-Para | Latencia (s, RTX 5090) | Licencia |
|---|---|---|---|---|---|---|---|
| TurboRUA-RL (este) | 4B | no disponible | 74,7 | 68,9 | 63,3 | 8,62 | apache-2.0 |
| TurboRUA-SFT | 4B | no disponible | 72,3 | 66,4 | 58,3 | 11,79 | apache-2.0 (según repo base) |
| PEAR | 27B | no disponible | 74,4 | 63,9 | 60,2 | 31,02 | no disponible |

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente en el simulador LIBERO; no hay evidencia publicada de transferencia a un robot físico.
- Solo soporta inglés (`language: en`); no se documentan capacidades multilingües.
- Longitud de contexto no publicada; el bucle multi-turno depende de mantener el historial de razonamiento en contexto, lo que puede limitar episodios largos.
- Diseñado como agente tool-free: no soporta tool calling ni function calling externo.
- Riesgo de alucinación en el razonamiento intermedio y en la acción JSON; el formato exige exactamente un bloque JSON por turno, y desviaciones pueden romper el bucle de control.
- Requiere respetar el formato de conversación exacto (system prompt del robot, estado JSON, imágenes `[agentview]` y `[wrist]`) para un funcionamiento correcto.
- Precisión mixta: si no se mantienen visión y `A_log` en FP32, el comportamiento puede diferir del entrenamiento.
- Licencia apache-2.0 permite uso comercial, pero no se documentan garantías ni sesgos específicos del modelo.
- Solo 4 descargas y 0 likes en el Hub en el momento de la ficha; comunidad y soporte muy limitados.
- MTP desactivado en la configuración; no se incluyen pesos MTP ni estado del optimizador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/336labs/Qwen3.5-4B-TurboRUA-RL
- Modelo base SFT: https://huggingface.co/336labs/Qwen3.5-4B-TurboRUA-SFT
- Modelo original Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset TurboRUA-Data: https://huggingface.co/datasets/336labs/TurboRUA-Data
- Colección TurboRUA en Hugging Face: https://huggingface.co/collections/336labs/turborua
- Repositorio GitHub TurboRUA: https://github.com/Littleor/TurboRUA
- Página del proyecto: https://littleor.github.io/TurboRUA/
- Paper (PDF): https://github.com/Littleor/TurboRUA/blob/main/assets/turborua-paper.pdf
