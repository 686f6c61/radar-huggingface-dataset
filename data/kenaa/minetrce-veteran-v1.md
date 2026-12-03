# kenaa/minetrce-veteran-v1

## Resumen

minetrce-veteran-v1 es una política de aprendizaje por refuerzo para Minecraft desarrollada por el usuario kenaa, publicada bajo el identificador `kenaa/minetrce-veteran-v1`. No es un modelo de lenguaje: se trata de un agente encarnado (embodied AI) que recibe observaciones estructuradas del mundo (una rejilla de vóxeles egocéntrica de 15x15x15 identificadores de bloque, vectores de entidades cercanas y estado del jugador) y emite acciones discretas de movimiento, rotación, ataque, colocación y selección de hotbar. La arquitectura, denominada `MCSkillMoEPolicy`, es una mezcla de expertos (MoE) por habilidades con 23.512.308 parámetros totales y un backbone temporal sobre 16 ticks de historia causal.

El modelo se entrenó desde cero sobre un conjunto de datos propio (`kenaa/minetrce-datasets`, split `novice_v1`, 3.555 ticks de supervivencia en 5 tareas novato) mediante un puente headless de Minecraft 1.21.1 con Fabric y Carpet Mod. La relevancia actual es acotada: se trata de un experimento de investigación sobre políticas MoE modulares en entornos de vóxeles, con un tamaño de repositorio de 0,1 GB y 21 descargas, no de un modelo listo para producción.

La etapa activa es `veteran`, con los expertos `activity_survival` y `building` operativos y los huecos `mechanics_farm` y `redstone` congelados o inactivos. Los resultados del benchmark propio muestran un rendimiento desigual: buena precisión en la predicción de yaw (0,9842 en validación) pero tasas de éxito bajas en tareas de supervivencia y minería en el conjunto de evaluación veteran.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MCSkillMoEPolicy (MoE por habilidades con encoder de vóxeles 3D, encoder de entidades, encoder estado-objetivo y backbone temporal) |
| Parámetros totales | 23.512.308 (~22,65 M) |
| Parámetros activos | No disponible (la model card indica expertos activos por etapa, no recuento de parámetros activos) |
| Longitud de contexto | 16 ticks de historia causal (TemporalBackbone) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | Pesos PyTorch (librería `pytorch`); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

`MCSkillMoEPolicy` combina cuatro componentes de entrada: un `Voxel3DEncoder` que procesa una rejilla egocéntrica de 15x15x15 identificadores de bloque, un `EntitySetEncoder` que codifica hasta 32 entidades cercanas, un `StateGoalEncoder` que integra 14 dimensiones de estado propio más hotbar y un `GoalPacket` estructurado, y un `TemporalBackbone` con 2 capas `SkillMoEBlock` que modela 16 ticks de historia causal. La salida son 7 flags de movimiento, `dyaw` y `dpitch` discretizados en 11 bins cada uno, `attack_mine`, `use_place`, `hotbar_slot` y una cabeza de valor, lo que configura un esquema de actor-crítico sobre acciones discretas.

El entrenamiento se realizó desde cero en Colab Pro con una A100, en `bf16`, durante 312,16 segundos, sobre el split `novice_v1` (3.555 ticks de supervivencia en 5 tareas novato). Se reporta una mejor pérdida de validación de 0,0495 y una precisión de bin de yaw en validación de 0,9842. No se documentan detalles sobre composición exacta del dataset, uso de RLHF/DPO (no aplicable a este dominio), ni innovaciones como decodificación especulativa o atención lineal. La modularidad por expertos de habilidad es el rasgo técnico diferencial: los expertos `mechanics_farm` y `redstone` están congelados como huecos futuros, lo que sugiere un diseño pensado para ampliación incremental por habilidades.

## Capacidades

- Control de agente encarnado en Minecraft 1.21.1 vía puente Fabric + Carpet Mod en modo headless.
- Percepción de vóxeles 3D egocéntricos (15x15x15 identificadores de bloque) y de hasta 32 entidades cercanas.
- Emisión de acciones discretas: 7 flags de movimiento, rotación en yaw y pitch (11 bins cada eje), ataque/minado, uso/colocación y selección de hotbar.
- Enrutamiento por experto de habilidad: `activity_survival` y `building` activos en la etapa `veteran`; `mechanics_farm` y `redstone` inactivos o congelados.
- Condicionamiento por `GoalPacket` estructurado, lo que permite especificar objetivos de tarea.
- Memoria temporal corta de 16 ticks para decisiones dependientes de historia reciente.
- Cabeza de valor para estimación de retorno (esquema actor-crítico).
- No soporta tool calling, function calling, agentes multi-paso genéricos, capacidades multilingües, visión natural, audio ni modo de razonamiento. No es un modelo de lenguaje.

## Casos de uso

- Investigación en políticas MoE modulares para entornos de vóxeles: el diseño por expertos de habilidad permite estudiar el enrutamiento y la especialización, comparando la ruta primaria observada en cada tarea del benchmark (por ejemplo, `building` con 0,991 en `house_wall_2layer`).
- Experimentos de aprendizaje por refuerzo con observaciones estructuradas: sirve como baseline reproducible para probar variantes de encoder de vóxeles o de backbone temporal sobre el mismo dataset `novice_v1`.
- Evaluación de agentes en entornos headless de Minecraft: el puente Fabric + Carpet Mod 1.21.1 permite ejecutar suites de benchmark automatizadas sin renderizado, útil para comparar políticas.
- Construcción de prototipos de comportamiento de supervivencia: el experto `activity_survival` puede emplearse para estudiar políticas de evasión de peligro, aunque con las limitaciones de éxito observadas.
- Docencia y demostraciones de embodied AI: el tamaño reducido (22,65 M de parámetros, 0,1 GB de repo) permite ejecutar el modelo en hardware modesto para clases o talleres.
- Base para ampliación por habilidades: los huecos congelados `mechanics_farm` y `redstone` están pensados para entrenar nuevos expertos sin reentrenar el resto de la política, lo que facilita proyectos de extensión.

## Benchmarks y rendimiento

Resultados del headless Minecraft 1.21.1 Veteran Benchmark Suite (3 ensayos por tarea), según la model card:

| Tarea | Métrica objetivo | Enrutamiento primario |
|---|---|---|
| `nether_hazard` | `reached_rate`: 0,0; `alive_rate`: 0,333 | `activity_survival` (0,889) |
| `mob_farm_base` | `avg_cobble_placed`: 4,67 (máx. 6) | `mechanics_farm` (0,558) |
| `house_wall_2layer` (con `building` congelado) | `avg_planks_placed`: 3,67 (máx. 6) | `building` (0,991) |
| `novice_mine_retention` | `avg_ores_mined`: 0,67 | `activity_survival` (0,999) |

Métricas de entrenamiento: mejor pérdida de validación 0,0495; precisión de bin de yaw en validación 0,9842; tiempo de entrenamiento 312,16 s en A100 con `bf16`. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no aplican a este dominio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 22,65 M de parámetros en `bf16`, el peso ronda los 45 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer con varios GB de VRAM, aunque el consumo real depende de los buffers del entorno Minecraft headless.
- GPU recomendadas: el entrenamiento se realizó en una A100 (Colab Pro); para inferencia basta una GPU consumer moderna, si bien no se documentan requisitos mínimos.
- Cabe en GPU consumer: sí, por tamaño de parámetros; no se especifican modelos concretos.
- Opciones de despliegue: pesos PyTorch con librería `pytorch`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a una política de RL). El despliegue requiere el puente Fabric + Carpet Mod de Minecraft 1.21.1.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (políticas MoE encarnadas para Minecraft) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Rendimiento limitado en las tareas evaluadas: `reached_rate` de 0,0 en `nether_hazard`, `avg_ores_mined` de 0,67 en `novice_mine_retention` y `avg_cobble_placed` de 4,67 sobre 6 en `mob_farm_base`.
- Entrenado solo sobre 3.555 ticks del split `novice_v1` en 5 tareas novato; la generalización a tareas veteran o a otros mundos no está demostrada.
- Expertos `mechanics_farm` y `redstone` congelados o inactivos: la política no cubre granjas de mecánicas ni redstone de forma fiable.
- Ventana temporal de solo 16 ticks, insuficiente para tareas que requieren planificación a largo plazo.
- No es un modelo de lenguaje: no soporta tool calling, agentes multi-paso genéricos, multilingüismo ni visión natural.
- No se documentan sesgos, tasas de alucinación (concepto no aplicable) ni restricciones de licencia más allá de MIT, que permite uso comercial con atribución.
- Proyecto de investigación con 21 descargas y 1 like; sin garantías de mantenimiento, soporte ni estabilidad de la API.
- Dependencia del puente Fabric + Carpet Mod de Minecraft 1.21.1 para cualquier despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kenaa/minetrce-veteran-v1
- Dataset: https://huggingface.co/datasets/kenaa/minetrce-datasets
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
