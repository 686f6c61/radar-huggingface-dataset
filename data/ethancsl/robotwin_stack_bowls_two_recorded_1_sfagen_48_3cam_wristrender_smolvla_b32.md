# ethanCSL/robotwin_stack_bowls_two_recorded_1_sfagen_48_3cam_wristrender_smolvla_b32

## Resumen
Este repositorio contiene una política de robótica (VLA, vision-language-action) llamada smolvla, publicada por el usuario ethanCSL y obtenida mediante fine-tuning de `lerobot/smolvla_base`. SmolVLA es un modelo visión-lenguaje-acción compacto descrito en el artículo arXiv 2506.01844, diseñado para lograr un rendimiento competitivo con un coste computacional reducido y poder desplegarse en hardware de consumo.

La política está especializada en una única tarea de manipulación: apilar un cuenco mediano sobre otro. Se ha entrenado con el conjunto de datos `ethanCSL/robotwin_stack_bowls_two_recorded_1_sfagen_48_3cam_wristrender` (49 episodios, 18.862 fotogramas a 30 FPS) con tres cámaras (alta y ambas muñecas) y un estado del robot de 6 dimensiones, produciendo acciones de 14 dimensiones.

Es relevante ahora porque muestra el flujo completo de LeRobot para entrenar y desplegar políticas de imitación de bajo coste en brazos robóticos, con pesos de 450 millones de parámetros, licencia Apache 2.0 y sin necesidad de infraestructura de gran escala para la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | smolvla (modelo vision-lenguaje-accion) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
La política se basa en la arquitectura smolvla, un modelo visión-lenguaje-acción compacto descrito en el artículo arXiv 2506.01844 que, según la documentación del proyecto, alcanza un rendimiento competitivo con costes computacionales reducidos y puede ejecutarse en hardware de consumo. En este repositorio no se detallan más componentes internos (tipo de backbone, codificador visual o mecanismo de fusión), por lo que esos datos figuran como no disponibles.

El entrenamiento consistió en un fine-tuning supervisado desde `lerobot/smolvla_base` sobre el dataset `ethanCSL/robotwin_stack_bowls_two_recorded_1_sfagen_48_3cam_wristrender`, con 49 episodios y 18.862 fotogramas a 30 FPS de la tarea de apilar cuencos. Configuración: 20.000 pasos, batch size 32, optimizador AdamW, learning rate 0,0001, semilla 1000 y LeRobot 0.6.2. No se mencionan etapas de RLHF o DPO ni datos adicionales.

## Capacidades
- Generación de acciones robóticas de 14 dimensiones a partir de observaciones multimodales (estado de 6 dimensiones y tres imágenes de 256x256).
- Percepción visual mediante tres cámaras (alta, muñeca izquierda y muñeca derecha).
- Control de un brazo robótico (tipo `arm`) en tarea de manipulación de objetos (apilar cuencos).
- Integración con la condicionamiento por instrucción textual (`--task`), aunque el soporte real de lenguaje se limita a la tarea de entrenamiento.
- Compatibilidad con el ecosistema LeRobot para entrenamiento, evaluación e inferencia.
- No dispone de soporte documentado de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso
- Demostración de apilado de cuencos en laboratorio: ejecutar la política en un brazo equipado con tres cámaras para replicar la tarea de colocar un cuenco mediano sobre otro, usando `lerobot-rollout` con los índices de cámara correctos.
- Reproducción de experimentos de imitación: reentrenar o evaluar el modelo con el dataset publicado para validar el pipeline de LeRobot 0.6.2 y comparar resultados con otras configuraciones.
- Desarrollo de bancos de prueba para políticas VLA: usar esta política como línea base de una tarea concreta en plataformas de robótica simulada tipo RoboTwin, dado que el nombre del dataset indica ese origen.
- Integración en flujos de automatización de manipulación: emplear la política como módulo de control en un brazo para tareas de apilado, con supervisión humana y límites de duración mediante `--duration`.
- Investigación sobre eficiencia computacional en VLA: servir de referencia para medir latencia y coste de inferencia de una política de 450 millones de parámetros en GPU de consumo frente a modelos mayores.
- Formación de personal técnico en robótica: utilizar los comandos de rollout y entrenamiento del repositorio como ejemplo práctico de entrenamiento por imitación con cámaras de muñeca.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; con 450 millones de parámetros en precisión completa (aproximadamente 1,8 GB) más el overhead del codificador visual y buffers suele requerir algunos gigabytes adicionales, pero el dato no se proporciona.
- GPU recomendadas: no disponible. La documentación del proyecto afirma que smolvla puede desplegarse en hardware de consumo.
- Si cabe en GPU de consumo: sí, según la afirmación general del modelo de ser desplegable en hardware de consumo; no se especifican modelos concretos.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia y `lerobot-train` para entrenamiento). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No se han encontrado en la información proporcionada modelos comparables con datos verificables. El propio repositorio referencia `lerobot/smolvla_base` como modelo base del fine-tuning, pero no incluye métricas comparativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (smolvla fine-tuned) | 450.046.176 | no disponible | sin evaluación publicada | apache-2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Especialización muy estrecha: la política solo está entrenada para la tarea "Pick up the medium-sized bowl for holding food and set the medium-sized bowl for holding food on it."; fuera de ese contexto su comportamiento no es fiable.
- No hay resultados de evaluación publicados: no se conoce la tasa de éxito en el robot real ni en simulación.
- Dependencia de la configuración de cámaras: los nombres y los índices de las cámaras deben coincidir exactamente con los del entrenamiento (`cam_high`, `cam_left_wrist`, `cam_right_wrist`), lo que limita la portabilidad a otro hardware.
- Dataset reducido (49 episodios, 18.862 fotogramas): alta probabilidad de sobreajuste y poca generalización a nuevas posiciones de objetos, iluminación o distractores.
- Riesgo de sesgos y alucinaciones visuales no cuantificado; no hay documentación sobre robustez ante condiciones fuera de distribución.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución y aviso correspondientes; no se indican restricciones adicionales.
- Sin soporte documentado de cuantización, despliegue en servidores de alto rendimiento ni métricas de latencia; no apto para producción sin evaluación propia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ethanCSL/robotwin_stack_bowls_two_recorded_1_sfagen_48_3cam_wristrender_smolvla_b32
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset: https://huggingface.co/datasets/ethanCSL/robotwin_stack_bowls_two_recorded_1_sfagen_48_3cam_wristrender
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=ethanCSL/robotwin_stack_bowls_two_recorded_1_sfagen_48_3cam_wristrender
- Artículo SmolVLA: https://huggingface.co/papers/2506.01844 (arXiv:2506.01844)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
