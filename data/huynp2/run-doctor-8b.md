# huynp2/run-doctor-8b

## Resumen

Run Doctor 8B es un modelo de lenguaje especializado en el diagnóstico automático de ejecuciones de entrenamiento de modelos. Lo desarrolla el usuario huynp2 como participación en la White Circle Halo Competition (pista ft-mistral) y constituye el motor de inferencia de rundoc, una herramienta abierta de monitorización de procesos de fine-tuning y post-entrenamiento. El modelo parte de Ministral-3-8B-Instruct y se ha sometido a un SFT con LoRA que posteriormente se ha fusionado en los pesos base en bf16, por lo que se carga exactamente igual que el modelo original.

La tarea que resuelve es concreta: recibe una ventana de log de entrenamiento y devuelve un veredicto en JSON con el fallo actual, la evidencia, la acción recomendada y una predicción del siguiente fallo esperado junto con su probabilidad y horizonte en pasos. Sobre el modelo base, la precisión de etiquetado de fallos pasa de 0,158 a 0,838 en el conjunto D1 y de 0,126 a 0,709 en D2, con una tasa de falsas alarmas que baja del 87,1 % al 7,5 %.

Con 8.918.026.240 parámetros y un repositorio de 17,9 GB en safetensors, es un modelo denso de tamaño medio, adecuado para despliegue en una sola GPU de gama alta y para integrarse en pipelines de observabilidad de entrenamiento. Su licencia Apache 2.0 facilita el uso comercial, aunque el alcance de su entrenamiento está acotado a cinco etiquetas de fallo típicas de SFT supervisado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (hereda la de Ministral-3-8B-Instruct); fine-tuning LoRA fusionado en los pesos base |
| Parametros totales | 8.918.026.240 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el entrenamiento uso max length 4.608 |
| Tipos de cuantizacion | no disponible (el repositorio publica pesos en bf16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning por LoRA sobre Ministral-3-8B-Instruct-2512-BF16. El adaptador se entrena con LoRA de rango 32 y alpha 64 aplicado a todas las proyecciones de atención y MLP, con learning rate 1e-4, scheduler coseno, 15 pasos de warmup, 2 épocas (130 pasos), batch efectivo de 4 × 4 acumulación, longitud máxima de 4.608 tokens, precisión bf16 y semilla 17, ejecutado en una única NVIDIA H200. Posteriormente el LoRA se fusiona en los pesos base, de modo que el artefacto publicado se carga como el modelo original sin necesidad de cargar adaptadores.

El conjunto de datos es huynp2/run-doctor-data, con 1.997 ventanas de logs. Las etiquetas de fallo provienen de los resultados reales de las ejecuciones y el texto explicativo se genera con Muse Spark 1.3. La receta completa está disponible en el fork de Halo, rama run-doctor, fichero `competition/run_doctor/sft_rundoc.yaml`. No se documentan innovaciones arquitectónicas adicionales más allá del propio proceso de post-entrenamiento orientado a una tarea de clasificación y predicción estructurada en JSON.

## Capacidades

- Lectura de ventanas de logs de entrenamiento y emisión de un veredicto estructurado en JSON con los campos status, fault, evidence, diagnosis, action y forecast.
- Clasificación de fallos de entrenamiento entre cinco etiquetas (el fallo "overfitting" aparece explícitamente en los ejemplos; el resto no se detalla en la información disponible).
- Predicción del siguiente fallo esperado, con probabilidad y horizonte en pasos.
- Generación de texto explicativo (diagnosis) y recomendación de acción correctiva (action).
- Salida consumible por máquina, pensada para integrarse en herramientas de monitorización.
- Generación de texto conversacional heredada del modelo base Ministral-3-8B-Instruct.
- Soporte de tool calling, agentes multi-paso, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Monitorización en vivo de un fine-tuning: conectando la salida estándar de un script de entrenamiento a rundoc (`python train.py 2>&1 | rundoc tui --stdin --run my-run`), el modelo recibe ventanas de log y devuelve el estado actual y la acción recomendada, permitiendo detectar overfitting sin revisar manualmente el log.
- Parada temprana automatizada: usando el campo action (por ejemplo, stop_use_best_checkpoint) un orquestador puede detener el run o restaurar el mejor checkpoint cuando el modelo detecta un fallo con evidencia suficiente.
- Predicción preventiva de fallos: el campo forecast con probabilidad y horizonte en pasos permite lanzar alertas antes de que el fallo se materialice, útil en runs largos donde cada hora de GPU es costosa.
- Integración en plataformas de MLOps: al devolver JSON con evidencia indexada, el resultado puede almacenarse en una base de datos de experimentos y correlacionarse con métricas de TensorBoard o W&B.
- Asistencia a investigadores noveles: la diagnosis en texto y la acción sugerida actúan como guía cuando el usuario no domina la interpretación de curvas de pérdida o de gradientes.
- Auditoría post-mortem de runs fallidos: procesar logs archivados en lote para clasificar la causa raíz y construir estadísticas de fallos por tipo de proyecto.
- Filtrado de runs en pipelines de hiperparametrización: descartar configuraciones que el modelo prevé que fallarán antes de consumir el presupuesto completo de cómputo.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre ventanas reservadas de logs públicos reales, sin solapamiento de runs ni de autores con el entrenamiento. Media de 3 semillas muestreadas con temperatura 0,7 y top_p 0,95.

| Metrica | Ministral-3-8B-Instruct (base) | Run Doctor 8B |
|---|---|---|
| D1 label accuracy | 0,158 | 0,838 |
| D1 forecast recall | 0,078 | 0,557 |
| D1 false alarms | 87,1 % | 7,5 % |
| D2 label accuracy | 0,126 | 0,709 |
| D2 forecast recall | 0,070 | 0,554 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 18 GB solo para pesos, más overhead de activaciones y caché KV; con contexto de 4.608 tokens conviene reservar al menos 24 GB.
- GPU recomendadas: H200 o H100 para el máximo throughput; A100 80 GB y L40S son suficientes para bf16.
- GPU de consumo: una RTX 4090 (24 GB) puede alojar los pesos en bf16 con contexto moderado; para contextos largos o mayor concurrencia es preferible cuantizar a 8 o 4 bits, aunque el autor no publica versiones cuantizadas.
- Opciones de despliegue: vLLM o TGI para servir con batching continuo; llama.cpp u Ollama si se generan pesos GGUF a partir de los safetensors; el uso previsto es a través de rundoc, que construye el formato de ventana del entrenamiento.
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento se ejecutó en una única H200, lo que sugiere que la inferencia cabe holgadamente en esa GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Run Doctor 8B | 8,9 B | no disponible (entrenado a 4.608) | Diagnóstico de logs de entrenamiento | Apache 2.0 | Hugging Face, 0 descargas |
| Ministral-3-8B-Instruct | ~8 B | no disponible | Instrucciones generales | no disponible en esta ficha | Hugging Face (modelo base) |
| Muse Spark 1.3 | no disponible | no disponible | Generación de explicaciones y referencia de comparación | no disponible | no disponible |

Frente a su modelo base, Run Doctor 8B mejora la precisión de etiquetado en 0,68 puntos absolutos en D1 y reduce las falsas alarmas en casi 80 puntos porcentuales. Frente a Muse Spark 1.3, el autor reconoce más falsas alarmas (7,5 % frente a 5,4 % en D1). No se dispone de datos para comparar con otros modelos especializados en diagnóstico de entrenamiento.

## Limitaciones y advertencias

- Mayor tasa de falsas alarmas que Muse Spark 1.3 (7,5 % frente a 5,4 % en D1).
- El entrenamiento se centró en logs de SFT supervisado con cinco etiquetas de fallo; métricas de RL y fallos como reward hacking son raros en los datos y el modelo no los cubre bien.
- En un conjunto de 15 ventanas con fallos poco frecuentes, el modelo no supera al base, por lo que su ventaja se limita al dominio representado en el dataset.
- Riesgo de alucinación en la diagnosis textual y en la evidencia indexada: el JSON puede citar líneas o causas plausibles pero incorrectas; conviene validar el esquema y contrastar la evidencia con el log real antes de actuar.
- Sesgos conocidos: no disponibles en la información proporcionada; al derivar del modelo base, puede heredar sesgos de este.
- Idiomas soportados no documentados; los logs de entrenamiento suelen estar en inglés, por lo que el rendimiento en logs con mensajes en castellano no está verificado.
- Contexto efectivo de entrenamiento de 4.608 tokens: ventanas más largas pueden degradar la calidad de la salida.
- Uso comercial permitido por Apache 2.0, pero sin garantías del autor sobre el rendimiento en producción ni sobre la idoneidad para dominios distintos al SFT.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: no hay validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/huynp2/run-doctor-8b
- Dataset de entrenamiento: https://huggingface.co/datasets/huynp2/run-doctor-data
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Repositorio Halo (fork con la receta, rama run-doctor): https://github.com/whitecircle/halo
- Herramienta rundoc: https://github.com/pndh/rundoc
