# helen9975/starvla_qwendiscretediffusion_telearms_v5_random_1500

## Resumen

StarVLA QwenDiscreteDiffusion TeleArms v5 Random 1500 es un modelo de política robótica (vision-language-action, VLA) construido sobre el backbone Qwen2.5-VL-3B-Instruct mediante un fine-tune completo, incluido el codificador visual. Lo desarrolla el usuario helen9975 dentro del ecosistema StarVLA y está entrenado sobre el conjunto de datos mliu48/telearms-yam-cube-v5-exp-random-1500, compuesto por 15.000 demostraciones bimanuales simuladas del robot YAM en 10 tareas distintas.

El modelo resuelve el problema de mapear observaciones visuales y proprioceptivas a acciones motoras de 14 dimensiones (6 articulaciones más pinza por brazo), generando chunks de 30 pasos. Es relevante en el contexto de la investigación en manipulación bimanual simulada, ya que forma parte de una comparativa controlada de cinco cabezas de acción StarVLA entrenadas con el mismo backbone y el mismo presupuesto de muestras (15,36 millones), lo que permite aislar el efecto del diseño de la cabeza de acción.

La arquitectura combina el VLM Qwen2.5-VL-3B con una cabeza de difusión discreta para acciones, sobre tres cámaras de 224x224. El checkpoint final corresponde al paso 320.000 y, según la model card, todavía no ha sido evaluado en simulación, por lo que no existen métricas de éxito publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM Qwen2.5-VL-3B-Instruct con cabeza de accion QwenDiscreteDiffusion (StarVLA) |
| Parametros totales | 3B en el backbone (parametros de la cabeza de accion: no disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo esta orientado a control robotico, no a texto) |
| Licencia | no disponible |
| Formato de pesos | pytorch_model.pt (state dict de StarVLA) + config.yaml / config.full.yaml |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-3B-Instruct como backbone vision-language, con fine-tune completo incluyendo el codificador visual. Sobre el backbone se acopla una cabeza de acción de tipo difusión discreta (QwenDiscreteDiffusion) que produce acciones articulares absolutas de 14 dimensiones (6 articulaciones más pinza por brazo), en chunks de 30 pasos, con normalización por cuantil q99. La entrada incluye estado proprioceptivo de 14 dimensiones además de las tres cámaras (frontal, muñeca izquierda, muñeca derecha) a 224x224.

El entrenamiento usó 15.000 demostraciones bimanuales simuladas del robot YAM (10 tareas x 1.500 episodios), con 14.340.545 frames a 30 Hz y sin domain randomization. Se ejecutó en 8 GPU H100 con ZeRO-2, batch de 6 por GPU (global 48), durante 320.000 pasos, lo que equivale a 15,36 millones de muestras. Se empleó un learning rate de 1e-5 para el VLM y 1e-4 para la cabeza de acción, con 1.000 pasos de warmup, decaimiento coseno hasta 5e-7 y optimizador AdamW (0.9, 0.95). La pérdida de acción (action_dit_loss) en el paso final fue de 0,1619. El archivo dataset_statistics.json contiene las estadísticas necesarias para desnormalizar las acciones predichas.

## Capacidades

- Generación de acciones motoras bimanuales de 14 dimensiones para el robot YAM simulado, en chunks de 30 pasos.
- Percepción visual multi-cámara: procesa simultáneamente vistas frontal y de ambas muñecas a 224x224.
- Integración de estado proprioceptivo de 14 dimensiones como entrada adicional.
- Control de tareas de manipulación bimanual sobre cubos (según el nombre del dataset, telearms-yam-cube-v5).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso orientado a agentes de software.
- Capacidades multilingües: no disponibles ni relevantes para el uso previsto.
- No se documentan modos especiales como thinking, visión general o audio más allá del pipeline robótico.

## Casos de uso

- Investigación en manipulación bimanual simulada: el modelo sirve como política de referencia para experimentos de pick-and-place con dos brazos en el entorno YAM, aprovechando las tres cámaras para la localización del objeto.
- Comparativa de cabezas de acción: al compartir backbone y presupuesto de muestras con las variantes pi0.5 y MolmoAct2, permite aislar el efecto del diseño de la cabeza (difusión discreta frente a alternativas) en estudios controlados.
- Replicación de experimentos StarVLA: sirve para reproducir el pipeline de entrenamiento con la configuración telearms_v5_random_1500 y el robot type telearms_yam_sim.
- Evaluación de robustez sin domain randomization: al entrenarse sin aleatorización de dominio, es útil para medir la brecha sim-to-real y la sensibilidad a cambios de iluminación o textura.
- Base para fine-tuning en tareas específicas: el checkpoint puede adaptarse a nuevas tareas de manipulación con pocos datos, reutilizando el backbone Qwen2.5-VL-3B ya ajustado.
- Estudio de normalización de acciones: el uso de cuantil q99 y el archivo dataset_statistics.json facilitan analizar el impacto de la normalización en la estabilidad del control.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que el modelo aún no ha sido evaluado en simulación ("Evaluation: not yet evaluated in simulation"), por lo que no existe tasa de éxito ni métrica de tarea que reportar.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 33,6 GB e incluye el state dict completo de un modelo de 3B con fine-tune integral; en precisión completa (fp32) se requieren aproximadamente 12-13 GB solo para los pesos del backbone, más el estado del optimizador si se reanuda el entrenamiento. La cifra exacta de VRAM en inferencia no está disponible.
- GPU recomendadas: el entrenamiento se realizó en 8 x H100; para inferencia de un modelo de 3B se puede usar una sola GPU de 24 GB o superior (A100, H100, RTX 4090).
- Cabe en GPU de consumo: sí, en principio en RTX 4090 (24 GB) o RTX 3090 (24 GB) en fp16/bf16, aunque no se documenta una ruta de cuantización específica para esta cabeza de acción.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el formato es un state dict de StarVLA (pytorch_model.pt) que requiere el código de starVLA (rama starVLA_dev, commit 13d8ad4) y la configuración examples/TelearmsYAM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StarVLA QwenDiscreteDiffusion TeleArms v5 | 3B (backbone) + cabeza | no disponible | sin evaluar | no disponible | Hugging Face (25 descargas) |
| StarVLA pi0.5 Random-1500 | mismo backbone y presupuesto | no disponible | no disponible en la informacion | no disponible | variante del mismo proyecto |
| StarVLA MolmoAct2 Random-1500 | mismo backbone y presupuesto | no disponible | no disponible en la informacion | no disponible | variante del mismo proyecto |

Las tres variantes comparten backbone Qwen2.5-VL-3B-Instruct y 15,36 millones de muestras de entrenamiento, diferenciándose únicamente en la cabeza de acción, lo que constituye una comparativa controlada. No se dispone de datos de rendimiento para ninguna de ellas.

## Limitaciones y advertencias

- El modelo no ha sido evaluado en simulación según la model card, por lo que se desconoce su tasa de éxito real en las tareas entrenadas.
- Entrenado sin domain randomization: es probable que sea sensible a variaciones de iluminación, textura, posición de cámara o ruido visual no presentes en el dataset.
- Uso restringido a un robot concreto (YAM bimanual simulado) y a un conjunto de 10 tareas de cubos; no es un modelo generalista de manipulación.
- La licencia no está especificada, lo que impide confirmar si se permite uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Riesgo de alucinación de acciones: como política generativa, puede producir trayectorias no físicamente plausibles fuera de la distribución de entrenamiento.
- El checkpoint es un state dict de StarVLA, no un modelo autónomo: requiere el código y la configuración del proyecto para cargarse y ejecutarse.
- No se documentan idiomas soportados ni capacidades de texto generales; el backbone VLM está reorientado a control motor.
- El tamaño del repo (33,6 GB) y la ausencia de versiones cuantizadas dificultan su despliegue en entornos con recursos limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/helen9975/starvla_qwendiscretediffusion_telearms_v5_random_1500
- Dataset de entrenamiento: https://huggingface.co/datasets/mliu48/telearms-yam-cube-v5-exp-random-1500
- Repositorio StarVLA: https://github.com/starVLA/starVLA
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
