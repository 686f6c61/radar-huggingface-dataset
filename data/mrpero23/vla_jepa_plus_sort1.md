# mrpero23/vla_jepa_plus_sort1

## Resumen
`vla_jepa_plus_sort1` es un policy de robótica de tipo Vision-Language-Action (VLA) desarrollado por el usuario mrpero23 y distribuido a través del ecosistema LeRobot de Hugging Face. Se trata de un fine-tuning del modelo base `lerobot/VLA-JEPA-Pretrain`, entrenado para la tarea concreta de ordenar cubos según su color ("sort cubes based on colors") sobre un robot `so_follower` equipado con tres cámaras (`fix`, `fix1`, `grip`).

El modelo combina, según la descripción del autor, un backbone de lenguaje Qwen3-VL con un world model de vídeo auto-supervisado (V-JEPA2) y una cabeza de acción DiT con flow matching. Consume el estado del robot (vector de 6 dimensiones) y tres imágenes de 480x640 píxeles, y produce un vector de acción de 6 dimensiones a 30 FPS.

Su relevancia es acotada: es un policy de imitación muy específico, con 100 episodios y 140.937 frames de entrenamiento, cero descargas y sin resultados de evaluación publicados. Resulta útil como ejemplo reproducible de fine-tuning de VLA-JEPA con LeRobot 0.7.0, no como modelo de propósito general ni listo para producción sin validación adicional.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | VLA-JEPA: backbone Qwen3-VL + world model de video V-JEPA2 + cabeza de accion DiT con flow matching |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria lerobot; tamano del repo 57,7 GB) |

## Arquitectura y entrenamiento
La arquitectura VLA-JEPA, descrita en el paper arXiv 2602.10098, integra tres componentes: un backbone de lenguaje y vision Qwen3-VL que procesa las observaciones visuales y textuales, un world model de video auto-supervisado V-JEPA2 que aporta representaciones espacio-temporales, y una cabeza de acción de tipo Diffusion Transformer (DiT) que genera acciones mediante flow matching. El modelo parte del checkpoint preentrenado `lerobot/VLA-JEPA-Pretrain` y se ha ajustado de forma supervisada sobre el dataset `mrpero23/sort1_20261220_122137`.

El entrenamiento se realizó con LeRobot 0.7.0 durante 26.000 pasos, batch size 16, optimizador AdamW, learning rate 0,0001 y semilla 1000. El dataset consta de 100 episodios y 140.937 frames grabados a 30 FPS. No se especifica en la model card el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades
- Generacion de acciones de robot (vector de 6 dimensiones) a partir de observaciones multimodales.
- Consumo de estado del robot (`observation.state`, shape (6,)) y tres streams de vision (`fix`, `fix1`, `grip`) con imagenes de 480x640.
- Ejecucion de una tarea especifica de ordenacion de cubos por color sobre robots `so_follower`.
- Integracion con el pipeline de inferencia de LeRobot mediante el comando `lerobot-rollout`.
- Entrenamiento y fine-tuning adicionales mediante `lerobot-train` a partir del modelo base.
- No dispone de tool calling, function calling, modo agente, modo thinking ni capacidades multilingues documentadas.

## Casos de uso
- Reproduccion de la tarea de ordenacion de cubos: el policy se ejecuta con `lerobot-rollout` sobre un robot `so_follower` para ordenar cubos por color, siendo adecuado porque fue entrenado exactamente para esa tarea con 100 episodios.
- Evaluacion de VLA-JEPA en un entorno controlado: sirve como referencia de fine-tuning del modelo base `VLA-JEPA-Pretrain` para investigadores que quieran comparar pipelines de imitacion.
- Generacion de nuevas politicas derivadas: se puede reutilizar como punto de partida o comparar con nuevos fine-tunings sobre datasets similares, usando LeRobot 0.7.0.
- Validacion de integracion de hardware: permite comprobar que el robot, las tres camaras y el pipeline de inferencia de LeRobot funcionan correctamente antes de escalar a otros modelos.
- Ejemplo didactico de entrenamiento de un policy VLA: el repositorio documenta los hiperparametros y pasos completos, lo que lo hace util para demostraciones tecnicas.
- Analisis de datos de imitacion: la combinacion con el dataset `sort1_20261220_122137` permite estudiar la relacion entre 140.937 frames y el comportamiento final de la politica.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que aun no se han aportado resultados de evaluacion real en robot para este policy.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible (el autor no detalla el tamaño de los pesos y la etiqueta de parametros no ha sido verificada; no se debe inferir a partir del tamano del repo de 57,7 GB).
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: integracion con LeRobot mediante `lerobot-rollout` y `lerobot-train`; el entrenamiento requiere `--policy.device=cuda`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mrpero23/vla_jepa_plus_sort1 | no disponible | no disponible | sin resultados | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| lerobot/VLA-JEPA-Pretrain | no disponible | no disponible | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | Hugging Face |
| Otros policies de LeRobot | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos VLA | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no documentados.
- Riesgo de alucinacion: en modelos de accion fisica, las salidas pueden ser incorrectas o inseguras sin validacion en puesta en marcha; no hay evaluaciones que acoten el riesgo.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados; el policy esta restringido a la tarea "sort cubes based on colors" y al robot `so_follower`.
- Restricciones de licencia: Apache 2.0, uso comercial permitido; no obstante, la responsabilidad sobre el comportamiento seguro en robot es del usuario.
- Caveat importante: no hay resultados de evaluacion publicados, el modelo tiene 0 descargas y 0 likes, y el dataset es reducido (100 episodios). No se recomienda su uso en produccion sin evaluacion adicional en escenarios reales.
- Especificidad del hardware: las configuraciones de camaras y robot deben coincidir exactamente con las observaciones de entrenamiento.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/mrpero23/vla_jepa_plus_sort1
- Dataset de entrenamiento: https://huggingface.co/datasets/mrpero23/sort1_20261220_122137
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=mrpero23/sort1_20261220_122137
- Modelo base: https://huggingface.co/lerobot/VLA-JEPA-Pretrain
- Paper VLA-JEPA: https://arxiv.org/abs/2602.10098
- Guia LeRobot VLA-JEPA: https://huggingface.co/docs/lerobot/main/en/vla_jepa
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guia de grabacion y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
