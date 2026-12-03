# Marquis03/G-Skill_Qwen3-4B-Instruct-2507_ALFWorld_GraphGPO

## Resumen

G-Skill Qwen3-4B-Instruct-2507 ALFWorld GraphGPO es un checkpoint de politica (policy checkpoint) del paso 140 resultado del entrenamiento con aprendizaje por refuerzo agéntico sobre el modelo base Qwen3-4B-Instruct-2507. Lo publica el autor Marquis03 en el contexto del trabajo G-Skill (GraphGPO), desarrollado por investigadores de la Universidad de Xiamen (XMUDeepLIT), y está especializado en la resolución de tareas del benchmark ALFWorld, un entorno de manipulación de objetos en texto donde el agente debe completar tareas domésticas mediante comandos de alto nivel.

El modelo no es un LLM de propósito general: es un agente entrenado específicamente para navegar entornos textuales, ejecutar acciones (ir a, coger, calentar, limpiar, colocar) y completar objetivos compuestos. Su relevancia radica en que demuestra que un modelo de 4.400 millones de parámetros, tras 140 pasos de RL con GraphGPO, alcanza un 91,9 % de éxito medio en ALFWorld con cinco semillas, superando ampliamente a los agentes basados en prompting y a los entrenados con GRPO clásico.

La arquitectura subyacente es la de Qwen3-4B-Instruct-2507 (transformer denso decoder-only), y el artefacto incluye además un banco de grafos de habilidades congelado (`skill_graphs.tar.gz`) con 1668 grafos de tarea persistentes que se usan durante la evaluación para guiar la política.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (hereda Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors, sin GGUF publicado) |
| Idiomas soportados | No disponible en la informacion proporcionada (el modelo base Qwen3 soporta multilingue, pero la ficha no lo detalla) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers); incluye `skill_graphs.tar.gz` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only denso de 4.400 millones de parámetros. Sobre esta base se aplica un proceso de RL agéntico con el backend GraphGPO + G-Skill, ejecutado durante 140 pasos de entrenamiento con lotes de 16 tareas y 8 rollouts por tarea. El resultado es un checkpoint de política que interactúa con el entorno ALFWorld mediante acciones textuales.

La innovación principal es el uso de grafos de habilidades persistentes (skill graphs): en el paso 140 se congelan 1668 grafos de tarea que actúan como memoria estructurada de habilidades reutilizables. GraphGPO (Graph-Grounded Policy Optimization) emplea estos grafos para fundamentar la optimización de la política, en lugar de depender únicamente de recompensas escalares por episodio como en GRPO. El artefacto `skill_graphs.tar.gz` se carga directamente durante la evaluación sin extracción manual. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO adicional.

## Capacidades

- Ejecución de tareas de manipulación de objetos en entornos textuales (ALFWorld): ir a ubicaciones, coger, calentar, enfriar, limpiar, colocar y examinar objetos.
- Planificación multi-paso para objetivos compuestos (por ejemplo, "calienta un tomate y colócalo en el frigorífico").
- Navegación y búsqueda en entornos con múltiples habitaciones y contenedores.
- Razonamiento agéntico guiado por grafos de habilidades persistentes.
- Generación de texto y conversación (heredadas del modelo base Qwen3-4B-Instruct-2507).
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no confirmadas en la información disponible.
- Modo thinking: no confirmado en la información disponible.

## Casos de uso

- Evaluación de agentes en ALFWorld: el modelo se usa directamente con el evaluador de 5 semillas del repositorio G-Skill para reproducir el 91,9 % de éxito reportado, cargando pesos y `skill_graphs.tar.gz` en el mismo directorio.
- Investigación en RL agéntico: sirve como checkpoint de referencia para comparar GraphGPO frente a GRPO y otras variantes de optimización de política en entornos textuales.
- Desarrollo de asistentes domésticos simulados: el agente puede integrarse en simuladores de hogar para prototipar flujos de instrucciones de alto nivel antes de trasladarlos a robótica real.
- Benchmarking de modelos pequeños en tareas agénticas: con 4.400 millones de parámetros y licencia MIT, es adecuado para medir la eficiencia de políticas pequeñas frente a modelos mucho mayores.
- Generación de datos de trayectorias: las ejecuciones del agente pueden usarse para recolectar trayectorias etiquetadas para SFT o para entrenar modelos de recompensa.
- Estudio de memoria estructurada en agentes: el banco de 1668 grafos permite analizar cómo la memoria de habilidades influye en la generalización a tareas no vistas.
- Base para fine-tuning en otros entornos textuales (WebShop, TextCraft): el mismo pipeline G-Skill se ha aplicado a WebShop con el mismo backbone, lo que facilita la transferencia.

## Benchmarks y rendimiento

Resultados reportados en la model card para ALFWorld (media de 5 semillas):

| Tarea | Tasa de exito (%) |
|---|---|
| Pick | 96,6 |
| Clean | 94,8 |
| Cool | 78,4 |
| Look | 100,0 |
| Heat | 86,3 |
| Pick2 | 95,0 |
| **ALFWorld All** | **91,9 ± 1,1** |

No se han publicado en la información disponible resultados comparativos directos frente a GRPO u otros métodos en la misma tabla, aunque la model card referencia checkpoints GRPO del mismo backbone como artefactos relacionados.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 8,8 GB solo para pesos (el repositorio ocupa 8,8 GB), más overhead de activaciones y KV cache; en la práctica, entre 10 y 12 GB en bf16.
- En cuantización de 8 bits: alrededor de 4,5-5 GB; en 4 bits: alrededor de 2,5-3 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S para evaluación a gran escala; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para inferencia en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) en bf16 ajustado, y en GPUs de 8-12 GB con cuantización.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; el evaluador oficial requiere el repositorio G-Skill y el fichero `skill_graphs.tar.gz`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Benchmark | Metodo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| G-Skill Qwen3-4B ALFWorld GraphGPO (este) | 4,41 B | ALFWorld All 91,9 ± 1,1 % | GraphGPO | MIT | Hugging Face |
| G-Skill Qwen3-4B ALFWorld GRPO | 4,41 B | No disponible en la informacion | GRPO | MIT | Hugging Face |
| G-Skill Qwen2.5-3B ALFWorld GraphGPO | ~3 B | No disponible en la informacion | GraphGPO | MIT | Hugging Face |
| G-Skill Qwen2.5-3B ALFWorld GRPO | ~3 B | No disponible en la informacion | GRPO | MIT | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no es posible cuantificar la mejora de GraphGPO frente a GRPO con cifras.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado para ALFWorld y su rendimiento fuera de ese entorno (u otros entornos textuales) no está garantizado.
- Dependencia del banco de grafos: la evaluación oficial requiere `skill_graphs.tar.gz`; sin él, el comportamiento de la política puede degradarse.
- Sesgos: no se documentan sesgos específicos en la información disponible; al heredar Qwen3-4B-Instruct-2507, puede arrastrar los sesgos del modelo base.
- Riesgo de alucinación: en entornos agénticos, el modelo puede generar acciones no válidas o referirse a objetos/ubicaciones inexistentes, lo que provoca fallos de episodio.
- Tareas con peor rendimiento: Cool (78,4 %) y Heat (86,3 %) son las más débiles, lo que sugiere dificultades con transformaciones de estado de objetos.
- Contexto e idiomas: no se especifican en la ficha; el uso en producción multilingüe requeriría validación adicional.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen3-4B-Instruct-2507 tiene su propia licencia que conviene revisar.
- Checkpoint de investigación: es un paso 140 de un proceso de RL, no un modelo afinado para producción general; se recomienda validación exhaustiva antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Marquis03/G-Skill_Qwen3-4B-Instruct-2507_ALFWorld_GraphGPO
- Paper (arXiv): https://arxiv.org/abs/2611.36935
- Repositorio GitHub: https://github.com/XMUDeepLIT/G-Skill
- Página del proyecto: https://xmudeeplit.github.io/G-Skill/
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Checkpoint GRPO del mismo backbone: https://huggingface.co/Marquis03/G-Skill_Qwen3-4B-Instruct-2507_ALFWorld_GRPO
- Checkpoint GraphGPO con Qwen2.5-3B: https://huggingface.co/Marquis03/G-Skill_Qwen2.5-3B-Instruct_ALFWorld_GraphGPO
- Checkpoint GraphGPO en WebShop: https://huggingface.co/Marquis03/G-Skill_Qwen3-4B-Instruct-2507_WebShop_GraphGPO
- Dataset SFT de WebShop: https://huggingface.co/datasets/Marquis03/G-Skill_WebShop_SFT_Data
