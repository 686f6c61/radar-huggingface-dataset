# muacha/act_twin_hang_plastic_mug

## Resumen

ACT ("hang the plastic mug") es una política robótica entrenada con el algoritmo Action Chunking Transformer (ACT) de LeRobot sobre un gemelo digital del brazo Franka FR3. El modelo lo publica el usuario muacha como parte de la tesis PolarBench, en su fase de simulación, y resuelve una tarea concreta de manipulación: colgar una taza de plástico. Con 51,7 millones de parámetros y un repositorio de 0,2 GB, es un checkpoint de investigación de tamaño contenido, pensado para ejecutarse en un bucle de control a 10 Hz.

La entrada combina el estado proprioceptivo del robot (15 dimensiones) con dos cámaras RGB: una lateral (d455) y otra en la muñeca (d405). La salida es la pose absoluta del efector final en formato [x y z qx qy qz qw] más un valor de pinza binario (1 abierta, 0 cerrada). El entrenamiento se hizo con 50 episodios sintéticos generados en simulación, usando los hiperparámetros por defecto de ACT en LeRobot.

Su relevancia es acotada pero clara: sirve como referencia reproducible de un pipeline completo de imitación en simulación (dataset sintético, entrenamiento ACT, evaluación en bucle cerrado con temporal ensembling) y como punto de partida para quien quiera replicar la metodología en un gemelo digital antes de pasar a hardware real. El autor advierte explícitamente de que no es un modelo ajustado para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) con backbone ResNet-18 preentrenado en ImageNet |
| Parámetros totales | 51.679.880 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; chunk de acciones de 100 pasos (10 s a 10 Hz) en configuración por defecto |
| Tipos de cuantización | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no aplica (modelo de robótica, sin entrada ni salida de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un transformer diseñado para imitación visomotora que predice secuencias de acciones (chunks) en lugar de acciones individuales, lo que reduce el error de acumulación típico de las políticas paso a paso. En esta implementación el modelo consume el estado del robot (15 dimensiones) y dos flujos de imagen RGB (cámara lateral d455 y cámara de muñeca d405), procesados por un ResNet-18 preentrenado en ImageNet, y emite la pose absoluta del efector final junto con la apertura de pinza.

El entrenamiento siguió los valores por defecto de LeRobot para ACT: batch de 8, learning rate de 1e-5, chunk de 100 acciones, 100.000 pasos y semilla 1000, sobre 50 episodios sintéticos del dataset muacha/stc_twin_hang_plastic_mug_sim50 generados en el gemelo digital del Franka FR3. No se documenta uso de RLHF ni DPO, algo esperable en un modelo de imitación supervisada. La innovación operativa relevante es el uso de temporal ensembling en la evaluación: con n_action_steps 1 y coeficiente 0,01, el modelo ejecuta en bucle cerrado sin disparar el reflejo de colisión de 30 N del robot simulado, algo que sí ocurre al reproducir los chunks de 10 s en lazo abierto.

## Capacidades

- Generación de trayectorias de manipulación: predice pose absoluta del efector final y estado de pinza a 10 Hz para la tarea de colgar una taza.
- Fusión multimodal de dos cámaras RGB (lateral y de muñeca) con el estado proprioceptivo del robot.
- Predicción por chunks de acciones con soporte de temporal ensembling para ejecución en bucle cerrado.
- Control reactivo limitado dentro de la distribución de entrenamiento (simulación).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Replicación de la tesis PolarBench: sirve para reproducir el pipeline completo de simulación a hardware, comparando los resultados del checkpoint con los reportados por el autor.
- Base para transferencia sim-to-real: el modelo puede inicializar un ajuste fino sobre datos reales del Franka FR3, reduciendo el coste de recolección de demostraciones humanas.
- Evaluación de infraestructura de control: útil para probar latencias y frecuencias de un bucle de política a 10 Hz en ROS 2 o en el stack de LeRobot antes de invertir en hardware.
- Estudio de temporal ensembling: permite medir el efecto de n_action_steps y del coeficiente 0,01 frente a la ejecución en lazo abierto de chunks largos, incluido el fallo por reflejo de colisión.
- Generación de datos sintéticos: el par modelo-dataset sirve de plantilla para crear nuevos datasets de imitación en gemelos digitales de otros brazos o tareas.
- Docencia y divulgación: ejemplo compacto (0,2 GB) de entrenamiento ACT con dos cámaras y estado proprioceptivo, adecuado para cursos de aprendizaje por imitación.
- Benchmark interno de manipulación: punto de referencia para comparar nuevas políticas sobre la misma tarea de colgar una taza en simulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo menciona una observación cualitativa: con chunks de 10 s en lazo abierto la política dispara el reflejo de colisión de 30 N del robot simulado al agarrar, mientras que con temporal ensembling (n_action_steps 1, coeficiente 0,01) la ejecución en bucle cerrado no lo hace.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; con 51,7 M de parámetros y dos flujos RGB el modelo es muy ligero, del orden de cientos de MB en FP32, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: RTX 3060, RTX 4060, RTX 4090 o superiores; también A100/H100 si se integra en un servidor de control compartido.
- Cabe en GPU consumer: sí, con amplio margen; incluso una GPU integrada reciente podría ejecutarlo a 10 Hz, aunque no hay datos publicados.
- Opciones de despliegue: lerobot (librería nativa), con exportación a safetensors; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de robótica.
- Latencia y throughput estimados: no disponibles; la frecuencia de control objetivo es 10 Hz.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / chunk | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| muacha/act_twin_hang_plastic_mug | 51,7 M | chunk 100 (10 s a 10 Hz) | Colgar taza, Franka FR3 sim | Apache 2.0 | Hugging Face |
| ACT original (Zhao et al., 2023) | no disponible | chunk configurable | Manipulación bimanual (ALOHA) | no disponible | Repositorio de investigación |
| Diffusion Policy (Chi et al., 2023) | no disponible | horizonte configurable | Manipulación visomotora | no disponible | Repositorio de investigación |
| LeRobot ACT por defecto | ~51 M | chunk 100 | Tareas varias | Apache 2.0 | Hugging Face / GitHub |

No se dispone de resultados comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigación no ajustado: el propio autor lo describe como "research checkpoint, not tuned"; no debe usarse en producción sin validación.
- Entrenado solo en simulación con 50 episodios sintéticos: la generalización a hardware real o a variaciones de iluminación, objetos y cámaras no está demostrada.
- Riesgo de fallo por colisión: con la configuración por defecto (chunks de 10 s en lazo abierto) la política dispara el reflejo de 30 N del robot simulado; es obligatorio usar temporal ensembling en bucle cerrado.
- Sesgos conocidos: no documentados, pero al derivar de un dataset sintético pequeño hereda sus sesgos de distribución (posiciones, objetos y condiciones de la simulación).
- Riesgo de alucinación: no aplica en el sentido de texto, pero sí existe riesgo de predicciones de acción fuera de distribución que pueden provocar movimientos erráticos.
- Limitaciones de idioma: no aplica; el modelo no procesa ni genera lenguaje.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia no cubre las dependencias (ResNet-18, LeRobot) ni garantiza idoneidad para aplicaciones físicas.
- Caveat de producción: requiere un entorno de simulación o un robot Franka FR3 con las mismas cámaras y calibración; cualquier cambio en la disposición de sensores invalida las entradas esperadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muacha/act_twin_hang_plastic_mug
- Dataset de entrenamiento: https://huggingface.co/datasets/muacha/stc_twin_hang_plastic_mug_sim50
- LeRobot (librería): https://github.com/huggingface/lerobot
- Paper de ACT (Action Chunking Transformer): https://arxiv.org/abs/2304.13705
- Paper de Diffusion Policy: https://arxiv.org/abs/2303.04137
