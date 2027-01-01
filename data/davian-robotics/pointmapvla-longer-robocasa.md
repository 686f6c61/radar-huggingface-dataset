# DAVIAN-Robotics/PointmapVLA-Longer-RoboCasa

## Resumen
PointmapVLA-Longer-RoboCasa es un modelo de visión-lenguaje-acción (VLA) para robótica desarrollado por DAVIAN-Robotics, aceptado en ICLR 2027 (arXiv:2612.43639). Construye sobre el backbone vision-lenguaje Qwen3.5-4B y añade un codificador de pointmaps (torre de visión alimentada con pointmaps XYZ métricos en el marco de la base del robot) y un experto de acciones DiT con flow-matching por capas de 32 capas.

El modelo tiene 5.440 millones de parámetros en bf16 y predice bloques de 16 acciones RoboCasa (15-D) a partir de tres vistas de cámara (izquierda, derecha y muñeca), una instrucción en lenguaje natural y un estado de 18-D ancla que pasa al experto de acciones como un ancla de efector final de 11-D.

La variante "Longer" se diferencia de PointmapVLA-RoboCasa únicamente en la inicialización: usa un preentrenamiento de Stage 2 más largo (150.000 pasos en lugar de 50.000) sobre 76,3 M de fotogramas de robot y 10,7 M de muestras de VQA espacial 3D, seguido de un ajuste fino en 24 tareas de cocina RoboCasa. Su interés radica en que explora cómo el preentrenamiento prolongado con representaciones geométricas explícitas mejora el rendimiento de políticas robóticas en tareas de manipulación.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | VLM (Qwen3.5-4B) + codificador de pointmaps + experto DiT de flow-matching (32 capas, 4 pasos Euler) |
| Parametros totales | 5,44 B |
| Parametros activos | No es MoE (no hay parametros activos diferenciados) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16) |
| Idiomas soportados | no disponible (instrucciones en inglés, sin listado oficial) |
| Licencia | MIT |
| Formato de pesos | safetensors (3 shards, ~11 GB, bf16) |

## Arquitectura y entrenamiento
PointmapVLA combina un backbone vision-lenguaje Qwen3.5-4B con dos módulos adicionales. Por un lado, un codificador de pointmaps: una copia de la torre de visión que procesa pointmaps XYZ métricos en el marco de la base del robot, cuyas características se suman a nivel de parche a los tokens RGB. Por otro lado, un experto de acciones DiT de 32 capas con flow-matching por capas que genera las acciones en 4 pasos de Euler en inferencia. Las claves del state-dict se organizan en `qwen_vl_interface.model.*`, `pointmap_encoder.*`, `action_model.*` y `project_layers.*`.

El entrenamiento del checkpoint "Longer" arranca del modelo `DAVIAN-Robotics/PointmapVLA-Longer-Pretrained`, preentrenado en dos etapas (Stage 1 con 50.000 pasos y Stage 2 con 150.000 pasos) sobre 76,3 millones de fotogramas de robot y 10,7 millones de muestras de VQA espacial 3D. Después se ajusta durante 20.000 pasos de optimizador con batch global 128 (4 GPU × 32), AdamW, schedule coseno con 1.000 pasos de warm-up, learning rates de 1e-5 para backbone y codificador de pointmaps y 1e-4 para el experto de acciones, con DeepSpeed ZeRO-2 y bf16. El dataset de ajuste es `robocasa-MG_300-r6` + `robocasa-MG_300-pointmap` (7.200 episodios, 2,08 M de fotogramas, 3 cámaras). Al cargar desde el checkpoint preentrenado se remapean las cuatro tensores del cabezal de acción dependientes del layout; el resto de pesos se transfiere sin cambios. No se menciona RLHF ni DPO.

## Capacidades
- Predicción de bloques de 16 acciones RoboCasa de 15 dimensiones (posición EE 3, rotación EE r6 6, gripper 1, movimiento de base 4, modo de control 1).
- Percepción multimodal con tres vistas de cámara (izquierda, derecha y muñeca) más pointmaps XYZ métricos en el marco de la base del robot.
- Comprensión de instrucciones en lenguaje natural junto con estado de 18-D (posición de base 3, cuaternión de base 4, posición EE 3, rotación EE r6 6, gripper 2).
- Integración de un ancla de efector final de 11-D como entrada al experto de acciones.
- Modo de razonamiento desactivado explícitamente (`enable_thinking: false`, equivalente a un bloque think vacío) mediante el prompt con prefijo `Task: ... Mode: <end_effector> Pointmap_origin: <robot>`.
- Capacidades multilingües: no disponibles declaradas en la ficha; las instrucciones de ejemplo están en inglés.
- No soporta tool calling, function calling ni razonamiento agente multi-paso como características documentadas.

## Casos de uso
- Banco de simulación RoboCasa kitchen-24: ejecutar la política del modelo en el entorno RoboCasa Panda-Omron con la distribución MG-300 para reproducir el resultado de 79,4 ± 0,7 % de éxito que reporta el artículo.
- Investigación en preentrenamiento prolongado: usar este checkpoint como referencia para estudiar el impacto de 150.000 pasos de Stage 2 frente a los 50.000 de PointmapVLA-RoboCasa partiendo del mismo recetario de ajuste fino.
- Evaluación reproducible de VLA: ejecutar el script `scripts/eval/run_eval_robocasa.sh` con la config de evaluación (24 tareas × 50 episodios, 720 pasos máximos, semilla de entorno 42) y comparar variantes de VLA en igualdad de condiciones.
- Prototipado de políticas con pointmaps: emplear el modelo como política de referencia cuando el pipeline dispone de profundidad métrica, intrínsecos y extrínsecos cámara-mundo, y tres vistas sincronizadas.
- Base para ajuste fino en tareas nuevas: partir de `PointmapVLA-Longer-Pretrained` (no de este checkpoint) cuando el robot o el layout difieran del aquí soportado, reutilizando la receta y el servidor de política.
- Servidor de política simulado: desplegar `deployment/model_server/server_policy.py` para alimentar un bucle de control externo que consuma acciones normalizadas 16×15 y las desnormalice con `dataset_statistics.json`.
- Análisis de factores de éxito de preentrenamiento: usar el modelo para ablaciones sobre cuánto del rendimiento proviene del preentrenamiento extendido y cuánto del ajuste fino específico de RoboCasa.

## Benchmarks y rendimiento
| Benchmark | Success rate (%) |
|---|---|
| RoboCasa kitchen-24 | 79,4 ± 0,7 |

Setting de evaluación: 24 tareas × 50 episodios, máximo 720 pasos, chunk de acción 16 ejecutado completo, 4 pasos Euler, semilla de entorno 42 (episodio i usa `42*100000 + i`), semilla de ruido de política 0. No se han publicado en la información disponible resultados de benchmarks comparativos frente a otros VLA.

## Requisitos de hardware
- VRAM estimada: el repo ocupa ~11 GB en bf16 (3 shards safetensors); en inferencia bf16 se espera un pico en el entorno de 12-16 GB de VRAM, dependiendo del tamaño de las imágenes y pointmaps en memoria. No se publica cifra oficial de VRAM de inferencia.
- GPU recomendadas: el recetario de ajuste fino usa 4 GPU × batch 32 (receta `_80gb.yaml` idéntica con gradient accumulation), lo que sugiere GPUs de 80 GB (A100/H100) para entrenamiento. Para inferencia no se especifica modelo concreto.
- GPU consumer: con 12-16 GB estimados de VRAM debería caber en RTX 4080/4090 o RTX 3090 en bf16; no hay cifras oficiales publicadas que lo confirmen.
- Despliegue: servidor de política incluido en el repositorio (`server_policy.py` con `--ckpt` y `--use_bf16`); inferencia vía la API `PointmapVLA.from_pretrained(...)` con `STARVLA_FORCE_SDPA=1` para forzar el kernel SDPA usado por el servidor. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PointmapVLA-Longer-RoboCasa | 5,44 B (bf16) | no disponible | 79,4 % éxito RoboCasa kitchen-24 | MIT | Hugging Face + repo GitHub |
| PointmapVLA-RoboCasa | 5,44 B | no disponible | no disponible en la información | MIT | Hugging Face |
| PointmapVLA-Longer-Pretrained | 5,44 B | no disponible | checkpoint preentrenado (sin ajuste RoboCasa) | MIT | Hugging Face |
| Otros VLA (p. ej. OpenVLA, Octo, π0) | no disponible | no disponible | no disponible en la información | no disponible | no disponible |

Solo se comparan las tres variantes del mismo modelo publicadas por el autor, que difieren en inicialización y ajuste fino.

## Limitaciones y advertencias
- Checkpoint de benchmark en simulación: validado exclusivamente en RoboCasa kitchen-24 (Panda-Omron, distribución MG-300) y no validado en robots físicos.
- Layout fijo: acción 15-D y horizonte 16; estado 18-D. No es directamente usable con otros robots ni configuraciones sin ajuste fino adicional desde `PointmapVLA-Longer-Pretrained`.
- Requiere profundidad métrica con intrínsecos conocidos y extrínsecos cámara-mundo; la máscara `pointmap_valid` debe indicar los píxeles sin profundidad.
- Idiomas no declarados: la ficha indica "no disponibles"; las instrucciones de ejemplo están en inglés. Existe riesgo de degradación con instrucciones en castellano.
- Sesgos: no se documentan sesgos específicos; al derivar de Qwen3.5-4B, hereda los sesgos no mitigados del backbone, aunque la política final está especializada en tareas RoboCasa.
- Riesgo de alucinación: no evaluado en la ficha; el contexto de uso es de control de manipulación, donde errores se manifiestan como fallos de tarea, no como texto alucinado.
- Licencia MIT: permisiva para uso comercial y modificación, con atribución. No se indican restricciones adicionales para uso comercial.
- En producción: el servidor incluido realiza desnormalización y conversión de r6 a ángulos de eje; ejecutarlo directamente evita errores manuales de postprocesado. El modo de razonamiento debe permanecer desactivado.

## Enlaces
- Hugging Face: https://huggingface.co/DAVIAN-Robotics/PointmapVLA-Longer-RoboCasa
- Artículo: https://arxiv.org/abs/2612.43639
- Repositorio de código: https://github.com/DAVIAN-Robotics/PointmapVLA
- Checkpoint de referencia RoboCasa: https://huggingface.co/DAVIAN-Robotics/PointmapVLA-RoboCasa
- Checkpoint preentrenado "Longer": https://huggingface.co/DAVIAN-Robotics/PointmapVLA-Longer-Pretrained
- Dataset `robocasa-MG_300-r6`: https://huggingface.co/datasets/DAVIAN-Robotics/robocasa-MG_300-r6
- Dataset `robocasa-MG_300-pointmap`: https://huggingface.co/datasets/DAVIAN-Robotics/robocasa-MG_300-pointmap
