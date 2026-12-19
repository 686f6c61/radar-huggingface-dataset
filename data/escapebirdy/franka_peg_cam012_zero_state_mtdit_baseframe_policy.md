# escapebirdy/franka_peg_cam012_zero_state_mtdit_baseframe_policy

## Resumen

`escapebirdy/franka_peg_cam012_zero_state_mtdit_baseframe_policy` es una política de robótica entrenada con LeRobot y publicada en Hugging Face por el usuario escapebirdy. Se trata de un modelo de tipo `multi_task_dit` (Diffusion Transformer multi-tarea) orientado a la tarea de inserción de una clavija (peg) con un brazo Franka, usando observaciones de cámara (`cam012`) y estado baseframe. No es un modelo de lenguaje: es una política de imitación que mapea observaciones (imágenes y estado propioceptivo) a comandos de control del robot.

El modelo se distribuye en formato safetensors con 277.355.274 parámetros y un repositorio de 2,2 GB, bajo licencia Apache 2.0. Su relevancia radica en que ejemplifica el flujo actual de entrenamiento de políticas robóticas con LeRobot, donde un Diffusion Transformer se entrena sobre un dataset de demostraciones (`escapebirdy/franka_peg_cam012_baseframe`) y se publica directamente en el Hub para su evaluación o reentrenamiento.

La model card es una plantilla genérica de LeRobot con el aviso explícito de que el tipo de modelo no fue reconocido por la plantilla; no incluye datos sobre arquitectura interna, hiperparámetros, número de tokens de entrenamiento ni resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer multi-tarea (`multi_task_dit`), según la etiqueta de la model card; detalles internos no disponibles |
| Parametros totales | 277.355.274 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de política robótica, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Tamano del repositorio | 2,2 GB |
| Dataset de entrenamiento | `escapebirdy/franka_peg_cam012_baseframe` |
| Descargas | 52 |
| Likes | 0 |

## Arquitectura y entrenamiento

La model card identifica el modelo como `multi_task_dit`, lo que sugiere un Diffusion Transformer (DiT) con condicionamiento multi-tarea. Sin embargo, la propia plantilla advierte que el tipo de modelo no fue reconocido, por lo que no hay información publicada sobre el número de capas, dimensiones de atención, mecanismo de difusión (DDPM, flow matching, etc.) ni sobre cómo se condiciona la política a las observaciones de cámara y al estado baseframe.

El entrenamiento se realizó presumiblemente con LeRobot sobre el dataset `escapebirdy/franka_peg_cam012_baseframe`, pero no se especifican el número de episodios, el número de pasos de entrenamiento, la composición del dataset ni si hubo aumentos de datos o técnicas de regularización. La model card no documenta innovaciones técnicas adicionales más allá del propio pipeline de LeRobot.

## Capacidades

- Generación de acciones de control para un brazo robótico Franka en una tarea de inserción de clavija (peg insertion).
- Condicionamiento a observaciones de cámara (`cam012`) y a estado baseframe del robot.
- Política multi-tarea según la etiqueta `multi_task_dit`, aunque no se detallan las tareas concretas cubiertas.
- Integración con el ecosistema LeRobot para entrenamiento (`lerobot-train`) e inferencia/evaluación (`lerobot-record`).
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión general ni tool calling.

## Casos de uso

- Evaluación de políticas de imitación en entornos simulados o reales: el modelo puede cargarse con `lerobot-record` apuntando `--policy.path` al checkpoint del Hub y ejecutar episodios de evaluación sobre un robot `so100_follower` u otro compatible, registrando el éxito de la tarea de inserción de clavija.
- Reentrenamiento y ajuste fino: al estar publicado en LeRobot con safetensors, puede usarse como punto de partida o referencia para entrenar políticas similares con `lerobot-train` sobre nuevos datasets de demostraciones.
- Investigación en Diffusion Transformers para robótica: sirve como ejemplo reproducible de una política DiT multi-tarea entrenada con LeRobot, útil para comparar arquitecturas de difusión frente a políticas tipo ACT o VLA.
- Benchmarking de políticas robóticas: el modelo puede compararse con otras políticas del Hub sobre el mismo dataset `franka_peg_cam012_baseframe` para medir tasas de éxito en inserción de clavija.
- Integración en pipelines de investigación de manipulación precisa: la tarea de peg insertion es un estándar en manipulación de precisión, y esta política puede servir como baseline en experimentos de control fino.
- Despliegue en laboratorio con hardware Franka: el modelo está asociado a un brazo Franka y observaciones de cámara concretas, por lo que es adecuado para reproducir experimentos en un montaje equivalente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 277 millones de parámetros en safetensors (2,2 GB de repositorio), la inferencia en precisión completa requeriría aproximadamente 1,1 GB solo para pesos, más memoria para activaciones y observaciones de cámara, pero no hay cifras oficiales.
- GPU recomendadas: no disponible. La model card no especifica GPU de referencia.
- Compatibilidad con GPU de consumo: no disponible; por el tamaño de parámetros es plausible que quepa en GPUs de consumo con 8-12 GB de VRAM, pero no está confirmado.
- Opciones de despliegue: LeRobot (`lerobot-record` para inferencia/evaluación y `lerobot-train` para entrenamiento). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política robótica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card no incluye referencias a políticas alternativas ni a resultados comparativos.

## Limitaciones y advertencias

- La model card es una plantilla genérica de LeRobot con el aviso "Model type not recognized — please update this template", por lo que falta documentación esencial sobre arquitectura, entrenamiento y evaluación.
- No se han publicado métricas de éxito de la tarea de inserción de clavija ni curvas de entrenamiento.
- El modelo está entrenado para un montaje específico (Franka, cámara `cam012`, estado baseframe); su generalización a otras configuraciones de robot, cámaras o tareas no está documentada.
- Riesgo de sobreajuste al dataset de demostraciones: al ser una política de imitación con 277 millones de parámetros y un único dataset asociado, el comportamiento fuera de la distribución de entrenamiento es incierto.
- No hay información sobre sesgos, robustez a perturbaciones ni seguridad en entornos reales.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de documentación sobre el dataset de entrenamiento impide verificar restricciones adicionales sobre los datos.
- El número de descargas (52) y likes (0) indica un uso muy limitado y poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/escapebirdy/franka_peg_cam012_zero_state_mtdit_baseframe_policy
- Dataset asociado: https://huggingface.co/datasets/escapebirdy/franka_peg_cam012_baseframe
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
