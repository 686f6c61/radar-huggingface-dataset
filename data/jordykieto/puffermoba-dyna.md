# jordykieto/puffermoba-dyna

## Resumen

Puffermoba-dyna es un artefacto de investigacion publicado por Jordy Kieto que contiene las politicas y los modelos de mundo entrenados para un bucle Dyna continuo sobre el entorno MOBA de PufferLib, un juego con 206 unidades y diez heroes que actuan en cada tick. No es un modelo de lenguaje: es un conjunto de checkpoints de aprendizaje por refuerzo (RL) y de un modelo de mundo estructurado denominado TokenWM, acompanado del codigo necesario para reproducir los experimentos. El objetivo del trabajo es demostrar que una politica puede entrenarse exclusivamente dentro de un modelo de mundo aprendido (el "sueno") y transferir despues al juego real.

La relevancia del artefacto esta en la metodologia: el bucle Dyna alterna la recoleccion de partidas reales con el entrenamiento dentro del modelo de mundo, y la politica estrella (`policies/ppol4_u69.pt`) alcanza un 70,2% de victorias como Radiant sobre 600 partidas reales con semillas no vistas, frente al 33,7% de la misma tuberia antes del bucle Dyna y el 0% del entrenamiento solo en el sueno. El modelo de mundo TokenWM es muy pequeno (0,66 M de parametros), lo que subraya que la contribucion es el procedimiento de entrenamiento y no la escala del modelo.

El repositorio es de tamano practicamente nulo (0,0 GB en Hugging Face), con licencia MIT y libreria PyTorch. Esta pensado para investigadores que quieran reproducir o extender el bucle Dyna en entornos de RL, no para inferencia de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica: encoder + 6 capas MinGRU (una red para los cinco heroes de un bando). Modelo de mundo: TokenWM, modelo de mundo estructurado por tokens |
| Parametros totales | TokenWM: 0,66 M. Politicas: no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch (`.pt`); `model.pt` como state dict y `stats.pt` con estadisticas de normalizacion y configuracion para el modelo de mundo |

## Arquitectura y entrenamiento

La politica sigue la arquitectura del entorno MOBA de PufferLib: un encoder seguido de seis capas MinGRU que producen acciones para los cinco heroes de un mismo bando con una unica red. El modelo de mundo TokenWM opera sobre representaciones estructuradas por tokens del estado del juego (206 unidades, diez heroes actuando cada tick) y se entrena con partidas generadas por las politicas. Se publican cuatro versiones del modelo de mundo: el sueno pre-Dyna (que nunca vio una partida de politica), la primera ronda Dyna (+270 partidas de politica), el Dyna continuo con la primera flota y el Dyna continuo con una flota sana de siete pods.

El entrenamiento sigue un bucle Dyna continuo: se generan partidas reales con una flota de pods PPO, se actualiza el modelo de mundo con esas partidas y se entrena la politica dentro del modelo de mundo, anclando la actualizacion con una restriccion KL. La model card describe una escalera de etapas previas (recompensa moldeada, flota PPO de cinco pods, episodios largos con recompensa de victoria, PPO en el sueno con recompensa del juego) que sirve de linea base. El bucle completo consumio aproximadamente 46.000 partidas reales para entrenar el modelo y seleccionar checkpoints, por lo que el autor aclara explicitamente que no se trata de un resultado de eficiencia de muestras.

## Capacidades

- Jugar al entorno MOBA de PufferLib controlando los cinco heroes de un bando con una sola red.
- Entrenamiento de politicas exclusivamente dentro de un modelo de mundo aprendido y transferencia al entorno real.
- Modelado de mundo estructurado por tokens sobre estados con 206 unidades y diez heroes por tick.
- Bucle Dyna continuo con actualizacion iterativa del modelo de mundo a partir de partidas de politica.
- Anclaje KL para estabilizar el entrenamiento de la politica dentro del modelo de mundo.
- Evaluacion en arena contra la politica que el propio juego incluye (`--opponents net`).
- No soporta tool calling, function calling, agentes de proposito general, vision, audio ni capacidades multilingues: es un artefacto de RL para un entorno concreto.

## Casos de uso

- Reproduccion del experimento principal: clonar el repositorio, descargar los checkpoints y ejecutar `python -m mobawm.rl.arena --policy artifacts/moba/policies/ppol4_u69.pt --games 60 --teams ppo --opponents net --seed-base 70000000` para verificar el rendimiento de la politica estrella en partidas reales.
- Investigacion en model-based RL: usar los cuatro modelos de mundo publicados para estudiar la fidelidad del sueno y como mejora al incorporar partidas de politica, comparando `pre_dyna_fleet20e_at500` con las versiones Dyna.
- Estudio de eficiencia de muestras: el autor documenta unas 46.000 partidas reales consumidas, de modo que el artefacto sirve para analizar el coste real del bucle Dyna frente a alternativas model-free.
- Analisis de curricula y escaleras de entrenamiento: los checkpoints de las etapas 1 a 4 (`e14_armC.pt`, `e36_J_envs128_4x_s2.pt`, `e37_pf1_u7.pt`, `e38_u0017.pt`) permiten estudiar como evoluciona el rendimiento con recompensas moldeadas y flotas PPO.
- Extension a otros entornos de PufferLib: el codigo `mobawm` y el bucle Dyna pueden adaptarse a otros juegos del ecosistema para probar la transferibilidad del metodo.
- Docencia y divulgacion: el contraste entre 0% (solo sueno), 33,7% (sin bucle Dyna) y 70,2% (bucle Dyna completo) es un ejemplo didactico claro de model-based RL con modelo de mundo imperfecto.

## Benchmarks y rendimiento

Resultados de victorias como Radiant sobre partidas reales con semillas no vistas, segun la model card:

| Configuracion | Victorias Radiant |
|---|---|
| Politica estrella, solo entrenada en el sueno (`ppol4_u69.pt`) | 70,2% (421/600, IC 95% 66,4-73,7) |
| Misma tuberia antes del bucle Dyna | 33,7% |
| Entrenamiento solo en el sueno | 0% |

Resultados de holdout por checkpoint:

| Checkpoint | Victorias en holdout |
|---|---|
| `ppol4_u69.pt` | 213/300 (holdout) y 208/300 (holdout2) |
| `ppol4_u49.pt` | 203/300 |
| `ppol4_u10.pt` | 167/300 |
| `ppol_u71.pt` | 159/300 |
| `e38_u0017.pt` | 101/300 |
| `e37_pf1_u7.pt` | 17/300 |
| `e36_J_envs128_4x_s2.pt` | 4/300 |
| `e14_armC.pt` | 0/300 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- No se especifican requisitos de VRAM en la informacion disponible; el modelo de mundo tiene solo 0,66 M de parametros y las politicas son redes MinGRU pequenas, por lo que la inferencia cabe con holgura en cualquier GPU consumer.
- GPU recomendadas: no disponible. Por el tamano de los modelos, una GPU consumer moderna (por ejemplo, RTX 4090 o similar) es mas que suficiente para inferencia; el entrenamiento con flotas de pods PPO puede requerir mas recursos, no detallados.
- Cabe en GPU consumer: si, dado el tamano de los checkpoints.
- Opciones de despliegue: el artefacto requiere el codigo del repositorio GitHub (entorno MOBA de PufferLib y el paquete `mobawm`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (modelos de mundo para MOBA o politicas RL sobre PufferLib) con los que establecer una comparacion de parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El autor aclara que la red incluida en el juego gana todas sus partidas como Radiant y en menos de la mitad de tiempo, por lo que la afirmacion es que una politica entrenada solo en el sueno gana la mayoria de partidas como Radiant, no que sea mejor jugadora.
- Ninguna politica gana como Dire: el rendimiento esta limitado a un bando.
- No es un resultado de eficiencia de muestras: el bucle consumio unas 46.000 partidas reales para entrenar el modelo y seleccionar checkpoints.
- Dependencia fuerte del codigo externo: los checkpoints necesitan el repositorio GitHub con el entorno MOBA de PufferLib y `mobawm`; no son utilizables de forma autonoma.
- Ambito restringido a un unico entorno (MOBA de PufferLib); no hay evidencia de generalizacion a otros juegos o tareas.
- No aplica a tareas de lenguaje, vision, audio ni agentes de proposito general.
- Licencia MIT: permite uso comercial y modificacion, pero el artefacto es de investigacion y no se documentan garantias de robustez en produccion.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de contexto o idioma porque el modelo no opera en esos dominios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jordykieto/puffermoba-dyna
- Dataset de partidas: https://huggingface.co/datasets/jordykieto/puffermoba-dyna-games
- Paper (arXiv 2610.08033): https://arxiv.org/abs/2610.08033
- Codigo en GitHub: https://github.com/JordyKieto/puffermoba-dyna
- Demo en YouTube: https://youtu.be/Uy0OsZlnd5Y
- Investigacion relacionada (PPO Hyrule): https://github.com/JordyKieto/ppo-hyrule
- Investigacion relacionada (Neural Simulators): https://github.com/JordyKieto/neural-simulators
- Investigacion relacionada (CARLA imitation learning): https://github.com/JordyKieto/carla-imitation-learning
- Pagina de investigacion del autor: https://jordykieto.tech/research
