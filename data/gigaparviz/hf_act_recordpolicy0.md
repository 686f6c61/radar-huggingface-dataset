# GIGAParviz/hf_act_recordpolicy0

## Resumen
`GIGAParviz/hf_act_recordpolicy0` es una política de robótica entrenada mediante imitación con el método Action Chunking with Transformers (ACT), un enfoque que predice bloques de acciones a corto plazo en lugar de pasos individuales. Lo publica el usuario GIGAParviz en Hugging Face Hub usando la librería LeRobot de Hugging Face, y se entrena a partir de datos de demostración teleoperada del conjunto `lerobot/aloha_sim_transfer_cube_human`. Su tarea declarada es «Pick up the cube with the right arm and transfer it to the left arm.»

La política toma una imagen de cámara superior (`top`, 3×480×640) y un vector de estado de 14 dimensiones, y emite un vector de acción de 14 dimensiones, ambos asociados al robot ALOHA simulado. El checkpoint cuenta con 51.685.006 parámetros y pesa 0,2 GB en el repositorio, lo que permite ejecutarlo en GPU de consumo e incluso en varios entornos basados en PyTorch.

Es relevante como ejemplo operativo del formato de políticas de LeRobot: un artefacto reproducible, entrenado con 1.000 pasos, lote de 8 y tasa de aprendizaje 1e-5, listo para rollout real o simulado mediante los comandos `lerobot-rollout` y `lerobot-train`. No obstante, se trata de un entrenamiento muy corto y sin evaluación publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con ACT (Action Chunking with Transformers), política de imitación con codificador visual y decodificador de acciones |
| Parametros totales | 51.685.006 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (política de robótica; entrada de observación, no secuencia de texto) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en safetensors sin cuantización declarada |
| Idiomas soportados | No disponible (modelo de robótica, sin capacidades de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento
ACT es un método de aprendizaje por imitación que predice un fragmento de acciones (chunk) por observación en lugar de una única acción, lo que reduce el compuesto de errores en tareas manipulativas. La política consume la imagen de la cámara `top` (3×480×640) y `observation.state` (14,), y produce `action` (14,). El repositorio declara 51.685.006 parámetros en formato safetensors, gestionados por la librería LeRobot 0.7.2.

El entrenamiento se realizó sobre el dataset `lerobot/aloha_sim_transfer_cube_human`, con 50 episodios, 20.000 fotogramas y 50 FPS, correspondiente a la tarea «Pick up the cube with the right arm and transfer it to the left arm.». La configuración registrada es de 1.000 pasos, lote de 8, optimizador AdamW, tasa de aprendizaje 1e-5 y semilla 1000. No se informa de fases de refuerzo, DPO, RLHF ni de una evaluación adicional del checkpoint.

## Capacidades
- Generación de trayectorias de acción de 14 dimensiones para el robot ALOHA a partir de observaciones visuales y de estado.
- Política de imitación entrenada para una única tarea: recoger un cubo con el brazo derecho y transferirlo al izquierdo.
- Predicción de bloques de acciones (action chunking) para reducir el error acumulado en manipulación.
- Integración con LeRobot mediante `lerobot-rollout` (ejecución) y `lerobot-train` (reentrenamiento o fine-tuning).
- Entrada visual de una cámara (`observation.images.top`) con resolución 480×640.
- Sin capacidades de lenguaje, diálogo, tool calling ni razonamiento simbólico.

## Casos de uso
- Rollout en simulación ALOHA: ejecutar la política sobre el entorno `aloha_sim_transfer_cube_human` con `lerobot-rollout` para comprobar el comportamiento del checkpoint antes de llevarlo a hardware real.
- Validación de formatos de dataset de LeRobot: usar el modelo como referencia para verificar la consistencia entre las entradas (`observation.images.top`, `observation.state`) y las salidas (`action`) esperadas.
- Tarea heredada: ejecutar transferencia de un cubo entre brazos cuando la geometría y la iluminación coinciden con el dataset de entrenamiento, o como línea base con 50 episodios y 20.000 fotogramas.
- Reentrenamiento a mayor escala: partir del checkpoint y lanzar `lerobot-train` con más pasos (frente al 1.000 de este) para comparar curvas de aprendizaje.
- Servicio de inferencia local en GPU de consumo: el tamaño de 51,7 millones de parámetros (0,2 GB) permite servir la política junto al simulador en una única GPU.
- Base para evaluación comparativa de métodos de imitación: comparar ACT frente a difusión de políticas u otros métodos con el mismo dataset y la misma configuración de entrenamiento.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explícitamente que «No evaluation results have been provided for this policy yet.», por lo que no se dispone de tasas de éxito, errores de posición ni métricas comparativas.

## Requisitos de hardware
- VRAM estimada para inferencia: muy reducida (menos de 1 GB por el tamaño del checkpoint, 0,2 GB en disco con 51,7 millones de parámetros). El consumo real dependerá más del simulador o del stack de cámaras que de la propia política.
- GPU recomendadas: cualquier GPU con CUDA, incluidas RTX 3060, RTX 4090, A100 o H100; el modelo es pequeño, por lo que no requiere aceleradores de centro de datos.
- Cabe en GPU de consumo: sí, holgadamente, en cualquier tarjeta con al menos 1 GB de VRAM efectiva y soporte de PyTorch.
- Opciones de despliegue: `lerobot-rollout` como vía principal; inferencia directa con PyTorch sobre los pesos safetensors. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; dependen de la resolución 480×640, del bucle de control del robot y del hardware utilizado.

## Comparativa con modelos similares
No se dispone de comparativas publicadas en la información proporcionada. Alternativas del ecosistema LeRobot como otras políticas ACT del Hub o políticas de difusión entrenadas sobre el mismo dataset podrían servir como referencia, pero no se especifican sus especificaciones o resultados en la información disponible.

## Limitaciones y advertencias
- Sin evaluación publicada: la tarjeta no reporta tasas de éxito, por lo que no hay evidencia de comportamiento fuera del conjunto de entrenamiento.
- Entrenamiento muy corto (1.000 pasos, lote 8) sobre 50 episodios: es probable que la política no haya convergido; se trata de un punto de partida más que de un modelo listo para producción.
- Tarea única y dominio estrecho: solo «recoger el cubo con el brazo derecho y transferirlo al brazo izquierdo» con el robot ALOHA simulado y cámara `top`.
- Dependencia de la configuración de observación: la política espera las claves y dimensiones exactas del checkpoint (`observation.images.top` a 480×640 y `observation.state` de 14 elementos); variaciones de cámara, iluminación u objeto no están cubiertas.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribución; hay que contactar con el autor antes de usarla en producción.
- Sesgos y alucinación: no aplica el comportamiento de alucinación lingüística, pero sí la alta sensibilidad al dominio visual de entrenamiento, que es el riesgo equivalente a sesgos en modelos generativos.
- Sin soporte de idiomas: no es un modelo de lenguaje y no debe esperarse capacidad multilingüe ni de diálogo.
- Estado del repositorio y trazabilidad: creado y actualizado el 2026-12-30 con 0 descargas y 0 likes; se recomienda verificar el contenido de los pesos y comparar el hash con la versión de entrenamiento usando LeRobot 0.7.2.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/GIGAParviz/hf_act_recordpolicy0
- Dataset de entrenamiento: https://huggingface.co/datasets/lerobot/aloha_sim_transfer_cube_human
- Artículo ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de la CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualización del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=lerobot/aloha_sim_transfer_cube_human
