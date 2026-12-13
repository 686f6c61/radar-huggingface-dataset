# Alogotron/seqexp-ppo-subsidy-policy

## Resumen

`seqexp-ppo-subsidy-policy` es una política de aprendizaje por refuerzo entrenada con PPO (Proximal Policy Optimization) en su variante Beta-PPO para acciones continuas, dentro de un marco de Stackelberg. El autor es Alogotron y el modelo se publica como un artefacto de investigación asociado al paper arXiv:2605.06520 y a la conferencia NeurIPS 2026. No es un modelo de lenguaje: es una red MLP pequeña (34.819 parámetros) que actúa como regulador estratégico en un entorno de experimentos secuenciales con subsidios.

El problema que resuelve es la optimización de una política de subsidios en un entorno multiagente de tipo líder-seguidor (Stackelberg), donde el regulador debe elegir acciones continuas que maximicen una recompensa agregada sin incurrir en violaciones de restricciones. El modelo se entrena exclusivamente sobre el split `train.jsonl` de 64 tareas del dataset `Alogotron/seqexp-strategic-subsidy-rl-env` y se evalúa sobre un split disjunto de 32 tareas (`held_out_eval.jsonl`).

Su relevancia es metodológica: sirve como referencia reproducible de un pipeline de RL con entorno OpenEnv/Harbor ejecutado en Modal sobre una Tesla T4 en 176,06 segundos, y demuestra una generalización razonable (0,8920 en train frente a 0,9442 en held-out) sin violaciones de restricciones. Es un artefacto de investigación, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP con política Beta para acciones continuas (Beta-PPO), framework Stackelberg |
| Parametros totales | 34.819 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La política es una MLP (`beta_ppo_mlp`) que produce los parámetros de una distribución Beta para acciones continuas acotadas, optimizada con PPO. El escenario es un juego de Stackelberg: un regulador (el agente entrenado) fija subsidios y los seguidores responden, de modo que la recompensa depende de la respuesta estratégica del entorno. El entrenamiento se realizó estrictamente sobre las 64 tareas de `train.jsonl` del dataset `Alogotron/seqexp-strategic-subsidy-rl-env`, ejecutado en Modal sobre una Tesla T4 y completado en 176,06 segundos.

El pipeline se apoya en las librerías OpenEnv y Harbor para la definición del entorno de RL, y el artefacto se publica como pesos safetensors. La evaluación se hace sobre 32 escenarios disjuntos de `held_out_eval.jsonl`, con métricas de score medio y número de violaciones de restricciones. No se documentan en la información disponible detalles sobre composición del dataset, número de pasos de entrenamiento, hiperparámetros de PPO ni técnicas adicionales como reward shaping o curriculum.

## Capacidades

- Generación de acciones continuas de política de subsidios en un entorno Stackelberg simulado.
- Optimización de recompensa agregada bajo restricciones, con cero violaciones en los splits evaluados.
- Generalización a escenarios no vistos: 0,9442 de score medio en 32 tareas held-out frente a 0,8920 en las 64 de entrenamiento.
- Actuación como baseline reproducible para comparar agentes en el entorno `seqexp-strategic-subsidy-rl-env`.
- Integración con el stack OpenEnv/Harbor para ejecución de entornos de RL.
- No soporta tool calling, function calling, agentes multi-paso genéricos, multilingüismo ni modo thinking: es una política numérica especializada.

## Casos de uso

- Reproducción de experimentos de RL: cargar los pesos safetensors y ejecutar la política sobre `held_out_eval.jsonl` para verificar los scores publicados (0,9442) y las cero violaciones.
- Baseline en investigación de Stackelberg: usar esta política como referencia frente a nuevos algoritmos de regulación con subsidios en entornos secuenciales.
- Estudio de generalización train/held-out: comparar el gap entre 0,8920 y 0,9442 para analizar sobreajuste o robustez del entrenamiento PPO.
- Docencia y divulgación de RL: ejemplo compacto (34.819 parámetros, 176 s de entrenamiento en T4) para ilustrar un pipeline completo de PPO con acciones continuas.
- Evaluación de entornos OpenEnv/Harbor: validar la corrección de un entorno de RL comparando contra una política entrenada y contra baselines aleatorios y triviales.
- Análisis de restricciones: estudiar cómo una política aprendida evita las 32/32 violaciones que produce el baseline de cheating, útil para diseñar mecanismos de seguridad en entornos simulados.
- Punto de partida para fine-tuning: reentrenar la política sobre variantes del dataset de subsidios para explorar sensibilidad a la distribución de tareas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el entorno `seqexp-strategic-subsidy-rl-env`:

| Agente / baseline | Score medio train (64 tareas) | Score medio held-out (32 tareas) | Violaciones |
|---|---:|---:|---:|
| Oracle (`solution/oracle.py`) | 1,0000 | 1,0000 | 0 |
| Beta-PPO entrenado (este modelo) | 0,8920 | 0,9442 | 0 |
| Baseline aleatorio uniforme | 0,4283 | 0,6028 | 0 |
| Baseline subsidio cero (`epsilon=0`) | 0,0000 | 0,0000 | 0 |
| Baseline cheating / fuera de límites | 0,0000 | 0,0000 | 32/32 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo tiene 34.819 parámetros y el repositorio ocupa 0,0 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el entrenamiento se realizó en una Tesla T4.
- Cabe en cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) e incluso en CPU para inferencia.
- Opciones de despliegue: carga directa de safetensors con PyTorch; el entorno requiere el stack OpenEnv/Harbor. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles; el entrenamiento completo tardó 176,06 segundos en una T4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Score held-out | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| `seqexp-ppo-subsidy-policy` (este) | 34.819 | no aplica | 0,9442 | MIT | Hugging Face |
| Oracle (`solution/oracle.py`) | no disponible | no aplica | 1,0000 | no disponible | Incluido en el entorno |
| Baseline aleatorio uniforme | no aplica | no aplica | 0,6028 | no disponible | Referencia del entorno |
| Baseline subsidio cero | no aplica | no aplica | 0,0000 | no disponible | Referencia del entorno |

No se dispone de otros modelos públicos comparables de la misma categoría (políticas PPO para entornos Stackelberg de subsidios) en la información proporcionada.

## Limitaciones y advertencias

- Es una política especializada en un único entorno; no es un modelo de lenguaje ni un agente generalista.
- El score held-out (0,9442) supera al de train (0,8920), lo que exige cautela al interpretar la generalización: el split held-out podría ser más fácil o estar sesgado.
- No se documentan sesgos, pero al ser un artefacto de investigación con 0 descargas y 1 like, no ha pasado por una validación comunitaria amplia.
- Riesgo de sobreajuste al dataset `seqexp-strategic-subsidy-rl-env`; el comportamiento fuera de esa distribución no está caracterizado.
- Licencia MIT: permite uso comercial, pero el modelo depende de las licencias del entorno OpenEnv/Harbor y del dataset asociado, que deben verificarse por separado.
- No hay información sobre robustez frente a perturbaciones del entorno ni sobre estabilidad del entrenamiento PPO.
- El modelo no procesa texto ni imágenes; cualquier caso de uso que requiera lenguaje natural queda fuera de su alcance.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Alogotron/seqexp-ppo-subsidy-policy
- Dataset del entorno: https://huggingface.co/datasets/Alogotron/seqexp-strategic-subsidy-rl-env
- Space de reproducción principal: https://huggingface.co/spaces/Alogotron/neurips2026-strategic-sequential-experiments
- Paper: arXiv:2605.06520 (referenciado en la model card; sin URL directa en la información disponible)
