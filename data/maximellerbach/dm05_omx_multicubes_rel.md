# maximellerbach/dm05_omx_multicubes_rel

## Resumen

DM05 es un modelo Vision-Language-Action (VLA) desarrollado por Dexmal para el control de robots. El repositorio `maximellerbach/dm05_omx_multicubes_rel` es un fine-tuning de ese modelo base, entrenado con LeRobot 0.6.2 sobre un dataset propio de 176 episodios y 137.392 fotogramas a 30 FPS para una única tarea de manipulación: recoger cubos y colocarlos uno a uno en una zona azul. El modelo consume observaciones de cámara (muñeca y cenital), el estado del robot y una instrucción en lenguaje natural, y produce chunks de acciones continuas mediante un experto de acciones con flow matching.

El checkpoint contiene 5.157.859.728 parámetros en formato safetensors y ocupa 55,9 GB en el repositorio, lo que refleja que se distribuyen los pesos del VLA completo aunque el fine-tuning se haya hecho sobre un robot concreto (`omx_follower`). La entrada de estado y la salida de acción son vectores de 6 dimensiones, y las cámaras trabajan a 480x640 píxeles.

Es relevante ahora porque ejemplifica el flujo actual de LeRobot para adaptar modelos VLA de propósito general a tareas concretas de imitación con pocos datos (176 episodios), aunque la ausencia de evaluación publicada y el número reducido de descargas (9) indican que se trata de un artefacto experimental, no de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) con experto de acciones por flow matching |
| Parametros totales | 5.157.859.728 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las instrucciones de tarea se proporcionan en texto; el dataset usa una instrucción en inglés) |
| Licencia | gemma |
| Formato de pesos | safetensors |
| Modelo base | Dexmal/DM05 |
| Libreria | lerobot 0.6.2 |
| Tipo de robot | omx_follower |
| Camaras | wrist, top |
| Entrada de estado | observation.state, shape (6,) |
| Salida de accion | action, shape (6,) |
| Resolucion de imagen | 3x480x640 por camara |
| Tamano del repositorio | 55,9 GB |
| Dataset de entrenamiento | maximellerbach/omx_multicubes (176 episodios, 137.392 fotogramas, 30 FPS) |
| Tarea | "pick all the cubes and place them one by one in the blue square" |
| Pasos de entrenamiento | 10.000 |
| Batch size | 4 |
| Optimizador | adamw |
| Learning rate | 2,5e-05 |
| Semilla | 1000 |

## Arquitectura y entrenamiento

El modelo sigue el paradigma VLA: un codificador visual y de lenguaje procesa las observaciones de las cámaras `wrist` y `top` junto con la instrucción textual, y un experto de acciones basado en flow matching genera chunks de acciones continuas de 6 dimensiones condicionados por el estado del robot. La model card no detalla la composición exacta del backbone (número de capas, dimensión oculta, tokenizador visual) ni el número de tokens de entrenamiento del modelo base; esa información corresponde al modelo original `Dexmal/DM05`, no a este fine-tuning.

El entrenamiento es de imitación supervisada sobre el dataset `maximellerbach/omx_multicubes`, con 10.000 pasos, batch de 4, AdamW y learning rate 2,5e-05, partiendo de los pesos de `Dexmal/DM05`. No se menciona RLHF, DPO ni ninguna fase de alineación adicional. El sufijo `_rel` en el nombre del repositorio sugiere el uso de acciones relativas, pero la model card no lo confirma explícitamente.

## Capacidades

- Control robótico de manipulación: predice acciones continuas de 6 dimensiones a partir de observaciones visuales y de estado.
- Condicionamiento por lenguaje natural: la política acepta una instrucción de tarea en texto ("pick all the cubes and place them one by one in the blue square").
- Percepción multi-cámara: procesa simultáneamente dos flujos visuales (muñeca y cenital) a 480x640.
- Generación de chunks de acciones mediante flow matching, adecuada para control a 30 FPS.
- Fine-tuning sobre un robot específico (`omx_follower`), lo que limita su uso directo a esa morfología.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento general ni otras modalidades (audio, vídeo) en la información disponible.

## Casos de uso

- Recogida y clasificación de cubos en laboratorio: el modelo ejecuta la tarea de pick-and-place para la que fue entrenado, colocando cubos uno a uno en una zona azul; es adecuado como referencia de reproducibilidad en experimentos de imitación.
- Base para fine-tuning en nuevas tareas de manipulación: sirve como punto de partida con `lerobot-train --policy.path=Dexmal/DM05` o desde este checkpoint para tareas similares con el mismo robot `omx_follower`.
- Evaluación de pipelines LeRobot: útil para validar el flujo completo de grabación de datos, entrenamiento y despliegue con `lerobot-rollout` en un entorno controlado.
- Benchmark interno de imitación con pocos datos: con 176 episodios y 10.000 pasos, permite estudiar la curva de aprendizaje y el sobreajuste en políticas VLA pequeñas.
- Docencia y demostraciones de VLA: el comando de rollout documentado facilita reproducir una política entrenada en hardware asequible.
- Investigación en percepción multi-cámara: permite analizar la contribución de las vistas de muñeca y cenital en tareas de manipulación con oclusiones.
- No se recomienda para aplicaciones de producción sin una evaluación de tasa de éxito en el robot real, que no está publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye una sección de evaluación vacía con la nota "No evaluation results have been provided for this policy yet", por lo que no existen tasas de éxito ni comparaciones numéricas verificables.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 5.157.859.728 parámetros, en FP16 se requieren aproximadamente 10,3 GB solo para pesos, más el coste de activaciones y del codificador visual; en FP32 serían unos 20,6 GB.
- GPU recomendadas: no especificadas por el autor. Por tamaño, una GPU con 16-24 GB (RTX 4090, A5000, L4) es un punto de partida razonable para FP16, y A100/H100 para entrenamiento o lotes mayores.
- Cabe en GPU de consumo: previsiblemente sí en RTX 4090 (24 GB) y RTX 3090 (24 GB) en FP16; en GPUs de 12 GB requeriría cuantización, no documentada.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución en robot, `lerobot-train` para reentrenamiento). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para un VLA de control robótico.
- Latencia y throughput: no disponibles. El control opera a 30 FPS en la captura de datos, pero no se publica la latencia de inferencia por chunk de acciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| maximellerbach/dm05_omx_multicubes_rel | 5.157.859.728 | no disponible | Manipulación pick-and-place con `omx_follower` | gemma | Hugging Face, 9 descargas |
| Dexmal/DM05 (base) | no disponible | no disponible | VLA general para control robótico | no disponible en la información | Hugging Face |
| Políticas LeRobot tipo ACT/Diffusion | no disponible | no disponible | Imitación robótica por tarea | según implementación | Hugging Face / GitHub |

La comparación cuantitativa con alternativas no está disponible: no hay benchmarks publicados de este checkpoint ni datos de rendimiento del modelo base en la información proporcionada.

## Limitaciones y advertencias

- Sin evaluación publicada: no hay tasa de éxito en robot real, por lo que se desconoce su fiabilidad fuera del dataset de entrenamiento.
- Especialización extrema: entrenado para una única tarea y un único tipo de robot (`omx_follower`) con dos cámaras concretas; no generaliza a otras morfologías ni configuraciones de sensores sin reentrenamiento.
- Dataset pequeño: 176 episodios y 10.000 pasos de entrenamiento con batch 4 aumentan el riesgo de sobreajuste y de baja robustez ante cambios de iluminación, posiciones de objetos o distracciones.
- Riesgo de alucinación de acciones: como política de imitación, puede producir secuencias de acción plausibles pero incorrectas ante observaciones fuera de distribución, sin mecanismo de verificación.
- Idiomas: no se declaran idiomas soportados; la instrucción de entrenamiento está en inglés y no hay evidencia de funcionamiento con instrucciones en castellano.
- Licencia `gemma`: impone las condiciones de la licencia Gemma, que incluyen restricciones de uso (por ejemplo, políticas de uso aceptable) y obligaciones de atribución; conviene revisarlas antes de cualquier uso comercial.
- Repositorio de gran tamaño (55,9 GB), lo que dificulta su descarga y almacenamiento en entornos con recursos limitados.
- Sin información sobre sesgos: no se documentan sesgos conocidos, pero al ser un modelo visual puede heredar sesgos de los datos de preentrenamiento del modelo base.
- Advertencia de producción: no debe desplegarse en entornos físicos sin supervisión y sin pruebas de seguridad en el robot real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maximellerbach/dm05_omx_multicubes_rel
- Modelo base DM05: https://huggingface.co/Dexmal/DM05
- Dataset de entrenamiento: https://huggingface.co/datasets/maximellerbach/omx_multicubes
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=maximellerbach/omx_multicubes
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía LeRobot para DM05: https://huggingface.co/docs/lerobot/main/en/dm05
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference
