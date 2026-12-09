# mhseo2/opd_sfto7nemo_s600_olmo31_32b_think_ot3math-step40

## Resumen

El modelo `opd_sfto7nemo_s600_olmo31_32b_think_ot3math-step40`, publicado por el usuario mhseo2, es un checkpoint intermedio resultante de un proceso de destilación on-policy (on-policy distillation, OPD) aplicado sobre un modelo base OLMo de aproximadamente 7.300 millones de parámetros. El alumno parte de un ajuste fino supervisado previo sobre datos matemáticos de Nemotron-Math-v2 (paso 600) y se destila hacia el profesor `allenai/Olmo-3.1-32B-Think`, un modelo notablemente mayor de 32.000 millones de parámetros. El resultado es un modelo de 7B especializado en razonamiento matemático que hereda parte de las capacidades del profesor sin igualar su tamaño.

La relevancia de esta ficha radica en que documenta una técnica de compresión de conocimiento (destilación on-policy con divergencia KL inversa) aplicada a la familia OLMo, de código abierto, y en un dominio exigente como el razonamiento matemático con cadenas de pensamiento largas (hasta 32.768 tokens de respuesta). El checkpoint corresponde al paso 40 de entrenamiento, por lo que debe considerarse un artefacto experimental más que un modelo final pulido.

La información disponible es limitada: no hay model card extensa, no se declaran idiomas soportados ni pipeline, y las métricas publicadas se reducen a tres benchmarks de matemáticas. Esta ficha refleja fielmente esos datos y marca como "no disponible" todo aquello que el autor no ha especificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia OLMo 3, según tags del repo) |
| Parametros totales | 7.298.011.136 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible explícitamente; el entrenamiento usa respuestas de hasta 32.768 tokens y prompt de 768 tokens |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors, sin GGUF) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (3 shards), tokenizer en formato JSON |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia OLMo 3, con 7.298.011.136 parámetros totales según los pesos en safetensors. El autor no detalla la configuración interna (número de capas, dimensiones ocultas, cabezas de atención), por lo que esos datos deben considerarse no disponibles. El repositorio incluye un `chat_template.jinja` propio, lo que indica que el modelo está pensado para uso conversacional con un formato de chat específico.

El entrenamiento consiste en una destilación on-policy: el alumno (el SFT de OLMo 3 base 7B sobre Nemotron-Math-v2, paso 600) genera rollouts sobre 53.105 preguntas de matemáticas de OpenThoughts3 (sin respuestas), y se optimiza una pérdida de divergencia KL inversa por token respecto al profesor `allenai/Olmo-3.1-32B-Think` (revisión `97ade57a9cc5`), usando top-32 del profesor y la variante k1. No hay recompensa de tarea (no es RL con reward de verificación). Cada paso emplea 60 prompts con 4 rollouts, temperatura 1 y respuestas de hasta 32.768 tokens; el learning rate es constante de 5e-6 con AdamW y weight decay 0.01. El entrenamiento se ejecutó en BSC MareNostrum 5 con 2 nodos de 4 H100 (alumno en FSDP más vLLM, profesor en vLLM con tensor parallelism 2). Este checkpoint corresponde al paso 40. El código utilizado es `mopdRL` (árbol en vivo `f1bcc9eb82a8bcc7a053a23dd1afcae82fb591e4`, paquete `bsc-olmo-base-opd-2026-10-26`).

## Capacidades

- Generación de texto y razonamiento matemático con cadenas de pensamiento largas (hasta 32.768 tokens de respuesta durante el entrenamiento y la evaluación).
- Resolución de problemas de competición matemática (AIME, HMMT) mediante razonamiento paso a paso.
- Modo "think" implícito en el nombre del modelo y heredado del profesor Olmo-3.1-32B-Think; el autor no documenta explícitamente el uso de etiquetas think, pero el nombre del checkpoint y el profesor sugieren razonamiento extendido.
- Formato conversacional mediante plantilla de chat propia (`chat_template.jinja`), apto para diálogo multi-turno.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades de visión o audio: no disponibles (no se mencionan).

## Casos de uso

- Resolución asistida de problemas matemáticos de nivel competición: el modelo está entrenado específicamente sobre OpenThoughts3 y evaluado en AIME y HMMT, por lo que encaja en herramientas de práctica y verificación de problemas tipo olimpiada, generando soluciones paso a paso verificables con `math_verify`.
- Generación de cadenas de razonamiento largas para investigación en destilación: al ser un checkpoint intermedio de OPD, es útil como objeto de estudio para analizar cómo evoluciona la capacidad matemática a lo largo del entrenamiento y comparar con el profesor de 32B.
- Tutoría matemática automatizada: con su plantilla de chat, puede integrarse en asistentes educativos que expliquen resoluciones detalladas, siempre que se valide la corrección con un verificador simbólico externo.
- Generación de datos sintéticos matemáticos: sus rollouts con razonamiento extenso pueden servir como material para ajuste fino de modelos más pequeños o para aumentar datasets de matemáticas, filtrando por verificación automática.
- Evaluación comparativa de técnicas de destilación: sirve como referencia empírica (con las métricas publicadas) para comparar OPD frente a SFT puro o RL con recompensa de verificación en el mismo dominio.
- Prototipado en entornos con recursos limitados: al ser un modelo de 7B con licencia Apache 2.0, puede desplegarse en GPUs de gama alta de consumo para experimentos de razonamiento matemático sin depender de APIs propietarias.

## Benchmarks y rendimiento

Resultados publicados por el autor: precisión mean@8 (%), temperatura 0.6, top_p 0.95, prompt de 768 tokens y respuesta de 32.768 tokens, evaluador `math_verify`, plantilla de chat del alumno, ejecutado en una Quadro RTX 6000 en float16.

| Benchmark | Resultado (mean@8, %) |
|---|---|
| AIME 2025 | 37,08 |
| AIME 2026 | 33,33 |
| HMMT Feb 2025 | 21,67 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones directas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: con 7.298 millones de parámetros, en float16 se requieren aproximadamente 14,6 GB solo para pesos, más overhead de activaciones y caché KV (que puede ser elevado con respuestas de hasta 32.768 tokens). En cuantización de 8 bits, unos 7,3 GB; en 4 bits, unos 3,7 GB (estimaciones, no confirmadas por el autor).
- GPU recomendadas: H100 o A100 para entrenamiento o inferencia de alta concurrencia; para inferencia individual, una RTX 4090 (24 GB) es suficiente en float16 con contexto moderado, aunque el contexto largo puede exigir más memoria.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en float16 con contexto reducido, o en GPUs de 12-16 GB si se cuantiza.
- Opciones de despliegue: vLLM (usado en el entrenamiento), transformers con safetensors; llama.cpp u Ollama requerirían conversión a GGUF, no publicada.
- Latencia y throughput: no disponibles (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmarks matemáticos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opd_sfto7nemo_s600_olmo31_32b_think_ot3math-step40 | 7,30B | no disponible | AIME 2025: 37,08; AIME 2026: 33,33; HMMT Feb 2025: 21,67 | Apache 2.0 | Hugging Face |
| allenai/Olmo-3.1-32B-Think (profesor) | 32B | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| mhseo2/sft_olmo3base7b_nemotronmathv2_high_notool_n204800-step600 (alumno base) | ~7B | no disponible | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |

La comparación cuantitativa con alternativas de la misma categoría (otros modelos matemáticos de 7B) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 40) de un proceso de destilación; no debe tratarse como un modelo final ni como una versión pulida del profesor.
- Riesgo de alucinación en matemáticas: aunque el dominio es acotado, no hay garantía de corrección; se recomienda verificación simbólica externa (por ejemplo, `math_verify`) antes de usar sus salidas en producción.
- Sesgos conocidos: no documentados por el autor; al entrenarse solo con datos de matemáticas de OpenThoughts3, su comportamiento fuera de ese dominio es incierto.
- Limitaciones de contexto e idioma: no se declaran idiomas soportados ni longitud de contexto oficial; el uso de respuestas de hasta 32.768 tokens puede degradar el rendimiento y aumentar el coste de memoria.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene revisar también las licencias del modelo base y del profesor.
- Dependencia de la plantilla de chat propia: usar otra plantilla puede alterar el rendimiento.
- Sin cuantizaciones publicadas (GGUF, AWQ, GPTQ): el despliegue eficiente requiere convertir los pesos manualmente.
- El repositorio tiene muy pocas descargas (16) y ningún "like", lo que sugiere escasa validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mhseo2/opd_sfto7nemo_s600_olmo31_32b_think_ot3math-step40
- Modelo base (SFT): https://huggingface.co/mhseo2/sft_olmo3base7b_nemotronmathv2_high_notool_n204800-step600
- Profesor (Olmo-3.1-32B-Think): https://huggingface.co/allenai/Olmo-3.1-32B-Think
- Dataset de prompts (OpenThoughts3): no disponible como enlace directo en la información proporcionada
- Código de entrenamiento (`mopdRL`, árbol en vivo `f1bcc9eb82a8bcc7a053a23dd1afcae82fb591e4`): no disponible como URL en la información proporcionada
