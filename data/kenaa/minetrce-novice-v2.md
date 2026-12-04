# kenaa/minetrce-novice-v2

## Resumen

minetrce-novice-v2 es una política de aprendizaje por refuerzo para Minecraft desarrollada por el usuario kenaa, publicada bajo el identificador `kenaa/minetrce-novice-v2`. No se trata de un modelo de lenguaje: es un agente encarnado (embodied AI) que recibe observaciones estructuradas del entorno (una rejilla de vóxeles egocéntrica de 15x15x15, vectores de entidades cercanas, estado del jugador y paquetes de objetivos) y emite acciones de bajo nivel sobre el juego (movimiento, giro, ataque, colocación de bloques y selección de hotbar).

El modelo implementa una arquitectura denominada `MCSkillMoEPolicy`, una mezcla de expertos (MoE) por habilidades con 22,65 millones de parámetros totales. En esta versión solo están activos los expertos `activity_survival` y `building`; los expertos `mechanics_farm` y `redstone` están congelados como espacios reservados para futuras etapas. El entrenamiento se realizó desde cero sobre 9.563 ticks de supervivencia del dataset `novice_v2`, en una A100 de Colab Pro durante 279,45 segundos en bf16.

Su relevancia es acotada pero concreta: demuestra un pipeline completo de agente encarnado en Minecraft con un puente headless sobre Fabric 1.21.1 y Carpet Mod, y publica métricas de benchmark por tarea. Los resultados son propios de un agente novato: alcanza 6,0 tablones colocados de 13 en construcción y una tasa de zombis eliminados de 0,333, pero no rompe ningún tronco ni completa objetivos de exploración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MCSkillMoEPolicy (MoE por habilidades con encoder de vóxeles 3D, encoder de entidades, encoder estado-objetivo y backbone temporal causal) |
| Parametros totales | 22.654.164 (~22,65 M) |
| Parametros activos | Expertos activos: `activity_survival`, `building`; inactivos/congelados: `mechanics_farm`, `redstone` (recuento de parámetros activos no disponible) |
| Longitud de contexto | Historial causal de 16 ticks |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (agente sobre observaciones de vóxeles y estado del juego; no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | Pesos PyTorch (librería `pytorch`); formato de fichero concreto no disponible |

## Arquitectura y entrenamiento

`MCSkillMoEPolicy` combina cuatro componentes de entrada: un `Voxel3DEncoder` que procesa la rejilla egocéntrica de IDs de bloque de 15x15x15, un `EntitySetEncoder` que codifica hasta 32 entidades cercanas, un `StateGoalEncoder` que integra 14 dimensiones de estado propio, el hotbar y el `GoalPacket`, y un `TemporalBackbone` con dos capas `SkillMoEBlock` que mantiene un historial causal de 16 ticks. La salida se descompone en 7 flags de movimiento, `dyaw` discretizado en 11 bins, `dpitch` en 11 bins, `attack_mine`, `use_place`, `hotbar_slot` y una cabeza de valor, lo que configura un esquema de actor-crítico con acciones discretizadas.

El entrenamiento se realizó desde cero sobre el dataset `kenaa/minetrce-datasets`, partición `novice_v2`, con 9.563 ticks de supervivencia repartidos en cinco tareas de nivel novato. La ejecución empleó precisión bf16 en una A100 de Colab Pro y duró 279,45 segundos, con una pérdida de validación mínima de 1,292 y una precisión de validación en el bin de yaw de 0,8349. No se documenta el uso de RLHF ni DPO, ni el número total de tokens o pasos de optimización. El enrutamiento por expertos es observable en el benchmark: las tareas de exploración, tala, minería y combate enrutan casi por completo a `activity_survival` (entre 0,988 y 1,0), mientras que la construcción enruta a `building` (0,989).

## Capacidades

- Control motor de bajo nivel en Minecraft: emisión de flags de movimiento, giro discretizado en yaw y pitch, ataque/minado, uso/colocación y selección de hotbar.
- Percepción espacial egocéntrica mediante rejilla de vóxeles de 15x15x15 IDs de bloque.
- Percepción de entidades cercanas: codificación de hasta 32 entidades en el entorno inmediato.
- Seguimiento de objetivos estructurados mediante `GoalPacket` junto con estado propio y hotbar.
- Memoria a corto plazo: historial causal de 16 ticks para decisiones dependientes de la secuencia reciente.
- Enrutamiento condicional por habilidad a través de mezcla de expertos con ranuras reservadas para futuras habilidades.
- Estimación de valor del estado mediante cabeza de valor (útil para entrenamiento con refuerzo).
- No soporta tool calling, function calling, razonamiento multi-paso simbólico, visión por imagen real, audio ni capacidades multilingües.

## Casos de uso

- Investigación en agentes encarnados: servir como línea base reproducible de política Skill-MoE entrenada desde cero sobre observaciones de vóxeles, con métricas de benchmark publicadas para comparar variantes.
- Evaluación de pipelines headless de Minecraft: integrar el modelo en el puente Fabric 1.21.1 + Carpet Mod para ejecutar suites de tareas automatizadas sin renderizado gráfico.
- Estudio de enrutamiento MoE por habilidad: analizar cómo se activan `activity_survival` y `building` según la tarea y usar los slots congelados como plantilla para añadir nuevas habilidades.
- Aprendizaje por refuerzo con recompensas escasas: emplear la cabeza de valor y el historial de 16 ticks en entornos de supervivencia donde la señal de recompensa llega con retraso.
- Prototipado de tareas de construcción simples: el experto `building` coloca tablones de forma consistente (6,0 de media sobre 13), lo que permite estudiar colocación estructurada de bloques en un entorno controlado.
- Docencia y demostraciones de embodied AI: el tamaño reducido (22,65 M de parámetros) y el tiempo de entrenamiento inferior a cinco minutos en A100 facilitan reproducir el flujo completo en un curso o taller.
- Pruebas de robustez frente a combate: con una tasa de supervivencia de 0,667 frente a zombis, resulta útil para medir la varianza de políticas novatas en escenarios de riesgo.

## Benchmarks y rendimiento

Suite headless de Minecraft 1.21.1, 3 ensayos por tarea:

| Tarea | Métrica objetivo | Actividad de acciones | Enrutamiento principal |
|---|---|---|---|
| `explore` | `reached_rate`: 0,0; `avg_moved_xz`: 7,7 | No disponible | `activity_survival` (0,988) |
| `chop_tree` | `avg_logs_broken`: 0,0 (máx. 0/4) | `avg_attack_ticks`: 86,0 | `activity_survival` (1,0) |
| `mine_ore` | `avg_ores_mined`: 1,0 (máx. 1/6) | `avg_attack_ticks`: 86,7 | `activity_survival` (0,999) |
| `combat` | `zombie_killed_rate`: 0,333; `alive_rate`: 0,667 | `avg_attack_ticks`: 1,0 | `activity_survival` (0,997) |
| `build_tofu_house` | `avg_planks_placed`: 6,0 (máx. 6/13) | `avg_use_ticks`: 94,3 | `building` (0,989) |

Métricas de entrenamiento: pérdida de validación 1,292; precisión de validación en el bin de yaw 0,8349; tiempo de entrenamiento 279,45 s en bf16 sobre A100.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 22,65 M de parámetros en fp32 el peso ronda los 90 MB, y en bf16 unos 45 MB, por lo que la huella de pesos es trivial frente a la del entorno de Minecraft.
- El cuello de botella real no es la GPU sino la ejecución del servidor headless de Minecraft 1.21.1 con Fabric y Carpet Mod, que requiere CPU y memoria del sistema.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente para el forward pass del modelo; el entrenamiento documentado se hizo en A100, pero por tamaño cabría en GPUs de gama media.
- Cabe en GPU consumer: sí, con margen amplio; el límite práctico lo impone el simulador, no la red.
- Opciones de despliegue: inferencia directa con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que además no aplican a un agente de acciones discretas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Entorno | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| minetrce-novice-v2 | 22,65 M | 16 ticks de historial | Minecraft 1.21.1 (Fabric + Carpet) | MIT | Hugging Face (`kenaa/minetrce-novice-v2`) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables de la misma categoría (políticas Skill-MoE para Minecraft con observaciones de vóxeles) en los datos proporcionados.

## Limitaciones y advertencias

- Rendimiento de nivel novato: no completa objetivos de exploración (`reached_rate` 0,0), no rompe troncos (`avg_logs_broken` 0,0) y mina como máximo 1 de 6 menas.
- Alta actividad de ataque sin resultado: 86,0 y 86,7 ticks de ataque medios en tala y minería con cero troncos y una mena, lo que sugiere acciones repetitivas sin progreso efectivo.
- Enrutamiento casi monolítico: cuatro de cinco tareas se resuelven con `activity_survival`, por lo que la diversidad de expertos está infrautilizada en esta versión.
- Los expertos `mechanics_farm` y `redstone` están congelados; el modelo no cubre agricultura ni redstone.
- Ventana temporal corta: 16 ticks de historial limitan la planificación de tareas de largo horizonte.
- Entrenamiento sobre solo 9.563 ticks y cinco tareas, con 3 ensayos por tarea en el benchmark: la varianza de las métricas es probablemente alta y las cifras deben interpretarse con cautela.
- Sin capacidades de lenguaje natural ni de visión por imagen real; las entradas son exclusivamente estructuradas (vóxeles, entidades, estado, objetivos).
- Sesgos conocidos: no documentados; al entrenarse sobre un conjunto reducido de tareas de supervivencia, es esperable un sesgo hacia comportamientos de esa distribución y escasa generalización fuera de ella.
- Riesgo de sobreajuste al puente concreto Fabric 1.21.1 + Carpet Mod; cambios de versión o de mod pueden invalidar las observaciones.
- Licencia MIT: permite uso comercial y modificación con atribución y sin garantía; conviene conservar el aviso de copyright.
- Uso en producción: no recomendado como agente autónomo sin supervisión dado el bajo éxito en objetivos y la posibilidad de bucles de acción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kenaa/minetrce-novice-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/kenaa/minetrce-datasets
- Paper, blog, repositorio de código y demo: no disponibles en la información proporcionada.
