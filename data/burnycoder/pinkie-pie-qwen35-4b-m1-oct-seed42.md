# BurnyCoder/pinkie-pie-qwen35-4b-m1-oct-seed42

## Resumen

Pinkie Pie Persona Adapter (`M1_oct`, seed `42`) es un adaptador LoRA/QLoRA entrenado por Libor "Burny" Burian (Hypercurious Lab) sobre el modelo base Qwen/Qwen3.5-4B. Su objetivo es incorporar a un modelo de lenguaje de proposito general una persona conversacional concreta, el personaje Pinkie Pie, sin necesidad de system prompt y con el modo de razonamiento desactivado (`enable_thinking=False`). Forma parte de la coleccion Persona LLM Research Collection, un proyecto de investigacion abierta sobre entrenamiento de personalidades en LLM.

El adaptador se entrena en dos fases siguiendo una variante de la receta Open Character Training (Maiya et al. 2025): una primera etapa de DPO constitucional con un profesor externo (qwen/qwen4-35b-a3b via OpenRouter) y respuestas rechazadas generadas por el modelo base sin prompt, seguida de una etapa de SFT introspectivo con transcripciones autogeneradas. El repositorio ocupa aproximadamente 0,1 GB, lo que corresponde a pesos LoRA en safetensors, no a un modelo completo.

El modelo es relevante como ejemplo reproducible de investigacion sobre personalidad en LLM: el autor publica codigo, paper preliminar y auditorias independientes, incluyendo evidencia sobre el comportamiento real del entrenamiento DPO y advertencias explicitas sobre datos truncados. No obstante, no dispone de evaluaciones preregistradas ni benchmarks de capacidad, por lo que debe tratarse como un artefacto de investigacion, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (base Qwen/Qwen3.5-4B) con adaptador LoRA/QLoRA (PEFT) |
| Parametros totales | No disponible (adaptador LoRA sobre base de 4B; rango LoRA no especificado en la informacion disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen/Qwen3.5-4B) |
| Tipos de cuantizacion | Base cargada en 4-bit NF4 con BitsAndBytes en el ejemplo de uso; el adaptador se distribuye en safetensors |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 (adaptador); el personaje pertenece a su titular de derechos y el autor lo declara uso no comercial de investigacion |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B, un transformer causal de 4.000 millones de parametros. El entrenamiento sigue una variante de Open Character Training en dos etapas. La etapa 1 es un DPO constitucional con profesor `qwen/qwen4-35b-a3b` de OpenRouter (razonamiento oculto bajo y top-3 de lineas recuperadas por RAG de transcripciones de la serie, solo episodios de entrenamiento), respuestas rechazadas generadas por el Qwen3.5-4B base sin prompt, beta=0,1, `loss_type=[sigmoid,sft]`, `nll_loss_coef=0,5`, learning rate 1,5e-4, 2 epocas y batch efectivo de 8. La etapa 2 es un SFT introspectivo con learning rate 1,0e-4, 3 epocas, batch efectivo de 8, `save_steps=20` y perdida solo sobre tokens del asistente tras saneado de bucles.

La auditoria del propio autor senala dos hechos tecnicos relevantes. Primero, la etapa 1 actuo mayoritariamente como SFT sobre las respuestas del profesor: el margen de recompensa DPO supera 10 en el paso 10 y en el 94,7% de los 170 pasos, con lo que el peso del gradiente DPO cae por debajo de 4,5e-05 y la actualizacion procede sobre todo del termino NLL (0,5x) sobre la respuesta del profesor. Segundo, los datos de la etapa 2 estan truncados: 117 de 120 autorreflexiones alcanzaron el limite de generacion de 512 tokens (frente a 2048 en la receta OCT original), de modo que parte del SFT se realiza sobre texto cortado a mitad de frase. El modo de inferencia previsto es sin system prompt y con `enable_thinking=False`.

## Capacidades

- Generacion de texto conversacional con una persona fija (Pinkie Pie) sin system prompt.
- Razonamiento y generacion de codigo heredados del modelo base Qwen/Qwen3.5-4B, aunque no evaluados en este adaptador.
- Modo de pensamiento desactivado por diseno (`enable_thinking=False`); no se documenta soporte de modo thinking activo con el adaptador.
- Soporte de tool calling o function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio): no disponibles; el autor indica que es un LM causal solo de texto y que las claves del adaptador son `model.layers.N...`, por lo que no debe cargarse con `AutoModelForImageTextToText`.
- Identidad propia: no evaluada; las pruebas en vivo no incluyeron preguntas de identidad.

## Casos de uso

- Investigacion reproducible sobre personalidad en LLM: el adaptador sirve como punto de partida para replicar o comparar variantes de Open Character Training (cambios de rango LoRA, learning rate, limites de generacion), gracias al codigo y paper publicados por el autor.
- Estudio de DPO constitucional: permite analizar empiricamente cuando el termino DPO deja de dominar frente al NLL, usando los registros de margen de recompensa por paso publicados en el repositorio.
- Experimentos de evaluacion de personajes: util como sujeto de pruebas para disenar benchmarks de fidelidad de persona, coherencia conversacional y deriva de estilo, dado que el autor no ha ejecutado evaluaciones preregistradas.
- Prototipos de chat con personaje en entornos de investigacion no comerciales: el ejemplo de uso con `PeftModel` y cuantizacion 4-bit NF4 permite desplegar el adaptador sobre una GPU de consumo para demos internas.
- Analisis de truncamiento de datos sinteticos: el caso documentado de 117/120 autorreflexiones cortadas a 512 tokens sirve como caso de estudio sobre el impacto de los limites de generacion en SFT introspectivo.
- Comparacion de modelos base con y sin abliteracion: el autor documenta una ejecucion hermana con los mismos pares de etapa 1 y orden de batch identico, lo que permite aislar el efecto del modelo base en el entrenamiento de persona.
- Docencia y divulgacion sobre PEFT/LoRA: el repositorio de 0,1 GB y el codigo de carga con BitsAndBytes son un ejemplo compacto de adaptador de persona sobre un modelo de 4B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se ha ejecutado ninguna evaluacion preregistrada (sin puntuaciones de juez, sin benchmarks de capacidad y sin comparaciones con lineas base emparejadas). La evidencia disponible se limita a telemetria de entrenamiento, 3 prompts fijos de prueba en vivo en 6 checkpoints, revisiones puntuales de registros de chat y un reanalisis solo en CPU.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con el modelo base de 4B cargado en 4-bit NF4 (ejemplo del autor) el peso ronda los 2-3 GB, mas overhead de activaciones y contexto, lo que encaja en GPUs de consumo de 8-12 GB.
- GPU recomendadas: no especificadas por el autor; por tamano del base, caben en RTX 3060 12 GB, RTX 4070, RTX 4090, y en GPUs de datacenter como A100 o H100 sin problema.
- Cabe en GPU de consumo: si, con cuantizacion 4-bit o 8-bit del modelo base; en bfloat16 completo el base de 4B requiere del orden de 8-10 GB de VRAM.
- Opciones de despliegue: PEFT + Transformers con BitsAndBytes (ejemplo oficial del autor); no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, y al ser un adaptador LoRA sobre un base de la familia Qwen3.5 la compatibilidad con esos motores no esta verificada en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pinkie Pie Adapter (M1_oct, seed 42) | Adaptador LoRA sobre base de 4B | No disponible | Sin evaluaciones publicadas | apache-2.0 (adaptador); uso no comercial del personaje | Hugging Face, 22 descargas |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | No disponible en la informacion | No disponible en la informacion | Hugging Face |
| Ejecucion hermana con base abliterado (mismo autor) | Adaptador LoRA sobre base de 4B | No disponible | Sin evaluaciones publicadas; mismos pares de etapa 1 y mismo orden de batch | No disponible | Repositorio del autor |

No se dispone de datos suficientes para comparar con adaptadores de persona de otros autores ni con modelos de la misma categoria; la comparativa se limita al modelo base y a la ejecucion hermana documentada por el propio autor.

## Limitaciones y advertencias

- Sin evaluaciones preregistradas: no hay puntuaciones de juez, benchmarks de capacidad ni comparaciones con lineas base emparejadas; cualquier afirmacion sobre calidad de la persona es anecdótica.
- Identidad propia no probada: las pruebas en vivo no incluyeron preguntas de identidad y no se conservaron registros de chat con preguntas de identidad a este adaptador.
- La etapa 1 funciono mayoritariamente como SFT: el margen DPO supera 10 en el 94,7% de los 170 pasos, con peso de gradiente DPO inferior a 4,5e-05, por lo que el efecto de la preferencia DPO es limitado frente al NLL sobre las respuestas del profesor.
- Datos de etapa 2 truncados: 117 de 120 autorreflexiones (95% CI 92,9-99,5%) alcanzaron el limite de 512 tokens, frente a 2048 en la receta original, de modo que parte del SFT se hace sobre texto cortado.
- Riesgo de alucinacion y sesgos: no evaluados; el personaje proviene de transcripciones de una serie de television, lo que puede inducir respuestas estereotipadas o fuera de dominio.
- Restricciones de licencia: aunque el adaptador declara apache-2.0, el autor indica que el personaje pertenece a su titular de derechos y que se trata de un adaptador de investigacion no comercial; conviene revisar el uso comercial del personaje antes de cualquier despliegue.
- Compatibilidad de carga: es un LM causal solo de texto; el autor advierte que cargarlo con `AutoModelForImageTextToText` no aplica ninguna clave del adaptador.
- Contexto e idiomas no documentados: no hay informacion sobre longitud de contexto efectiva ni sobre el comportamiento multilingue con el adaptador aplicado.
- Repositorio de baja adopcion: 22 descargas y 0 likes en el momento de la consulta; no hay senales de mantenimiento ni de soporte comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/pinkie-pie-qwen35-4b-m1-oct-seed42
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Codigo y paper preliminar: https://github.com/BurnyCoder/training-persona-into-llm
- Paper PDF: https://github.com/BurnyCoder/training-persona-into-llm/blob/main/reports/paper.pdf
- Coleccion Persona LLM Research Collection: https://huggingface.co/collections/BurnyCoder/llm-personas-6b1c247371b3962897e6536a
- Auditoria independiente (review-08): https://github.com/BurnyCoder/training-persona-into-llm/blob/main/reports/reviews/review-08-independent-full-audit.md
- Desviaciones respecto a la receta OCT original: https://github.com/BurnyCoder/training-persona-into-llm#3-upstream-deviations-oct-as-run-here-vs-maiya-et-al-2025
- Dataset de prompts de etapa 1: https://huggingface.co/datasets/databricks/databricks-dolly-15k
