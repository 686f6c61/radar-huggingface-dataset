# Ishaan-codes11/act_combo11_rgb_only

## Resumen

`act_combo11_rgb_only` es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT), publicado en el paper arXiv:2304.13705, y empaquetada con la librería LeRobot de Hugging Face. El modelo lo publica el usuario Ishaan-codes11 y resuelve una tarea concreta de manipulación: coger un vaso de cristal y depositarlo en una zona roja ("Pick up the glass cup and place it in the red area"). No es un modelo de lenguaje: es un controlador visomotor que mapea observaciones (estado articular de 6 dimensiones y dos cámaras RGB de 480x640) a comandos de acción de 6 dimensiones.

El interés técnico está en su carácter de política ACT ligera (51,7 millones de parámetros, repo de 0,2 GB) entrenada sobre un dataset propio de 50 episodios y 14.235 fotogramas a 30 FPS, con 30.000 pasos de entrenamiento y batch de 8. Es un ejemplo típico de imitación de bajo coste para el robot `so_follower` (SO-100/SO-101 de LeRobot), pensado para reproducirse en hardware de sobremesa.

La relevancia es acotada: se trata de un artefacto de investigación reproducido a partir de una receta estándar, sin evaluación publicada ni benchmarks. Resulta útil como referencia de formato, pipeline de entrenamiento y despliegue con `lerobot-rollout`, no como modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con encoder visual y decoder de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de imitación; ventana de observación definida por la configuración ACT, no documentada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF/INT8 publicadas) |
| Idiomas soportados | no aplica (modelo robótico; sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,2 GB) |

## Arquitectura y entrenamiento

ACT es un transformer encoder-decoder que recibe observaciones multimodales (estado articular y hasta dos flujos de imagen) y predice *chunks* de acciones de longitud fija en lugar de pasos individuales, lo que reduce el error de acumulación y estabiliza el control. En esta instancia concreta, la entrada es `observation.state` de forma (6,) más dos cámaras `observation.images.front` y `observation.images.wrist` de (3, 480, 640); la salida es `action` de forma (6,), correspondiente a las 6 articulaciones del robot `so_follower`.

El entrenamiento se realizó con LeRobot 0.6.2 sobre el dataset `Ishaan-codes11/pick_place_glass_cup_combo11_no_pol_20261210`: 50 episodios, 14.235 fotogramas a 30 FPS, una única tarea. Configuración: 30.000 pasos, batch 8, optimizador AdamW, learning rate 1e-05, semilla 1000. No se documenta aumento de datos, regularización ni ajuste fino con RLHF/DPO (no aplica en imitación supervisada). El sufijo "rgb_only" del nombre sugiere que se prescindió de entradas adicionales (por ejemplo, profundidad o estado privilegiado) presentes en variantes previas del mismo autor.

## Capacidades

- Control visomotor de manipulación: genera comandos de 6 dimensiones para el robot `so_follower` a partir de dos vistas RGB.
- Ejecución de una tarea única y específica: coger un vaso de cristal y colocarlo en una zona roja.
- Política de imitación entrenada con teleoperación; no requiere recompensa explícita en tiempo de ejecución.
- Predicción de *chunks* de acciones (propiedad del método ACT), lo que aporta suavidad temporal en la ejecución.
- Integración nativa con el ecosistema LeRobot: `lerobot-rollout` para inferencia y `lerobot-train` para reentrenamiento.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento simbólico, matemáticas, código ni capacidades multilingües.
- No dispone de modo *thinking*, visión general, audio ni generación de texto.

## Casos de uso

- **Automatización de pick-and-place en laboratorio**: ejecutar la tarea "coger vaso y dejarlo en zona roja" con un SO-100/SO-101 equipado con cámara frontal y de muñeca, usando `lerobot-rollout` con `--duration` acotado para evitar ejecuciones indefinidas.
- **Reproducción de experimentos de imitación**: servir como punto de partida para comparar hiperparámetros (pasos, batch, learning rate) sobre el mismo dataset y medir tasas de éxito reales.
- **Base para *fine-tuning* en tareas análogas**: reentrenar con `lerobot-train --policy.type=act` sobre datasets propios de manipulación de objetos similares (vasos, tazas) para adaptar la política a nuevas posiciones o colores de destino.
- **Validación de pipelines de datos teleoperados**: usar el dataset asociado (50 episodios, 14.235 fotogramas) como referencia para comprobar la cadena de grabación, calibración y sincronización de cámaras en LeRobot.
- **Docencia y divulgación en robótica de imitación**: ilustrar el flujo completo grabación → entrenamiento → despliegue con un modelo pequeño (51,7 M de parámetros) que cabe en GPU de consumo.
- **Pruebas de integración de hardware**: verificar el cableado, los índices de cámara y la correspondencia de claves de observación (`observation.images.front`, `observation.images.wrist`) antes de escalar a políticas más complejas.
- **Evaluación de robustez frente a cambios de iluminación o posición**: al no haber métricas publicadas, el modelo puede usarse como sujeto de pruebas controladas para medir degradación fuera de distribución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No se dispone de tasas de éxito en robot real, ni de comparaciones con otras políticas sobre el mismo dataset.

## Requisitos de hardware

- **VRAM estimada para inferencia**: el modelo tiene 51,7 M de parámetros; en fp32 ocupa aproximadamente 0,2 GB de pesos, y en fp16/bf16 en torno a 0,1 GB. Sumando activaciones y buffers de imagen (dos flujos de 3x480x640), la inferencia cabe holgadamente en 1-2 GB de VRAM.
- **GPU recomendadas**: cualquier GPU con al menos 4 GB, incluidas NVIDIA RTX 3060, RTX 4060, RTX 4090; también A100/H100 si se comparte con otros procesos.
- **Cabe en GPU de consumo**: sí, en la práctica totalidad de GPU consumer modernas; incluso podría ejecutarse en CPU para inferencia a baja frecuencia, aunque no se documenta latencia.
- **Opciones de despliegue**: `lerobot-rollout` (CLI oficial), scripts de LeRobot en Python; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a políticas robóticas).
- **Latencia y throughput estimados**: no disponibles. El control se ejecuta a 30 FPS según la configuración del dataset, pero no se publica latencia medida ni tiempo por chunk.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_combo11_rgb_only (este) | 51,7 M | estado (6,) + 2 imágenes 480x640 | pick-and-place de vaso | Apache 2.0 | Hugging Face, 0 descargas |
| Políticas ACT de referencia de LeRobot (p. ej. `lerobot/act_aloha_*`) | ~50 M (similar) | estado + cámaras | tareas ALOHA / SO-100 | Apache 2.0 | Hugging Face |
| Diffusion Policy (Chi et al., 2023) | variable, típicamente decenas de M | estado + imágenes | manipulación diversa | MIT/Apache según implementación | Repos públicos y LeRobot |
| VQ-BeT (Lee et al., 2024) | variable | estado + imágenes | manipulación | MIT (implementación) | Repos públicos |

La comparación cuantitativa de rendimiento no está disponible: ninguna de las alternativas se ha evaluado sobre el mismo dataset `pick_place_glass_cup_combo11_no_pol_20261210`, y este modelo carece de métricas publicadas.

## Limitaciones y advertencias

- **Sin evaluación**: no hay tasas de éxito ni pruebas en robot real documentadas; el rendimiento en producción es desconocido.
- **Sobreajuste probable**: 50 episodios y 14.235 fotogramas son un volumen reducido; la política puede fallar ante cambios de iluminación, posición del vaso, color de la zona destino o presencia de distractores.
- **Tarea única**: solo ejecuta "Pick up the glass cup and place it in the red area"; no generaliza a otras instrucciones ni objetos.
- **Dependencia de hardware**: entrenada para `so_follower` con cámaras `front` y `wrist`; requiere calibración y correspondencia exacta de claves de observación.
- **Riesgo de alucinación**: no aplica en el sentido lingüístico, pero sí existe riesgo de acciones erráticas fuera de distribución que pueden dañar objetos frágiles (vaso de cristal) o el robot.
- **Licencia**: Apache 2.0 permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte; conviene conservar la atribución del paper ACT y de LeRobot.
- **Sesgos**: no documentados; el dataset refleja una única configuración física y un operador humano, por lo que puede heredar sesgos de posicionamiento y velocidad.
- **Caveat de producción**: al no haber validación, no se recomienda su despliegue en entornos no controlados sin una fase previa de pruebas y, preferiblemente, reentrenamiento con datos propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ishaan-codes11/act_combo11_rgb_only
- Dataset de entrenamiento: https://huggingface.co/datasets/Ishaan-codes11/pick_place_glass_cup_combo11_no_pol_20261210
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Ishaan-codes11/pick_place_glass_cup_combo11_no_pol_20261210
- Paper ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
