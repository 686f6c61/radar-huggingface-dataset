# DAVIAN-Robotics/PointmapVLA-Longer-LIBERO

## Resumen

PointmapVLA-Longer-LIBERO es un modelo vision-language-action (VLA) para robótica desarrollado por DAVIAN-Robotics, aceptado en ICLR 2027 (paper arXiv:2612.43639). Se construye sobre el backbone vision-language Qwen3.5-4B y añade dos componentes propios: un codificador de pointmaps (una copia de la torre de visión alimentada con pointmaps XYZ métricos en el marco de la base del robot, cuyas características se suman patch a patch a los tokens RGB) y un experto de acción DiT de 32 capas con flow matching por capas que ejecuta 4 pasos de Euler en inferencia. El modelo total tiene 5,44 mil millones de parámetros en bf16.

Esta variante concreta se diferencia de PointmapVLA-LIBERO únicamente en la inicialización: parte de un preentrenamiento de Stage 2 más largo (150.000 pasos en lugar de 50.000) sobre 76,3 millones de fotogramas de robot y 10,7 millones de muestras de VQA espacial 3D, y después se ajusta fino sobre los cuatro suites de LIBERO (spatial, object, goal y 10) con una única política para todos ellos. El checkpoint predice trozos de 8 acciones LIBERO (10-D) a partir de dos vistas de cámara (agentview y wrist), la instrucción en lenguaje natural y un estado de efector final de 11-D.

Es relevante porque combina representación geométrica explícita (pointmaps métricos) con un backbone VLM moderno y un experto de acción generativo por flow matching, logrando un 99,2 % de éxito en LIBERO y un 91,0 % en LIBERO-Plus zero-shot, con una licencia MIT permisiva y pesos abiertos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM Qwen3.5-4B + codificador de pointmaps + experto de acción DiT de 32 capas con flow matching por capas |
| Parametros totales | 5,44 B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (3 shards, ~11 GB en bf16) |

## Arquitectura y entrenamiento

El modelo sigue un diseño VLA de tres bloques. El backbone es Qwen3.5-4B en su variante vision-language, que procesa las dos vistas RGB (agentview y wrist, 224x224, rotadas 180° como en los datasets LIBERO) junto con la instrucción textual. El codificador de pointmaps es una copia de la torre de visión que recibe pointmaps XYZ métricos en el marco de la base del robot (256x256x3 en float16, en metros) junto con una máscara de validez, y cuyas características se suman patch a patch a los tokens RGB. El experto de acción es un DiT de 32 capas con flow matching por capas que genera las acciones mediante 4 pasos de Euler en inferencia, con proyecciones por capa (`project_layers.*`) que conectan el backbone con el experto. La cabeza del modelo de lenguaje está atada al embedding de tokens y se almacena una sola vez.

El entrenamiento tiene dos fases. El preentrenamiento (Stage 1 de 50.000 pasos y Stage 2 de 150.000 pasos) usa 76,3 millones de fotogramas de robot y 10,7 millones de muestras de VQA espacial 3D. El ajuste fino sobre LIBERO dura 30.000 pasos de optimizador con batch global de 128 (4 GPUs x 32), AdamW, schedule coseno con 1.500 pasos de warm-up, learning rates de 1e-5 para backbone y codificador de pointmaps y 1e-4 para experto de acción y proyecciones, DeepSpeed ZeRO-2 y bf16. Los datos de ajuste son `libero-r6` y `libero-r6-pointmap` (1.693 episodios sobre 40 tareas, 2 cámaras). Al cargar desde el checkpoint preentrenado se remapearon los cuatro tensores de la cabeza de acción cuyo shape depende del layout (slots compartidos de efector final copiados, gripper solo en los tres tensores de acción, slots nuevos inicializados desde cero); el resto de pesos se transfirió sin cambios.

## Capacidades

- Predicción de acciones robóticas: genera chunks de 8 acciones de 10 dimensiones (posición del efector final en 3-D, rotación r6 en 6-D y gripper en 1-D) a partir de dos vistas de cámara, instrucción y estado de efector final de 11-D.
- Comprensión de instrucciones en lenguaje natural mediante el backbone Qwen3.5-4B.
- Razonamiento espacial 3D explícito gracias al codificador de pointmaps métricos en el marco de la base del robot.
- Generación de acciones por flow matching con 4 pasos de Euler, lo que reduce el coste de inferencia frente a métodos de difusión con más pasos.
- Modo de prompt con etiquetas think por defecto (chat template estándar sin clave `enable_thinking`), según se registra en `config.yaml`.
- Soporte multi-tarea: una única política cubre los cuatro suites de LIBERO (spatial, object, goal, 10).
- No se documentan capacidades de tool calling, agentes multi-paso, visión general fuera del pipeline robótico ni audio.

## Casos de uso

- Evaluación de referencia en manipulación simulada: el modelo sirve como checkpoint de referencia para comparar métodos VLA en LIBERO y LIBERO-Plus, con harness de evaluación reproducible en el repositorio (4 suites x 10 tareas x 50 ensayos = 2.000 episodios; LIBERO-Plus con 10.030 tareas perturbadas).
- Investigación en representación geométrica para robótica: permite estudiar el efecto de incorporar pointmaps métricos frente a solo RGB en políticas VLA, ya que el codificador de pointmaps es un componente aislado y separable en el state dict.
- Desarrollo de políticas de manipulación con Franka Panda en simulación: el modelo predice acciones de efector final y gripper directamente utilizables en el simulador LIBERO con el servidor de políticas incluido (`server_policy.py`).
- Base para ajuste fino en nuevos benchmarks simulados: al estar los pesos en safetensors y la receta en `pointmapvla_libero.yaml`, se puede reentrenar la cabeza de acción para otros layouts de acción o conjuntos de tareas.
- Estudio de robustez ante perturbaciones: LIBERO-Plus permite medir el comportamiento zero-shot del modelo ante cambios de cámara, iluminación, textura o instrucción sin reentrenar.
- Integración en pipelines de evaluación distribuida: el servidor de políticas con puerto configurable y semilla fija facilita la ejecución en paralelo con K = 12 entornos.
- Referencia para comparativas de eficiencia en inferencia: con 4 pasos de Euler y chunk de 8 acciones, sirve para medir latencia y throughput de políticas basadas en flow matching frente a alternativas autorregresivas o de difusión.

## Benchmarks y rendimiento

Resultados reportados en el paper (chunk de acción 8 ejecutado completo, 4 pasos de Euler, K = 12 entornos paralelos, semilla 7):

| Benchmark | Success rate (%) |
|---|---|
| LIBERO (4 suites) | 99,2 ± 0,1 |
| LIBERO-Plus (zero-shot) | 91,0 ± 0,3 |

No se han publicado en la información disponible resultados de benchmarks adicionales (por ejemplo, comparativas por suite individual ni métricas de latencia).

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa ~11 GB en bf16, por lo que se necesita aproximadamente 12-16 GB de VRAM para cargar los pesos más los buffers de activación de las dos vistas RGB, los pointmaps 256x256x3 y el experto de acción.
- GPU recomendadas: el ajuste fino se realizó con 4 GPUs (batch 32 por GPU) y existe una receta `_80gb.yaml` con acumulación de gradientes, lo que sugiere GPUs de 80 GB (A100/H100) para entrenamiento. Para inferencia, una GPU de 24 GB (RTX 4090, L4) o superior debería ser suficiente en bf16.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090 (24 GB) y GPUs de 16 GB con cuantización, aunque no se documentan recetas de cuantización en la información disponible.
- Opciones de despliegue: servidor de políticas propio del repositorio (`deployment/model_server/server_policy.py --ckpt DAVIAN-Robotics/PointmapVLA-Longer-LIBERO --port 21000 --use_bf16 --seed 7`), con el kernel de atención SDPA (`STARVLA_FORCE_SDPA=1`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | LIBERO (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PointmapVLA-Longer-LIBERO | 5,44 B | no disponible | 99,2 ± 0,1 | MIT | Pesos abiertos en HF |
| PointmapVLA-LIBERO | 5,44 B (misma arquitectura) | no disponible | no disponible en esta ficha | MIT | Pesos abiertos en HF |
| PointmapVLA-Longer-Pretrained | 5,44 B (misma arquitectura) | no disponible | no aplica (preentrenamiento) | MIT | Pesos abiertos en HF |

La única diferencia documentada entre PointmapVLA-Longer-LIBERO y PointmapVLA-LIBERO es la inicialización: el primero parte de un Stage 2 de 150.000 pasos frente a 50.000 del segundo. No se dispone de datos de otros modelos VLA comparables en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de benchmark en simulación para LIBERO y LIBERO-Plus (Franka Panda); no está validado en robots físicos.
- Los layouts son fijos: acción de 10-D (posición del efector final en 3-D, rotación r6 en 6-D, gripper en 1-D) y estado de efector final de 11-D; no admite otros formatos sin reentrenar la cabeza de acción.
- Requiere exactamente dos vistas de cámara (agentview y wrist) a 224x224 rotadas 180° como en los datasets LIBERO, además de pointmaps métricos de 256x256x3 en el marco de la base del robot y máscara de validez.
- El prompt debe seguir el formato `Task: {instruction} Mode: <end_effector> Pointmap_origin: <robot>` con el chat template por defecto con etiquetas think; el checkpoint de RoboCasa usa una configuración distinta.
- La normalización y desnormalización de acciones y estados depende de `dataset_statistics.json`; usar valores incorrectos invalida las predicciones.
- No hay información sobre sesgos, comportamiento multilingüe ni riesgos de alucinación en el dominio textual, ya que el modelo está orientado a la generación de acciones.
- La licencia MIT permite uso comercial, pero la ausencia de validación en hardware real limita su uso en producción física sin evaluación adicional.
- No se documentan recetas de cuantización ni soporte para frameworks de despliegue estándar (vLLM, llama.cpp, Ollama, TGI).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DAVIAN-Robotics/PointmapVLA-Longer-LIBERO
- Checkpoint preentrenado: https://huggingface.co/DAVIAN-Robotics/PointmapVLA-Longer-Pretrained
- Checkpoint base LIBERO: https://huggingface.co/DAVIAN-Robotics/PointmapVLA-LIBERO
- Repositorio de código: https://github.com/DAVIAN-Robotics/PointmapVLA
- Paper: https://arxiv.org/abs/2612.43639
- Dataset libero-r6: https://huggingface.co/datasets/DAVIAN-Robotics/libero-r6
- Dataset libero-r6-pointmap: https://huggingface.co/datasets/DAVIAN-Robotics/libero-r6-pointmap
