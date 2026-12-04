# DCTR/FlashRobo-27B-NVFP4

## Resumen

FlashRobo-27B-NVFP4 es la versión cuantizada del modelo robótico FlashRobo-27B, desarrollado por DCTR a partir de un post-entrenamiento sobre Qwen3.8-27B-PEAR. El modelo resuelve el problema de desplegar un VLM (modelo de visión-lenguaje) de 27.000 millones de parámetros como política robótica en tiempo real: mediante una receta mixta NVFP4/FP8 generada con NVIDIA Model Optimizer, reduce el coste de inferencia hasta alcanzar más de 1.000 tokens por segundo en hardware Hopper sin degradar de forma crítica la precisión.

La arquitectura es un transformer híbrido con atención lineal y atención completa (clase `Qwen3_5ForConditionalGeneration`), con una longitud de contexto de hasta 262.144 tokens, pensada para episodios robóticos que acumulan decenas de miles de tokens de historial. El checkpoint está calibrado específicamente sobre trayectorias largas de tareas de robot (LIBERO, LIBERO-Pro, RoboDojo y RoboLab), no sobre conversaciones genéricas, lo que lo diferencia de la cuantización equivalente publicada por NVIDIA para el modelo base.

Es relevante ahora porque demuestra que la cuantización FP4 a nivel de producción es viable para políticas encarnadas (embodied reasoning): mantiene un 95,1% de acuerdo top-1 con el modelo BF16 y permite servir el modelo junto con un drafter especulativo (DFlash2) en una sola H100. Es un checkpoint de investigación, no un producto final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (atención lineal + atención completa), clase `Qwen3_5ForConditionalGeneration` |
| Parametros totales | 27B (18.164.649.200 según safetensors del checkpoint cuantizado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | NVFP4 (bloque de 16, escalas FP8) en capas MLP y `lm_head`; FP8 en atención y atención lineal; 401 capas cuantizadas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (producido con nvidia-modelopt v0.48, receta `nvfp4_w4a4_mlp_fp8_attn_local_hessian`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B-PEAR, un transformer híbrido que combina capas de atención lineal con capas de atención completa, lo que permite manejar contextos de 262K tokens con un coste de memoria y cómputo menor que un transformer de atención completa pura. Sobre esa base, DCTR aplicó un post-entrenamiento orientado a robótica (PEAR) para convertirlo en una política de robot que razona en tiempo real a partir de entradas de imagen y texto.

La cuantización se realizó con NVIDIA Model Optimizer v0.48 usando la misma receta mixta que nvidia/Qwen3.8-27B-NVFP4, pero con un conjunto de calibración propio: 640 muestras y 5,3 millones de tokens extraídos de trayectorias del propio FlashRobo-27B en los cuatro benchmarks PEAR. El conjunto incluye 128 trayectorias completas de hasta 64K tokens cada una y 512 ventanas de 2K tokens, de modo que la calibración cubre contextos largos típicos de episodios robóticos. Las capas NVFP4 se calibraron capa a capa con el algoritmo Local-Hessian. El resultado es un checkpoint de despliegue pensado para usarse junto con el drafter especulativo DFlash2 (decodificación especulativa con 8 tokens de borrador).

## Capacidades

- Generación de texto y razonamiento encarnado (embodied reasoning) orientado a la toma de decisiones en tareas de manipulación robótica.
- Procesamiento conjunto de imagen y texto (pipeline image-text-to-text): interpreta observaciones visuales del robot y las combina con instrucciones en lenguaje natural.
- Razonamiento multi-paso con cadena de pensamiento (etiquetas think), usado para planificar acciones a lo largo de un episodio.
- Contexto largo de hasta 262.144 tokens, adecuado para episodios robóticos que acumulan decenas de miles de tokens de historial.
- Decodificación especulativa compatible con el drafter DFlash2, que acelera la generación en producción.
- Integración con motores de inferencia SGLang y vLLM.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Control de robots manipuladores en laboratorio: el modelo recibe la observación visual y la instrucción de la tarea y genera la secuencia de acciones; su contexto de 262K tokens permite mantener el historial completo de un episodio largo sin truncar.
- Evaluación de políticas robóticas a gran escala: con 3.284 tokens/s en 4 GPUs y 16 peticiones concurrentes, se pueden ejecutar protocolos de evaluación de cientos de episodios (por ejemplo, los 168 episodios de LIBERO) en tiempos reducidos.
- Investigación en razonamiento encarnado: sirve como checkpoint de referencia para comparar el efecto de la cuantización FP4 frente al modelo BF16 en tareas de planificación visual.
- Despliegue en una sola GPU H100: al caber el modelo y el drafter DFlash2 en una H100 con TP1, es adecuado para prototipos de robot con hardware de un solo nodo.
- Generación de trayectorias sintéticas para calibración o aumento de datos: el modelo puede producir episodios completos que luego se usan como datos de entrenamiento o calibración de otras cuantizaciones.
- Servicio de inferencia de bajo coste para investigación: al reducir el peso a 21,1 GB en el repositorio, simplifica el almacenamiento y la distribución del checkpoint frente al BF16.
- Integración en pipelines SGLang/vLLM existentes: al usar la misma receta de capas cuantizadas que nvidia/Qwen3.8-27B-NVFP4, se puede reutilizar la infraestructura de despliegue ya validada para ese modelo.

## Benchmarks y rendimiento

Los resultados de tareas del modelo BF16 están en la model card de FlashRobo-27B; esta ficha recoge solo las métricas publicadas para el checkpoint NVFP4.

Distancia respecto a BF16 (divergencia KL por token y acuerdo top-1 sobre 100 muestras retenidas):

| Longitud de contexto | 0-16K | 16-32K | 32-64K | 64-96K | Acuerdo top-1 |
|---|---|---|---|---|---|
| FlashRobo-27B-NVFP4 | 0,026 | 0,031 | 0,032 | 0,031 | 95,1% |

Velocidad en H100 con el drafter DFlash2:

| Escenario | Throughput |
|---|---|
| Petición única en 4 GPUs (TP4) | 576-606 tok/s |
| Un servidor por GPU, 16 peticiones concurrentes, 4 GPUs en total | 3.284 tok/s |

Éxito en tareas (mismos episodios que BF16, protocolo PEAR de 25 rondas y 32K tokens por turno):

| Benchmark | Episodios | NVFP4 | BF16 | Diferencia |
|---|---|---|---|---|
| LIBERO | 168 | 68,2% | 74,1% | -6,0 (significativa) |
| LIBERO-Pro | 160 | 60,6% | 55,3% | sin caída |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 21,1 GB, por lo que la inferencia requiere aproximadamente 22-24 GB de VRAM para los pesos, más memoria para el contexto KV y el drafter DFlash2.
- GPU recomendadas: NVIDIA H100 (Hopper), el único hardware probado según la model card. La receta NVFP4 requiere soporte de FP4 nativo, disponible en arquitecturas Hopper y posteriores.
- GPU de consumo: no hay evidencia de soporte en GPUs consumer; la cuantización NVFP4 con escalas FP8 está pensada para hardware de centro de datos.
- Opciones de despliegue: SGLang (comando de ejemplo incluido en la model card, con `--attention-backend fa3`, `--mamba-ssm-dtype float32` y decodificación especulativa DFLASH) y vLLM.
- Latencia y throughput: 576-606 tok/s en petición única con TP4; 3.284 tok/s agregados con 16 peticiones concurrentes en 4 GPUs.
- Una sola H100 puede alojar el modelo y el drafter DFlash2 con TP1.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FlashRobo-27B-NVFP4 (este) | 27B | 262.144 | NVFP4/FP8 mixta, calibrada en trayectorias robóticas | Apache 2.0 | Hugging Face, 25 descargas |
| FlashRobo-27B (BF16) | 27B | 262.144 | BF16 | Apache 2.0 | Hugging Face, referencia de precisión |
| nvidia/Qwen3.8-27B-NVFP4 | 27B | no disponible | NVFP4/FP8, misma receta de capas | no disponible | Hugging Face |
| Qwen3.8-27B-PEAR (mit-han-lab) | 27B | no disponible | BF16 | no disponible | Hugging Face |

La diferencia clave frente a nvidia/Qwen3.8-27B-NVFP4 es el conjunto de calibración: FlashRobo usa trayectorias robóticas largas en lugar de muestras genéricas, lo que debería favorecer la fidelidad en contextos de decenas de miles de tokens. Frente a FlashRobo-27B en BF16, este checkpoint sacrifica aproximadamente 6 puntos en LIBERO a cambio de un throughput superior a 1.000 tok/s.

## Limitaciones y advertencias

- La cuantización NVFP4 reduce la precisión en LIBERO en unos 6 puntos (68,2% frente a 74,1%) y alarga la cadena de pensamiento en esa tarea aproximadamente un 10%.
- Para evaluación científica se recomienda usar el modelo BF16; este checkpoint es un formato de despliegue.
- Es un checkpoint de investigación, no un producto listo para producción.
- Las limitaciones del modelo base (Qwen3.8-27B-PEAR post-entrenado) se aplican íntegramente.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información proporcionada; en tareas robóticas, una alucinación se traduce en una acción incorrecta.
- Idiomas soportados: no disponible.
- Licencia Apache 2.0, que permite uso comercial, pero sin garantías del autor.
- El hardware probado es únicamente H100; no hay datos de rendimiento en otras GPUs.
- La calibración se hizo sobre cuatro benchmarks concretos (LIBERO, LIBERO-Pro, RoboDojo, RoboLab); el comportamiento fuera de esa distribución no está medido.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/DCTR/FlashRobo-27B-NVFP4
- Modelo base: https://huggingface.co/DCTR/FlashRobo-27B
- Drafter DFlash2: https://huggingface.co/DCTR/FlashRobo-27B-DFlash2
- Modelo Qwen3.8-27B-PEAR: https://huggingface.co/mit-han-lab/Qwen3.8-27B-PEAR
- Cuantización de referencia de NVIDIA: https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4
- Página del proyecto: https://xiyuanyang45.github.io/FlashRobo/
- Código: https://github.com/xiyuanyang45/FlashRobo
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- Algoritmo Local-Hessian: https://nvidia.github.io/Model-Optimizer/announcements/local-hessian.html
- SGLang: https://github.com/sgl-project/sglang
