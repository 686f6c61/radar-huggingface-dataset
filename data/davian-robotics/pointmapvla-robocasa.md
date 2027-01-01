# DAVIAN-Robotics/PointmapVLA-RoboCasa

## Resumen
PointmapVLA-RoboCasa es un modelo vision-language-action (VLA) para control robótico desarrollado por DAVIAN-Robotics, aceptado en ICLR 2027 y presentado en el artículo arXiv:2612.43639. Se trata de un ajuste fino del checkpoint PointmapVLA-Pretrained sobre las 24 tareas de cocina del benchmark RoboCasa, con 7.200 episodios y 2,08 millones de fotogramas procedentes de demostraciones MimicGen-300. Su propósito es predecir bloques de 16 acciones de 15 dimensiones a partir de tres vistas de cámara, una instrucción en lenguaje natural y un estado de 18 dimensiones.

La arquitectura combina un backbone de visión-lenguaje Qwen3.5-4B con un codificador de *pointmap* que procesa mapas de puntos XYZ métricos en el marco de la base del robot, cuyas características se suman por parches a los tokens RGB. La cabeza de acción es un experto DiT de 32 capas con *flow matching* por capas que ejecuta 4 pasos de Euler en inferencia. El modelo tiene 5,44 mil millones de parámetros en bf16 y una ventana de contexto no especificada en la información disponible.

Es relevante ahora porque publica una tasa de éxito de 78,2 % en RoboCasa kitchen-24 con un procedimiento de evaluación reproducible (semillas fijas, 50 episodios por tarea, 720 pasos máximos) y porque la incorporación de *pointmaps* métricos como entrada adicional es una alternativa a los enfoques que dependen solo de RGB y lenguaje en modelos VLA de nueva generación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action con backbone Qwen3.5-4B, codificador de pointmap (copia de la torre de visión alimentada con XYZ métricos) y experto de acción DiT de 32 capas con flow matching por capas |
| Parametros totales | 5,44 B (bf16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | solo bf16 en el checkpoint publicado; no se documentan otras |
| Idiomas soportados | no disponible |
| Licencia | MIT (código y pesos de esta publicación); pesos derivados de Qwen3.5-4B, Apache 2.0; varios datasets de preentrenamiento restringen su uso a investigación no comercial |
| Formato de pesos | safetensors (3 shards, ~11 GB, bf16) con index.json, config.yaml y dataset_statistics.json |

## Arquitectura y entrenamiento
PointmapVLA-RoboCasa parte de un diseño VLA modular. El backbone Qwen3.5-4B procesa las instrucciones y las tres imágenes RGB (izquierda, derecha y muñeca, 224×224). En paralelo, un codificador de *pointmap* —una copia de la torre de visión cargada con mapas de puntos XYZ en metros del marco de la base del robot— genera características que se suman a los tokens RGB a nivel de parche. La predicción de acciones la realiza un experto DiT de 32 capas con *flow matching* por capas, que ejecuta 4 pasos de Euler durante la inferencia para producir bloques de 16 acciones de 15 dimensiones. Un ancla de efector final de 11 dimensiones se obtiene a partir del estado de 18 dimensiones y se inyecta en el experto de acción.

El entrenamiento se inicializó desde PointmapVLA-Pretrained, entrenado en dos fases con 76,3 millones de fotogramas de robots y 10,7 millones de muestras de VQA espacial 3D. El ajuste fino en RoboCasa se ejecutó durante 20.000 pasos de optimizador con lote global 128 (4 GPU × 32), AdamW, bf16, DeepSpeed ZeRO-2 y un calendario coseno con 1.000 pasos de calentamiento, usando 1e-5 para el backbone y el codificador de *pointmap*, y 1e-4 para el experto de acción y las proyecciones. Los datos provienen de los conjuntos `robocasa-MG_300-r6` y `robocasa-MG_300-pointmap` (7.200 episodios, 2,08 millones de fotogramas, 3 cámaras). Al cargar desde el checkpoint preentrenado se remapearon las cuatro tensores de la cabeza de acción cuyas formas dependen del layout robótico: se copiaron los slots compartidos del efector final, el gripper se mantuvo solo en los tres tensores de acción y los slots nuevos se inicializaron de cero. El prompt empleado es `Task: {instruction} Mode: <end_effector> Pointmap_origin: <robot>` con `enable_thinking: false`, lo que corresponde a escribir un bloque vacío con etiquetas think.

## Capacidades
- Generación de bloques de acción para robótica manipulativa: predicción de 16 acciones consecutivas de 15 dimensiones (posición del efector final, rotación en r6, gripper, movimiento de base y modo de control) a partir de tres cámaras, estado e instrucción.
- Comprensión de instrucciones en lenguaje natural de tareas de cocina, integrada con el backbone de visión-lenguaje Qwen3.5-4B.
- Fusión multimodal RGB más geometría métrica: procesa mapas de puntos XYZ en el marco de la base del robot, con máscara booleana de validez para píxeles sin profundidad.
- Decodificación por *flow matching* con 4 pasos de Euler, determinista dado un `noise_seed`.
- Condicionamiento por estado propioceptivo de 18 dimensiones (posición de base, cuaternión, efector final, rotación r6 y gripper).
- Modo de razonamiento explícitamente desactivado (bloque vacío con etiquetas think) en el prompt de evaluación.
- No se documentan capacidades de tool calling, agentes, visión general fuera del dominio robótico, audio ni otras lenguas distintas de las incluidas en el entrenamiento de Qwen3.5-4B.

## Casos de uso
- **Investigación en manipulación robótica doméstica**: reproduce la evaluación de RoboCasa kitchen-24 con `scripts/eval/run_eval_robocasa.sh` y semillas fijas (42 × 100000 + índice de episodio; ruido de política 0) para comparar políticas de forma controlada.
- **Desarrollo de políticas VLA con geometría métrica**: sirve como punto de partida para experimentos con *pointmaps* frente a políticas puramente RGB; basta con sustituir el checkpoint en el servidor de políticas y mantener el formato de entrada documentado.
- **Integración en un servidor de políticas**: mediante `python deployment/model_server/server_policy.py --ckpt DAVIAN-Robotics/PointmapVLA-RoboCasa --port 20000 --use_bf16`, que realiza la desnormalización con `dataset_statistics.json` y la conversión de r6 a eje-ángulo, lo que permite conectar un simulador o bucle de control local por puerto.
- **Generación sintética de trayectorias en simulación**: aplicar el modelo sobre los datos MimicGen-300 para probar combinaciones de instrucción, estado y vistas antes de lanzar episodios completos, reduciendo coste de evaluación exploratoria.
- **Ajuste fino en tareas de cocina adicionales**: la receta completa (`pointmapvla_robocasa_kitchen.yaml`, más la variante `_80gb.yaml` con acumulación de gradiente) sirve de plantilla para fine-tuning sobre variantes de RoboCasa con la misma distribución de acciones.
- **Análisis de sensibilidad a la profundidad**: dado que la entrada de *pointmap* admite máscara de validez, el modelo permite estudiar degradación al ocultar píxeles sin profundidad y cuantificar cuánto aporta la geometría métrica frente a RGB.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado |
|---|---|---|
| RoboCasa kitchen-24 | Tasa de éxito (%) | 78,2 ± 0,9 |

Ajustes de evaluación: 24 tareas × 50 episodios, máximo 720 pasos, bloque de acción de 16 ejecutado completo, 4 pasos de Euler, semilla de entorno 42 y semilla de ruido de política 0. No se han publicado resultados de MMLU, HumanEval, GSM8K ni comparaciones adicionales en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en bf16: al menos ~11–12 GB solo para los pesos; contando el codificador de *pointmap* y la caché de activaciones, se recomienda disponer de 16–24 GB.
- GPU recomendadas: cualquier GPU con ≥24 GB, como RTX 4090 o L40S, es suficiente; A100 y H100 son opciones holgadas y coherentes con el entorno de entrenamiento (4 GPU, lote 32 por GPU).
- Cabe en GPU de consumo en bf16 con 24 GB (RTX 4090/3090); no hay pesos cuantizados publicados (GGUF, AWQ, GPTQ) que reduzcan requisitos.
- Opciones de despliegue: biblioteca `pointmapvla`/`starVLA` con `PointmapVLA.from_pretrained` y servidor de políticas `server_policy.py --use_bf16`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la información solo indica 4 pasos de Euler y bloque de acción de 16 ejecutado completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento RoboCasa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PointmapVLA-RoboCasa | 5,44 B | no disponible | 78,2 ± 0,9 % en kitchen-24 | MIT (pesos derivados de Qwen3.5-4B, Apache 2.0) | Hugging Face + repo de código |
| PointmapVLA-Pretrained | no disponible | no disponible | no disponible | no disponible | Hugging Face (checkpoint base) |
| Otros modelos VLA de RoboCasa | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han encontrado en la información proporcionada otros modelos de la misma categoría con resultados comparables en RoboCasa.

## Limitaciones y advertencias
- Checkpoint de banco de simulación: validado en RoboCasa kitchen-24 (Panda-Omron, distribución MG-300) y no validado en robots físicos.
- Layout fijo: acción de 15 dimensiones (posición EE 3, rotación r6 6, gripper 1, movimiento de base 4, modo de control 1), horizonte 16 y estado de 18 dimensiones (base 3, cuaternión 4, EE 3, rotación r6 6, gripper 2). Para otro robot o layout debe hacerse *fine-tune* desde PointmapVLA-Pretrained.
- Requiere profundidad métrica con intrínsecos conocidos y extrínsecos cámara-a-mundo para el *pointmap*; el modelo fue entrenado con *pointmaps* presentes.
- Licencia: el código y los pesos de esta publicación son MIT, pero los pesos derivan de Qwen3.5-4B (Apache 2.0) y el preentrenamiento usó conjuntos públicos de los que varios restringen su uso a investigación no comercial; debe revisarse el `NOTICE` antes de un uso comercial.
- Riesgo de alucinación en instrucciones no presentes en la distribución RoboCasa kitchen-24; no hay datos publicados de sesgos demográficos ni de idioma (los idiomas soportados no están documentados).
- El procedimiento de evaluación depende del código del repositorio (`scripts/eval/run_eval_robocasa.sh`); la tasa de éxito de 78,2 ± 0,9 % es la reportada en el artículo y no incluye verificación independiente en la información disponible.
- El número de descargas de Hugging Face (85) es bajo, lo que sugiere una comunidad pequeña de usuarios externos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/DAVIAN-Robotics/PointmapVLA-RoboCasa
- Checkpoint preentrenado: https://huggingface.co/DAVIAN-Robotics/PointmapVLA-Pretrained
- Repositorio de código y evaluación: https://github.com/DAVIAN-Robotics/PointmapVLA
- Dataset `robocasa-MG_300-r6`: https://huggingface.co/datasets/DAVIAN-Robotics/robocasa-MG_300-r6
- Dataset `robocasa-MG_300-pointmap`: https://huggingface.co/datasets/DAVIAN-Robotics/robocasa-MG_300-pointmap
- Artículo: https://arxiv.org/abs/2612.43639
