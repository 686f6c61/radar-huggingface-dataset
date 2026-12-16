# cortex-ai-nova/NOVA-Spark-7-512

## Resumen

NOVA-Spark-7-512 es un checkpoint experimental de tipo "pre-checkpoint" publicado por Cortex AI, un proyecto de fine-tuning independiente. El modelo parte de `google/gemma-4-E4B-it` y se ha continuado entrenando con 17 datasets orientados a tres dominios principales: conocimiento sobre animales, programación y uso de terminal. Se distribuye con licencia Apache 2.0 y pesos en formato safetensors, con un total de aproximadamente 7.996 millones de parámetros según los metadatos del Hub.

El modelo se presenta como un "any-to-any" en el Hub, aunque la model card no documenta capacidades multimodales específicas más allá de heredar la arquitectura del modelo base Gemma 4 E4B IT. El entrenamiento se realizó en Google Colab sobre una GPU NVIDIA Tesla T4 usando Unsloth como motor de fine-tuning, lo que indica un presupuesto computacional modesto y un enfoque de experimentación más que de producción.

Es relevante ahora como ejemplo de fine-tuning comunitario sobre modelos abiertos de Google, pero debe tratarse con cautela: el propio autor lo describe como un checkpoint temprano, no una versión final, y no se han publicado evaluaciones ni benchmarks que validen sus capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Gemma 4 E4B IT); detalles específicos no disponibles |
| Parametros totales | 7.996.156.490 (~8B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo solo contiene safetensors; no se publican versiones GGUF, AWQ ni GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (tamaño del repo: 16,0 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `google/gemma-4-E4B-it`, un transformer de aproximadamente 8.000 millones de parámetros. La model card no detalla innovaciones arquitectónicas propias: el trabajo se centra en fine-tuning continuado sobre el checkpoint de Google. El pipeline declarado en el Hub es `any-to-any`, aunque no se especifican modalidades concretas (texto, visión, audio) más allá de lo que pueda aportar el modelo base.

El entrenamiento se realizó con Unsloth sobre una NVIDIA Tesla T4 en Google Colab, lo que limita el alcance del ajuste. Se emplearon 17 datasets, muchos de ellos destilados de modelos propietarios y de otros modelos abiertos (Claude, GPT, GLM, DeepSeek, MiniMax), incluyendo conjuntos como `asparius/dolci-instruct-sft-opus5.5`, `TeichAI/Claude-Opus-4.6-Reasoning-887x`, `empero-ai/MiniMax-M3-70k-CodeMath` y `greghavens/glm-5.2-coding-and-debugging-traces`. El foco declarado son tres áreas: animales, código y terminal. No se reportan datos sobre número de tokens de entrenamiento, composición exacta de mezclas, uso de RLHF/DPO ni técnicas de decodificación especulativa.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Gemma 4 E4B IT.
- Conocimiento y conversaciones sobre animales, según el foco declarado del entrenamiento.
- Programación y tareas de código, con datasets específicos de coding y debugging traces.
- Uso de terminal y conceptos de línea de comandos.
- Razonamiento y trazas de razonamiento procedentes de datasets destilados de modelos como Claude Opus y GPT (etiquetas think en los datos de entrenamiento, no documentadas como funcionalidad verificada del modelo).
- Soporte de tool calling y function calling: no disponible (no documentado en la model card).
- Capacidades de agente y razonamiento multi-paso: no disponible (los tags incluyen "agent", pero no hay documentación técnica).
- Capacidades multilingües: no disponible.
- Capacidades multimodales (any-to-any): declaradas en el pipeline del Hub, sin documentación específica.

## Casos de uso

- Asistente de programación en local: el modelo puede integrarse en editores o terminales para sugerir código y explicar errores, aprovechando los datasets de coding y debugging traces. Su tamaño (~8B) permite ejecutarlo en GPUs de consumo con cuantización.
- Explicación de comandos de terminal: útil como ayuda interactiva para usuarios que aprenden bash o herramientas CLI, dado el foco declarado en terminal.
- Chatbot divulgativo sobre animales: el foco en conocimiento animal permite desplegarlo como asistente temático en webs educativas o proyectos de divulgación.
- Prototipado de agentes experimentales: los tags "agent" y "terminal" sugieren su uso como base para experimentos de agentes que ejecutan comandos, aunque sin garantías de fiabilidad en producción.
- Fine-tuning posterior como punto de partida: al estar bajo Apache 2.0 y sobre Gemma 4, puede servir como checkpoint inicial para experimentos de la comunidad que quieran continuar el entrenamiento.
- Evaluación comparativa de técnicas de destilación: los 17 datasets destilados lo convierten en un caso de estudio para investigar cómo afecta la mezcla de datos de distintos profesores al rendimiento final.
- Investigación sobre fine-tuning de bajo coste: documenta un flujo completo (Unsloth + T4 + Colab) replicable por desarrolladores con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16 GB para los ~8B parámetros, más overhead de contexto (no confirmado por el autor).
- VRAM estimada con cuantización de 8 bits: ~8-9 GB; con 4 bits: ~5-6 GB (estimaciones estándar para un modelo de 8B, no publicadas por el autor).
- GPU recomendadas: NVIDIA A100 o H100 para entrenamiento; RTX 4090, RTX 3090 o GPUs con 16-24 GB para inferencia en precisión completa; GPUs de 8 GB en cuantización 4 bits.
- Cabe en GPU de consumo: sí, en GPUs con 8-16 GB según cuantización, aunque el autor no ha publicado versiones cuantizadas.
- Opciones de despliegue: vLLM, llama.cpp, Ollama o TGI son compatibles en teoría al ser un transformer estándar con safetensors, pero no hay versiones GGUF ni configuraciones probadas publicadas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NOVA-Spark-7-512 | ~8B | No disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes) | Checkpoint experimental, sin benchmarks |
| google/gemma-4-E4B-it | ~8B (E4B) | No disponible | Gemma Terms (no Apache 2.0) | Hugging Face, ampliamente usado | Modelo base oficial de Google |
| Llama 3.1 8B Instruct | 8B | 128K | Llama 3.1 Community License | Hugging Face, ecosistema maduro | Benchmarks públicos extensos |
| Qwen 2.5 7B Instruct | 7B | 128K | Apache 2.0 | Hugging Face, ecosistema maduro | Buena cobertura multilingüe |

La comparativa debe interpretarse con cautela: NOVA-Spark-7-512 no tiene evaluaciones publicadas, mientras que los modelos base y alternativas cuentan con benchmarks y adopción verificables. La licencia Apache 2.0 declarada por el autor puede entrar en conflicto con los términos del modelo base Gemma, algo que conviene verificar antes de uso comercial.

## Limitaciones y advertencias

- Es un "early pre-checkpoint": el propio autor indica que no es la versión final y que habrá más entrenamiento, evaluación y optimización.
- No hay benchmarks publicados, por lo que no se puede verificar su rendimiento frente al modelo base ni frente a alternativas.
- Entrenado en una NVIDIA Tesla T4 con Unsloth en Colab, lo que sugiere un ajuste limitado en alcance y posible sobreajuste a los datasets destilados.
- Los datos de entrenamiento provienen en gran parte de destilaciones de modelos propietarios (Claude, GPT), lo que puede introducir sesgos heredados y problemas de licencia de los datasets de origen.
- Riesgo de alucinación no evaluado; al ser un fine-tuning sobre un modelo base, hereda los sesgos y errores del mismo.
- La licencia Apache 2.0 declarada puede ser incompatible con los términos de uso de Gemma 4 E4B IT; conviene revisar antes de uso comercial.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe.
- Longitud de contexto no documentada; no se recomienda asumir ventanas largas sin verificación.
- Cero descargas y cero likes en el Hub en el momento de la consulta: no hay evidencia de uso en la comunidad.
- El pipeline "any-to-any" no está respaldado por documentación técnica de modalidades soportadas.

## Enlaces

- Hugging Face: https://huggingface.co/cortex-ai-nova/NOVA-Spark-7-512
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Contacto del autor (Telegram): https://t.me/alexsem_just
- Datasets citados en la model card:
  - https://huggingface.co/datasets/asparius/dolci-instruct-sft-opus5.5
  - https://huggingface.co/datasets/PawanKrd/claude-fable-5-code
  - https://huggingface.co/datasets/suayptalha/fable-5-claude-code
  - https://huggingface.co/datasets/DSFFGFG456/fable-5-coding-and-debugging-traces
  - https://huggingface.co/datasets/TeichAI/Claude-Opus-4.6-Reasoning-887x
  - https://huggingface.co/datasets/TeichAI/claude-4.5-opus-high-reasoning-250x
  - https://huggingface.co/datasets/clzoro/Claude-Distills
  - https://huggingface.co/datasets/empero-ai/MiniMax-M3-70k-CodeMath
  - https://huggingface.co/datasets/Schnuckade/MiniMax-M3-1.5k-Distilled
  - https://huggingface.co/datasets/greghavens/glm-5.2-coding-and-debugging-traces
  - https://huggingface.co/datasets/WithinUsAI/GPT_5.5_Distilled
  - https://huggingface.co/datasets/cortex-ai-nova/Insider-Nano
