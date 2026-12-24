# eddykang06/qwen3.5-9b-pear-libero-sft-compressed

## Resumen

Qwen3.5-9B PEAR LIBERO SFT Compressed es un ajuste fino supervisado (SFT) del modelo multimodal Qwen/Qwen3.5-9B, publicado por el usuario eddykang06 (proyecto conjunto de Eric Ge, Eddy Kang, Sophie Zeng y Jennie Pan, Harvard University, COMPSCI 2420). El modelo está especializado en robótica manipulativa: actúa como agente robot-use en el benchmark LIBERO, tomando observaciones visuales en lenguaje natural y emitiendo razonamiento y acciones.

La principal contribución es la compresión del razonamiento: se destiló a partir de 808 episodios exitosos del agente profesor PEAR (Qwen3.8-27B-PEAR-LIBERO_only) con esfuerzo de razonamiento `xhigh`, seleccionando entre dos respuestas muestreadas simultáneamente la primera que termina con una acción utilizable. El resultado es un modelo de 9.4B parámetros (9.409.813.744 pesos en fp32) que alcanza un 57,25 % de éxito en LIBERO frente al 53,50 % del SFT estándar, reduciendo el tiempo medio por episodio a 10,9-12,2 minutos según configuración.

Es relevante porque demuestra que la destilación en política (on-policy distillation) con currículo de razonamiento corto permite que un modelo de 9B se acerque al profesor de 27B (73,00 % de éxito) en robótica simulada, con una licencia permisiva Apache 2.0 y pesos safetensors compatibles con Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en Qwen3.5-9B |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (presupuesto de evaluación: 4.096 tokens de prompt y 256k tokens de respuesta) |
| Tipos de cuantizacion | pesos publicados en fp32; cuantizaciones adicionales no disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 37,6 GB, fp32) + config y tokenizer |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B (revisión `c202236`) y hereda su arquitectura multimodal de entrada imagen-texto a texto. Los pesos se publican en precisión completa fp32 (37,6 GB) con config y tokenizer incluidos, lo que exige cuantizar o cargar con precisión reducida para desplegarlo en hardware de consumo. El prompt utiliza la plantilla de chat del profesor (incluida en el repositorio), que configura el esfuerzo de razonamiento en el system prompt; en entrenamiento y evaluación se emplea `reasoning_effort=xhigh`.

El entrenamiento es un ajuste fino supervisado sobre el dataset `eddykang06/qwen3.8-27b-pear-libero-rollouts-compressed`: 808 episodios exitosos del profesor PEAR 27B, hasta 25 por tarea, generados con esfuerzo `xhigh`. En cada ronda el profesor muestrea dos respuestas simultáneamente y conserva la primera que finaliza con una acción usable, favoreciendo razonamientos más cortos. La pérdida se aplica sobre todos los tokens generados por el profesor (razonamiento y acciones), en el mismo contexto multi-ronda que en inferencia. El optimizador es AdamW con lr 1e-5, schedule coseno con 5 % de warmup, batch 32 y 3 épocas. La receta es idéntica a la de `eddykang06/qwen3.5-9b-pear-libero-sft`; solo cambian los datos.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen y texto, salida de texto), orientado a decisiones de acción en robótica manipulativa.
- Razonamiento en modo `xhigh` configurable mediante system prompt con la plantilla del profesor.
- Actuación en bucle de agente sobre el entorno LIBERO a través del agent loop de PEAR.
- Decodificación de acciones robot-use a partir de observaciones visuales del simulador.
- Capacidades multilingües: no disponibles en la información.
- Tool calling / function calling: no disponible explícitamente.
- Modo thinking: sí, mediante etiquetas think dentro de la plantilla de chat del profesor.

## Casos de uso

- Investigación en robótica manipulativa simulada: evaluar agentes robot-use en LIBERO (400 episodios, cada quinto estado inicial de las 40 tareas) y LIBERO-Pro (480 episodios sobre cuatro perturbaciones) usando el protocolo de PEAR.
- Destilación y estudio de compresión de razonamiento: comparar un estudiante 9B entrenado con currículo de respuesta corta frente al profesor 27B, reproducible con la receta del proyecto.
- Benchmarking de eficiencia de agentes: medir éxito frente a tiempo por episodio con `libero_speed80.json` (80 episodios en una máquina H200), donde este modelo logra 57,25 % con 12,2 min de media.
- Generación de datos sintéticos de política: usar el modelo como profesor barato para producir trayectorias LIBERO adicionales que alimenten entrenamientos de modelos más pequeños.
- Desarrollo de pipelines de evaluación de agentes robóticos: integrar los per-episode records de `eddykang06/robot-distillation-accuracy` y `eddykang06/robot-distillation-speed` en tests de regresión.
- Prototipado de control visual en simulador: experimentar con policy generation a partir de imágenes de cámara y estado del brazo dentro del bucle de PEAR.

## Benchmarks y rendimiento

Tasa de éxito (%) en LIBERO por suite y global, LIBERO-Pro global y tiempo medio por episodio, según la model card. Evaluación con un rollout por episodio, temperatura 1.0, top-p 0.95, esfuerzo `xhigh`, presupuesto de prompt 4.096 tokens y respuesta 256k tokens; éxito medido por el simulador.

| Modelo | Spatial | Object | Goal | LIBERO-10 | LIBERO | LIBERO-Pro | Tiempo (min) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Profesor 27B, xhigh | 86 | 96 | 59 | 51 | 73,00 | 61,67 | 10,6 |
| 9B SFT | 72 | 76 | 41 | 25 | 53,50 | 44,79 | 10,9 |
| **9B compressed SFT (este modelo)** | **70** | **82** | **44** | **33** | **57,25** | – | **12,2** |
| 9B SFT + OPD | 79 | 87 | 46 | 23 | 58,75 | 48,54 | 12,6 |
| 9B SFT + OPD, thinking cap | 81 | 89 | 50 | 26 | 61,50 | – | 9,9 |

Protocolo LIBERO: 400 episodios, cada quinto estado inicial de las 40 tareas (`libero_every5.json`). LIBERO-Pro: 480 episodios sobre cuatro perturbaciones (`libero_pro_every20.json`). Tiempo: media sobre 80 episodios LIBERO en una máquina H200 (`libero_speed80.json`).

## Requisitos de hardware

- Pesos en fp32: 37,6 GB solo en el fichero `model.safetensors`, más overhead de activaciones y KV cache; requiere GPU de 48-80 GB (A100 80GB, H100 80GB, L40S 48GB) o carga con cuantización si se dispone de menor memoria.
- Precisa cuantización (no publicada en el repo; cuantificaciones adicionales no disponibles) para caber en GPUs de consumo como RTX 4090 (24 GB); en fp16/bfloat16 serían ~18,8 GB de pesos, todavía ajustado para 24 GB con los buffers de inferencia.
- Configuración recomendada de evaluación según la model card: una máquina H200 con el bucle de PEAR, tiempo medio por episodio de 12,2 minutos en el conjunto de velocidad de 80 episodios.
- Opciones de despliegue: Transformers (library_name indicado) y el agent loop de PEAR; vLLM, llama.cpp, Ollama o TGI no se citan explícitamente para este checkpoint.
- Throughput: no disponible más allá del tiempo medio por episodio (12,2 min en LIBERO sobre H200).

## Comparativa con modelos similares

| Modelo | Parámetros | LIBERO (%) | LIBERO-Pro (%) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Profesor 27B PEAR LIBERO (mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only) | 27B | 73,00 | 61,67 | No disponible | Hugging Face |
| 9B SFT (eddykang06/qwen3.5-9b-pear-libero-sft) | 9,4B | 53,50 | 44,79 | Apache 2.0 | Hugging Face |
| 9B compressed SFT (este modelo) | 9,4B | 57,25 | No disponible | Apache 2.0 | Hugging Face |
| 9B SFT + OPD, thinking cap | 9,4B | 61,50 | No disponible | No disponible | Colección robot-distillation |

Este modelo supera al SFT base en 3,75 puntos en LIBERO (57,25 frente a 53,50) y en LIBERO-10 (33 frente a 25), con un coste de tiempo ligeramente mayor (12,2 frente a 10,9 min). La variante 9B SFT + OPD, thinking cap es superior en éxito (61,50 %) y tiempo (9,9 min), pero no es el mismo modelo.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información; el entrenamiento se limita a 808 episodios de 40 tareas LIBERO, lo que restringe la generalización fuera de ese dominio.
- Riesgo de alucinación: aplicable a las etiquetas think y a los tokens de acción; el protocolo de evaluación mide éxito del simulador, no fidelidad del razonamiento.
- Idiomas: no se especifican los idiomas soportados por el ajuste; el prompt en inglés es la referencia de uso.
- Licencia Apache 2.0: permisiva para uso comercial, pero el modelo base Qwen3.5-9B y el dataset de destilación pueden tener condiciones adicionales no verificadas aquí.
- Caveat para producción: la inferencia requiere `reasoning_effort=xhigh` y la plantilla de chat del profesor para reproducir los resultados; otros ajustes pueden degradar la tasa de éxito.
- Pesos fp32 de 37,6 GB: obstáculo práctico de despliegue; la model card no proporciona cuantizaciones validadas ni resultados de throughput más allá del tiempo por episodio en LIBERO.
- LIBERO-Pro no está evaluado para este checkpoint (dato ausente en la tabla).
- Evaluación subrogada: los números provienen del simulador con un único rollout por episodio, sin estimaciones de varianza.

## Enlaces

- Hugging Face: https://huggingface.co/eddykang06/qwen3.5-9b-pear-libero-sft-compressed
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Profesor PEAR LIBERO: https://huggingface.co/mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only
- Dataset de rollouts (compressed): https://huggingface.co/datasets/eddykang06/qwen3.8-27b-pear-libero-rollouts-compressed
- Modelo SFT base: https://huggingface.co/eddykang06/qwen3.5-9b-pear-libero-sft
- Paper: https://eddykang.com/images/robot-distillation.pdf
- Project page: https://eddykang.com/robot-distillation/
- Código: https://github.com/ericjkge/robot-distillation
- Colección de modelos y datos: https://huggingface.co/collections/eddykang06/robot-distillation-6b072adc11798b1c0c17c36c
- Repositorio PEAR: https://github.com/mit-han-lab/pear
- Dataset de precisión: https://huggingface.co/datasets/eddykang06/robot-distillation-accuracy
- Dataset de velocidad: https://huggingface.co/datasets/eddykang06/robot-distillation-speed
- Configuraciones de episodios: https://github.com/ericjkge/robot-distillation/blob/main/configs/episodes/libero_every5.json, https://github.com/ericjkge/robot-distillation/blob/main/configs/episodes/libero_pro_every20.json, https://github.com/ericjkge/robot-distillation/blob/main/configs/episodes/libero_speed80.json
