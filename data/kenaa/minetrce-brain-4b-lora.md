# kenaa/minetrce-brain-4b-lora

## Resumen

minetrce-brain-4b-lora es un adaptador LoRA (QLoRA) desarrollado por el usuario kenaa para el proyecto de código abierto minetrce, un agente de IA destinado a jugar a Minecraft. No se trata de un modelo completo, sino de un ajuste fino sobre el modelo base unsloth/Qwen3.5-4B, orientado a convertir un LLM de propósito general en un "cerebro comandante" con conocimiento determinista del juego y capacidad de decidir cuándo razonar en profundidad y cuándo actuar por reflejo.

El adaptador resuelve dos problemas concretos: por un lado, la alta tasa de alucinación de los LLM al responder preguntas sobre datos específicos de Minecraft (alturas de menas, herramientas de recolección, recetas de crafteo) que cambian entre versiones; por otro, la necesidad de un control adaptativo de latencia en un agente encarnado que debe alternar entre razonamiento deliberado (System 2) y respuestas inmediatas (System 1) según el contexto de peligro.

El modelo se entrenó con 1.497 registros deterministas generados a partir de PrismarineJS/minecraft-data para cuatro versiones del juego (1.16.5, 1.18.2, 1.20.4 y 1.21.1), con un total de 21,23 millones de parámetros entrenables LoRA. Es un proyecto de nicho, con 16 descargas y sin likes en el momento de la consulta, relevante para quienes investigan agentes encarnados y control de alucinaciones mediante datos estructurados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA) sobre transformer decoder-only (base: unsloth/Qwen3.5-4B) |
| Parametros totales | 21,23 M de parametros entrenables LoRA (r=16, alpha=16); total del modelo base no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-4B, no especificada) |
| Tipos de cuantizacion | QLoRA (cuantizacion del base durante el entrenamiento); formatos de inferencia no disponibles |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); libreria peft |

## Arquitectura y entrenamiento

El adaptador emplea la técnica LoRA con rango 16 y alpha 16, aplicada sobre el modelo base Qwen3.5-4B mediante QLoRA y la librería Unsloth. El entrenamiento se realizó durante 3 épocas (282 pasos) en una GPU Colab Pro L4, con un total de 21,23 millones de parámetros entrenables. El conjunto de datos consta de 1.497 registros deterministas generados a partir de PrismarineJS/minecraft-data para las versiones 1.16.5, 1.18.2, 1.20.4 y 1.21.1, complementados con reglas de generación de menas del mundo vanilla, publicados en el dataset kenaa/minetrce-datasets (archivo knowledge/mc_knowledge_cot_sft.jsonl).

La innovación principal no está en la arquitectura, sino en el enfoque de datos y en el esquema de control: el adaptador aprende a emitir cadenas de razonamiento (chain-of-thought) con etiquetas think para conocimiento versionado, y a decidir autónomamente entre el modo "think" (System 2, razonamiento deliberado) y el modo "reflex" (System 1, respuesta inmediata sin cadena de pensamiento) a partir de alertas de fondo limitadas en frecuencia por un BackgroundAlertThrottler. El objetivo es que el agente ignore amenazas irrelevantes (por ejemplo, mobs encerrados en una granja) mientras continúa una construcción, pero reaccione de inmediato ante ataques sin bloqueo o daño por lava.

## Capacidades

- Conocimiento determinista de Minecraft entre versiones: alturas exactas de menas (por ejemplo, carbón en Y=0..128 y diamante en Y=11 en 1.16.5 frente a carbón en Y=96 y diamante en Y=-59 en 1.21.1), herramientas y dureza de bloques, recetas de crafteo, alimentos y categorías de entidades.
- Generación de cadenas de razonamiento (chain-of-thought) con etiquetas think para consultas de conocimiento del juego.
- Conmutación adaptativa entre System 1 (modo "reflex", sin etiquetas think) y System 2 (modo "think", con etiquetas think) ante alertas de fondo.
- Toma de decisiones autónoma sobre prioridad de amenazas en un entorno encarnado.
- Capacidades heredadas del modelo base Qwen3.5-4B (generación de texto, razonamiento general): no verificadas ni documentadas en la model card.
- Soporte de tool calling, function calling, agentes multi-paso, multilingüismo, visión o audio: no disponible.

## Casos de uso

- Agente de Minecraft con conocimiento versionado: el adaptador responde consultas sobre alturas de menas, herramientas y recetas con datos exactos por versión, eliminando la necesidad de consultar fuentes externas en tiempo de ejecución y reduciendo alucinaciones en el bucle de decisión del agente.
- Control de latencia en agentes encarnados: el modelo decide cuándo activar el modo "think" para planificar una construcción y cuándo pasar a "reflex" ante un ataque sin bloqueo, lo que permite mantener una frecuencia de respuesta alta en situaciones de peligro sin sacrificar planificación en momentos tranquilos.
- Filtrado de amenazas irrelevantes: con las alertas de fondo limitadas por el BackgroundAlertThrottler, el agente ignora mobs encerrados en una granja y sigue construyendo, evitando interrupciones costosas en tareas de larga duración.
- Investigación en agentes encarnados: sirve como banco de pruebas para estudiar la conmutación System 1/System 2 en entornos con recompensas escasas y peligros intermitentes, con datos de entrenamiento reproducibles y deterministas.
- Generación de bases de conocimiento de videojuegos: el pipeline de datos (PrismarineJS/minecraft-data más reglas de worldgen) puede reutilizarse para otros juegos con datos estructurados, y el adaptador resultante sirve como capa de consulta interna.
- Asistente para modding y servidores de Minecraft: responde preguntas técnicas sobre recetas, categorías de entidades y reglas de generación por versión, útil para validar configuraciones de plugins o datapacks.
- Educación en ajuste fino eficiente: con 21,23 M de parámetros entrenables y 282 pasos en una L4, es un ejemplo práctico de QLoRA con Unsloth para especializar un modelo de 4B en un dominio acotado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; al ser un adaptador LoRA sobre un modelo base de 4B, el requisito lo determina el modelo base y su cuantización (no especificada).
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA L4 (Colab Pro); para inferencia no se documentan GPU concretas.
- Cabe en GPU de consumo: no confirmado, pero un modelo base de 4B cuantizado suele ser viable en GPU de consumo; el adaptador en sí ocupa 0,1 GB.
- Opciones de despliegue: no documentadas; al ser un adaptador PEFT en safetensors, requiere cargarse junto al modelo base mediante la librería peft (compatible con frameworks que soporten PEFT, como Transformers o vLLM, aunque no se confirma compatibilidad).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kenaa/minetrce-brain-4b-lora | 21,23 M LoRA sobre base 4B | no disponible | Agente Minecraft, conocimiento versionado, System 1/2 | apache-2.0 | Hugging Face (16 descargas) |
| Modelo base unsloth/Qwen3.5-4B | 4B (aproximado por el nombre) | no disponible | LLM generalista | no disponible | Hugging Face |
| Alternativas de agentes para Minecraft | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros adaptadores o modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está especializado exclusivamente en Minecraft y en el esquema de control del proyecto minetrce; su rendimiento fuera de ese dominio no está documentado y probablemente degrada las capacidades generales del modelo base.
- El conocimiento cubre solo cuatro versiones del juego (1.16.5, 1.18.2, 1.20.4 y 1.21.1); versiones anteriores o posteriores pueden producir respuestas incorrectas o alucinadas.
- El entrenamiento se basa en 1.497 registros deterministas; la cobertura de casos límite (mods, datapacks, generación personalizada) no está garantizada.
- Riesgo de alucinación en consultas fuera del conjunto de datos de entrenamiento, a pesar de que la model card reivindica "zero hallucination" para el conocimiento cubierto.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base Qwen3.5-4B, cuya licencia no se detalla en la información disponible.
- El proyecto tiene muy poca tracción (16 descargas, 0 likes) y una única revisión, sin validación externa ni benchmarks publicados; no se recomienda para producción sin evaluación propia.
- La conmutación System 1/System 2 depende de un componente externo (BackgroundAlertThrottler) del proyecto minetrce; el adaptador por sí solo no implementa ese mecanismo.
- No se documentan idiomas soportados ni comportamiento multilingüe.

## Enlaces

- Hugging Face: https://huggingface.co/kenaa/minetrce-brain-4b-lora
- Repositorio del proyecto minetrce: https://github.com/ken-aa-cpu/minetrce
- Dataset: https://huggingface.co/datasets/kenaa/minetrce-datasets
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
- Fuente de datos del juego: https://github.com/PrismarineJS/minecraft-data
