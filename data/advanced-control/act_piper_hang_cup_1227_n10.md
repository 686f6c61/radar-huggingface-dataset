# advanced-control/act_piper_hang_cup_1227_n10

## Resumen

`act_piper_hang_cup_1227_n10` es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT) sobre el framework LeRobot de Hugging Face. La desarrolla el usuario `advanced-control` y está pensada para controlar un robot manipulador Piper en la tarea de colgar una taza, a partir de tres cámaras y el estado articular del brazo.

El modelo consume una observación de 7 dimensiones del estado del robot (`observation.state`) y tres imágenes RGB de 3×360×640 (`camera_hand`, `camera_chest`, `camera_top`), y produce una acción de 7 dimensiones (`action`). Con 51.670.663 parámetros y un repositorio de 0,2 GB, es un modelo compacto que puede ejecutarse en hardware de consumo, lo que facilita su despliegue en robots de bajo coste.

Su relevancia radica en que ilustra el flujo completo de LeRobot: dataset de 10 episodios y 4803 fotogramas a 15 FPS, entrenamiento de 100.000 pasos con AdamW y batch 8, y publicación de la política lista para ejecutar con `lerobot-rollout`. Es un caso práctico de imitación de precisión en manipulación, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y predicción de chunks de acción |
| Parametros totales | 51.670.663 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (política de imitación por pasos, sin ventana de contexto textual) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que predice chunks de acción de corta duración en lugar de pasos individuales, lo que reduce el error acumulado en tareas de manipulación. El modelo combina un codificador visual (tres cámaras de 360×640) con un transformer que fusiona las características visuales y el estado articular de 7 dimensiones para generar la acción de 7 dimensiones.

El entrenamiento se realizó con LeRobot 0.6.1 sobre el dataset `advanced-control/piper_hang_cup_1227_n10`: 10 episodios, 4803 fotogramas a 15 FPS, tarea etiquetada como "task". Se usaron 100.000 pasos de entrenamiento, batch size 8, optimizador AdamW, learning rate 1e-05 y semilla 1000. No se documenta el uso de RLHF ni DPO, ya que se trata de aprendizaje supervisado por imitación a partir de datos de teleoperación.

## Capacidades

- Control robótico de manipulación: genera acciones de 7 grados de libertad a partir de observaciones visuales y propioceptivas.
- Predicción de chunks de acción, que mejora la estabilidad en tareas de precisión como colgar una taza.
- Fusión multimodal de tres cámaras (mano, pecho y vista superior) con el estado articular.
- Ejecución en tiempo real mediante `lerobot-rollout` con la estrategia base.
- Entrenamiento reproducible con `lerobot-train` y el dataset asociado.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Automatización de tareas de ensamblaje en línea de producción: la política puede ejecutar la secuencia de colgar una taza en un manipulador Piper, usando las tres cámaras para localizar la pieza y el estado articular para controlar el brazo.
- Investigación en aprendizaje por imitación: sirve como referencia reproducible para comparar variantes de ACT con el mismo dataset y configuración de entrenamiento.
- Prototipado rápido de robots de bajo coste: al tener 51,7 millones de parámetros y 0,2 GB de pesos, puede ejecutarse en una GPU de consumo o incluso en CPU para pruebas de validación.
- Benchmark interno de políticas robóticas: el modelo permite medir tasas de éxito en la tarea "task" y comparar con otras políticas entrenadas sobre el mismo dataset.
- Educación y formación en robótica: el flujo de LeRobot (grabación, entrenamiento, rollout) se puede usar en cursos para enseñar imitación con datos reales.
- Integración en pipelines de laboratorio: la política puede desplegarse con `lerobot-rollout` para ejecutar experimentos repetibles de manipulación con duración configurable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que aún no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 millones de parámetros y pesos safetensors de 0,2 GB, la inferencia en fp32 requeriría aproximadamente 0,2-0,4 GB de VRAM, más el coste de procesar tres imágenes de 360×640.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; modelos como RTX 3060, RTX 4090, A100 o H100 son suficientes, aunque el modelo está sobredimensionado para estas últimas.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores; también es viable en CPU para pruebas lentas.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con soporte para PyTorch y CUDA; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles. El dataset se grabó a 15 FPS, lo que sugiere que la política debe ejecutarse al menos a esa frecuencia para control en tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `advanced-control/act_piper_hang_cup_1227_n10` | 51.670.663 | No disponible | Sin evaluación publicada | Apache 2.0 | Hugging Face (LeRobot) |
| Otras políticas ACT de LeRobot | No disponible | No disponible | Variable según dataset | Apache 2.0 (habitual) | Hugging Face |
| Políticas Diffusion Policy de LeRobot | No disponible | No disponible | Variable según dataset | Apache 2.0 (habitual) | Hugging Face |

No se dispone de datos comparativos detallados de benchmarks entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al entrenarse con 10 episodios de una única tarea, la política puede sobreajustarse a las condiciones específicas de ese dataset.
- Riesgo de alucinación: no aplica en el sentido textual, pero la política puede generar acciones erróneas fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no es un modelo lingüístico; no procesa texto ni instrucciones en lenguaje natural.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del dataset asociado.
- Caveats para producción: la model card no reporta tasa de éxito en robot real; el entrenamiento con solo 10 episodios y 4803 fotogramas es limitado para generalización; se requiere que los nombres de cámara coincidan exactamente con los de entrenamiento (`camera_hand`, `camera_chest`, `camera_top`); la tarea está etiquetada genéricamente como "task", lo que dificulta la trazabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/advanced-control/act_piper_hang_cup_1227_n10
- Dataset: https://huggingface.co/datasets/advanced-control/piper_hang_cup_1227_n10
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Visualizador de dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=advanced-control/piper_hang_cup_1227_n10
