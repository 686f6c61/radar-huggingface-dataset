# Briannnnnnn/cup_stacking_policy_experiments

## Resumen
`cup_stacking_policy_experiments` es un repositorio de Hugging Face que agrupa tres politicas de control robótico entrenadas para una tarea de apilamiento de vasos (vaso azul sobre vaso rosa) con un robot Franka en el simulador Isaac Sim. Lo publica el usuario `Briannnnnnn` como parte de un proyecto de curso y contiene checkpoints en formato LeRobot de tres familias: Diffusion Policy (DDIM, 10 pasos de inferencia), SmolVLA (ajustado desde `lerobot/smolvla_base`) y GR00T N1.5 (con visión y lenguaje congelados). Todas se entrenaron sobre el dataset `Abner0501/cup_stacking_sm_v2` con el mismo aumento de brillo y contraste, usando LeRobot 0.4.4.

El interés del repositorio es comparativo: no es un modelo generalista, sino un banco de experimentos que mide cuánto rinde cada arquitectura en una tarea de manipulación concreta bajo condiciones idénticas. Las tasas de éxito en evaluación pública (100 episodios, semilla 42) son 52/100 para Diffusion Policy, 37/100 para SmolVLA y 4/100 para GR00T N1.5; la mejor política del proyecto, ACT con 98/100, está en un repositorio separado.

Su relevancia ahora es metodológica: sirve como referencia reproducible para depurar politicas de imitación en simulación, ya que documenta modos de fallo concretos (cierre del gripper desplazado 2-3 cm respecto al vaso, con un margen de tolerancia de ±1,6 cm) y permite descargar cada checkpoint con su `train_config.json` completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tres familias: Diffusion Policy (DDIM, 10 pasos de inferencia), SmolVLA (base VLM SmolVLM2) y GR00T N1.5 (visión y lenguaje congelados) |
| Parametros totales | No disponible (el repo ocupa 8,9 GB; GR00T N1.5 referencia el checkpoint de 3B de NVIDIA) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (el modelo está orientado a robótica y no expone capacidades lingüísticas) |
| Licencia | No disponible |
| Formato de pesos | Safetensors, en estructura de checkpoints de LeRobot (con `train_config.json` por carpeta) |

## Arquitectura y entrenamiento
El repositorio contiene tres checkpoints de políticas de imitación entrenadas con LeRobot 0.4.4 sobre el dataset `Abner0501/cup_stacking_sm_v2`, con el mismo preprocesado de aumento de brillo y contraste:

- `E10_diffusion_v2_aug/`: Diffusion Policy con muestreo DDIM y 10 pasos de inferencia (`--policy_type lerobot-diffusion`).
- `E9_smolvla/`: SmolVLA ajustado desde `lerobot/smolvla_base` (`--policy_type lerobot-smolvla`), que carga su backbone SmolVLM2 del Hub en el primer uso.
- `E7_groot_v2/`: GR00T N1.5 con visión y lenguaje congelados (`--policy_type lerobot-groot`), que carga `nvidia/GR00T-N1.5-3B` del Hub en el primer uso.

No se documentan en la información disponible detalles sobre el número de tokens o episodios de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas más allá de la configuración indicada.

## Capacidades
- Generación de acciones de control de extremo a extremo para una tarea de manipulación robótica: colocar un vaso azul sobre un vaso rosa con un brazo Franka en Isaac Sim.
- Ejecución de rollouts en simulación mediante `scripts/rollout.py` del repositorio del proyecto, con soporte de cámaras y modo headless.
- Comparación controlada entre tres familias de políticas bajo el mismo dataset, aumento de datos y framework (LeRobot 0.4.4).
- Inferencia en GPU (`--device=cuda`) con políticas que cargan pesos auxiliares del Hub en el primer uso.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, multilingüismo, visión generalista, audio o modo de pensamiento.

## Casos de uso
- Evaluación comparativa de políticas de imitación: descargar los tres checkpoints y ejecutar 100 episodios con semilla fija para reproducir la tabla de tasas de éxito (52/100, 37/100 y 4/100) y analizar cuál priorizar.
- Depuración de modos de fallo de agarre: los logs indican que las tres políticas fallan principalmente cerrando el gripper a 2-3 cm del vaso frente a un margen de ±1,6 cm, lo que permite diseñar ajustes de calibración o aumentos de datos específicos.
- Estudio del efecto del congelado de visión y lenguaje: el checkpoint de GR00T N1.5 congelado aporta una línea base (4/100) útil para justificar experimentos con ajuste completo.
- Reproducción de experimentos académicos: el repositorio incluye `train_config.json` por carpeta y enlaza a `report/policy_experiments/README.md` en el repositorio del curso, lo que permite repetir condiciones exactas.
- Selección de arquitectura para tareas de apilamiento en simulación: Diffusion Policy a 10 pasos DDIM es la mejor de las tres aquí, lo que sirve como criterio orientativo para tareas de contacto preciso.
- Integración en pipelines de validación con LeRobot: al seguir el formato estándar de checkpoints de LeRobot 0.4.4, los modelos se pueden cargar con `--policy_checkpoint_path` desde cualquier script compatible.
- Análisis de estabilidad de agarre en SmolVLA: el README señala que esta política abre y cierra el gripper alrededor del agarre, un comportamiento útil para estudios de histeresis en control.

## Benchmarks y rendimiento
Evaluación pública en Isaac Sim: 100 episodios, semilla 42.

| Política | Carpeta | Tipo (`--policy_type`) | Éxito |
|---|---|---|---|
| Diffusion Policy (DDIM, 10 pasos) | `E10_diffusion_v2_aug/` | `lerobot-diffusion` | 52/100 |
| SmolVLA (desde `lerobot/smolvla_base`) | `E9_smolvla/` | `lerobot-smolvla` | 37/100 |
| GR00T N1.5 (visión y lenguaje congelados) | `E7_groot_v2/` | `lerobot-groot` | 4/100 |
| ACT (referencia, en otro repo) | `Briannnnnnn/cup_stacking_act_e6` | no disponible en esta ficha | 98/100 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita. El repo ocupa 8,9 GB y GR00T N1.5 referencia un checkpoint de 3B, lo que implica requisitos superiores a los de SmolVLA y Diffusion Policy.
- GPU recomendadas: no disponibles; el comando de rollout usa `--device=cuda`, por lo que se requiere una GPU CUDA.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: LeRobot 0.4.4 con `scripts/rollout.py` del repositorio `abner0501/physical-final-project`, ejecutado en el entorno del simulador (`scripts/sim_env.sh`), con `--enable_cameras`, `--headless` y `--eval_rounds=100`; las políticas GR00T y SmolVLA descargan pesos auxiliares del Hub en el primer uso.
- Latencia y throughput: no disponibles. Diffusion Policy está configurada con 10 pasos de inferencia DDIM, pero no se reportan tiempos por episodio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Diffusion Policy (este repo, `E10_diffusion_v2_aug`) | No disponible | No aplica | 52/100 | No disponible | Hugging Face, repo público |
| SmolVLA (este repo, `E9_smolvla`) | No disponible | No aplica | 37/100 | No disponible | Hugging Face, repo público |
| GR00T N1.5 (este repo, `E7_groot_v2`) | Referencia `nvidia/GR00T-N1.5-3B` | No disponible | 4/100 | No disponible | Hugging Face, repo público |
| ACT (`Briannnnnnn/cup_stacking_act_e6`) | No disponible | No aplica | 98/100 | No disponible | Hugging Face, repo público |

No se dispone de datos de otros modelos comparables fuera de este conjunto de experimentos.

## Limitaciones y advertencias
- Rendimiento bajo en la tarea: la mejor política del repositorio logra 52/100 y la peor 4/100; no son adecuadas para uso productivo sin ajustes.
- Modo de fallo sistemático: las tres políticas cierran el gripper a 2-3 cm del vaso frente a un margen de tolerancia de ±1,6 cm; SmolVLA además abre y cierra el gripper alrededor del agarre.
- Específicas de una tarea y un simulador: entrenadas solo para apilar un vaso azul sobre uno rosa con un Franka en Isaac Sim; no hay evidencia de generalización a otros objetos, robots o entornos reales.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribución.
- Dependencias externas en el primer uso: GR00T y SmolVLA descargan pesos del Hub (`nvidia/GR00T-N1.5-3B` y el backbone SmolVLM2), lo que exige conectividad y puede introducir requisitos de licencia adicionales.
- Sin información de sesgos, alucinación o cobertura lingüística: al ser un modelo de robótica sin capacidades lingüísticas expuestas, estas dimensiones no son evaluables con los datos disponibles.
- Repositorio con 0 descargas y 0 likes, creado y actualizado el 2026-12-26: es un artefacto de curso sin validación externa conocida.

## Enlaces
- Repositorio del modelo en Hugging Face: https://huggingface.co/Briannnnnnn/cup_stacking_policy_experiments
- Dataset de entrenamiento: https://huggingface.co/datasets/Abner0501/cup_stacking_sm_v2
- Política ACT de referencia: https://huggingface.co/Briannnnnnn/cup_stacking_act_e6
- Repositorio del proyecto (código y logs): https://github.com/abner0501/physical-final-project
- Checkpoint GR00T N1.5 referenciado: `nvidia/GR00T-N1.5-3B` (en el Hub de Hugging Face; sin URL explícita en la información disponible)
- Backbone SmolVLA base referenciado: `lerobot/smolvla_base` (en el Hub de Hugging Face; sin URL explícita en la información disponible)
