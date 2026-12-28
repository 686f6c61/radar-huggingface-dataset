# DAVIAN-Robotics/PointmapVLA-Longer-LIBERO

## Resumen

PointmapVLA-Longer-LIBERO es un checkpoint de un modelo vision-language-action (VLA) desarrollado por DAVIAN-Robotics para control robótico en simulación. Se construye sobre el backbone vision-language Qwen3.5-4B y añade dos componentes propios: un codificador de pointmaps que introduce información métrica 3D (coordenadas XYZ en el sistema de referencia de la base del robot) y un experto de acción DiT de 32 capas con flow-matching por capas, que genera chunks de 8 acciones mediante 4 pasos de Euler en inferencia.

Con 6,08 B de parámetros en bf16, esta variante se distingue de PointmapVLA-LIBERO por una segunda etapa de preentrenamiento más larga (150.000 pasos frente a 50.000), tras la cual se ha ajustado fino sobre los cuatro conjuntos de LIBERO (spatial, object, goal y 10). El modelo predice acciones de 10 dimensiones a partir de dos vistas de cámara (agentview y wrist), una instrucción en lenguaje natural y un estado del efector final de 11 dimensiones.

Es relevante ahora porque combina información geométrica métrica explícita (pointmaps) con un VLM de última generación para tareas de manipulación, y porque el autor publica tanto los pesos como el recetario de entrenamiento y el arnés de evaluación. Los resultados reportados alcanzan un 99,2 ± 0,1 % de tasa de éxito en LIBERO y un 91,0 ± 0,3 % en LIBERO-Plus en cero-shot, con una reproducción independiente de 99,5 % y 91,0 % respectivamente con semilla 7.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM Qwen3.5-4B + codificador de pointmaps + experto de acción DiT de 32 capas con flow-matching por capas |
| Parametros totales | 6,08 B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | MIT (código y pesos de la release); los pesos derivan de Qwen3.5-4B, distribuido bajo Apache License |
| Formato de pesos | safetensors (3 shards, ~11 GB en total, bf16) con index.json |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B como backbone vision-language. Sobre él se añade un codificador de pointmaps: una copia del vision tower que recibe pointmaps XYZ métricos en el sistema de referencia de la base del robot, cuyas características se suman por parches a los tokens RGB. A continuación, un experto de acción DiT de 32 capas con flow-matching por capas genera los chunks de acción; en inferencia se usan 4 pasos de Euler. La predicción está fijada a chunks de 8 acciones de 10 dimensiones (posición del efector final 3, rotación r6 6 y gripper 1), a partir de las vista agentview y wrist, la instrucción y un estado de 11 dimensiones (posición 3, rotación r6 6 y gripper 2).

El preentrenamiento se realizó en dos etapas: 50.000 pasos en Stage 1 más 150.000 pasos en Stage 2 sobre 76,3 M de fotogramas de robot y 10,7 M de muestras de VQA espacial 3D. El ajuste fino para este checkpoint fue de 30.000 pasos de optimizador con batch global 128 (4 GPU × 32), AdamW, schedule coseno con 1.500 pasos de warm-up, learning rates de 1e-5 para backbone y codificador de pointmaps y 1e-4 para experto de acción y proyecciones, DeepSpeed ZeRO-2 y bf16. Una única política cubre los cuatro conjuntos de LIBERO. Los datos de ajuste fino son las versiones libero-r6 y libero-r6-pointmap (1.693 episodios sobre 40 tareas, 2 cámaras). Al cargar desde el checkpoint preentrenado se reasignaron cuatro tensores de la cabeza de acción dependientes del layout (slots compartidos de efector/gripper copiados, slots nuevos inicializados a cero); el resto de pesos se transfirió sin cambios. El prompt empleado es `Task: {instruction} Mode: <end_effector> Pointmap_origin: <robot>`, con plantilla de chat por defecto para modo thinking (sin clave `enable_thinking`, a diferencia del checkpoint de RoboCasa).

## Capacidades

- Generación de acciones robóticas de manipulación en chunks de 8 pasos a partir de instrucciones en lenguaje natural.
- Predicción de una acción de 10 dimensiones (posición, orientación r6 y gripper) y consumo de un estado de 11 dimensiones del efector final.
- Integración de entrada multimodal: dos vistas RGB (224×224 agentview y wrist) más pointmaps métricos de 256×256×3 en float16 y máscara de validez.
- Razonamiento espacial 3D apoyado en información métrica del pointmap en el sistema de la base del robot.
- Planificación multi-paso dentro del horizonte de chunk (8 acciones) mediante el experto de flow-matching.
- Modo thinking del backbone Qwen3.5 a través de la plantilla de chat por defecto (etiquetas think).
- Evaluación y despliegue mediante servidor de política y arnés de evaluación del repositorio, con conversión r6 a axis-angle incluida.

## Casos de uso

- Benchmarking de políticas VLA en LIBERO y LIBERO-Plus: el checkpoint está diseñado para ejecutar los protocolos de evaluación (4 suites × 10 tareas × 50 ensayos; 10.030 tareas perturbadas en cero-shot) y comparar tasas de éxito en condiciones controladas.
- Investigación en codificadores de pointmaps: permite ablar la aportación de la información métrica 3D frente a VLA puramente 2D, al poder cargar el mismo recetario con y sin el codificador.
- Entrenamiento base para manipulación en simulación: los pesos preentrenados y el recetario sirven de inicialización para adaptar la política a otros robots o layouts mediante ajuste fino de PointmapVLA-Longer-Pretrained.
- Evaluación de robustez a perturbaciones: la métrica en LIBERO-Plus (91 % con semilla 7) proporciona una referencia para medir estabilidad ante variaciones de cámara, iluminación y objetos.
- Integración en pipelines de simulación con múltiples entornos paralelos: el servidor de política (`server_policy.py`) con bf16 y semilla configurable se ha probado con K=12 entornos en paralelo, lo que encaja en flujos de evaluación de alto throughput.
- Estudio de métodos de orientación 6D: el modelo expone la conversión r6 → axis-angle y la normalización con estadísticas del dataset, útil como base para proyectos de planificación con representaciones de rotación continuas.
- Reproducción de resultados de paper: el arnés y las semillas permiten verificar números publicados (99,2 ± 0,1 % en LIBERO y 91,0 ± 0,3 % en LIBERO-Plus) con ejecuciones independientes.

## Benchmarks y rendimiento

| Benchmark | Paper | Reproducción (semilla 7) |
|---|---|---|
| LIBERO (4 suites), tasa de éxito (%) | 99,2 ± 0,1 | 99,5 |
| LIBERO-Plus (cero-shot), tasa de éxito (%) | 91,0 ± 0,3 | 91,0 |

Protocolo: chunk de 8 acciones ejecutado completo, 4 pasos de Euler, K = 12 entornos paralelos, servidor y entorno comparten semilla. LIBERO: 4 suites × 10 tareas × 50 ensayos = 2.000 episodios. LIBERO-Plus: 10.030 tareas perturbadas × 1 ensayo (2402 / 2518 / 2591 / 2519 por suite). Una sola semilla suele caer a ±0,2 puntos de la media de LIBERO.

## Requisitos de hardware

- VRAM estimada para inferencia: ~11 GB en bf16 según el tamaño del repo (6,08 B de parámetros); no se publican cifras exactas ni de cuantizaciones más bajas.
- GPU recomendadas: no especificadas por el autor; el ajuste fino se hizo con 4 GPU × 32 de batch global (config `_80gb.yaml` indica GPUs de 80 GB, tipo A100/H100).
- Targeta de consumo: por VRAM, un checkpoint en bf16 de ~11 GB cabe en GPUs como RTX 4090 (24 GB) o similares; no se ha publicado validación específica en estas tarjetas.
- Opciones de despliegue: servidor de política del repositorio (`deployment/model_server/server_policy.py` con `--use_bf16`), cliente de `from_pretrained` de `PointmapVLA`; no se menciona soporte nativo para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican de manera explícita; el protocolo de evaluación usa K=12 entornos paralelos con 4 pasos de Euler por chunk de 8 acciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | LIBERO | LIBERO-Plus | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PointmapVLA-Longer-LIBERO | 6,08 B | no disponible | 99,2 ± 0,1 % (paper) / 99,5 % (seed 7) | 91,0 ± 0,3 % / 91,0 % (seed 7) | MIT (pesos derivados de Apache) | Hugging Face DAVIAN-Robotics |
| PointmapVLA-LIBERO | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face DAVIAN-Robotics |
| PointmapVLA-Longer-Pretrained | no disponible | no disponible | no disponible (checkpoint preentrenado) | no disponible | no disponible | Hugging Face DAVIAN-Robotics |

La comparativa con alternativas de otros grupos (por ejemplo, políticas VLA tipo OpenVLA u otros modelos de LIBERO) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de benchmark de simulación para LIBERO y LIBERO-Plus (Franka Panda); no validado en robots físicos.
- Layout de acciones fijo: acción 10D (posición 3, rotación r6 6, gripper 1) y horizonte 8; estado 11D (posición 3, rotación r6 6, gripper 2). Para otro robot o layout debe ajustarse fino PointmapVLA-Longer-Pretrained.
- Requiere profundidad métrica con intrínsecos conocidos y extrínsecos cámara-mundo para construir el pointmap; el modelo fue entrenado con pointmaps presentes.
- Las imágenes de LIBERO se rotan 180°, codificado en los datasets mediante un `fx` negativo; aplicar mal esta rotación degrada el rendimiento.
- No se publican idiomas soportados ni longitud de contexto, por lo que no puede garantizarse multilingüismo fuera del inglés o instrucciones largas.
- Licencia MIT para código y pesos de esta release, pero los pesos derivan de Qwen3.5-4B bajo Apache License: conviene verificar el cumplimiento de las condiciones de la licencia original antes de uso comercial.
- No se han publicado análisis de sesgos, alucinación u otras limitaciones de producción; el modelo está orientado a evaluación en simulación.
- Una única semilla puede desviarse hasta ±0,2 puntos de la media de LIBERO; no usar resultados de una sola ejecución como métrica definitiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DAVIAN-Robotics/PointmapVLA-Longer-LIBERO
- Repositorio de código: https://github.com/DAVIAN-Robotics/PointmapVLA
- Checkpoint preentrenado: https://huggingface.co/DAVIAN-Robotics/PointmapVLA-Longer-Pretrained
- Checkpoint de referencia LIBERO: https://huggingface.co/DAVIAN-Robotics/PointmapVLA-LIBERO
- Dataset libero-r6: https://huggingface.co/datasets/DAVIAN-Robotics/libero-r6
- Dataset libero-r6-pointmap: https://huggingface.co/datasets/DAVIAN-Robotics/libero-r6-pointmap
