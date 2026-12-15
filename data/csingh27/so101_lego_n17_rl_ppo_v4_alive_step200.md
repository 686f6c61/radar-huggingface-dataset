# csingh27/so101_lego_n17_rl_ppo_v4_alive_step200

## Resumen
`so101_lego_n17_rl_ppo_v4_alive_step200` es un checkpoint de política robótica publicado por el usuario `csingh27` en Hugging Face, construido sobre la arquitectura GR00T N1.7 (`Gr00tN1d7`) y entrenado con refuerzo por política proximal (PPO) mediante el framework RLinf. La tarea concreta es una tarea de pick-and-place de piezas LEGO sobre el brazo robótico SO-101, con recompensa dispersa ("sparse success") y el checkpoint correspondiente al paso global 200 de la ejecución `v4_alive`.

El modelo parte de un checkpoint de ajuste supervisado (SFT) denominado `so101/from5k/checkpoint-5000`, que según la model card alcanza una puntuación de 0.83 en la métrica "Path A". Se ha eliminado la cabeza de valor (`add_value_head=false`) y los pesos se almacenan en bf16. El repositorio ocupa 6,9 GB y los metadatos del Hub indican 3.455.180.928 parámetros totales. Es relevante porque documenta un experimento reproducible de RL sobre un modelo fundacional de robótica, aunque con información muy limitada sobre resultados finales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (`Gr00tN1d7`), política robótica basada en modelo fundacional |
| Parámetros totales | 3.455.180.928 (según metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en bf16 según la model card) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (tag del Hub); la model card menciona `full_weights.pt` como origen |

## Arquitectura y entrenamiento
El modelo se basa en GR00T N1.7, un modelo fundacional de robótica orientado a control de políticas visuomotoras. La model card indica que el entrenamiento parte del checkpoint SFT `so101/from5k/checkpoint-5000` (con puntuación Path A de 0.83) y se continúa con PPO usando RLinf en la ejecución `so101_lego_ppo_gr00t_n1d7_v4_alive`, directorio `20261214-184306-v4_alive`. La recompensa es dispersa por éxito ("sparse success") y el checkpoint publicado corresponde a `global_step_200`.

La cabeza de valor se ha eliminado (`add_value_head=false`) y los pesos están en bf16. No se dispone de detalles sobre el número de tokens, composición del dataset, hiperparámetros de PPO, ni innovaciones técnicas adicionales.

## Capacidades
- Control de política robótica para la tarea de pick-and-place de piezas LEGO con el brazo SO-101.
- Ejecución de políticas entrenadas con RL (PPO) sobre un modelo fundacional GR00T N1.7.
- Compatible con el ecosistema RLinf y la librería `gr00t`.
- No es un modelo de lenguaje: no genera texto, código ni mantiene conversaciones.
- No se documentan capacidades de tool calling, agentes, multilingüismo, visión general ni modos de razonamiento.

## Casos de uso
- Evaluación de políticas de RL en robótica: el checkpoint sirve para comparar el rendimiento de PPO frente al SFT base (`checkpoint-5000`, Path A 0.83) en la misma tarea SO-101 LEGO.
- Reproducción de experimentos: el identificador de ejecución (`20261214-184306-v4_alive`) y la ruta de origen permiten replicar el pipeline de entrenamiento con RLinf.
- Investigación en recompensas dispersas: útil para estudiar el efecto de recompensas sparse success en tareas de manipulación con el brazo SO-101.
- Integración en simuladores de robótica: puede cargarse en entornos de simulación compatibles con GR00T N1.7 para validar la política antes de transferirla a hardware.
- Benchmark interno de checkpoints intermedios: al ser el paso 200, permite trazar la curva de aprendizaje de PPO frente a pasos posteriores.
- Base para ajuste posterior: puede servir como inicialización para continuar el entrenamiento con RL o SFT en tareas relacionadas de manipulación LEGO.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card solo menciona una puntuación Path A de 0.83 para el checkpoint SFT de partida (`so101/from5k/checkpoint-5000`), sin datos de rendimiento del checkpoint RL publicado.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; con 3.455.180.928 parámetros en bf16, el peso ronda los 6,9 GB, por lo que la inferencia requiere al menos ~8 GB de VRAM más overhead.
- GPU recomendadas: no disponible; por tamaño, cabría en GPUs consumer de gama alta (RTX 4090, 24 GB) y en GPUs de datacenter (A100, H100).
- Cabe en GPU consumer: sí, previsiblemente en RTX 3090/4090 o superiores, aunque no está confirmado por el autor.
- Opciones de despliegue: no disponible; el modelo usa la librería `gr00t` y el ecosistema RLinf, no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No disponible. No se han proporcionado modelos comparables de la misma categoría (políticas robóticas GR00T N1.7 para SO-101) en la información disponible.

## Limitaciones y advertencias
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución.
- Modelo específico de una tarea (pick-and-place LEGO con SO-101); no generaliza a otras tareas sin reentrenamiento.
- Checkpoint intermedio (`global_step_200`): la model card advierte explícitamente de comprobar la puntuación Path A de la ejecución antes de asumir que supera al SFT base.
- Sin datos de benchmarks ni de rendimiento final publicados.
- Sin información sobre sesgos, alucinación (no aplica a un modelo de política) ni limitaciones de contexto/idioma.
- Riesgo de sobreajuste a la configuración de simulación/entrenamiento concreta; la transferencia a hardware real no está documentada.
- El repositorio tiene 0 descargas y 0 likes, sin validación externa de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/csingh27/so101_lego_n17_rl_ppo_v4_alive_step200
