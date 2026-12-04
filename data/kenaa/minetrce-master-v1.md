# kenaa/minetrce-master-v1

## Resumen

minetrce-master-v1 es una política de aprendizaje por refuerzo (reinforcement learning) diseñada para operar dentro de Minecraft 1.21.1 de forma nativa. La desarrolla el autor independiente kenaa y se publica bajo licencia MIT. A diferencia de los modelos de lenguaje generativos, este modelo no produce texto: recibe observaciones estructuradas del entorno (una rejilla de vóxeles 3D de 15x15x15 bloques centrada en el agente, vectores de entidades cercanas, estado del jugador y objetivos estructurados GoalPackets) y emite acciones discretas de control del personaje.

La arquitectura, denominada MCSkillMoEPolicy, es una mezcla de expertos (MoE) de habilidad con unos 24,22 millones de parámetros totales. El modelo se entrena desde cero mediante un puente headless de Minecraft con Fabric y el mod Carpet, lo que permite simular el juego sin renderizado gráfico. La etapa activa actual, "master", enruta las acciones hacia los expertos `activity_survival` y `building`, mientras que los expertos `mechanics_farm` y `redstone` están congelados como ranuras futuras.

Su relevancia radica en el ámbito de la IA encarnada (embodied AI) en entornos de vóxeles: demuestra un enfoque modular por habilidades sobre un mundo abierto y programable como Minecraft. El modelo es pequeño (0,1 GB de repositorio) y su entrenamiento reportado es muy breve (151,66 s en bf16), lo que lo sitúa como un prototipo experimental más que como un sistema de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MCSkillMoEPolicy: mezcla de expertos (MoE) de habilidad con codificadores de vóxeles, entidades y estado/objetivo, backbone temporal causal y 2 capas SkillMoEBlock |
| Parametros totales | 24.224.534 (~24,22 M) |
| Parametros activos | Etapa `master`: expertos activos `activity_survival` y `building`; expertos congelados/inactivos `mechanics_farm` y `redstone` (número de parámetros activos no disponible) |
| Longitud de contexto | Historial causal de 16 ticks |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje; opera sobre observaciones estructuradas) |
| Licencia | MIT |
| Formato de pesos | Pesos PyTorch (librería pytorch); formatos concretos no disponibles |

## Arquitectura y entrenamiento

La arquitectura MCSkillMoEPolicy combina varios codificadores especializados. Un `Voxel3DEncoder` procesa la rejilla egocéntrica de identificadores de bloque de 15x15x15; un `EntitySetEncoder` procesa hasta 32 entidades cercanas; y un `StateGoalEncoder` procesa un vector de estado propio de 14 dimensiones, la hotbar y el GoalPacket. Sobre estas representaciones actúa un `TemporalBackbone` con historial causal de 16 ticks y dos capas `SkillMoEBlock`, que enrutan el cómputo hacia expertos por habilidad. La salida incluye 7 indicadores de movimiento, `dyaw` discretizado en 11 bins, `dpitch` en 11 bins, `attack_mine`, `use_place`, `hotbar_slot` y una cabeza de valor.

El entrenamiento se realizó sobre el dataset `kenaa/minetrce-datasets` (variante `novice_v1`), compuesto por 1.866 ticks de supervivencia repartidos en 5 tareas para principiantes. El tiempo de entrenamiento reportado es de 151,66 s en bf16, con una pérdida de validación mínima de 2,6519 y una precisión de bin de yaw en validación de 0,652. No se detalla en la información disponible la composición completa del dataset ni si se emplearon técnicas de RLHF o DPO; el pipeline declarado es reinforcement-learning.

## Capacidades

- Control de agente encarnado en Minecraft 1.21.1 mediante acciones discretas (movimiento, giro, ataque/minado, uso/colocación y selección de hotbar).
- Percepción de entorno por vóxeles 3D egocéntricos de 15x15x15 bloques.
- Percepción de entidades cercanas (hasta 32) mediante codificador de conjuntos.
- Procesamiento de objetivos estructurados (GoalPacket) para condicionar la política a tareas concretas.
- Enrutamiento por habilidad mediante mezcla de expertos (supervivencia, construcción y ranuras congeladas de granja y redstone).
- Memoria temporal corta: historial causal de 16 ticks.
- Cabeza de valor, lo que sugiere uso en esquemas de aprendizaje por refuerzo con estimación de valor.
- No dispone de generación de texto, visión por imagen, tool calling ni capacidades multilingües.

## Casos de uso

- Investigación en IA encarnada: servir como banco de pruebas para estudiar enrutamiento MoE por habilidades en un mundo de vóxeles abierto, comparando la política entrenada con líneas base.
- Automatización de tareas de supervivencia: la política puede gestionar el estado del agente y reaccionar a entidades cercanas para mantenerse con vida, como muestra la tasa de supervivencia de 1,0 en el benchmark de combate con cristales del End.
- Construcción básica guiada por objetivos: con el experto `building` activo, puede colocar planchas según un GoalPacket, útil para estudiar la descomposición de tareas de construcción en subtareas.
- Evaluación de entornos headless: integrarse en el puente Fabric + Carpet para ejecutar experimentos reproducibles sin renderizado, acelerando ciclos de evaluación.
- Aprendizaje por refuerzo con recompensas dispersas: la cabeza de valor y el historial de 16 ticks permiten experimentar con estimación de valor y crédito temporal en tareas de Minecraft.
- Prototipado de políticas modulares: las ranuras congeladas (`mechanics_farm`, `redstone`) permiten investigar la incorporación incremental de nuevas habilidades sin reentrenar desde cero.
- Docencia y divulgación: ejemplo compacto (24,22 M de parámetros) de arquitectura MoE aplicada a control, adecuado para demostraciones y cursos.

## Benchmarks y rendimiento

Resultados del conjunto de benchmarks master en Minecraft 1.21.1 headless (3 ensayos por tarea):

| Tarea | Métrica objetivo | Enrutamiento primario |
|---|---|---|
| `redstone_circuit` | `avg_redstone_placed`: 4,67 (máx. 5/5) | `redstone` (0,786) |
| `redstone_piston_gate` | `avg_components_placed`: 1,33 (máx. 2/4) | `redstone` (0,554) |
| `end_crystal_combat` | `alive_rate`: 1,0; `avg_attack_ticks`: 5,3 | `activity_survival` (0,987) |
| `mob_farm_retention` (experto `mechanics_farm` congelado) | `avg_cobble_placed`: 5,67 (máx. 7) | `mechanics_farm` (0,598) |
| `house_wall_retention` (experto `building` congelado) | `avg_planks_placed`: 2,0 (máx. 6) | `building` (0,362) |

Además, en validación se reporta una precisión de bin de yaw de 0,652 y una pérdida de validación de 2,6519. No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- El modelo tiene ~24,22 M de parámetros y el repositorio ocupa 0,1 GB, por lo que la inferencia cabe holgadamente en cualquier GPU de consumo actual e incluso en CPU.
- VRAM estimada para inferencia: por debajo de 1 GB en precisión completa; no se dispone de cifras oficiales de cuantización.
- GPU recomendadas: cualquier GPU con soporte PyTorch (por ejemplo, RTX 3060 o superior); para entrenamiento en bf16 se recomienda una GPU con soporte bf16 nativo (Ampere o posterior).
- Despliegue: al ser un modelo PyTorch de política de RL, se integra mediante el puente headless de Minecraft 1.21.1 con Fabric + Carpet; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El entrenamiento reportado de 151,66 s en bf16 sugiere un coste computacional muy bajo.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Las alternativas habituales en IA encarnada en Minecraft (por ejemplo, políticas basadas en VPT, MineDojo o Voyager) no aparecen citadas ni evaluadas en la información disponible, por lo que no se ofrece comparación numérica.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| minetrce-master-v1 | ~24,22 M | 16 ticks | MIT | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Entrenado únicamente sobre 1.866 ticks de supervivencia en 5 tareas para principiantes (`novice_v1`), lo que limita la generalización a escenarios más complejos.
- Los expertos `mechanics_farm` y `redstone` están congelados; el rendimiento en tareas de granja y redstone es bajo (por ejemplo, 2,0 planchas de 6 en `house_wall_retention`).
- Riesgo de sobreajuste y de comportamiento frágil fuera de la distribución de entrenamiento; no se documentan evaluaciones de robustez.
- Ventana temporal muy corta (16 ticks), insuficiente para tareas que requieran planificación a largo plazo.
- No es un modelo de lenguaje: no procesa instrucciones en lenguaje natural ni soporta tool calling, agentes multi-paso o capacidades multilingües.
- No se documentan sesgos específicos ni evaluaciones de seguridad; al ser un prototipo experimental con 20 descargas y 0 likes, carece de validación comunitaria.
- Licencia MIT: permite uso comercial y modificación, pero no se ofrece garantía alguna por parte del autor.
- Dependencia del entorno concreto (Minecraft 1.21.1, Fabric + Carpet) para su ejecución; no es portable a otros entornos sin adaptación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kenaa/minetrce-master-v1
- Dataset: https://huggingface.co/datasets/kenaa/minetrce-datasets
- No se han encontrado en la búsqueda web papers, blogs, repositorios ni demos adicionales en la información disponible.
