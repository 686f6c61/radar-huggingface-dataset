# axel-darmouni/ascension-qwen-kl512

## Resumen

Ascension Qwen KL512 es un adaptador LoRA de rango 16 entrenado sobre el modelo base Qwen/Qwen3-4B para imitar la distribución de acciones legales de un agente docente denominado AlphaDefect Ironclad EMA v24782 en el videojuego Slay the Spire 2, versión 0.114.0. Lo desarrolla el equipo liderado por @axeld5 en el marco de la competición White Circle Halo, y se publica bajo licencia Apache 2.0 como un adaptador PEFT que no debe fusionarse con el modelo base.

El modelo resuelve un problema muy acotado: la selección de acciones legales en turnos cortos del personaje Ironclad. No es un modelo de propósito general ni un chat assistant; es un adaptador de imitación (behavior cloning) sobre un transformer de 4B parámetros. Su relevancia es fundamentalmente metodológica y de nicho: demuestra un flujo completo de transferencia de política desde un agente docente hacia un modelo de lenguaje pequeño mediante LoRA de bajo coste computacional (un solo H200, 64 actualizaciones de optimizador, 512 decisiones de entrenamiento).

La información disponible es escasa y muy específica del dominio. No se publican resultados de benchmarks estándar, no se documentan idiomas soportados y el repositorio aparece con tamaño 0.0 GB en el momento de la consulta, lo que sugiere que los pesos pueden no estar materializados o que el artefacto es mínimo. Cualquier evaluación fuera del entorno de Slay the Spire 2 queda explícitamente fuera del alcance declarado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3-4B; rango 16, base congelada |
| Parametros totales | no disponible (adaptador LoRA de rango 16 sobre base de 4B; recuento exacto no publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-4B; no especificada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (uso restringido a decisiones de acción en un entorno de juego) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre Qwen/Qwen3-4B con la base congelada, sin fusión de pesos. El entrenamiento se realizó con Halo 1.3.1 sobre una GPU Hyperbolic H200, con 512 decisiones de entrenamiento, una época, 64 actualizaciones de optimizador, learning rate 0.0001 y semilla 42. El conjunto de datos es axel-darmouni/ascension-transfer-512, que incluye prompts, etiquetas, créditos de generación y limitaciones declaradas.

El objetivo de entrenamiento es la imitación de la distribución de acciones legales del agente docente AlphaDefect Ironclad EMA v24782 en Slay the Spire 2 v0.114.0. El evaluador restringe las respuestas a identificadores de acción legales, de modo que el adaptador aprende a puntuar o seleccionar entre un conjunto cerrado de opciones válidas. No se documentan técnicas de RLHF, DPO ni decodificación especulativa; el proceso es behavior cloning supervisado sobre un panel de desarrollo que, según el autor, informó el desarrollo y no proporciona estimación de tasa de victoria.

## Capacidades

- Selección de acciones legales en turnos cortos del personaje Ironclad en Slay the Spire 2 v0.114.0.
- Imitación de la política de un agente docente concreto (AlphaDefect Ironclad EMA v24782) sobre un espacio de acciones restringido.
- Integración como adaptador PEFT sobre la revisión fijada de Qwen3-4B, sin fusión de pesos.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá de la decisión puntual.
- Capacidades multilingües no evaluadas ni declaradas.
- No se documentan modos especiales (thinking, visión, audio).

## Casos de uso

- Investigación en imitación de políticas: usar el adaptador como referencia reproducible de un pipeline LoRA de bajo coste para transferir la distribución de acciones de un agente docente a un LLM de 4B, con hiperparámetros y semilla documentados.
- Baseline en experimentos de Slay the Spire 2: emplear el adaptador como línea base de imitación para comparar nuevas estrategias de entrenamiento o de recolección de datos en el mismo entorno y versión del juego.
- Estudio de evaluación restringida a acciones legales: analizar cómo un evaluador que limita las respuestas a identificadores válidos afecta a la métrica de coincidencia con el docente (72 vs 93 aciertos sobre 256 decisiones de desarrollo).
- Docencia y divulgación: ilustrar el flujo completo de PEFT (carga de base fijada, adjunción del adaptador sin merge, evaluación sobre panel de desarrollo) en un caso real y acotado.
- Reproducibilidad de experimentos: replicar el entrenamiento con los mismos datos (ascension-transfer-512), semilla 42 y 64 actualizaciones para validar la estabilidad del procedimiento.
- Análisis de limitaciones de transferencia: estudiar por qué un adaptador entrenado solo con decisiones de Ironclad no se evalúa en otros personajes ni en chat general, como caso de estudio de generalización restringida.

## Benchmarks y rendimiento

| Metrica | Base Qwen3-4B | Adaptador Ascension KL512 |
|---|---|---|
| Coincidencia con el docente sobre 256 decisiones de desarrollo (8 partidas) | 72 | 93 |
| Tasa de victoria estimada | no disponible | no disponible (el panel no la estima) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única métrica reportada es la coincidencia con el agente docente en el panel de desarrollo, que mide imitación y no rendimiento de juego.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; al ser un adaptador sobre Qwen3-4B, los requisitos vienen determinados por el modelo base y la cuantización elegida (no documentada).
- GPU recomendadas: el entrenamiento se realizó en una Hyperbolic H200; para inferencia del adaptador se aplican los requisitos del base Qwen3-4B.
- Cabe en GPU de consumo: previsiblemente sí con el base cuantizado, aunque no se documentan cuantizaciones soportadas ni pruebas en GPU de consumo.
- Opciones de despliegue: PEFT (carga del adaptador sobre la revisión fijada del base, sin merge). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ascension Qwen KL512 | LoRA r16 sobre Qwen3-4B | no disponible | Imitación de acciones en Slay the Spire 2 | Apache 2.0 | Hugging Face (repo 0.0 GB en la consulta) |
| Qwen/Qwen3-4B (base) | 4B | no disponible en esta ficha | LLM generalista | Apache 2.0 | Hugging Face |
| Adaptadores LoRA de dominio público comparables | variable | variable | Tareas acotadas | variable | no disponible |

No se dispone de información sobre otros adaptadores directamente comparables en la misma tarea (imitación de políticas en Slay the Spire 2) ni de resultados que permitan una comparación cuantitativa más allá del par base/adaptador reportado por el autor.

## Limitaciones y advertencias

- Uso restringido a decisiones cortas y acotadas de Ironclad; el chat general y otros personajes no han sido evaluados.
- El panel de evaluación mide imitación del docente y no proporciona estimación de tasa de victoria; no debe interpretarse como rendimiento de juego.
- Entrenamiento con solo 512 decisiones y 64 actualizaciones de optimizador; riesgo elevado de sobreajuste al panel de desarrollo.
- Sesgos conocidos: no documentados, pero la política imita un agente docente concreto y hereda sus sesgos de acción.
- Riesgo de alucinación: el evaluador restringe respuestas a identificadores legales, pero fuera de ese entorno el adaptador no está validado.
- Limitaciones de contexto e idioma: no documentadas; no se declaran idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no valida usos fuera del dominio declarado.
- El repositorio aparece con tamaño 0.0 GB y 0 descargas en la consulta; verificar la disponibilidad real de los pesos antes de integrarlo en producción.
- Es imprescindible usar la revisión fijada del base (1cfa9a7208912126459214e8b04321603b3df60c) y adjuntar el adaptador con PEFT sin fusionar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axel-darmouni/ascension-qwen-kl512
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B/tree/1cfa9a7208912126459214e8b04321603b3df60c
- Dataset de entrenamiento: https://huggingface.co/datasets/axel-darmouni/ascension-transfer-512
- Perfil del autor: https://huggingface.co/axel-darmouni
