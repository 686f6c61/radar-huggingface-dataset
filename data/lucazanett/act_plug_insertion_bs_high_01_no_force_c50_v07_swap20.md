# lucazanett/act_plug_insertion_bs_high_01_no_force_c50_v07_swap20

## Resumen

`act_plug_insertion_bs_high_01_no_force_c50_v07_swap20` es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT) y publicada en el Hub mediante la librería LeRobot. El modelo ha sido desarrollado por el usuario `lucazanett` y resuelve una tarea concreta de manipulación: coger un cargador e insertarlo en la toma central. En lugar de predecir una sola acción por paso, ACT predice fragmentos cortos de acciones (chunks), lo que reduce el error de composición y mejora la estabilidad en tareas de precisión como la inserción de conectores.

La política opera sobre el robot `hrii_panda` con dos cámaras RGB (`behind_rgb` y `wrist_rgb`) a 480x640 y un vector de estado de 12 dimensiones, y produce un vector de acción de 10 dimensiones. Se entrenó con 100 episodios y 72.428 fotogramas a 50 FPS del dataset `lucazanett/plug_insertion_bs_high_01_clean`, durante 400.000 pasos con batch de 8 y optimizador AdamW. El repositorio ocupa 0,2 GB y contiene 51.627.658 parámetros en formato safetensors.

Su relevancia es acotada pero clara: es un ejemplo reproducible de extremo a extremo de aprendizaje por imitación en robótica real con LeRobot 0.7.0, útil para quien quiera replicar el pipeline de entrenamiento, evaluar variantes de ACT o comparar configuraciones de datos (el nombre sugiere una variante sin señal de fuerza y con `swap20`) antes de desplegar una política propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de chunks de acción |
| Parametros totales | 51.627.658 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Librería | lerobot |
| Tipo de robot | hrii_panda |
| Cámaras | behind_rgb, wrist_rgb |
| Entrada observación.state | STATE (12,) |
| Entrada visual | VISUAL (3, 480, 640) x 2 cámaras |
| Salida action | ACTION (10,) |
| Tarea | "Pick up the charger and insert it in the middle socket." |
| Dataset de entrenamiento | lucazanett/plug_insertion_bs_high_01_clean (100 episodios, 72.428 fotogramas, 50 FPS) |
| Pasos de entrenamiento | 400.000 |
| Batch size | 8 |
| Optimizador | AdamW |
| Learning rate | 1e-05 |
| Seed | 1000 |
| Versión de LeRobot | 0.7.0 |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que predice chunks de acciones de longitud fija en lugar de acciones individuales. La arquitectura combina un codificador visual (procesa las dos imágenes RGB de 480x640) con un transformer que fusiona las representaciones visuales con el vector de estado proprioceptivo de 12 dimensiones, y un decodificador que emite el chunk de acciones de 10 dimensiones. Al predecir varios pasos de acción de una vez, el modelo mitiga el problema de acumulación de errores típico de las políticas paso a paso, algo especialmente crítico en tareas de inserción con tolerancias milimétricas.

El entrenamiento se realizó con teleoperación como fuente de datos: 100 episodios y 72.428 fotogramas a 50 FPS de la tarea de inserción del cargador. Se ejecutaron 400.000 pasos con batch de 8, AdamW y learning rate de 1e-05, semilla 1000 y LeRobot 0.7.0. El nombre del repositorio indica que esta variante no usa señal de fuerza (`no_force`), emplea una configuración `c50` y una variante `swap20`; el autor no documenta en la model card el significado exacto de estos sufijos ni detalles adicionales sobre aumento de datos o composición del dataset. No se especifica si hubo etapas de RL o ajuste fino posterior; el método es puramente de imitación supervisada.

## Capacidades

- Control robótico de manipulación: genera comandos de acción de 10 dimensiones para el robot `hrii_panda` a partir de observaciones visuales y proprioceptivas.
- Percepción visual multimodal: procesa simultáneamente dos cámaras RGB (`behind_rgb` y `wrist_rgb`) a 480x640.
- Predicción de chunks de acción: emite secuencias cortas de acciones en lugar de pasos individuales, lo que mejora la estabilidad en tareas de precisión.
- Ejecución de una tarea específica: "Pick up the charger and insert it in the middle socket."
- Integración con LeRobot: compatible con `lerobot-rollout` para ejecución en robot real y `lerobot-train` para reentrenamiento.
- No dispone de generación de texto, razonamiento lingüístico, código, matemáticas, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Inserción de conectores en línea de montaje: la política ejecuta la secuencia completa de coger el cargador e insertarlo en la toma central, aprovechando la predicción de chunks para mantener precisión en la fase de inserción, donde los errores de un solo paso se acumulan.
- Banco de pruebas para reproducir ACT con LeRobot: sirve como referencia reproducible (dataset, hiperparámetros, seed y versión de LeRobot documentados) para validar el pipeline `lerobot-train` y `lerobot-rollout` en un entorno propio.
- Estudio comparativo de variantes de datos: el sufijo `no_force` y `swap20` en el nombre permite comparar esta política frente a otras variantes del mismo autor con y sin señal de fuerza, o con distintas estrategias de aumento de datos.
- Investigación en aprendizaje por imitación: caso de estudio para analizar el efecto del chunking en tareas de contacto con tolerancias estrechas, comparando curvas de éxito con políticas paso a paso.
- Base para ajuste fino en tareas análogas: al estar entrenada sobre un robot `hrii_panda` con dos cámaras, puede servir como inicialización para tareas de inserción similares (conectores, clavijas, piezas) recogiendo nuevos episodios de teleoperación.
- Evaluación de infraestructura de inferencia robótica: el tamaño moderado (51,6 M de parámetros, 0,2 GB) permite medir latencia y throughput en GPU de consumo y en estaciones de trabajo con GPU de datacenter antes de escalar a políticas mayores.
- Demostración educativa: ejemplo completo y autocontenido de un flujo de aprendizaje por imitación en robótica real, desde la grabación con teleoperación hasta el despliegue con `lerobot-rollout`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No hay tasas de éxito en robot real, número de ensayos ni condiciones de evaluación documentadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,6 M de parámetros en safetensors (0,2 GB de repositorio) la huella de pesos es inferior a 1 GB en FP32, y el consumo real vendrá dominado por el procesamiento de las dos imágenes de 480x640 y las activaciones del transformer.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos 4-8 GB de VRAM debería poder ejecutar la política, pero el autor no publica requisitos.
- GPU de consumo: previsiblemente compatible con RTX 3060, RTX 4060, RTX 4090 y similares, aunque no está confirmado por el autor.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base` y `--policy.path`), con soporte de dispositivo CUDA mediante `--policy.device=cuda` en entrenamiento. No se documentan exportaciones a ONNX, TensorRT ni otros runtimes.
- Latencia y throughput estimados: no disponible. La frecuencia de captura del dataset es de 50 FPS, pero no se publica la latencia de inferencia en hardware concreto.
- Requisitos de robot: robot `hrii_panda` con dos cámaras configuradas con nombres que coincidan con las claves de observación (`behind_rgb` y `wrist_rgb`), puerto de robot y índices de cámara propios.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. La model card no cita alternativas ni resultados frente a otras políticas. Como referencia metodológica, el propio autor del método ACT (paper arXiv:2304.13705) publica políticas ACT para tareas de manipulación, pero no se aportan datos comparativos en este repositorio.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_plug_insertion_bs_high_01_no_force_c50_v07_swap20 | 51.627.658 | no aplica | no disponible | no disponible | Hugging Face (LeRobot) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sin evaluación publicada: no hay tasas de éxito en robot real, por lo que no se puede afirmar su fiabilidad en producción.
- Tarea única y muy específica: entrenada exclusivamente para "Pick up the charger and insert it in the middle socket"; no generaliza a otras tareas sin reentrenamiento.
- Dependencia del hardware exacto: asume robot `hrii_panda`, dos cámaras con nombres `behind_rgb` y `wrist_rgb`, resolución 480x640 y un vector de estado de 12 dimensiones; cambios de cámara, calibración o robot degradan el rendimiento.
- Sin señal de fuerza: el sufijo `no_force` indica que la política no usa realimentación de fuerza, lo que puede limitar la robustez en inserciones con contacto.
- Licencia no especificada: la model card marca la licencia como "[More Information Needed]"; no se puede asumir uso comercial sin confirmación del autor.
- Dataset pequeño: 100 episodios y 72.428 fotogramas; la cobertura de posiciones, iluminación y distracciones es limitada y no se documenta variabilidad.
- Riesgo de sobreajuste al entorno de grabación: sin datos de aumento ni evaluación en condiciones nuevas, el éxito fuera del entorno de entrenamiento es incierto.
- Sin soporte lingüístico ni de razonamiento: no es un modelo de lenguaje y no debe usarse para tareas de texto, código o agentes.
- Documentación incompleta: no se detallan el significado de `c50` y `swap20`, la composición del dataset ni los requisitos de hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lucazanett/act_plug_insertion_bs_high_01_no_force_c50_v07_swap20
- Dataset de entrenamiento: https://huggingface.co/datasets/lucazanett/plug_insertion_bs_high_01_clean
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=lucazanett/plug_insertion_bs_high_01_clean
- Paper de ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de rollout e inferencia: https://huggingface.co/docs/lerobot/main/en/inference
