# DevHunterAI/NeuroWorld-50M

## Resumen

NeuroWorld-50M es un prototipo de investigación de modelo del mundo (*world model*) híbrido de 49,79 millones de parámetros desarrollado por DevHunterAI. Combina percepción JEPA, *slot attention* para el enlace de objetos, dinámica latente, una cabeza contrafactual de efectos de acción, memoria con reglas delta y un planificador CEM sobre el espacio latente que el autor denomina "imagincación recursiva".

El modelo está entrenado y evaluado sobre un mundo físico 2D sintético propio (`Physics2D`: 3 bolas, gravedad, colisiones elásticas, 5 acciones discretas, RGB 64x64), con un barrido adicional muy breve en MiniGrid, MuJoCo y PushT. No es un modelo de lenguaje ni un modelo multimodal de propósito general: es una arquitectura experimental de modelado del entorno orientada a *model-based RL* y planificación.

Su relevancia es limitada y académica: el propio autor reconoce que los benchmarks son ejecuciones cortas de 120 pasos que sirven como comprobaciones de cordura y no como afirmaciones de estado del arte, y que el modelo completo no supera a su módulo JEPA aislado en la métrica de rollout latente. Es útil como referencia abierta (Apache 2.0) para investigar arquitecturas object-centric con planificación latente.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: codificador convolucional + transformer causal JEPA, slot attention con transformer de relaciones, transformer de dinámica, cabeza contrafactual, memoria de reglas delta con capa AdaptiveLIF, planificador CEM latente |
| Parametros totales | 49,79 M (repartidos en 6 módulos: A 8,96 M; B 5,20 M; C 12,52 M; D 5,56 M; E 5,66 M; F 11,09 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (secuencias de 12 fotogramas en los experimentos publicados) |
| Tipos de cuantizacion | No disponible (checkpoint en punto flotante PyTorch, `neuro_world_50m.pt`) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje; no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | State dict de PyTorch (`.pt`); repositorio de 0,2 GB |

## Arquitectura y entrenamiento

La arquitectura se organiza en seis módulos. El módulo A (percepción + JEPA, 8,96 M) usa un codificador convolucional que reduce 64x64 a una rejilla 8x8 de 64 tokens, un transformer de 3 capas y un predictor causal de 5 capas que genera autoregresivamente embeddings de tokens futuros, con codificador objetivo EMA y regularización VICReg anti-colapso. El módulo B (motor de objetos, 5,20 M) aplica slot attention con 5 slots y 3 iteraciones más un transformer de relaciones de 4 capas, con centroides de slot y decodificador de máscaras por slot. El módulo C (dinámica + física, 12,52 M) es un transformer de 7 capas sobre [slots + token de acción] con d=320 que predice los siguientes centroides de slot con delta acotado, junto con cabezas cinemática y de energía.

El módulo D (causalidad, 5,56 M) predice el delta de slot para las 5 acciones y se entrena con smooth-L1 e InfoNCE. El módulo E (memoria, 5,66 M) implementa pesos rápidos de reglas delta, un búfer episódico en anillo con recuperación dispersa top-k por coseno, un transformer de memoria de 6 capas y una capa AdaptiveLIF con umbrales aprendibles. El módulo F (planificación e incertidumbre, 11,09 M) añade cabeza de recompensa, un ensamble de valores de 4 miembros, cabeza de política, cabeza de incertidumbre heteroscedástica y un transformer de imaginación de 2 capas.

El entrenamiento se realiza en `Physics2D` con 400 secuencias de política aleatoria de 12 fotogramas (64x64 RGB, 5 acciones discretas), 120 pasos de entrenamiento y 60 secuencias reservadas para evaluación; el enlace de objetos está supervisado con máscaras de atención por objeto (gaussianas sobre la rejilla de 8x8 tokens) y posiciones de centroide. No se reportan volúmenes de datos en tokens, composición de dataset más allá del mundo sintético, ni uso de RLHF o DPO.

## Capacidades

- Predicción latente del futuro mediante rollout autoregresivo de embeddings de tokens (JEPA).
- Enlace de objetos (*object binding*) con slot attention: 5 slots fijos asignados a bola0, bola1, bola2, objetivo y fondo en Physics2D.
- Estimación de centroides por slot y predicción de su evolución temporal.
- Modelado de dinámica latente condicionada a acción discreta (5 acciones) con cabezas de cinemática y energía.
- Cabeza contrafactual de efectos de acción: predice el delta de cada slot para las 5 acciones.
- Memoria episódica con recuperación top-k por similitud coseno y capa de neuronas con picos (AdaptiveLIF).
- Planificación por muestreo CEM en el espacio latente con horizonte de 6 pasos.
- Cabeza de recompensa, ensamble de valor de 4 miembros y cabeza de incertidumbre heteroscedástica.
- No soporta generación de texto, código, matemáticas, visión general, tool calling ni agentes conversacionales.

## Casos de uso

- Investigación en model-based RL: integrar el checkpoint en un bucle de entrenamiento de política donde el modelo actúe como simulador latente, sustituyendo interacciones reales por imaginación si el dominio se asemeja a entornos 2D simples.
- Estudio de planificadores latentes: `plan_latent.py` implementa CEM sobre el espacio latente y permite comparar planificación en espacio latente frente a planificación en espacio de estados (`state_planner3.py`).
- Evaluación de aprendizaje object-centric: el módulo B puede aislarse para reproducir resultados de enlace de objetos (error de centroide de 1,0 a 5,6 px según objeto) en dominios sintéticos con objetos distinguibles.
- Reproducción de ablaciones: los scripts (`compare_jepa.py`, `benchmarks.py`) permiten reproducir la comparación entre JEPA aislado y el modelo completo, útil para estudiar atribución de ganancias por módulo.
- Base para prototipos de predicción de colisiones: en dominios 2D con gravedad y colisiones elásticas, el modelo ofrece un estimador de centroides a 0,54–2,72 px de MAE en pasos 1 a 6 según la card.
- Benchmarking de metodologías: los protocolos sobre MiniGrid-Empty-8x8, PushT y MuJoCo (Reacher, InvertedPendulum) sirven como punto de partida para comparar métricas de rollout latente entre arquitecturas.
- Banco de pruebas para memoria asociativa: el módulo E con reglas delta y recuperación top-k puede aislarse para estudiar retención episódica en secuencias cortas.

## Benchmarks y rendimiento

Rollout latente JEPA (P=8, smooth-L1, menor es mejor; 400 secuencias de entrenamiento, 120 pasos, 60 secuencias reservadas):

| Entorno | Modelo | Last-copy | Lineal | Ganancia |
|---|---|---|---|---|
| Physics2D | 0.0713 | 0.4636 | 0.4636 | 6,50x |
| MiniGrid-Empty-8x8 | 0.0673 | 0.4639 | 0.4641 | 6,89x |
| PushT | 0.0709 | 0.4828 | 0.4828 | 6,81x |
| MuJoCo InvertedPendulum | 0.0712 | 0.4634 | 0.4633 | 6,51x |
| MuJoCo Reacher | 0.0707 | 0.4765 | 0.4765 | 6,74x |

Enlace de objetos en Physics2D (run 25):

| Objeto | Slot | Error de centroide |
|---|---|---|
| ball0 (amarilla) | 0 | 2,1 / 2,1 px |
| ball1 (cian) | 1 | 2,1 / 2,6 px |
| ball2 (rosa) | 2 | 1,6 / 1,0 px |
| target (verde) | 3 | 5,6 / 5,0 px |
| background | 4 | supervisado (sin posición) |

Sonda ridge (slots a posiciones de bola): R²=0,845, 3,6 px (frente a -0,15 antes de la supervisión con máscaras de atención). MAE de rollout de centroides en pasos 1..6: 0,54, 0,98, 1,45, 1,84, 2,23, 2,72 px.

Planificación en la tarea de empuje de Physics2D (20 pasos, 30 episodios):

| Política | Retorno medio | Distancia final media | Éxito |
|---|---|---|---|
| Random | -7,23 | 26,1 px | 7% |
| Greedy (lookahead latente de 1 paso) | -5,05 | 19,0 px | 10% |
| CEM (imaginación latente de 6 pasos) | -5,07 | 18,6 px | 10% |
| Planificador en espacio de estados | -3,51 | 9,8 px | 60% |
| Oracle greedy (dinámica real) | -1,89 | 1,6 px | 97% |

Ablación JEPA puro frente a NeuroWorld-50M completo:

| Modelo | Parámetros | Rollout JEPA | Last-copy | Ganancia | Sonda R² |
|---|---|---|---|---|---|
| JEPA-only (módulo A) | 8,96 M | 0,0665 | 0,4852 | 7,29x | -5,0 |
| NeuroWorld-50M (completo) | 49,79 M | 0,0682 | 0,4246 | 6,22x | -5,0 |

## Requisitos de hardware

- VRAM estimada para inferencia: no publicada. Con 49,79 M de parámetros en fp32 el peso ocupa aproximadamente 200 MB, por lo que cabe con holgura en cualquier GPU con 2 GB o más, asumiendo único batch y entradas 64x64.
- GPU recomendadas: no hay recomendaciones del autor; el modelo es de juguete por tamaño y no requiere A100 ni H100. Cualquier RTX (2060 en adelante), T4, MPS en Apple o incluso CPU son suficientes para ejecución puntual.
- Cabe en GPU de consumidor: sí, en prácticamente todas las actuales.
- Opciones de despliegue: el código del modelo está en `neuro_world.py` y se carga con PyTorch (`state_dict`), no se distribuyen cuantizaciones GGUF ni soporte para llama.cpp, Ollama, vLLM o TGI. El checkpoint incluido es `neuro_world_50m.pt`.
- Latencia y throughput: no disponibles. El autor no reporta tiempos de inferencia ni de planificación.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeuroWorld-50M | 49,79 M | World model JEPA + slots + CEM latente | Rollout JEPA 0,0713 en Physics2D; éxito 10% en empuje | Apache 2.0 | Checkpoint PyTorch |
| JEPA-only (módulo A del propio modelo) | 8,96 M | JEPA puro | Rollout JEPA 0,0665; sin enlace de objetos ni planificación | Apache 2.0 (mismo repo) | Checkpoint PyTorch |
| DreamerV3 | No disponible | World model basado en RSSM | No disponible (el autor no ha ejecutado comparación) | No disponible | Repo separado |
| TD-MPC2 | No disponible | Model-based RL con MPC latente | No disponible (sin comparación) | No disponible | Repo separado |
| LeWorldModel | No disponible | World model | No disponible (sin comparación) | No disponible | Repo separado |

La comparación más significativa disponible es interna: NeuroWorld-50M completo usa 5,5 veces más parámetros que su módulo JEPA aislado y obtiene una ganancia menor en la métrica de rollout latente (6,22x frente a 7,29x). El autor explícitamente indica que no se ha comparado contra DreamerV3, TD-MPC2 ni LeWorldModel.

## Limitaciones y advertencias

- Los resultados de enlace de objetos y planificación son exclusivamente sobre el mundo sintético Physics2D; no hay validación en dominios reales.
- El planificador latente obtiene éxito del 10% frente al 60% de un planificador en espacio de estados del propio repositorio, lo que indica que la planificación sobre el espacio latente no compite con alternativas más simples.
- El error de centroide del objetivo es de ~5 px, lo que introduce ruido en la señal de recompensa del planificador latente.
- La capa AdaptiveLIF (con picos) no mostró ventaja medible frente a una ablación sin LIF, según el propio autor.
- Los benchmarks utilizan 120 pasos de entrenamiento: son comprobaciones de cordura y no afirmaciones de estado del arte.
- La sonda ridge sobre tokens con *mean pooling* falla en ambos modelos (R²=-5,0) porque la información de posición está en el índice de token o en los centroides de slot, no en el contenido medio de los tokens.
- No hay evaluación de sesgos ni de alucinación porque el modelo no procesa texto ni lenguaje natural.
- No es un modelo de producción: es un prototipo de investigación con 0 descargas publicadas en la fecha de creación (28/12/2026) y 1 like.
- La licencia Apache 2.0 permite uso comercial sin restricciones relevantes, pero el contexto de uso es de investigación.
- No se distribuyen pesos cuantizados ni pipelines estandarizados (pipeline no disponible en el Hub), por lo que el despliegue requiere cargar el `state_dict` con `strict=False` usando el código del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DevHunterAI/NeuroWorld-50M
- Archivos del repositorio citados en la model card: `neuro_world.py`, `env_physics2d.py`, `train.py`, `benchmarks.py`, `plan_latent.py`, `state_planner3.py`, `neuro_world_50m.pt` (todos en la misma URL del Hub).
- Repositorio independiente, paper, blog o demo: no disponibles en la información proporcionada.
