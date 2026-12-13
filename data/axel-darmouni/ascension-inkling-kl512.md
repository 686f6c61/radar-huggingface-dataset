# axel-darmouni/ascension-inkling-kl512

## Resumen

Ascension-inkling-kl512 es un adaptador LoRA de rango 16 entrenado sobre el modelo base thinkingmachines/Inkling-2-Mini, desarrollado por axel-darmouni en el contexto de la competición White Circle Halo. El adaptador está especializado en la imitación de decisiones del personaje Ironclad en el videojuego Slay the Spire 2 (versión 0.114.0), concretamente en la distribución de acciones legales del agente docente AlphaDefect Ironclad EMA v24782. No se trata de un modelo de propósito general, sino de un ajuste fino orientado a una tarea muy acotada: seleccionar una acción válida entre el conjunto de acciones legales disponibles en cada turno.

El entrenamiento se realizó con la librería Halo 1.3.1 sobre una única GPU B200 de Modal, utilizando 512 decisiones de entrenamiento, una época, 64 actualizaciones del optimizador, una tasa de aprendizaje de 0.0001 y semilla 42, manteniendo el modelo base congelado. En la evaluación sobre 256 decisiones de desarrollo extraídas de ocho partidas, el modelo base coincidió con el profesor 74 veces, mientras que el adaptador lo hizo 111 veces, lo que supone una mejora medible en la imitación de la política docente.

El adaptador es relevante como ejemplo de ajuste fino eficiente (PEFT) aplicado a dominios de decisión restringida, pero su alcance es muy limitado: no se ha evaluado en chat general ni con otros personajes, y la propia model card advierte que la métrica mide imitación, no tasa de victoria. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0.0 GB, lo que sugiere que los pesos pueden no estar materializados o que el repositorio está vacío.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) de rango 16 sobre transformer (modelo base Inkling-2-Mini) |
| Parametros totales | no disponible (adaptador LoRA; parametros del base no disponibles) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 entrenado con la librería Halo 1.3.1 sobre el modelo base thinkingmachines/Inkling-2-Mini, cuya arquitectura interna no se detalla en la información disponible. El modelo base se mantuvo congelado durante todo el entrenamiento y el adaptador debe adjuntarse con PEFT sin fusionar, según indica la model card. El entrenamiento se ejecutó en una GPU B200 de Modal con 512 decisiones, una época, 64 actualizaciones del optimizador, learning rate de 0.0001 y semilla 42.

Los datos de entrenamiento provienen del dataset axel-darmouni/ascension-transfer-512, que incluye prompts, etiquetas, créditos de generación y limitaciones. La tarea de entrenamiento consiste en imitar la distribución de acciones legales del agente docente AlphaDefect Ironclad EMA v24782 en Slay the Spire 2 v0.114.0. El evaluador restringe las respuestas a identificadores de acción legales, de modo que el adaptador aprende a seleccionar entre un conjunto cerrado de opciones. No se menciona el uso de RLHF ni DPO; se trata de imitación supervisada sobre decisiones de un profesor.

## Capacidades

- Selección de acciones legales en Slay the Spire 2 para el personaje Ironclad, restringida a identificadores de acción válidos.
- Imitación de la política del agente docente AlphaDefect Ironclad EMA v24782 en decisiones de corta duración.
- Ajuste fino eficiente mediante LoRA de rango 16, adjuntable con PEFT sin fusionar con el base.
- No se ha evaluado en chat general.
- No se ha evaluado con otros personajes del juego.
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo, visión, audio ni modo de razonamiento.

## Casos de uso

- Investigación en imitación de políticas: el adaptador sirve como caso de estudio para medir cuánto mejora un LoRA de rango 16 sobre un base congelado en una tarea de decisión restringida, usando la métrica de coincidencia con el profesor (74 vs 111 sobre 256 decisiones).
- Evaluación de PEFT en dominios de acción cerrada: permite reproducir el pipeline con Halo 1.3.1, dataset de 512 decisiones y 64 actualizaciones para comparar configuraciones de rango, learning rate o número de épocas.
- Generación de agentes para videojuegos con acciones discretas: el adaptador puede integrarse en un bucle de juego que filtre las acciones legales antes de la inferencia, siempre que se use la revisión fijada del base.
- Benchmark de imitación frente a profesores: útil para comparar la fidelidad de distintos adaptadores contra el mismo agente docente en el mismo conjunto de desarrollo de ocho partidas.
- Docencia y divulgación: ejemplo reproducible de entrenamiento LoRA en una sola GPU B200 con un presupuesto de cómputo pequeño (64 pasos de optimizador).
- Prototipado de asistentes de decisión acotados: como base para experimentar con restricción de acciones legales en entornos con espacio de acciones discreto y verificable.

## Benchmarks y rendimiento

| Metrica | Modelo base | Adaptador |
|---|---|---|
| Coincidencia con el profesor (256 decisiones de desarrollo, 8 partidas) | 74 | 111 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única métrica reportada mide imitación de la política docente y, según la model card, no proporciona una estimación de la tasa de victoria en el juego.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del modelo base Inkling-2-Mini, cuyos parámetros no se detallan).
- GPU recomendadas: no disponible para el adaptador; el entrenamiento se realizó en una Modal B200.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: PEFT (adjuntar el adaptador al base sin fusionar) según la model card; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada adaptadores comparables de la misma categoría (LoRA sobre Inkling-2-Mini para Slay the Spire 2) ni se dispone de datos de parámetros, contexto o rendimiento de alternativas.

## Limitaciones y advertencias

- El adaptador está diseñado únicamente para decisiones cortas y restringidas de Ironclad; el chat general y otros personajes no han sido evaluados.
- La métrica reportada mide imitación del profesor, no tasa de victoria ni calidad de juego real.
- El repositorio muestra 0 descargas, 0 likes y un tamaño de 0.0 GB, lo que puede indicar que los pesos no están disponibles o que el repositorio está incompleto.
- Es obligatorio usar la revisión fijada del modelo base (fcd43a4241eb71e9f56f5f4d4bb125438cc613d9) y adjuntar el adaptador con PEFT sin fusionar.
- No se documentan sesgos, riesgo de alucinación ni comportamiento multilingüe; al tratarse de una tarea de acción cerrada, el riesgo principal es seleccionar una acción legal pero subóptima.
- Licencia apache-2.0 para el adaptador; deben verificarse las condiciones del modelo base y del dataset antes de un uso comercial.
- No hay información sobre cuantizaciones, contexto máximo ni latencia, lo que dificulta planificar un despliegue en producción.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/axel-darmouni/ascension-inkling-kl512
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/fcd43a4241eb71e9f56f5f4d4bb125438cc613d9
- Dataset de entrenamiento: https://huggingface.co/datasets/axel-darmouni/ascension-transfer-512
