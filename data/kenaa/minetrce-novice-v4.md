# kenaa/minetrce-novice-v4

## Resumen

minetrce-novice-v4 es una política de aprendizaje por refuerzo para Minecraft desarrollada por el usuario kenaa (kenaa en Hugging Face) bajo el nombre de proyecto minetrce. No es un modelo de lenguaje: es una red neuronal de tipo Skill-MoE diseñada para controlar un agente dentro de Minecraft de forma nativa, entrenada desde cero sobre observaciones estructuradas de vóxeles 3D, entidades cercanas, estado del jugador y paquetes de objetivos (GoalPackets). El modelo se conecta a una instancia headless de Minecraft 1.21.1 mediante un puente basado en Fabric y Carpet Mod.

La arquitectura, denominada MCSkillMoEPolicy, combina un encoder de vóxeles de 15x15x15 bloques, un encoder de conjuntos de hasta 32 entidades cercanas, un encoder de estado y objetivo, y un backbone temporal con historial causal de 16 ticks y dos capas SkillMoEBlock. El modelo tiene 24,22 millones de parámetros y activa únicamente dos expertos en la etapa "novice" (activity_survival y building), dejando otros dos slots (mechanics_farm y redstone) congelados para fases futuras.

Su relevancia radica en que demuestra un enfoque de "conocimiento nativo de Minecraft sin LLM": en lugar de apoyarse en un modelo de lenguaje, integra sondas tensoriales que codifican conocimiento del dominio (alturas de menas, árbol tecnológico, tiers de herramientas, cadenas de pensamiento simbólicas de 4 pasos). Es un caso de estudio sobre IA encarnada (embodied AI), enrutamiento condicional por habilidades y evaluación en entorno real headless.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MCSkillMoEPolicy: encoder de voxeles 3D (15x15x15), encoder de entidades, encoder estado+objetivo, backbone temporal causal (16 ticks) con 2 capas SkillMoEBlock |
| Parametros totales | 24.224.534 (~24,22 M) |
| Parametros activos | No es MoE de escala de lenguaje; enrutamiento por expertos de habilidad con 2 activos en etapa novice (activity_survival, building) y 2 congelados (mechanics_farm, redstone) |
| Longitud de contexto | Historial causal de 16 ticks |
| Tipos de cuantizacion | no disponible (entrenamiento en bf16; no se documentan pesos cuantizados) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (libreria pytorch); tamano de repo 0,1 GB |

## Arquitectura y entrenamiento

MCSkillMoEPolicy es una red neuronal modular compuesta por cuatro encoders especializados y un backbone temporal. El Voxel3DEncoder procesa una rejilla egocéntrica de 15x15x15 IDs de bloque; el EntitySetEncoder codifica hasta 32 entidades cercanas; el StateGoalEncoder combina un vector de estado propio de 14 dimensiones, la hotbar y un GoalPacket estructurado; y el TemporalBackbone mantiene un historial causal de 16 ticks sobre el que operan dos capas SkillMoEBlock. La salida incluye 7 flags de movimiento, dyaw discretizado en 11 bins, dpitch en 11 bins, attack_mine, use_place, hotbar_slot y una cabeza de valor. El enrutamiento por expertos de habilidad permite activar subredes específicas (supervivencia, construcción) y mantener otras congeladas para fases posteriores.

El entrenamiento se realizó desde cero sobre el dataset kenaa/minetrce-datasets (split novice_v4, 5.653 ticks de supervivencia en 5 tareas novice), con un tiempo total de 431,39 s en bf16 y una mejor pérdida de validación de 1,605. La precisión de bin de yaw en validación no está disponible. El modelo integra además 5.940 sondas tensoriales nativas que codifican conocimiento del dominio (ore_y, tech_tree, block_tier, adaptive_cot): la precisión del modo reflexión/pensamiento adaptativo es 1,0, la de la cadena de pensamiento simbólica de 4 pasos (PlanToken) es 0,9963, la de dirección de menas entre versiones es 0,9733 (MAE de ore_y de 4,31 bloques) y las de tier de herramienta y prerrequisitos del árbol tecnológico son 0,9584 y 1,0 respectivamente. No se documenta uso de RLHF ni DPO; el pipeline declarado es reinforcement-learning.

## Capacidades

- Control de agente encarnado en Minecraft 1.21.1 mediante observaciones de vóxeles 3D egocéntricos.
- Emisión de acciones de bajo nivel: 7 flags de movimiento, giro (yaw/pitch) discretizado, ataque/minado, uso/colocación y selección de hotbar.
- Enrutamiento condicional por habilidad: supervivencia y construcción activas; agricultura/mecánicas y redstone reservadas.
- Conocimiento nativo del dominio sin LLM: alturas de menas por versión, tiers de herramientas y prerrequisitos del árbol tecnológico.
- Cadena de pensamiento simbólica de 4 pasos (PlanToken) para planificación de objetivos.
- Modo adaptativo reflexión/pensamiento según contexto.
- Estimación de valor mediante cabeza de valor (compatible con RL).
- Integración con puente headless Fabric + Carpet Mod para evaluación automatizada.
- No dispone de capacidades de lenguaje natural, visión RGB, audio ni tool calling al uso.

## Casos de uso

- Investigación en IA encarnada: usar el modelo como política base para experimentos de aprendizaje por refuerzo en entornos de vóxeles, aprovechando su cabeza de valor y su historial causal de 16 ticks.
- Evaluación de enrutamiento por expertos: analizar cómo el SkillMoE deriva tareas a activity_survival o building y estudiar el desbloqueo de los slots mechanics_farm y redstone en fases posteriores.
- Benchmarking headless reproducible: desplegar la suite de 1.21.1 con Fabric + Carpet Mod para medir tasas de éxito en explore, chop_tree, mine_ore, combat y build_tofu_house de forma automatizada.
- Estudio de conocimiento de dominio sin LLM: emplear las sondas tensoriales (ore_y, tech_tree, block_tier) para comparar representaciones internas frente a enfoques basados en modelos de lenguaje.
- Agente de minería y recolección: pese a los resultados limitados actuales (1,67 menas de media), sirve como punto de partida para tareas de minado en pipelines de investigación con recompensas densas.
- Construcción asistida en entornos controlados: la ruta al experto building (0,827) permite experimentar con colocación de bloques (4,0 planchas de media) en escenarios de construcción simples.
- Educación y divulgación: ejemplo didáctico de arquitectura MoE aplicada a control, con código y pesos ligeros (0,1 GB) aptos para portátiles.

## Benchmarks y rendimiento

Suite headless de Minecraft 1.21.1 (3 ensayos por tarea):

| Tarea | Metrica objetivo | Actividad de accion | Enrutamiento primario |
|---|---|---|---|
| explore | reached_rate: 0,0; avg_moved_xz: 7,7 | — | activity_survival (0,985) |
| chop_tree | avg_logs_broken: 0,0 (max 0/4) | avg_attack_ticks: 86,0 | activity_survival (1,0) |
| mine_ore | avg_ores_mined: 1,67 (max 2/6) | avg_attack_ticks: 84,7 | activity_survival (0,998) |
| combat | zombie_killed_rate: 0,667; alive_rate: 0,667 | avg_attack_ticks: 1,0 | activity_survival (0,984) |
| build_tofu_house | avg_planks_placed: 4,0 (max 6/13) | avg_use_ticks: 66,0 | building (0,827) |

Sondas de conocimiento nativo:

| Sonda | Metrica | Valor |
|---|---|---|
| Modo reflexion/pensamiento adaptativo | precision | 1,0 |
| Cadena de pensamiento simbolica (PlanToken, 4 pasos) | precision | 0,9963 |
| Direccion de menas entre versiones | precision | 0,9733 |
| Error absoluto de altura de mena | MAE (bloques) | 4,31 |
| Tier de herramienta | precision | 0,9584 |
| Prerrequisitos del arbol tecnologico | precision | 1,0 |

No se han publicado resultados de benchmarks frente a modelos comparables en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 24,22 M de parametros, los pesos en bf16 ocupan aproximadamente 48 MB y en fp32 unos 97 MB, más los buffers de observación (rejilla 15x15x15 y entidades).
- GPU recomendadas: cualquier GPU moderna con soporte bf16; suficiente una RTX 3060 o superior. Para entrenamiento, una RTX 4090 o A100 aceleran las épocas, aunque el entrenamiento reportado (431 s) sugiere que es viable en GPU de consumo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU con al menos 2-4 GB de VRAM, incluidas GTX 1650 o superiores.
- Opciones de despliegue: PyTorch nativo; requiere el puente headless de Minecraft 1.21.1 con Fabric + Carpet Mod. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a este tipo de modelo).
- Latencia y throughput: no disponibles; el bucle de decisión opera a nivel de tick (16 ticks de historial causal).

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Las alternativas habituales en IA encarnada para Minecraft (políticas basadas en RL o agentes con LLM como Voyager) no aparecen referenciadas ni medidas en la model card, por lo que no es posible establecer una comparación con datos verificables.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| minetrce-novice-v4 | 24,22 M | 16 ticks | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento empírico bajo en varias tareas: reached_rate de 0,0 en explore y 0,0 registros talados en chop_tree; mine_ore solo alcanza 1,67 de 6 menas y build_tofu_house 4,0 de 13 planchas.
- Entrenamiento con solo 5.653 ticks en 5 tareas: cobertura limitada y riesgo alto de sobreajuste (pérdida de validación de 1,605).
- La precisión de bin de yaw en validación no está disponible, lo que impide validar la calidad del control de orientación.
- Dos de los cuatro expertos (mechanics_farm, redstone) están congelados: no cubre agricultura, mecánicas avanzadas ni redstone.
- Dependencia estricta del entorno: requiere Minecraft 1.21.1, Fabric y Carpet Mod; no es portable a otros juegos ni a entornos sin ese puente.
- No es un modelo de lenguaje: no procesa texto libre, no soporta tool calling convencional ni conversación, y no tiene capacidades multilingües.
- Riesgo de sobreajuste a la distribución de las cinco tareas novice; el conocimiento de menas por versión es aproximado (MAE de 4,31 bloques).
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte; conviene auditar los pesos antes de integrarlos en producción.
- Con 18 descargas y 0 likes, la comunidad de validación es prácticamente inexistente; los resultados no han sido replicados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kenaa/minetrce-novice-v4
- Dataset: https://huggingface.co/datasets/kenaa/minetrce-datasets
- Perfil del autor: https://huggingface.co/kenaa
