# lucazanett/pi05_wiping_adapt_c50

## Resumen

`lucazanett/pi05_wiping_adapt_c50` es un fine-tune de política robótica del modelo Vision-Language-Action π₀.₅ (Pi05) de Physical Intelligence, adaptado a la librería LeRobot de Hugging Face. El autor, `lucazanett`, lo ha entrenado sobre el modelo base `lerobot/pi05_base` para ejecutar una tarea concreta: limpiar una pizarra blanca ("Wipe the white board clean.") con un robot `hrii_panda` equipado con dos cámaras (`behind_rgb` y `wrist_rgb`).

El modelo consume tres imágenes RGB de 224×224 píxeles y un vector de estado de 32 dimensiones, y produce un vector de acción de 11 dimensiones. Con 4.143.404.816 parámetros totales (aproximadamente 4,1 mil millones) y un repositorio de 9,4 GB en formato safetensors, es una política de imitación entrenada con 30.000 pasos sobre un dataset propio de 101 episodios y 157.375 frames a 50 FPS.

Su relevancia radica en que demuestra el flujo completo de fine-tuning de un VLA de última generación en LeRobot: un modelo base preentrenado por Physical Intelligence, adaptado con datos propios y desplegable mediante `lerobot-rollout`. Es, sin embargo, un modelo muy especializado y con cero descargas y cero likes en el momento de la consulta, por lo que debe tratarse como un experimento reproducible más que como un artefacto listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) π₀.₅ (Pi05), implementación LeRobot adaptada de OpenPI |
| Parametros totales | 4.143.404.816 (~4,1 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (el modelo no es de texto libre; la tarea se especifica en inglés) |
| Licencia | gemma |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

El modelo es un VLA basado en π₀.₅ (Pi05) de Physical Intelligence, diseñado para generalización en entornos abiertos. La implementación utilizada proviene del repositorio OpenPI de Physical Intelligence, adaptada a LeRobot. La política recibe observaciones multimodales (tres vistas RGB de 224×224 y un vector de estado de 32 dimensiones) y emite acciones continuas de 11 dimensiones, lo que es típico de un brazo robótico con pinza y articulaciones.

El fine-tuning se realizó sobre el dataset `lucazanett/wiping_policy_adaptive_01`, con 101 episodios, 157.375 frames y una tasa de 50 FPS, para la tarea "Wipe the white board clean.". La configuración de entrenamiento fue: 30.000 pasos, batch size 8, optimizador AdamW, learning rate 2,5e-05, semilla 1000 y LeRobot 0.7.0. No se documenta el número de tokens de entrenamiento ni si hubo etapas de RLHF o DPO; al tratarse de una política de imitación, lo esperable es aprendizaje supervisado por imitación, aunque esto no se explicita en la model card. Tampoco se detallan innovaciones técnicas específicas del fine-tune (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Control robótico de manipulación: genera acciones de 11 dimensiones para un robot `hrii_panda` a partir de observaciones visuales y de estado.
- Percepción visual multi-cámara: procesa tres vistas RGB simultáneas (`base_0_rgb`, `left_wrist_0_rgb`, `right_wrist_0_rgb`) de 224×224.
- Ejecución de una tarea específica: limpiar una pizarra blanca, condicionada por el texto de tarea "Wipe the white board clean.".
- Política de imitación: reproduce comportamientos aprendidos de demostraciones humanas (101 episodios).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, razonamiento textual, matemáticas, generación de código ni capacidades multilingües: es un modelo de acción, no un modelo de lenguaje conversacional.
- No se documenta modo de razonamiento (thinking) ni capacidades de audio.

## Casos de uso

- Limpieza automatizada de pizarras en entornos de laboratorio o aula: el modelo ejecuta la tarea "Wipe the white board clean." sobre un robot `hrii_panda` con dos cámaras, usando `lerobot-rollout` con `--strategy.type=base` y una duración configurable (por ejemplo, 60 segundos).
- Reproducción de experimentos de imitación: sirve como referencia para validar el pipeline de LeRobot (grabación de datos, entrenamiento y despliegue) con un dataset pequeño de 101 episodios.
- Punto de partida para fine-tuning adicional: al estar construido sobre `lerobot/pi05_base`, se puede reentrenar con `lerobot-train` sobre nuevos datasets para otras tareas de manipulación.
- Investigación en generalización de políticas VLA: permite estudiar cómo un modelo base de Physical Intelligence se adapta a una tarea concreta con pocos datos y comparar configuraciones de entrenamiento (pasos, batch, learning rate).
- Benchmark interno de infraestructura robótica: útil para medir latencia y throughput de inferencia de un VLA de ~4,1 mil millones de parámetros en el hardware disponible antes de escalar a tareas más complejas.
- Docencia y formación en robótica de imitación: ejemplo completo y reproducible de una política entrenada con LeRobot 0.7.0, con configuración de entrenamiento y comandos de despliegue documentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No hay tasas de éxito en robot real ni comparaciones numéricas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con ~4,1 mil millones de parámetros en safetensors (repo de 9,4 GB), la inferencia en precisión completa requiere del orden de 8-10 GB de VRAM solo para pesos, más overhead de activaciones y de las tres cámaras; en cuantización de 8 bits o 4 bits el requisito bajaría, pero no se documentan cuantizaciones soportadas.
- GPU recomendadas: no disponible en la model card. Por tamaño, cabría esperar GPU de gama alta (A100, H100, RTX 4090) para inferencia en precisión completa; no hay datos oficiales que lo confirmen.
- ¿Cabe en GPU de consumo? No confirmado. Un modelo de ~4,1 mil millones de parámetros en fp16 ocupa ~8,3 GB, lo que en teoría cabría en una RTX 4090 (24 GB) o similar, pero no hay validación publicada.
- Opciones de despliegue: `lerobot-rollout` (estrategia `base`) es el método documentado; también `lerobot-train` para reentrenamiento. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no son adecuados para un modelo de acción robótica.
- Latencia y throughput estimados: no disponible. La tasa de entrenamiento fue de 50 FPS en el dataset, pero no se reporta latencia de inferencia en robot.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `lucazanett/pi05_wiping_adapt_c50` | ~4,1 mil millones | no disponible | sin evaluación publicada | gemma | Hugging Face, 0 descargas, 0 likes |
| `lerobot/pi05_base` | no disponible en la información | no disponible | no disponible | no disponible en la información | Hugging Face (modelo base) |
| Otras políticas LeRobot (p. ej. ACT, Diffusion Policy) | no disponible en la información | no disponible | no disponible | no disponible en la información | Hugging Face / LeRobot |

La comparación cuantitativa no es posible con los datos proporcionados: no hay benchmarks ni especificaciones de los modelos alternativos en la información disponible. La única comparación directa documentada es que este modelo es un fine-tune de `lerobot/pi05_base`, por lo que hereda su arquitectura y licencia.

## Limitaciones y advertencias

- Modelo altamente especializado: solo se ha entrenado para la tarea "Wipe the white board clean." con un robot `hrii_panda` y dos cámaras concretas; no generaliza a otras tareas ni a otros robots sin reentrenamiento.
- Sin evaluación publicada: no hay tasas de éxito en robot real, por lo que se desconoce su fiabilidad en producción.
- Riesgo de alucinación motora: como toda política de imitación, puede producir acciones fuera de distribución ante objetos, iluminación o posiciones no vistas en el dataset de 101 episodios.
- Dependencia de la configuración de sensores: las claves de observación (`base_0_rgb`, `left_wrist_0_rgb`, `right_wrist_0_rgb`) y el vector de estado de 32 dimensiones deben coincidir exactamente con las del entrenamiento; un desajuste invalida la política.
- Licencia `gemma`: impone restricciones de uso comercial y obligaciones de atribución; conviene revisar los términos de la licencia Gemma antes de cualquier despliegue productivo.
- Idiomas: no se documenta soporte multilingüe; la tarea se especifica en inglés.
- Madurez: 0 descargas y 0 likes en el Hub, creado y actualizado el mismo día (15 de diciembre de 2026); se trata de un artefacto experimental sin validación comunitaria.
- Tamaño del repositorio: 9,4 GB, lo que exige espacio en disco y ancho de banda considerables para su descarga y despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lucazanett/pi05_wiping_adapt_c50
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/lucazanett/wiping_policy_adaptive_01
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=lucazanett/wiping_policy_adaptive_01
- Blog de π₀.₅ (Physical Intelligence): https://www.physicalintelligence.company/blog/pi05
- Guía de LeRobot para pi05: https://huggingface.co/docs/lerobot/main/en/pi05
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
