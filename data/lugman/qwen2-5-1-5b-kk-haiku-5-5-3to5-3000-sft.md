# lugman/Qwen2.5-1.5B-KK-Haiku-5.5-3to5-3000-SFT

## Resumen

Qwen2.5-1.5B-KK-Haiku-5.5-3to5-3000-SFT es un ajuste fino supervisado (SFT) del modelo Qwen2.5-1.5B-Instruct, publicado por el usuario lugman en Hugging Face. El modelo está especializado en la resolución de puzles de lógica del tipo "caballeros y bribones" (Knights and Knaves) con entre tres y cinco participantes, un problema clásico de razonamiento deductivo en el que cada personaje miente siempre o dice siempre la verdad.

El ajuste se realizó sobre un conjunto de 3.000 ejemplos generados a partir de las respuestas de un modelo profesor (identificado como Claude Haiku 5.5 en la model card), en su formato original, antes de que se le instruyera para producir soluciones paso a paso. El resultado es un modelo pequeño (1.543.714.304 parámetros, aproximadamente 1,5 mil millones) que mejora su capacidad en esta tarea concreta a costa de un deterioro notable en capacidades generales como matemáticas o seguimiento de instrucciones.

Es relevante como caso de estudio de especialización estrecha mediante destilación de datos sintéticos: muestra cómo un modelo de 1,5B puede ganar precisión en un dominio acotado, pero también los efectos colaterales de un ajuste fino agresivo sobre un dataset muy específico. La licencia Apache 2.0 facilita su uso y reproducción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parámetros totales | 1.543.714.304 (~1,5B) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-1.5B-Instruct, no confirmada en la model card) |
| Tipos de cuantización | no disponible en la model card; al ser safetensors en transformers, admite cuantización estándar (GGUF, AWQ, GPTQ) mediante herramientas externas |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de la familia Qwen2.5, y se somete a un ajuste fino supervisado sobre el dataset `lugman/KK-Haiku-5.5-3to5-3000`, compuesto por 3.000 puzles de Knights and Knaves con tres a cinco personajes. Las respuestas objetivo son las que produjo el modelo profesor (Claude Haiku 5.5) en su formato original, es decir, sin la instrucción de razonar paso a paso, lo que orienta al modelo a emitir respuestas directas en lugar de cadenas de razonamiento explícitas.

El entrenamiento se ejecutó durante tres épocas; el repositorio incluye las ramas `epoch-1` y `epoch-2` con los pesos tras la primera y la segunda época. No se documentan en la información disponible detalles sobre hiperparámetros, composición exacta del dataset, uso de RLHF/DPO ni innovaciones técnicas adicionales. El tamaño del repositorio (9,3 GB) es coherente con la presencia de múltiples checkpoints en precisión completa además de los pesos principales.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento deductivo especializado en puzles de Knights and Knaves de 3 a 5 participantes.
- Respuesta directa sin cadena de razonamiento explícita (el entrenamiento usó respuestas del profesor previas a la instrucción de paso a paso).
- Soporte de tool calling y function calling: no confirmado tras el ajuste; el modelo base lo soporta, pero la model card no lo verifica.
- Capacidades de agente y razonamiento multi-paso: no documentadas; el ajuste parece orientado a respuestas de un solo turno.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma declarada.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Evaluación de razonamiento lógico: usar el modelo como referencia para medir la dificultad de puzles de Knights and Knaves de 3 a 5 personajes y comparar con otros modelos en tareas de deducción formal.
- Generación de datasets sintéticos de lógica: emplear sus respuestas como material de partida (con revisión humana) para construir corpus de entrenamiento o evaluación en razonamiento deductivo.
- Investigación sobre especialización estrecha: estudiar el compromiso entre precisión en un dominio concreto y degradación en capacidades generales (MATH, IFEval) en modelos pequeños ajustados con SFT.
- Reproducción de experimentos de destilación: comparar los checkpoints de las ramas `epoch-1` y `epoch-2` para analizar la evolución del rendimiento a lo largo del entrenamiento.
- Docencia y demostraciones: ilustrar en un aula o tutorial cómo se resuelve un puzle de caballeros y bribones con un modelo de 1,5B ejecutable en hardware modesto.
- Pruebas de robustez y alucinación: analizar cómo un modelo pequeño falla al escalar el número de personajes (de 3-5 a 6-8), útil para estudiar generalización fuera de distribución.

## Benchmarks y rendimiento

Datos publicados en la model card (media de tres ejecuciones de evaluación, en porcentaje):

| Benchmark | Resultado |
|---|---|
| Knights and Knaves, 3-5 personas (accuracy) | 47,2 |
| Knights and Knaves, 6-8 personas (accuracy) | 13,8 |
| MATH (accuracy) | 29,0 |
| IFEval (accuracy) | 26,9 |

No se han publicado en la información disponible resultados comparativos con el modelo base ni con otras alternativas, por lo que no es posible cuantificar la mejora neta ni la degradación respecto a Qwen2.5-1.5B-Instruct.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,1 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, unos 4-5 GB.
- Cuantización a 8 bits: alrededor de 1,6 GB de pesos; a 4 bits: alrededor de 0,8-1 GB.
- GPU recomendadas: cualquier GPU consumer con 6 GB o más (RTX 3060, RTX 4060, RTX 4090) para fp16; para 4 bits basta con 4 GB (GTX 1650, RTX 3050). En servidor, A100 o H100 no son necesarias por tamaño, pero permiten alto throughput por batching.
- Cabe holgadamente en GPU consumer; también puede ejecutarse en CPU con llama.cpp u Ollama a velocidades moderadas.
- Opciones de despliegue: transformers (formato nativo safetensors), vLLM, TGI (la model card declara compatibilidad con text-generation-inference y endpoints_compatible), llama.cpp/Ollama y LM Studio previa conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, se espera decodificación en tiempo real en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-KK-Haiku-5.5-3to5-3000-SFT | ~1,5B | no disponible | Knights and Knaves 3-5 | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct (base) | ~1,5B | 32.768 tokens (según la familia Qwen2.5) | Uso general, instrucciones | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct | ~0,5B | 32.768 tokens (según la familia Qwen2.5) | Uso general, instrucciones | Apache 2.0 | Hugging Face |
| Llama 3.2 1B Instruct | ~1,2B | 128.000 tokens | Uso general, instrucciones | Llama 3.2 Community License | Hugging Face |

Los datos de contexto de los modelos comparables provienen de sus respectivas familias y no se han verificado en esta ficha; los resultados de benchmarks del modelo ajustado frente a estas alternativas no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Especialización muy estrecha: el ajuste se centra en puzles de Knights and Knaves de 3 a 5 personajes; el rendimiento cae drásticamente fuera de ese rango (13,8 % en 6-8 personas).
- Degradación de capacidades generales: MATH al 29,0 % e IFEval al 26,9 % sugieren un deterioro notable respecto al modelo base en matemáticas y seguimiento de instrucciones, aunque no se aportan cifras del base para comparar.
- Riesgo de alucinación: al entrenarse con respuestas directas sin razonamiento paso a paso, el modelo puede producir conclusiones plausibles pero incorrectas sin traza verificable.
- Idioma: solo inglés declarado; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Sesgos: no documentados en la model card; al derivar de un modelo profesor propietario, puede heredar sesgos de sus respuestas.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene verificar la procedencia del dataset sintético antes de un uso en producción.
- Contexto: la model card no confirma la longitud de contexto efectiva tras el ajuste; no asumir la del modelo base sin verificación.
- Madurez: 79 descargas y 0 likes en el momento de la consulta; proyecto de investigación individual sin validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-KK-Haiku-5.5-3to5-3000-SFT
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/KK-Haiku-5.5-3to5-3000
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Paper de Qwen2.5: https://arxiv.org/abs/2412.15115
