# kenaa/minetrce-novice-v1

## Resumen

minetrce-novice-v1 es una política de aprendizaje por refuerzo encarnado (embodied AI) para Minecraft, desarrollada por el usuario kenaa. El modelo aprende desde cero a partir de observaciones estructuradas del entorno: una rejilla egocéntrica de bloques de 15x15x15, vectores de entidades cercanas, estado del jugador y paquetes de objetivos (GoalPackets) enviados a través de un puente headless de Minecraft 1.21.1 con Fabric y Carpet Mod. No se trata de un modelo de lenguaje, sino de un agente que traduce percepciones del mundo voxel en acciones de control discretizadas.

La arquitectura, denominada MCSkillMoEPolicy, es una mezcla de expertos (MoE) con 22,65 millones de parámetros totales. En esta versión novice solo están activos dos expertos: activity_survival y building; los expertos mechanics_farm y redstone permanecen congelados como espacios reservados para futuras etapas. El modelo produce banderas de movimiento, incrementos de orientación (dyaw y dpitch) discretizados en 11 bins cada uno, acciones de ataque/minado, uso/colocación, selección de hotbar y un value head.

Su relevancia radica en que ejemplifica un enfoque modular de habilidades para agentes encarnados en entornos abiertos y de mundo abierto como Minecraft, con un entrenamiento extremadamente ligero (98,08 segundos en bf16 sobre una A100 de Colab Pro) y un repositorio de apenas 0,1 GB. Es un modelo de investigación temprana, con 19 descargas y sin likes, orientado a experimentación con RL y sistemas MoE aplicados a control motor discreto en voxels.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MCSkillMoEPolicy (MoE con encoders de voxel 3D, entidades, estado/objetivo y backbone temporal causal) |
| Parametros totales | 22.654.164 (~22,65 M) |
| Parametros activos | 2 expertos activos (activity_survival, building); 2 congelados (mechanics_farm, redstone) |
| Longitud de contexto | 16 ticks de historial causal |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | no disponible (libreria pytorch; repo de 0,1 GB) |

## Arquitectura y entrenamiento

MCSkillMoEPolicy combina varios encoders especializados: Voxel3DEncoder procesa la rejilla de IDs de bloque de 15x15x15; EntitySetEncoder codifica hasta 32 entidades cercanas; StateGoalEncoder integra 14 dimensiones de estado propio, hotbar y GoalPacket. Sobre ellos actúa un TemporalBackbone que modela 16 ticks de historial causal, seguido de dos capas SkillMoEBlock que enrutan la representación hacia los expertos de habilidad. La salida incluye 7 banderas de movimiento, dyaw y dpitch discretizados en 11 bins cada uno, attack_mine, use_place, hotbar_slot y un value head, lo que sugiere un esquema de actor-crítico.

El entrenamiento se realizó desde cero sobre el dataset kenaa/minetrce-datasets (novice_v1), con 3.818 ticks de supervivencia repartidos en 5 tareas novatas, durante 98,08 segundos en bf16 sobre una A100 de Colab Pro. La mejor pérdida de validación fue 1,3531 y la precisión de bin de yaw en validación alcanzó 0,7746. No se documenta el uso de RLHF, DPO ni técnicas de decodificación especulativa; el paradigma es aprendizaje por refuerzo con observaciones estructuradas y evaluación en bucle cerrado sobre Minecraft headless.

## Capacidades

- Control de movimiento en Minecraft: genera banderas de movimiento, incrementos de orientación (dyaw/dpitch en 11 bins) y acciones de ataque/minado y uso/colocación.
- Percepción voxel egocéntrica: interpreta una rejilla de bloques de 15x15x15 y hasta 32 entidades cercanas.
- Gestión de inventario básica: selección de slot de hotbar.
- Enrutamiento por habilidades: el MoE activa expertos según la tarea (activity_survival para explorar, talar, minar y combatir; building para construcción).
- Seguimiento de objetivos: consume GoalPackets estructurados para orientar la conducta.
- Estimación de valor: incluye un value head, útil para esquemas actor-crítico.
- Capacidades multilingües: no aplica; no es un modelo de lenguaje.
- Tool calling, agentes multi-paso y modos de razonamiento extendido: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en RL encarnado: servir como política base reproducible para experimentar con MoE de habilidades en Minecraft, gracias a su tamaño reducido (22,65 M) y entrenamiento en menos de dos minutos.
- Evaluación de enrutamiento de expertos: analizar cómo el modelo asigna pesos a activity_survival frente a building en tareas como build_tofu_house, donde el experto de construcción domina con 0,997.
- Benchmark de agentes en mundo abierto: usar las cinco tareas novatas (explore, chop_tree, mine_ore, combat, build_tofu_house) como suite de evaluación en bucle cerrado con Minecraft 1.21.1 headless.
- Prototipado de percepción voxel: reutilizar Voxel3DEncoder y EntitySetEncoder como componentes para otros agentes que operen sobre rejillas de bloques.
- Educación y divulgación: ejemplo didáctico de arquitectura MoE aplicada a control motor discreto, con métricas de validación claras (loss 1,3531, accuracy de yaw 0,7746).
- Base para currículos de habilidades: extender el modelo activando los expertos congelados mechanics_farm y redstone para tareas de agricultura y redstone en fases posteriores.
- Integración en pipelines de simulación: desplegar el agente sobre el puente Fabric + Carpet Mod para pruebas automatizadas de comportamiento en servidores de Minecraft.

## Benchmarks y rendimiento

Evaluación en bucle cerrado sobre Minecraft 1.21.1 headless (datos de la model card):

| Tarea | Pasos | Movimiento horizontal | Delta de yaw | Experto principal (peso) |
|---|---:|---:|---:|---|
| explore | 40 | 16,7 | 0,0° | activity_survival (0,997) |
| chop_tree | 45 | 4,2 | 0,0° | activity_survival (0,999) |
| mine_ore | 45 | 4,2 | 0,0° | activity_survival (0,999) |
| combat | 45 | 38,31 | -50,0° | activity_survival (0,991) |
| build_tofu_house | 45 | 0,0 | 0,0° | building (0,997) |

Métricas de validación: mejor pérdida 1,3531 y precisión de bin de yaw 0,7746. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 22,65 M de parámetros, el modelo ocupa del orden de decenas de MB en precisión completa y menos aún en bf16/fp16.
- GPU recomendadas: cualquier GPU moderna es suficiente; el entrenamiento se realizó en una A100 de Colab Pro, pero la inferencia cabe en GPUs de consumo.
- Cabe en GPU de consumo: sí, en cualquier GPU con unos pocos GB de VRAM (RTX 3060, RTX 4090, etc.), e incluso en CPU para inferencia.
- Opciones de despliegue: al ser un modelo PyTorch personalizado (MCSkillMoEPolicy), requiere el código del autor; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de política).
- Latencia y throughput: no disponibles; el entrenamiento completo tardó 98,08 s en bf16, lo que sugiere una inferencia por tick muy rápida.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoría (políticas MoE encarnadas para Minecraft) en la información disponible.

## Limitaciones y advertencias

- Modelo en etapa novice: solo dos expertos activos; las habilidades de agricultura (mechanics_farm) y redstone están congeladas y no operativas.
- Entrenamiento muy limitado: 3.818 ticks en 5 tareas, lo que restringe la generalización a escenarios no vistos.
- Orientación limitada: en cuatro de las cinco tareas evaluadas el delta de yaw es 0,0°, lo que indica poca capacidad de giro en la práctica pese a la precisión de bin en validación.
- Movimiento horizontal reducido en tareas de tala y minado (4,2), lo que sugiere conductas poco eficientes fuera de explore y combat.
- Riesgo de sobreajuste al puente concreto (Fabric + Carpet Mod, Minecraft 1.21.1) y al formato exacto de observaciones y GoalPackets.
- No es un modelo de lenguaje: no soporta idiomas, tool calling ni razonamiento textual; no aplican sesgos lingüísticos.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene validar el comportamiento en producción.
- Sin datos de cuantización ni formatos de pesos alternativos publicados; el despliegue depende del código PyTorch del autor.

## Enlaces

- Hugging Face: https://huggingface.co/kenaa/minetrce-novice-v1
- Dataset: https://huggingface.co/datasets/kenaa/minetrce-datasets
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
