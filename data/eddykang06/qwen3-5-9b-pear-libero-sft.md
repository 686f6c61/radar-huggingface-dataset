# eddykang06/qwen3.5-9b-pear-libero-sft

## Resumen

`eddykang06/qwen3.5-9b-pear-libero-sft` es un ajuste fino supervisado (SFT) del modelo multimodal Qwen3.5-9B, desarrollado por Eddy Kang (y colaboradores en el proyecto *On-Policy Distillation for Robot-Use Agents*, Harvard University). El modelo está especializado en robótica: actúa como agente "robot-use" en el entorno de simulación LIBERO, ejecutando tareas de manipulación a partir de observaciones de imagen y texto.

El ajuste se realizó sobre 819 episodios exitosos generados por el agente profesor PEAR de 27B (`mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only`), con un presupuesto de razonamiento `xhigh`. La arquitectura subyacente es la de Qwen3.5-9B (transformer multimodal image-text-to-text) con 9.409.813.744 parámetros, y se distribuye en formato `safetensors` en fp32 (37,6 GB). Su relevancia radica en que sirve como punto de partida para la destilación on-policy (OPD) y demuestra que un modelo de 9B puede retener una fracción sustancial del rendimiento de un profesor de 27B en tareas robóticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3.5-9B |
| Parametros totales | 9.409.813.744 (9,4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (presupuesto de prompt de 4.096 tokens y respuesta de 256k tokens en evaluación) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32, 37,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-9B` (revisión `c202236`) y conserva su arquitectura transformer multimodal, con capacidad de procesar entradas de imagen y texto. El ajuste SFT se realizó sobre 819 episodios exitosos del profesor PEAR de 27B, extraídos del dataset `eddykang06/qwen3.8-27b-pear-libero-rollouts`, con hasta 25 episodios por tarea y cubriendo 37 de las 40 tareas de LIBERO que el profesor resolvió al menos una vez.

La receta de entrenamiento aplica pérdida sobre cada token generado por el profesor (tanto razonamiento como acciones), en el mismo contexto multi-ronda que en inferencia, con AdamW, learning rate 1e-5, schedule coseno con 5% de warmup, batch de 32 y 3 épocas. El formato de prompt utiliza la plantilla de chat del profesor, que fija el esfuerzo de razonamiento en el system prompt (`reasoning_effort=xhigh`). La evaluación emplea una plantilla de chat con etiquetas think para el razonamiento.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen y texto).
- Actuación como agente robótico en el entorno LIBERO: genera acciones a partir de observaciones visuales y del estado de la tarea.
- Razonamiento multi-paso con esfuerzo configurable (`reasoning_effort=xhigh` en entrenamiento y evaluación).
- Soporte de conversación multi-ronda en el bucle de agente de PEAR.
- Capacidad de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo de razonamiento con etiquetas think (heredado del modelo base y del profesor).

## Casos de uso

- Evaluación de agentes robóticos en simulación: el modelo se integra en el bucle de agente de PEAR para ejecutar tareas de manipulación en LIBERO, con una tasa de éxito global del 53,50% en 400 episodios, lo que lo hace adecuado para validar políticas robóticas antes de transferirlas a hardware real.
- Destilación on-policy como punto de partida: este SFT es la inicialización del modelo `qwen3.5-9b-pear-libero-opd`, por lo que sirve como base para experimentos de destilación con corrección on-policy que elevan la tasa de éxito hasta el 58,75% (o 61,50% con tope de razonamiento).
- Investigación en destilación de profesores grandes a estudiantes pequeños: permite estudiar la transferencia de capacidades de un profesor de 27B a un estudiante de 9B en tareas de razonamiento visual y control robótico.
- Benchmarking de robustez en robótica: la evaluación en LIBERO-Pro (cuatro perturbaciones, 480 episodios) permite medir la degradación del modelo ante variaciones del entorno (44,79% de éxito).
- Generación de datos de entrenamiento para políticas robóticas: el modelo puede generar rollouts etiquetados en LIBERO que alimenten datasets posteriores de SFT o RL.
- Análisis de coste/rendimiento en despliegue robótico: con un tiempo medio de 10,9 minutos por episodio en una máquina H200, el modelo permite comparar el compromiso entre tamaño (9B frente a 27B) y tasa de éxito para decidir la arquitectura de un agente en producción.

## Benchmarks y rendimiento

Tasa de éxito (%) en LIBERO por suite y global, en LIBERO-Pro global, y tiempo medio por episodio (medido sobre 80 episodios de LIBERO en una máquina H200).

| Modelo | Spatial | Object | Goal | LIBERO-10 | LIBERO | LIBERO-Pro | Tiempo (min) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Teacher 27B, xhigh effort | 86 | 96 | 59 | 51 | 73,00 | 61,67 | 10,6 |
| **9B SFT** (este modelo) | **72** | **76** | **41** | **25** | **53,50** | **44,79** | **10,9** |
| 9B compressed SFT | 70 | 82 | 44 | 33 | 57,25 | – | 12,2 |
| 9B SFT + OPD | 79 | 87 | 46 | 23 | 58,75 | 48,54 | 12,6 |
| 9B SFT + OPD, thinking cap | 81 | 89 | 50 | 26 | 61,50 | – | 9,9 |

Protocolo de evaluación: 400 episodios de LIBERO (cada quinto estado inicial de las 40 tareas) y 480 episodios de LIBERO-Pro (cuatro perturbaciones), una rollout por episodio con temperatura 1,0 y top-p 0,95, esfuerzo de razonamiento `xhigh`, presupuesto de prompt de 4.096 tokens y de respuesta de 256k tokens; el éxito lo determina el simulador.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en fp32 ocupan 37,6 GB, por lo que se requiere al menos ~40 GB de VRAM para cargar el modelo sin cuantizar. Con cuantización a fp16/bf16 (no publicada en el repo, pero factible a partir de los pesos) se reduciría a ~19 GB; con cuantizaciones de 8 bits o 4 bits, a ~10 GB o ~5 GB respectivamente (estimaciones, no verificadas en la información disponible).
- GPU recomendadas: la evaluación oficial se realizó en una máquina H200; para fp32 se recomienda H100/H200/A100 de 80 GB. En consumer GPU, una RTX 4090 (24 GB) solo sería viable con cuantización a 8 bits o inferior.
- Cabe en consumer GPU: sí, únicamente con cuantización (RTX 4090, RTX 3090 o similares de 24 GB con 8 bits; GPUs de 16 GB con 4 bits).
- Opciones de despliegue: el modelo se ejecuta a través del bucle de agente de PEAR (`github.com/mit-han-lab/pear`) y del repositorio de evaluación (`github.com/ericjkge/robot-distillation`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: tiempo medio de 10,9 minutos por episodio en LIBERO sobre una máquina H200 (80 episodios), con esfuerzo de razonamiento `xhigh` y presupuesto de respuesta de 256k tokens. No se proporcionan cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LIBERO (%) | LIBERO-Pro (%) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Teacher 27B (PEAR-LIBERO) | 27B | no disponible | 73,00 | 61,67 | no disponible | Hugging Face (`mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only`) |
| **9B SFT** (este modelo) | 9,4B | no disponible | 53,50 | 44,79 | Apache 2.0 | Hugging Face |
| 9B compressed SFT | 9,4B | no disponible | 57,25 | – | no disponible | Hugging Face (colección robot-distillation) |
| 9B SFT + OPD | 9,4B | no disponible | 58,75 | 48,54 | no disponible | Hugging Face |
| 9B SFT + OPD, thinking cap | 9,4B | no disponible | 61,50 | – | no disponible | Hugging Face |

La comparativa se limita a las variantes del mismo proyecto; no se dispone de datos de otros modelos robóticos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en el entorno LIBERO y su bucle de agente PEAR; fuera de ese dominio su comportamiento no está caracterizado.
- Tasa de éxito notablemente inferior a la del profesor de 27B (53,50% frente a 73,00% en LIBERO; 44,79% frente a 61,67% en LIBERO-Pro), especialmente en LIBERO-10 (25% frente a 51%).
- Riesgo de alucinación en el razonamiento generado: no se documentan mecanismos de verificación de las cadenas de razonamiento.
- La evaluación se realizó con una única rollout por episodio y temperatura 1,0, lo que introduce variabilidad estocástica en las métricas.
- Los pesos se publican en fp32 (37,6 GB), lo que dificulta el despliegue en hardware de consumo sin cuantización adicional no oficial.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B y el profesor PEAR pueden tener condiciones adicionales no detalladas en la información disponible.
- El formato de prompt debe respetar la plantilla de chat del profesor con `reasoning_effort=xhigh`; usarlo con otra configuración puede degradar el rendimiento.
- No se documentan idiomas soportados ni sesgos conocidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eddykang06/qwen3.5-9b-pear-libero-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Profesor PEAR: https://huggingface.co/mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only
- Variante OPD: https://huggingface.co/eddykang06/qwen3.5-9b-pear-libero-opd
- Dataset de rollouts: https://huggingface.co/datasets/eddykang06/qwen3.8-27b-pear-libero-rollouts
- Colección del proyecto: https://huggingface.co/collections/eddykang06/robot-distillation-6b072adc11798b1c0c17c36c
- Paper: https://eddykang.com/images/robot-distillation.pdf
- Página del proyecto: https://eddykang.com/robot-distillation/
- Código: https://github.com/ericjkge/robot-distillation
- Repositorio PEAR: https://github.com/mit-han-lab/pear
- Dataset de precisión: https://huggingface.co/datasets/eddykang06/robot-distillation-accuracy
- Dataset de velocidad: https://huggingface.co/datasets/eddykang06/robot-distillation-speed
