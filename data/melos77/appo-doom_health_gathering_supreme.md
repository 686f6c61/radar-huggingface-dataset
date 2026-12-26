# melos77/appo-doom_health_gathering_supreme

## Resumen

`melos77/appo-doom_health_gathering_supreme` es un agente de aprendizaje por refuerzo profundo entrenado con el algoritmo APPO (Asynchronous Proximal Policy Optimization) sobre el entorno `doom_health_gathering_supreme` de ViZDoom, un escenario de Doom en el que el suelo es ácido y el agente solo sobrevive recogiendo botiquines. El modelo lo publica el usuario melos77 como parte de la Unidad 8 del curso de RL profundo de Hugging Face, utilizando Sample Factory como framework de entrenamiento distribuido y ViZDoom como simulador.

La relevancia de esta ficha es acotada: no es un modelo de lenguaje ni un modelo fundacional, sino un checkpoint de política (policy network) para una tarea concreta de RL visual, entrenado desde cero a partir de píxeles de pantalla. El agente consume observaciones visuales del juego y produce acciones discretas, con una recompensa media declarada de 13,07 ± 5,56 sobre 100 episodios de evaluación, donde el máximo teórico es 21.

El repositorio ocupa 0.0 GB y no declara licencia ni idiomas, lo que condiciona su uso en producción. Es un artefacto útil como referencia didáctica de un pipeline completo de RL (Sample Factory + Hugging Face Hub + ViZDoom) y como punto de partida reproducible para experimentos en entornos ViZDoom.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal de RL profundo con capa recurrente (rnn_size = 512), entrenada con APPO (Asynchronous PPO) sobre observaciones visuales de ViZDoom |
| Parametros totales | No disponible (no se declara el recuento de parámetros del checkpoint) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje; el agente opera con observaciones por paso y estado recurrente de 512 unidades) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo lingüístico) |
| Licencia | No disponible |
| Formato de pesos | Checkpoint de Sample Factory cargable mediante `sample_factory.huggingface.load_from_hub` (formato nativo del framework; no se detalla el contenedor exacto) |

## Arquitectura y entrenamiento

El agente se entrena con APPO, la variante asíncrona de PPO implementada en Sample Factory, orientada a throughput alto en entornos de RL. La política procesa la imagen del entorno ViZDoom `doom_health_gathering_supreme` y mantiene estado recurrente, con un tamaño de RNN de 512, lo que permite al agente integrar información temporal entre pasos (posición relativa, movimiento, estado del escenario). El escenario es parcialmente observable y requiere memoria a corto plazo para localizar y recoger botiquines mientras el suelo drena la salud.

Los hiperparámetros declarados en la model card son: `train_for_env_steps = 10.000.000`, `learning_rate = 0.0001`, `gamma = 0.99`, `ppo_clip_ratio = 0.1`, `exploration_loss_coeff = 0.001` y `rnn_size = 512`. No se documenta composición de dataset (al ser RL, el dato proviene de la interacción con el simulador), número de tokens, ni fases de RLHF/DPO, que no aplican a este tipo de modelo. Tampoco se especifica la arquitectura exacta del encoder visual ni si hubo preentrenamiento de la red convolucional.

## Capacidades

- Control de un agente en el entorno ViZDoom `doom_health_gathering_supreme` a partir de observaciones visuales (píxeles de pantalla).
- Política recurrente con estado de 512 unidades para decisiones dependientes de la historia reciente del episodio.
- Aprendizaje de una tarea de supervivencia con recompensa basada en tiempo de supervivencia (un punto equivale a 100 ticks de juego, aproximadamente 3 segundos; máximo 21).
- Ejecución de inferencia en CPU o GPU mediante `sf_examples.vizdoom.enjoy_vizdoom`.
- No soporta tool calling, function calling, agentes multi-paso en el sentido de LLM, ni capacidades multilingües, de visión general o de audio. Sus capacidades se limitan al dominio del entorno ViZDoom entrenado.

## Casos de uso

- Reproducción didáctica del pipeline de RL de Sample Factory: cargar el checkpoint desde el Hub y ejecutar `enjoy_vizdoom` para observar la política entrenada con un único comando, útil en formación y talleres de RL.
- Línea base en experimentos de ViZDoom: comparar nuevas variantes de algoritmo o hiperparámetros contra una política APPO con recompensa media conocida (13,07 ± 5,56) en el mismo entorno.
- Estudio de políticas recurrentes en entornos parcialmente observables: analizar cómo el estado de 512 unidades de la RNN contribuye a la toma de decisiones en una tarea de supervivencia con memoria.
- Pruebas de integración de ViZDoom + Sample Factory + Hugging Face Hub: validar que el flujo de descarga (`load_from_hub`) y ejecución funciona en un entorno de desarrollo o CI sencillo.
- Ajuste fino (fine-tuning) como inicialización para variantes del escenario: reutilizar los pesos entrenados para acelerar el entrenamiento en versiones modificadas del entorno de recogida de salud.
- Benchmark interno de throughput de inferencia en CPU frente a GPU para políticas de RL pequeñas, útil para dimensionar entornos de simulación en lote.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Algoritmo | Entorno / dataset | Metrica | Valor |
|---|---|---|---|
| APPO | doom_health_gathering_supreme | mean_reward | 13.07 +/- 5.56 |

Según la model card, la evaluación se realizó sobre 100 rondas, con máxima recompensa posible de 21 (un punto = 100 ticks de juego, aproximadamente 3 segundos). No se han publicado resultados comparativos con otros modelos o algoritmos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de una política con encoder visual y RNN de 512 unidades, el checkpoint es pequeño en comparación con modelos de lenguaje, aunque no se declara el tamaño exacto del repositorio (0.0 GB en el Hub).
- GPU recomendadas: no disponible. La model card propone ejecución con `--device=cpu`, lo que indica que la inferencia es viable en CPU.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño reducido del checkpoint, aunque no se aportan datos de consumo de memoria para confirmarlo.
- Opciones de despliegue: Sample Factory (`sf_examples.vizdoom.enjoy_vizdoom`) con ViZDoom instalado mediante `pip install sample-factory[vizdoom]`. No se documentan otros motores (vLLM, llama.cpp, Ollama, TGI), que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han encontrado en la información proporcionada otros checkpoints comparables de RL sobre `doom_health_gathering_supreme` ni métricas de referencia de terceros para establecer una comparativa fiable.

## Limitaciones y advertencias

- Licencia no declarada: sin licencia explícita no se puede asumir permiso para uso comercial ni para redistribución modificada; conviene contactar con el autor antes de reutilizarlo en producción.
- Modelo de un solo entorno: la política está entrenada específicamente para `doom_health_gathering_supreme` y no generaliza a otros escenarios de ViZDoom ni a otras tareas.
- Resultados no verificados: el `model-index` marca las métricas como `verified: false`, y la evaluación se limita a 100 rondas, con una desviación estándar elevada (5,56) que indica variabilidad considerable.
- Sin información sobre sesgos ni robustez: no hay análisis de sensibilidad a cambios en la observación, ruido, ni evaluación de colapso de política.
- Repositorio sin tamaño significativo declarado (0.0 GB) y sin documentación sobre formato exacto de los pesos, lo que puede complicar la carga fuera de Sample Factory.
- No dispone de capacidades lingüísticas, de razonamiento simbólico ni de tool calling; cualquier uso fuera de RL en ViZDoom quedan fuera de su alcance.
- No es un modelo apto para despliegue como servicio de texto o multimodal general: su interfaz es la de un agente RL con observaciones y acciones del simulador.

## Enlaces

- Hugging Face: https://huggingface.co/melos77/appo-doom_health_gathering_supreme
- Sample Factory (repositorio): https://github.com/alex-petrenko/sample-factory
- ViZDoom (repositorio): https://github.com/Farama-Foundation/ViZDoom
