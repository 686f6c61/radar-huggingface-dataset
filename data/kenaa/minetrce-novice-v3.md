# kenaa/minetrce-novice-v3

## Resumen

minetrce-novice-v3 es una politica de aprendizaje por refuerzo para Minecraft desarrollada por el usuario kenaa, publicada bajo el identificador `kenaa/minetrce-novice-v3`. No es un modelo de lenguaje: se trata de un agente encarnado (embodied AI) que recibe observaciones estructuradas del entorno y emite acciones discretas de control del jugador. El modelo se entrena desde cero sobre observaciones de vóxeles 3D en primera persona, vectores de entidades cercanas, estado del jugador y paquetes de objetivos (GoalPackets) obtenidos mediante un puente headless de Minecraft 1.21.1 con Fabric y Carpet Mod.

La arquitectura, denominada MCSkillMoEPolicy, es una mezcla de expertos (MoE) por habilidades con 23.512.316 parametros totales (unos 22,65 millones) y una etapa activa "novice" que enruta hacia los expertos `activity_survival` y `building`, dejando congelados los slots futuros `mechanics_farm` y `redstone`. El modelo procesa una rejilla egocentrica de bloques de 15x15x15, hasta 32 entidades cercanas y un historial causal de 16 ticks, y produce 7 flags de movimiento, incrementos de orientacion discretizados (11 bins de yaw y 11 de pitch), acciones de ataque, uso/colocacion, seleccion de hotbar y un cabezal de valor.

Su relevancia es acotada pero concreta: es un ejemplo abierto (licencia MIT) de politica encarnada con enrutamiento MoE por habilidades para tareas de supervivencia basica en Minecraft, con un conjunto de benchmarks headless publicado. Con solo 19 descargas y 0 likes, es un artefacto de investigacion temprano mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MCSkillMoEPolicy (MoE por habilidades sobre encoders de vóxeles, entidades y estado/objetivo, con backbone temporal) |
| Parametros totales | 23.512.316 (~22,65 M) |
| Parametros activos | No disponible (expertos activos: `activity_survival`, `building`; inactivos: `mechanics_farm`, `redstone`) |
| Longitud de contexto | Historial causal de 16 ticks; rejilla de vóxeles 15x15x15; hasta 32 entidades cercanas |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje; las GoalPackets son estructuradas) |
| Licencia | MIT |
| Formato de pesos | Pesos PyTorch (libreria `pytorch`); formato de fichero no especificado en la model card |

## Arquitectura y entrenamiento

MCSkillMoEPolicy combina varios encoders especializados: `Voxel3DEncoder` procesa una rejilla egocentrica de IDs de bloque de 15x15x15; `EntitySetEncoder` codifica hasta 32 entidades cercanas; `StateGoalEncoder` integra un vector de autoestado de 14 dimensiones, el hotbar y la GoalPacket estructurada. Sobre estas representaciones se aplica un `TemporalBackbone` con historial causal de 16 ticks y dos capas `SkillMoEBlock`, que enrutan la computacion hacia expertos por habilidad. La salida incluye 7 flags de movimiento, `dyaw` y `dpitch` discretizados en 11 bins cada uno, acciones de ataque y uso/colocacion, seleccion de hotbar y un cabezal de valor, lo que sugiere un esquema de actor-critico con politicas discretas.

El entrenamiento se realizo desde cero sobre el dataset `kenaa/minetrce-datasets` (particion `novice_v3`), con 5.653 ticks de supervivencia repartidos en 5 tareas novato, en una instancia Colab Pro con A100 y precision `bf16`. La mejor perdida de validacion registrada es 1,2416 y la precision de bin de yaw en validacion figura como no disponible. No se documentan tecnicas de RLHF/DPO ni detalles sobre composicion completa del dataset o numero total de tokens, por lo que esos extremos quedan como no disponibles.

## Capacidades

- Control de movimiento en Minecraft: emision de 7 flags de movimiento y cambios discretos de orientacion (yaw y pitch en 11 bins cada uno).
- Interaccion con el mundo: acciones de ataque/minado, uso/colocacion de bloques y seleccion de slot de hotbar.
- Supervivencia basica: el experto `activity_survival` se activa de forma dominante en tareas de exploracion, tala, mineria y combate.
- Construccion basica: el experto `building` se activa en la tarea de construccion de una casa de tofu (probabilidad de enrutamiento 0,851).
- Percepcion espacial 3D: procesa una rejilla egocentrica de bloques de 15x15x15 y hasta 32 entidades cercanas.
- Seguimiento de objetivos estructurados: consume GoalPackets con la meta de la tarea.
- Historial temporal corto: contexto causal de 16 ticks.
- No soporta tool calling, function calling, agentes multi-paso generales ni capacidades multilingues, de vision natural o de audio; no es un modelo de lenguaje.

## Casos de uso

- Investigacion en embodied AI: usar la politica como linea base reproducible para comparar arquitecturas MoE por habilidades en entornos de vóxeles, aprovechando que los pesos y el dataset son abiertos bajo MIT.
- Agentes de supervivencia en servidores de prueba: desplegar el agente en un entorno headless de Minecraft 1.21.1 con Fabric y Carpet Mod para tareas de recoleccion de recursos basicos, dado que el benchmark reporta 1,33 troncos talados de media y 1,0 menas minadas de media.
- Evaluacion de enrutamiento MoE: estudiar como el modelo distribuye la computacion entre `activity_survival` y `building` en funcion de la tarea, con probabilidades de enrutamiento documentadas (0,851 a 1,0).
- Prototipado de pipelines de RL: reutilizar el esquema de observaciones (voxeles, entidades, estado, GoalPacket) y el cabezal de valor como plantilla para entrenar nuevas habilidades sobre el mismo backbone.
- Docencia y demos de agentes encarnados: ilustrar el ciclo percepcion-accion en un entorno de vóxeles con un modelo de solo 22,65 M de parametros que cabe en recursos modestos.
- Benchmarking de entornos headless: emplear la suite de 3 ensayos por tarea como referencia para medir regresiones al modificar el puente Fabric/Carpet o el simulador.
- No recomendado para atencion al cliente, generacion de codigo, analisis de documentos ni ninguna tarea de lenguaje natural: el modelo no procesa texto libre.

## Benchmarks y rendimiento

Resultados de la suite headless de Minecraft 1.21.1 publicada por el autor (3 ensayos por tarea):

| Tarea | Metrica objetivo | Actividad de acciones | Enrutamiento primario |
|---|---|---|---|
| `explore` | `reached_rate`: 0,0; `avg_moved_xz`: 7,7 | No disponible | `activity_survival` (0,986) |
| `chop_tree` | `avg_logs_broken`: 1,33 (max 4/4) | `avg_attack_ticks`: 61,0 | `activity_survival` (1,0) |
| `mine_ore` | `avg_ores_mined`: 1,0 (max 1/6) | `avg_attack_ticks`: 86,3 | `activity_survival` (0,999) |
| `combat` | `zombie_killed_rate`: 0,667; `alive_rate`: 0,667 | `avg_attack_ticks`: 0,7 | `activity_survival` (0,991) |
| `build_tofu_house` | `avg_planks_placed`: 2,67 (max 4/13) | `avg_use_ticks`: 65,7 | `building` (0,851) |

No se han publicado resultados de benchmarks comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 22,65 M de parametros, los pesos en FP32 ocupan aproximadamente 90 MB y en bf16 unos 45 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: el entrenamiento se realizo en una A100 (Colab Pro); para inferencia basta con GPUs consumer como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU consumer: si, con margen amplio.
- Opciones de despliegue: al ser pesos PyTorch con dependencias de entorno (Fabric + Carpet Mod para Minecraft 1.21.1), el despliegue requiere el puente headless del autor; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de politica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros modelos encarnados comparables ni datos que permitan una comparacion rigurosa de parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Rendimiento bajo en las tareas evaluadas: tasa de exito 0,0 en exploracion, 1,0 menas de un maximo de 6 y 2,67 tablones de un maximo de 13, lo que indica una politica en fase temprana.
- Enrutamiento casi colapsado hacia `activity_survival` en cuatro de cinco tareas, lo que sugiere escasa especializacion efectiva del MoE en esta etapa.
- Los expertos `mechanics_farm` y `redstone` estan congelados e inactivos; el modelo no cubre granjas ni redstone.
- Entrenamiento parcial: la model card indica "partial (>50m FP32)s", por lo que el modelo puede estar infraentrenado.
- Contexto temporal muy corto (16 ticks) y ausencia de memoria de largo plazo, lo que limita tareas que requieran planificacion extendida.
- Dependencia estricta del entorno: requiere Minecraft 1.21.1 con Fabric y Carpet Mod y el formato exacto de observaciones; no es portable a otros juegos o simuladores sin reentrenamiento.
- No procesa lenguaje natural ni soporta tool calling; no debe presentarse como modelo de lenguaje.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre 5.653 ticks de tareas novato, el comportamiento queda sesgado hacia esas cinco tareas.
- Riesgo de alucinacion: no aplica en el sentido de lenguaje, pero si existe riesgo de acciones sin sentido o bucles de accion derivados de una politica poco entrenada.
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias; verificar la licencia de Minecraft y de Fabric/Carpet Mod para despliegues.
- Volumen de adopcion muy bajo (19 descargas, 0 likes) y fecha de creacion futura en los metadatos, lo que aconseja tratar el artefacto con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kenaa/minetrce-novice-v3
- Dataset de entrenamiento: https://huggingface.co/datasets/kenaa/minetrce-datasets
- No se han encontrado en la informacion disponible enlaces a papers, blogs, repositorios de codigo ni demos adicionales.
