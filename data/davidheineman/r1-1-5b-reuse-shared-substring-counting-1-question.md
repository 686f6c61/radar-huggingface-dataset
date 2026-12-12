# davidheineman/r1-1.5b-reuse-shared-substring-counting-1-question

## Resumen

Este repositorio contiene un adaptador LoRA entrenado sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, un transformer denso de 1.500 millones de parametros derivado de la familia DeepSeek-R1. El adaptador forma parte de un experimento de investigacion etiquetado como "science-of-rl-data" y orientado al estudio de la reutilizacion de datos en el entrenamiento con refuerzo (RL). Su nombre, "Data reuse — Shared substring counting — 1 question", indica que fue entrenado para una tarea especifica de conteo de subcadenas compartidas sobre un unico problema o pool de una sola pregunta.

El adaptador se genero entrenando 4.096 respuestas sobre ese pool de una sola pregunta, un diseno pensado para medir como se comporta el aprendizaje con refuerzo cuando el conjunto de datos se reutiliza intensivamente. No se trata de un modelo de proposito general, sino de un artefacto de investigacion para analizar dinamicas de entrenamiento, no para despliegue en produccion.

El repositorio es de tipo PEFT (adapter), pesa unos 0,1 GB y no registra descargas ni likes en el momento de la consulta. No se dispone de informacion sobre licencia ni sobre idiomas soportados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (adaptador LoRA sobre deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B) |
| Parametros totales | 1.500 millones (modelo base); el adaptador LoRA anade un numero reducido de parametros entrenables, no especificado |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; el modelo base admite cuantizaciones habituales (GGUF, AWQ, GPTQ) a traves de herramientas externas |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre DeepSeek-R1-Distill-Qwen-1.5B, un transformer denso de tipo decoder-only de 1.500 millones de parametros. El modelo base es un destilado de la familia DeepSeek-R1 sobre la arquitectura Qwen, entrenado para razonamiento con cadenas de pensamiento (etiquetas think). El adaptador LoRA congela los pesos del modelo base e inyecta matrices de bajo rango en determinadas capas, lo que permite ajustar el comportamiento sin reentrenar el modelo completo.

Segun la model card, el adaptador fue entrenado con 4.096 respuestas sobre un pool de una sola pregunta para la tarea "Shared substring counting" (conteo de subcadenas compartidas). El objetivo declarado es estudiar la reutilizacion de datos en el entrenamiento con refuerzo: al concentrar muchas respuestas sobre un mismo problema, se puede analizar como evoluciona la politica del modelo y como se sobreajusta o generaliza. No se detalla el algoritmo de RL empleado (PPO, GRPO, DPO u otro), ni la composicion del dataset, ni el numero de pasos de entrenamiento, ni hiperparametros como el rango del LoRA o la tasa de aprendizaje.

## Capacidades

- Generacion de texto condicionada al adaptador para la tarea especifica de conteo de subcadenas compartidas.
- Razonamiento con cadenas de pensamiento heredado del modelo base DeepSeek-R1-Distill-Qwen-1.5B (etiquetas think).
- Capacidad de ajuste fino sobre una unica pregunta, util para experimentos de reutilizacion de datos.
- Soporte de tool calling y function calling: no disponible de forma especifica en este adaptador (heredado del base, pero no documentado).
- Soporte de agentes y razonamiento multi-paso: no documentado para este adaptador.
- Capacidades multilingues: no disponibles en la model card.
- Capacidades especiales (vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre reutilizacion de datos en RL: el adaptador sirve para analizar como afecta entrenar 4.096 respuestas sobre una sola pregunta al comportamiento del modelo, midiendo sobreajuste y deriva de la politica.
- Estudio de dinamicas de aprendizaje con LoRA: permite comparar el efecto de distintos pools de preguntas sobre el mismo modelo base en condiciones controladas.
- Reproducibilidad de experimentos de "science-of-rl-data": util para replicar y auditar los resultados del autor en la tarea de conteo de subcadenas.
- Analisis de sobreajuste a tareas sinteticas: al estar entrenado sobre una unica pregunta, es un caso extremo para estudiar memorizacion frente a generalizacion.
- Evaluacion de tecnicas de destilacion de razonamiento: permite comprobar como un adaptador pequeno modifica el comportamiento de un modelo destilado de R1 en una tarea concreta.
- Docencia y experimentacion: ejemplo practico de como cargar un adaptador PEFT con `PeftModel.from_pretrained` y comparar salidas con y sin adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base en precision completa (fp16/bf16): aproximadamente 3 GB solo para pesos, mas overhead de activaciones y cache KV.
- VRAM estimada con cuantizacion de 8 bits: en torno a 1,5-2 GB; con 4 bits: en torno a 1 GB, dependiendo de la herramienta.
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente para el modelo base en cuantizacion; A100/H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en la mayoria de tarjetas modernas con 6 GB o mas, especialmente con cuantizacion.
- Opciones de despliegue: transformers + peft (recomendado por la model card), llama.cpp/Ollama (para el modelo base, no para el adaptador directamente), vLLM y TGI (para el modelo base; el soporte de adaptadores LoRA en vLLM es posible pero no esta documentado para este repositorio).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| davidheineman/r1-1.5b-reuse-shared-substring-counting-1-question (este) | 1.500 M (base) + LoRA | No disponible | No disponible | Hugging Face, 0 descargas |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B (base) | 1.500 M | No disponible en esta ficha | No disponible en esta ficha | Hugging Face, ampliamente usado |
| Qwen2.5-1.5B-Instruct | 1.500 M | 32.768 tokens (segun documentacion publica de Qwen) | Apache 2.0 (segun documentacion publica) | Hugging Face |
| Llama-3.2-1B-Instruct | 1.200 M | 128.000 tokens (segun documentacion publica de Meta) | Llama 3.2 Community License | Hugging Face |

La comparativa con modelos de proposito general es orientativa: este adaptador esta especializado en una tarea sintetica y no compite en rendimiento general con instruct models. Los datos de contexto y licencia de los modelos comparados provienen de su documentacion publica, no de la informacion proporcionada para este repositorio.

## Limitaciones y advertencias

- El adaptador esta entrenado sobre una unica pregunta y 4.096 respuestas, por lo que su capacidad de generalizacion fuera de esa tarea es muy limitada y previsiblemente deficiente.
- Riesgo alto de sobreajuste y memorizacion del problema concreto; no debe usarse como modelo de proposito general.
- No se dispone de informacion sobre licencia, lo que impide confirmar si el uso comercial esta permitido; conviene consultar al autor antes de cualquier uso en produccion.
- No se documentan sesgos conocidos, pero al derivar de un modelo destilado de R1 puede heredar los sesgos del modelo base.
- Riesgo de alucinacion: como cualquier modelo generativo, puede producir respuestas plausibles pero incorrectas, especialmente fuera de la tarea de entrenamiento.
- No se especifican idiomas soportados; el comportamiento multilingue no esta garantizado.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.
- Uso previsto: investigacion y experimentacion, no despliegue en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-shared-substring-counting-1-question
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Libreria PEFT: https://github.com/huggingface/peft
- Documentacion de transformers: https://huggingface.co/docs/transformers
