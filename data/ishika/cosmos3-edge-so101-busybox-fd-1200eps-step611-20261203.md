# ishika/Cosmos3-Edge-SO101-Busybox-FD-1200eps-step611-20261203

## Resumen

Cosmos3-Edge-SO101-Busybox-FD es un modelo de dinámica directa (forward dynamics) para robótica, obtenido mediante fine-tuning del generador Cosmos3-Edge 4B de NVIDIA sobre un conjunto de datos de rollouts del brazo robótico SO101 en una tarea concreta de pulsación de botón (BusyBox). El modelo predice la evolución visual futura de la escena robótica a partir de un fotograma de condición y una secuencia de acciones articulares, generando vídeo de los 16 pasos siguientes a 20 fps.

Lo publica el usuario ishika como un export EMA del checkpoint tras 611 actualizaciones del optimizador, dentro de una campaña de entrenamiento de 1.000 pasos que continúa de forma independiente. El modelo tiene 3.369.657.024 parámetros y se distribuye en safetensors con código personalizado bajo la librería cosmos-framework.

Su relevancia es acotada y muy específica: no es un modelo de propósito general, sino un artefacto de investigación reproducible para evaluar dinámicas de manipulación robótica con una métrica de pérdida de flow-matching fija (0,52965472 sobre 800 ventanas de validación). Resulta útil para quien trabaje con world models aplicados a robótica y quiera comparar checkpoints intermedios de una misma línea de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Generador Cosmos3-Edge (cosmos3_omni), flow-matching con VAE de vídeo Wan2.2-TI2V-5B |
| Parámetros totales | 3.369.657.024 (~3,37 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (ventana de 16 pasos de acción, 17 fotogramas de vídeo) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de vídeo/robótica, no lingüístico) |
| Licencia | openmdw1.1-license (OpenMDW 1.1) |
| Formato de pesos | safetensors (repo de 10,6 GB) |

## Arquitectura y entrenamiento

El modelo se construye sobre el generador Cosmos3-Edge 4B de NVIDIA, un modelo de difusión/flow-matching orientado a generación de vídeo, adaptado aquí a la tarea de forward dynamics: dado un fotograma inicial (grid 832x480 con tres vistas de cámara: top, front y wrist) y una secuencia de 16x6 controles articulares (shoulder_pan.pos, shoulder_lift.pos, elbow_flex.pos, wrist_flex.pos, wrist_roll.pos, gripper.pos), predice los 16 fotogramas futuros correspondientes a la evolución de la escena. El VAE de vídeo empaquetado es Wan2.2-TI2V-5B (revisión 921dbaf3f1674a56f47e83fb80a34bac8a8f203e).

El entrenamiento es 100% forward dynamics sobre el dataset AutoRLBench/so101_busybox_push_green_button_rollouts_20261123, con batch 250 por GPU y global de 2.000, distribuido en dos nodos con cuatro GB200 cada uno. Se retuvieron 1.222.000 ventanas de entrenamiento observadas, de las cuales 441.588 son válidas, lo que equivale a 2,767285 épocas sobre ventanas. El checkpoint exportado corresponde al paso 611 de optimizador, con EMA. No se documenta uso de RLHF ni DPO; el entrenamiento es puramente supervisado sobre rollouts.

## Capacidades

- Predicción de dinámica directa: genera los 16 fotogramas futuros de la escena robótica a partir de un fotograma de condición y una secuencia de acciones articulares.
- Generación de vídeo multi-vista: integra tres cámaras (top, front, wrist) en un grid 832x480 con celdas de 416x240.
- Control condicionado por acciones: acepta 16x6 controles en el orden de articulaciones del SO101, con división previa por 100 de los controles brutos.
- Prompts en formato JSON: la petición de inferencia incluye prompt textual estructurado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (modelo no lingüístico).
- Capacidades especiales: modo forward_dynamics, dominio rlbench_so101_joint, raw_action_dim 6, action_chunk_size 16, fps 20, image_size 480.

## Casos de uso

- Evaluación de world models en robótica: el modelo permite reproducir la métrica de pérdida de flow-matching (0,52965472) sobre las 800 ventanas de validación con semilla 20261202 + ID global de ventana, sirviendo como referencia para comparar checkpoints intermedios de la misma campaña.
- Planificación basada en modelo: al predecir la evolución visual de una secuencia de acciones, puede integrarse en bucles de planificación donde el robot simula mentalmente el resultado de una trayectoria antes de ejecutarla sobre el SO101.
- Generación de datos sintéticos de manipulación: los 16 fotogramas predichos a 20 fps pueden usarse para aumentar datasets de entrenamiento de políticas en la tarea de pulsar el botón verde del BusyBox.
- Validación de controladores: comparar la predicción del modelo con la ejecución real permite detectar desviaciones en el controlador del brazo (por ejemplo, calibración de articulaciones o latencia).
- Investigación en sim-to-real: el modelo aprende la dinámica visual real de un brazo SO101, útil para estudiar la brecha entre simulación y realidad en tareas de contacto.
- Depuración de pipelines de robótica: la inferencia empaquetada (infer.py con request.json de ejemplo) permite verificar en una GPU real que el entorno Cosmos Framework y las dependencias CUDA funcionan antes de escalar a entrenamiento.
- Estudio de checkpoints intermedios: al ser un export EMA del paso 611 de una campaña de 1.000 pasos, permite analizar la curva de convergencia y el efecto del EMA en la calidad de la predicción.

## Benchmarks y rendimiento

Métricas de forward-dynamics sobre 800 ventanas fijas de los 100 episodios de validación (semilla 20261202 + ID global de ventana, 30 pasos, guidance 1,0, sin guardrails):

| Métrica | Valor | Desviación entre ventanas |
|---|---|---|
| Pérdida flow-matching (fixed-noise) | 0,52965472 | no disponible |
| PSNR (dB) | 24,3835 | 3,0491 |
| dPSNR (dB) | 19,6479 | 3,3269 |
| SSIM | 0,8378 | 0,0466 |
| PSNR repetición primer fotograma (dB) | 23,7765 | 5,6437 |
| Ganancia PSNR sobre estático (dB) | 0,6070 | 3,2380 |

La definición de dPSNR es PSNR sobre píxeles de movimiento real (GT) por encima del percentil 80 por cámara, con máscara del vídeo completo de 17 fotogramas y puntuación sobre los 16 futuros; los casos estáticos usan PSNR. La agregación es media sobre 3 vistas por ventana y luego media sobre 800 ventanas. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo pesa 10,6 GB en safetensors, por lo que en precisión nativa (probablemente bf16) se requiere al menos una GPU con 24-40 GB de VRAM, más el VAE Wan2.2-TI2V-5B empaquetado.
- GPU recomendadas: el entrenamiento se realizó en GB200; para inferencia se espera compatibilidad con GPUs NVIDIA de数据中心 (A100, H100) por la dependencia de CUDA y Cosmos Framework.
- ¿Cabe en GPU consumer? No confirmado; probablemente no en RTX 4090 (24 GB) en precisión nativa, y no hay información sobre cuantizaciones GGUF.
- Opciones de despliegue: NVIDIA Cosmos Framework (commit probado ef8a399c48c2e04d070e23d62c1287bfaa4b677b), con script infer.py incluido. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmos3-Edge-SO101-Busybox-FD (este) | 3,37 B | 16 pasos de acción, 17 fotogramas | Forward dynamics SO101 | OpenMDW 1.1 | Hugging Face |
| nvidia/Cosmos3-Edge (base) | ~4 B (generador) | no disponible | Generación de vídeo general | no disponible | Hugging Face |
| Wan2.2-TI2V-5B (VAE empaquetado) | 5 B (VAE) | no disponible | VAE de vídeo | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de forward dynamics en la información proporcionada. La comparación con el modelo base y el VAE es estructural, no de rendimiento.

## Limitaciones y advertencias

- Especialización extrema: el modelo solo predice la dinámica de la tarea SO101 BusyBox push green button; no generaliza a otras tareas, brazos o entornos sin reentrenamiento.
- Checkpoint intermedio: corresponde al paso 611 de una campaña de 1.000 pasos que continúa; no es el modelo final ni el de mejor rendimiento esperado.
- Métricas modestas: la ganancia de PSNR sobre repetir el primer fotograma es de solo 0,607 dB, lo que indica que la predicción de movimiento supera al baseline estático de forma limitada.
- Sin guardrails: la evaluación se realizó con guardrails desactivados; no se documentan filtros de seguridad.
- Idiomas: no aplica ni se documenta soporte lingüístico.
- Licencia OpenMDW 1.1: es una licencia de pesos abiertos con condiciones específicas; conviene revisar los términos de uso comercial en el enlace oficial antes de desplegar en producción.
- Riesgo de alucinación visual: como modelo generativo, puede producir fotogramas plausibles pero físicamente incorrectos, especialmente en contacto o colisiones.
- Dependencia de entorno: requiere Cosmos Framework y CUDA con un commit concreto; la reproducibilidad fuera de ese entorno no está garantizada.
- Sin datos de sesgos: no se documentan sesgos conocidos, pero el dataset proviene de una única tarea y configuración de cámara.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ishika/Cosmos3-Edge-SO101-Busybox-FD-1200eps-step611-20261203
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Edge
- Dataset de entrenamiento: https://huggingface.co/datasets/AutoRLBench/so101_busybox_push_green_button_rollouts_20261123
- Informe de snapshots intermedios: https://huggingface.co/datasets/ishika/so101-busybox-cosmos3-edge-fd-evaluations-20261202/blob/main/intermediate_snapshots/README.md
- Repositorio Cosmos Framework: https://github.com/NVIDIA/cosmos-framework
- VAE Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
