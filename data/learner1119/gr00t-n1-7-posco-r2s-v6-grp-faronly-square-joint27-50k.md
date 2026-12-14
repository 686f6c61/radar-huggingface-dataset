# learner1119/gr00t-n1.7-posco-r2s-v6-grp-faronly-square-joint27-50k

## Resumen

`gr00t-n1.7-posco-r2s-v6-grp-faronly-square-joint27-50k` es un checkpoint de política robótica de una sola tarea derivado de NVIDIA GR00T N1.7 (modelo base `nvidia/GR00T-N1.7-3B`), publicado por el usuario `learner1119`. La tarea aprendida es manipular un "square saggar" con el brazo y la mano derechos hasta depositarlo en la bandeja derecha, en el contexto de un experimento comparativo entre tres configuraciones (TP, MP y GRP) sobre datos de POSCO v6.

El modelo se entrenó con el VLM congelado y un cabezal de acción que predice 27 articulaciones (7 del brazo de trabajo más 20 de la mano) en espacio de articulaciones absolutas, con un horizonte de acción de 30 pasos. El entrenamiento se realizó durante 50 000 pasos en una NVIDIA B200, con checkpoints cada 10 000 pasos, y el repositorio ocupa 12,6 GB en formato safetensors.

Su relevancia es acotada: se trata de un artefacto de investigación muy específico (una política de una sola tarea, entrenada sobre datos sintéticos de MuJoCo con aumento por banda gaussiana alrededor de la trayectoria planificada), no de un modelo de propósito general. Resulta útil únicamente para reproducir o evaluar el experimento concreto de GRP frente a MP y TP en el entorno descrito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM congelado (NVIDIA GR00T N1.7, base 3B) + cabezal de acción para predicción de articulaciones (27 dimensiones) |
| Parametros totales | No disponible de forma explícita; el modelo base declarado es `nvidia/GR00T-N1.7-3B` (3B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de política robótica, no de texto) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Espacio de estado/acción | joint27: 7 articulaciones del brazo de trabajo + 20 de la mano, objetivos absolutos de articulación |
| Horizonte de acción | 30 pasos |
| Tamaño del repositorio | 12,6 GB |
| Entradas | Cámaras: cabeza + muñeca de trabajo (render MuJoCo) |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA GR00T N1.7 (base `nvidia/GR00T-N1.7-3B`) y mantiene el VLM congelado, entrenando únicamente el cabezal de acción sobre un espacio de 27 articulaciones en valores absolutos. La configuración usada es `gr00t_ffw_sh5_posco_task_joint27_h30_config.py` junto con `modality.json`, que se coloca en la carpeta `meta/` del dataset. El horizonte de predicción es de 30 pasos.

Los datos de entrenamiento proceden de `MP_MuJoCo_GRP v6`, un conjunto sintético en MuJoCo en el que los episodios MP v6 se ejecutan con una banda gaussiana aleatoria de trayectoria alrededor del camino planificado (sigma de 0,15 rad, escala de longitud de 1 s). La variante "faronly" corresponde a F0 = G1 sin la banda cercana, es decir, solo banda lejana. La etiqueta supervisada es el comando ejecutado (`posco_square_round_tray_mp_grp_faronly_real2sim_mujoco_v6`), con layouts v6 (`layout_real_v6.json`, sha256 `961b7a1b...`) que definen bandejas y el saggar recogido en el marco del brazo. Se añaden los episodios cuadrados de los layouts compartidos de entrenamiento (`meta/episodes.jsonl`, `real_episode`) y se reservan 10 layouts reales por tarea. Hiperparámetros: semilla 42, 50 000 pasos, learning rate 1e-4, batch 32, checkpoint cada 10 000 pasos, entrenado en una NVIDIA B200.

## Capacidades

- Política robótica de una sola tarea: recoger un square saggar con brazo y mano derechos y depositarlo en la bandeja derecha.
- Control de 27 articulaciones en espacio de articulaciones absoluto (7 del brazo + 20 de la mano).
- Predicción con horizonte de acción de 30 pasos.
- Consumo de observaciones visuales desde dos cámaras: cabeza y muñeca de trabajo (render MuJoCo).
- Ejecución de comandos de trayectoria con tolerancia a desviaciones (banda gaussiana alrededor del camino planificado).
- No se indica soporte de tool calling, agentes, razonamiento multi-paso, visión generalista, audio ni capacidades multilingües.

## Casos de uso

- Evaluación comparativa de políticas de manipulación: el checkpoint sirve para medir la variante GRP (banda gaussiana solo lejana) frente a las variantes MP y TP en la tarea del saggar cuadrado, usando los 10 layouts reales reservados por tarea como conjunto de validación.
- Reproducción de experimentos de real-to-sim: permite reproducir el pipeline `real2sim_mujoco_v6` sobre datos POSCO v6 y verificar el efecto de la banda de ruido en la robustez de la política.
- Investigación en aprendizaje por imitación con VLM congelado: útil para estudiar cómo un cabezal de acción ligero entrenado sobre un VLM congelado (GR00T N1.7) generaliza a layouts no vistos.
- Generación de datos de entrenamiento sintéticos: la política puede ejecutarse en MuJoCo para producir rollouts adicionales sobre los layouts v6 y ampliar el conjunto de episodios.
- Análisis de sensibilidad al ruido de trayectoria: comparando checkpoints cada 10 000 pasos (0, 10k, 20k, 30k, 40k, 50k) se puede medir cómo evoluciona la tolerancia a la banda gaussiana de sigma 0,15 rad.
- Banco de pruebas para despliegue de políticas de robot en simulación: integrable en bucles de evaluación en MuJoCo con observaciones de cámara de cabeza y muñeca para validar latencia y estabilidad antes de transferir a hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 12,6 GB en safetensors y el modelo base declarado es de 3B parámetros; una estimación razonable en precisión completa ronda los 12-14 GB, aunque no se proporciona el dato de precisión de los pesos.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA B200; no se especifican GPU recomendadas para inferencia.
- Cabe en GPU de consumo: no confirmado. Con 12,6 GB de pesos, cabría potencialmente en GPUs de 16 GB o más (por ejemplo, RTX 4090 de 24 GB) si los pesos están en fp16/bf16, pero no hay dato que lo confirme.
- Opciones de despliegue: no disponible. Al ser un checkpoint de GR00T N1.7 con configuración específica (`gr00t_ffw_sh5_posco_task_joint27_h30_config.py` y `modality.json`), el despliegue previsible sería mediante el stack de GR00T, no mediante vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-posco-r2s-v6-grp-faronly-square-joint27-50k | Base 3B (VLM congelado) | No disponible | No disponible | No disponible | Hugging Face (0 descargas, 0 likes) |
| nvidia/GR00T-N1.7-3B | 3B | No disponible | No disponible | No disponible | Hugging Face (modelo base) |
| Variantes MP y TP de POSCO v6 | No disponible | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

La única comparación directa documentada es frente al modelo base `nvidia/GR00T-N1.7-3B`, del que este checkpoint hereda el VLM congelado, y frente a las variantes MP y TP del mismo experimento POSCO v6, cuyos artefactos no se detallan en la información disponible.

## Limitaciones y advertencias

- Política de una sola tarea: no generaliza a otras tareas de manipulación fuera del saggar cuadrado y la bandeja derecha.
- Entrenada sobre datos sintéticos de MuJoCo con aumento por banda gaussiana; el rendimiento en hardware real no está documentado y la transferencia sim-to-real no está garantizada.
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor y al modelo base.
- Sesgos conocidos: no disponibles; al ser un modelo de política robótica, los sesgos relevantes serían de distribución de layouts y de condiciones de iluminación/render del simulador, no documentados.
- Riesgo de alucinación: no aplica en el sentido de texto, pero sí existe riesgo de predicciones de acción fuera de distribución ante layouts o estados no vistos.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa lenguaje natural como tarea principal.
- Repositorio con 0 descargas y 0 likes, creado y actualizado el mismo día (2026-12-14): sin evidencia de validación por la comunidad.
- El checkpoint corresponde al paso 50 000; no se publican métricas de éxito de la tarea para ninguno de los checkpoints intermedios.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-grp-faronly-square-joint27-50k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
