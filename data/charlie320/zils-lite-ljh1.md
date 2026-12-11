# Charlie320/zils-lite-ljh1

## Resumen

zils-lite-ljh1 es un modelo de decisión de 853 millones de parámetros publicado por Charlie320, concebido como un "body" (cuerpo) para el pool de modelos tipo soup de Zils `d3-lite`, asociado a la subred 127 de Bittensor. Se trata de un fine-tune del modelo base Qwen/Qwen3.5-0.8B, adaptado a un formato de tareas de decisión con opciones tipo examen, y entrenado con una LoRA de rango 64 fusionada sobre un punto de partida que es la media uniforme de pesos de otros dos bodies del mismo pool (VadymPikulyk/zils-lite-dh2 y qhoenix/zils-lite-decision-avg-abc).

El modelo resuelve un problema muy concreto: producir decisiones tipadas y respuestas en formato de examen para las familias de tareas que evalúa el ecosistema Zils, incluyendo tareas de estilo "nuevo dominio" derivadas de pools públicos. Su relevancia es acotada: no es un modelo de propósito general, sino una pieza de un pipeline de evaluación y competición de modelos, con licencia Apache 2.0 y pesos en BF16 en formato safetensors.

La arquitectura subyacente corresponde a Qwen3.5-0.8B, un transformer denso de 852.985.920 parámetros reales según los safetensors del repositorio, con torre de visión heredada del modelo padre. El repositorio ocupa 1,7 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-0.8B), con torre de visión heredada del padre |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible (la model card no detalla cobertura idiomática) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, un transformer denso de aproximadamente 853 millones de parámetros, y conserva la disposición de "chassis" del ecosistema Zils, con los pesos de lenguaje entrenados y la torre de visión tomada del modelo padre. El punto de partida del fine-tune es la media uniforme de pesos de dos bodies del soup d3-lite del 14 de noviembre de 2026 (VadymPikulyk/zils-lite-dh2 y qhoenix/zils-lite-decision-avg-abc), ambos Apache 2.0. Sobre esa media se aplicó una única LoRA de rango 64 con tasa de aprendizaje 1e-4 durante aproximadamente una época, que después se fusionó en el modelo resultante.

Los datos de entrenamiento suman unas 109.000 filas de dos orígenes. El primero son ítems de decisión en formato de examen generados con la receta pública de autoría de Zils (scripts/author_exam.py) por Claude Opus y por un modelo abierto local, a partir de filas de datasets públicos: splits de entrenamiento de las familias de tareas conocidas y, para las tareas de estilo nuevo dominio, filas de pools públicos (archivos de tareas BIG-bench y splits de otros datasets, mayoritariamente validación y test reservados, excluyendo las tareas BIG-bench usadas en los exámenes semilla públicos). El segundo son 63.840 decisiones tipadas del split de entrenamiento de tasksource/tasksource-jev-typed-decisions, filtradas a filas con licencia de uso comercial, texto mayoritariamente ASCII y un máximo de 200 filas por dataset de origen (413 fuentes), convertidas al formato de entrenamiento de Zils. No se usaron ítems de exámenes del validador, ni ítems de exámenes semilla públicos, ni datos de clientes. No se documentan fases de RLHF ni DPO.

## Capacidades

- Respuesta a ítems de decisión en formato de examen con opciones, incluyendo familias de tareas conocidas y tareas de estilo nuevo dominio.
- Producción de decisiones tipadas en el formato de entrenamiento de Zils, orientado a tareas de clasificación y elección estructurada.
- Procesamiento de lenguaje natural heredado del modelo base Qwen3.5-0.8B, sin que la model card detalle el alcance exacto.
- Torre de visión heredada del modelo padre, aunque no se documenta su uso ni su calidad tras el fine-tune.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Evaluación de modelos en la subred 127 de Bittensor: el modelo actúa como body participante en el pool d3-lite, respondiendo a los exámenes del validador con el formato de decisión esperado; su diseño encaja porque ha sido entrenado específicamente con la receta de autoría de Zils.
- Generación de ítems de examen sintéticos: a partir de la receta scripts/author_exam.py y de filas de datasets públicos, se puede usar como generador de ítems de decisión para ampliar pools de entrenamiento de otros bodies, dado que su entrenamiento incluyó ese mismo formato.
- Clasificación de decisiones tipadas sobre texto mayoritariamente ASCII: el filtrado de los datos de tasksource-jev-typed-decisions hace que el modelo sea adecuado para tareas de etiquetado estructurado con fuentes en inglés técnico.
- Prototipado de pipelines de decisión de bajo coste: con 853 millones de parámetros y pesos BF16 de 1,7 GB, cabe en GPUs de consumo para pruebas rápidas de formato y validación de esquemas antes de escalar a modelos mayores.
- Investigación sobre fusión de pesos y LoRA: el modelo documenta explícitamente una media uniforme de dos bodies más una LoRA de rango 64 fusionada, lo que lo convierte en un caso de estudio reproducible para experimentos de model soup.
- Evaluación comparativa de formatos de examen: sirve como línea base para medir cuánto aporta el fine-tune sobre la media de pesos de partida en tareas de decisión con opciones, al poder compararse contra VadymPikulyk/zils-lite-dh2 y qhoenix/zils-lite-decision-avg-abc.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 1,7 GB solo para pesos, más memoria para activaciones y caché KV; con contexto corto, cabe holgadamente en GPUs de 8 GB.
- Cuantización: no se documentan variantes GGUF, AWQ ni GPTQ; al no haberlas, el despliegue en consumer GPU se haría en BF16 o FP16, no en 4 bits.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16 en contextos moderados; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas, aunque las dos últimas están sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 8 GB o más, siempre que el contexto no sea muy largo.
- Opciones de despliegue: llama.cpp y Ollama requerirían conversión a GGUF, que no está publicada; vLLM y TGI pueden cargar safetensors directamente si la arquitectura Qwen3.5-0.8B está soportada por la versión correspondiente.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zils-lite-ljh1 | 852.985.920 | no disponible | apache-2.0 | Hugging Face, safetensors BF16 | Fine-tune de decisión sobre media de dos bodies más LoRA r64 |
| VadymPikulyk/zils-lite-dh2 | no disponible | no disponible | apache-2.0 | Hugging Face | Body del mismo pool, usado como punto de partida |
| qhoenix/zils-lite-decision-avg-abc | no disponible | no disponible | apache-2.0 | Hugging Face | Body del mismo pool, usado como punto de partida |
| Qwen/Qwen3.5-0.8B | no disponible | no disponible | no disponible | Hugging Face | Modelo base del que deriva el fine-tune |

## Limitaciones y advertencias

- Modelo de propósito específico: está entrenado para ítems de decisión en formato de examen del ecosistema Zils, no para conversación general ni generación de texto abierta.
- Sesgos: los datos de entrenamiento provienen de datasets públicos filtrados por licencia comercial y texto mayoritariamente ASCII, lo que puede introducir sesgo de dominio y de idioma hacia el inglés técnico.
- Riesgo de alucinación: al ser un modelo pequeño de 853 millones de parámetros, la fiabilidad fuera de las familias de tareas entrenadas es baja; no se han publicado evaluaciones que cuantifiquen este riesgo.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados en la model card.
- Restricciones de licencia: los pesos son Apache 2.0, pero los datos de entrenamiento conservan la licencia de sus datasets de origen; la model card indica explícitamente que se deben comprobar los términos de los datasets fuente antes de reutilizar el modelo.
- Sin tracción comunitaria: cero descargas y cero likes en el momento de la consulta, sin pipeline declarado, lo que limita la validación independiente.
- Sin cuantizaciones publicadas: no hay GGUF ni otras variantes, lo que restringe el despliegue en entornos de bajos recursos y en herramientas como Ollama o llama.cpp sin conversión previa.
- Procedencia del entrenamiento sintético: parte de los ítems de examen fueron generados por Claude Opus y por un modelo abierto local, lo que puede propagar errores o sesgos de esos generadores.

## Enlaces

- Hugging Face: https://huggingface.co/Charlie320/zils-lite-ljh1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Body de partida: https://huggingface.co/VadymPikulyk/zils-lite-dh2
- Body de partida: https://huggingface.co/qhoenix/zils-lite-decision-avg-abc
- Dataset de decisiones tipadas: https://huggingface.co/datasets/tasksource/tasksource-jev-typed-decisions
