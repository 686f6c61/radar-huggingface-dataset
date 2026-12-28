# DevHunterAI/NeuroWorld-50M

## Resumen

NeuroWorld-50M es un prototipo de investigacion de modelo del mundo (world model) hibrido de 49,79 millones de parametros desarrollado por DevHunterAI. Combina percepcion JEPA, binding de objetos mediante slot attention, dinamica latente, una cabeza contrafactual de efecto de acciones, memoria con reglas delta y un planificador CEM en espacio latente (Recursive Imagination).

El modelo no es un modelo de lenguaje: recibe observaciones RGB de 64x64 y acciones discretas, y predice la evolucion futura del entorno en espacio latente. Esta pensado para model-based reinforcement learning y planificacion. Se ha entrenado y evaluado principalmente en un mundo sintetico 2D propio (`Physics2D`: 3 bolas, gravedad, colisiones elasticas, 5 acciones discretas) con un barrido breve sobre MiniGrid, MuJoCo y PushT.

Es relevante como referencia de arquitectura para quien investigue world models object-centric, JEPA y planificacion latente, pero su utilidad practica es limitada: los resultados son sanity checks con 120 pasos de entrenamiento y el propio autor reconoce que no se ha comparado con DreamerV3, TD-MPC2 ni LeWorldModel.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con percepcion JEPA, slot attention, memoria de reglas delta y planificador CEM latent |
| Parametros totales | 49,79M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en tokens de texto; secuencias de entrenamiento de 12 frames de 64x64 RGB |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch `neuro_world_50m.pt`) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch state dict (`.pt`) |

Desglose de parametros por modulo:

| Modulo | Parametros | Funcion |
|---|---|---|
| A. Percepcion + JEPA | 8,96M | Encoder convolucional 64x64 -> 8x8 (64 tokens), transformer de 3 capas, predictor causal de 5 capas, encoder objetivo EMA, VICReg |
| B. Motor de objetos | 5,20M | Slot attention (5 slots, 3 iteraciones) + transformer de relaciones de 4 capas, centroides de slot y decodificador de mascaras |
| C. Dinamica + fisica | 12,52M | Transformer de 7 capas sobre [slots + token de accion], d=320, delta acotado, cabezas cinematica y de energia |
| D. Causalidad | 5,56M | Cabeza contrafactual de efecto de accion para las 5 acciones, smooth-L1 + InfoNCE |
| E. Memoria | 5,66M | Fast weights de reglas delta, ring buffer episodico con recuperacion top-k coseno, transformer de memoria de 6 capas, capa AdaptiveLIF con umbrales aprendibles |
| F. Planificacion + incertidumbre | 11,09M | Cabeza de recompensa, ensemble de 4 valores, cabeza de politica, cabeza de incertidumbre heteroscedastica, transformer de imaginacion de 2 capas |

## Arquitectura y entrenamiento

Arquitectura de seis modulos que operan sobre espacio latente. Un encoder convolucional reduce la observacion de 64x64 a una rejilla de 8x8 (64 tokens); un transformer de 3 capas y un predictor causal de 5 capas generan rollouts autorregresivos de embeddings futuros, con encoder objetivo EMA y regularizacion VICReg para evitar el colapso. El slot attention produce 5 slots con 3 iteraciones de refinamiento, reforzados por un transformer de relaciones de 4 capas, y cada slot predice centroide (posicion ponderada de los tokens) y mascara.

Sobre los slots y un token de accion actua un transformer de 7 capas con dimension 320 que predice los siguientes centroides mediante deltas acotados, junto a cabezas cinematica y de energia. La cabeza contrafactual estima el delta de cada slot para las 5 acciones discretas y se entrena con smooth-L1 e InfoNCE. La memoria combina fast weights de reglas delta, recuperacion episodica top-k por coseno, un transformer de memoria de 6 capas y una capa AdaptiveLIF con umbrales aprendibles. El modulo de planificacion incluye cabeza de recompensa, ensemble de 4 valores, politica, incertidumbre heteroscedastica y un transformer de imaginacion de 2 capas, usado con CEM en espacio latente.

Entrenamiento: no se especifica el numero de tokens ni el dataset completo; el autor indica 400 secuencias de entrenamiento con politica aleatoria (12 frames, 64x64 RGB, 5 acciones discretas) y 120 pasos de entrenamiento en cada entorno del barrido. El binding de objetos se supervisa con mascaras de atencion por objeto (gaussianas sobre la rejilla 8x8) y posiciones de centroide. No se menciona RLHF ni DPO (no aplica). Innovaciones destacables: prediccion latente tipo JEPA con VICReg, binding object-centric supervisado por mascaras, cabeza contrafactual de efecto de accion y planificacion CEM sobre la dinamica latente.

## Capacidades

- Prediccion latente del futuro con rollouts autorregresivos de embeddings de tokens (JEPA).
- Binding de objetos en slots: 5 slots asignados a ball0, ball1, ball2, target y background en Physics2D.
- Prediccion de centroides y deltas de posicion por slot, con cabezas cinematica y de energia.
- Modelado contrafactual: delta de cada slot por accion para 5 acciones discretas.
- Memoria episodica con recuperacion top-k coseno y fast weights de reglas delta.
- Planificacion en espacio latente mediante CEM (Recursive Imagination), con ensemble de valores e incertidumbre heteroscedastica.
- Capacidades de lenguaje, vision general, audio o tool calling: no disponibles; el modelo no es multimodal textual ni soporta function calling.

## Casos de uso

- Investigacion en world models object-centric: como base para reproducir y extenderse en arquitecturas que combinan JEPA, slot attention y dinamica latente, usando los ficheros `neuro_world.py` y `train.py` del repositorio.
- Prototipado de model-based RL en entornos sinteticos 2D: entrenar en `Physics2D` (3 bolas, gravedad, colisiones elasticas) como banco de pruebas antes de escalar a entornos mayores.
- Estudio de binding de objetos: medicion de error de centroide por slot (1,6-5,6 px en Physics2D) y sondas ridge sobre los slots para evaluar la representacion de posiciones.
- Evaluacion de planificacion latente: comparar CEM de 6 pasos en espacio latente frente a planificadores en espacio de estados, con los scripts `plan_latent.py` y `state_planner3.py`.
- Experimentos de memoria episodica: validar recuperacion top-k por coseno y fast weights de reglas delta en tareas con dependencia temporal de hasta 12 frames.
- Barrido multi-entorno reproducible: ejecutar `benchmarks.py` sobre MiniGrid-Empty-8x8, PushT, MuJoCo InvertedPendulum y MuJoCo Reacher con el mismo protocolo de 120 pasos.
- Docencia y prototipos academicos: explicar JEPA, slot attention y planificacion latente con un modelo pequeno (49,79M parametros) que se ejecuta en CPU.

## Benchmarks y rendimiento

Rollout latente JEPA (P=8, smooth-L1, menor es mejor; 400 secuencias de entrenamiento, 120 pasos, 60 secuencias de test):

| Entorno | Modelo | last-copy | linear | Ganancia |
|---|---|---|---|---|
| Physics2D (propio) | 0,0713 | 0,4636 | 0,4636 | 6,50x |
| MiniGrid-Empty-8x8 | 0,0673 | 0,4639 | 0,4641 | 6,89x |
| PushT | 0,0709 | 0,4828 | 0,4828 | 6,81x |
| MuJoCo InvertedPendulum | 0,0712 | 0,4634 | 0,4633 | 6,51x |
| MuJoCo Reacher | 0,0707 | 0,4765 | 0,4765 | 6,74x |

Binding de objetos (Physics2D, run 25):

| Objeto | Slot | Error de centroide |
|---|---|---|
| ball0 (amarilla) | 0 | 2,1 / 2,1 px |
| ball1 (cian) | 1 | 2,1 / 2,6 px |
| ball2 (rosa) | 2 | 1,6 / 1,0 px |
| target (verde) | 3 | 5,6 / 5,0 px |
| background | 4 | supervisado (sin posicion) |

- Sonda ridge (slots a posiciones de bola): R2 0,845, 3,6 px (frente a -0,15 antes de la supervision con mascaras de atencion).
- MAE de rollout de centroides de la dinamica latente (pasos 1 a 6): 0,54, 0,98, 1,45, 1,84, 2,23, 2,72 px.

Planificacion (tarea push de Physics2D: llevar ball0 al target, 20 pasos, 30 episodios):

| Politica | Retorno medio | Distancia final media | Exito |
|---|---|---|---|
| random | -7,23 | 26,1 px | 7% |
| greedy (lookahead latente de 1 paso) | -5,05 | 19,0 px | 10% |
| CEM (imaginacion latente de 6 pasos) | -5,07 | 18,6 px | 10% |
| planificador en espacio de estados (modulo separado) | -3,51 | 9,8 px | 60% |
| oracle greedy (dinamica real) | -1,89 | 1,6 px | 97% |

No hay comparativa frente a DreamerV3, TD-MPC2 ni LeWorldModel en la informacion disponible. El autor advierte que estas cifras son sanity checks con 120 pasos de entrenamiento y miden prediccion latente, no rendimiento en tarea.

## Requisitos de hardware

- VRAM estimada: con 49,79M parametros y pesos en fp32 el checkpoint ocupa aproximadamente 0,2 GB; en inferencia con lotes pequenos el consumo cabe holgadamente en 2-4 GB de VRAM. No se publican cifras oficiales.
- GPU recomendadas: cualquier GPU con >= 4 GB de VRAM es suficiente para inferencia; para entrenamiento, el barrido del autor usa entornos 64x64 y secuencias de 12 frames, por lo que una RTX 3090, RTX 4090, A100 o H100 funcionan sin cuello de botella. No hay datos de throughput.
- Consumer GPU: si cabe en GPUs de gama de entrada con >= 4 GB (GTX 1650, RTX 3050, RTX 4060); tambien se ejecuta en CPU, como muestra el snippet de carga del modelo con `map_location="cpu"`.
- Opciones de despliegue: PyTorch nativo (libreria declarada: `pytorch`). No se proporcionan pesos GGUF, safetensors ni integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Metrica latente (Physics2D) | Planificacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| NeuroWorld-50M | 49,79M | 12 frames, rollouts de 8 pasos | 0,0713 (smooth-L1, P=8) | CEM latente: 10% exito en push | Apache 2.0 | Hugging Face (DevHunterAI) |
| DreamerV3 | no disponible | no disponible | no comparable en la info | no comparable en la info | no disponible | no disponible (sin comparativa del autor) |
| TD-MPC2 | no disponible | no disponible | no comparable en la info | no comparable en la info | no disponible | no disponible (sin comparativa del autor) |
| LeWorldModel | no disponible | no disponible | no comparable en la info | no comparable en la info | no disponible | no disponible (sin comparativa del autor) |

No se dispone de datos de parametros, contexto ni resultados de esas alternativas en la informacion proporcionada; el autor indica explicitamente que no ha ejecutado la comparativa.

## Limitaciones y advertencias

- Los resultados de binding de objetos y planificacion son exclusivamente sobre el mundo sintetico Physics2D; no hay validacion cuantitativa equivalente en MiniGrid, MuJoCo ni PushT.
- La recompensa del planificador latente es ruidosa: el error de centroide del target es de aproximadamente 5 px, lo que hunde el exito del CEM al 10%.
- La capa AdaptiveLIF (spiking) no mostro ventaja medible frente a la ablacion sin LIF.
- No existe comparacion con DreamerV3, TD-MPC2 ni LeWorldModel, por lo que no puede afirmarse superioridad frente a referencias del area.
- Los benchmarks usan 120 pasos de entrenamiento: son sanity checks, no afirmaciones de SOTA.
- Modo de fallo de vocabulario y texto: no es un modelo de lenguaje, no genera texto ni soporta chat, tool calling ni multilenguaje; las filas correspondientes figuran como "no disponible".
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion; aun asi, el autor la presenta como investigacion y prototipo, sin garantias de robustez en produccion.
- Riesgo de sobreajuste al entorno sintetico de 64x64 con 5 acciones discretas; la transferencia a entornos reales no esta demostrada.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso externo, soporte ni mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/DevHunterAI/NeuroWorld-50M
- Ficheros en el repositorio: `neuro_world.py`, `env_physics2d.py`, `train.py`, `benchmarks.py`, `plan_latent.py`, `state_planner3.py`, `neuro_world_50m.pt`
- Paper, blog, demo o repositorio adicional: no disponibles en la informacion proporcionada.
