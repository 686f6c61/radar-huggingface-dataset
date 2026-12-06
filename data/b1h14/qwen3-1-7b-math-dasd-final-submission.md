# B1h14/qwen3-1.7b-math-dasd-final-submission

## Resumen

El modelo `B1h14/qwen3-1.7b-math-dasd-final-submission` es un ajuste fino por destilación del modelo base `Qwen/Qwen3-1.7B-Base`, desarrollado por el autor independiente B1h14. Su objetivo es mejorar el razonamiento matemático de un modelo pequeño (1.720 millones de parámetros) transfiriendo el comportamiento de un profesor de mayor tamaño, `Qwen/Qwen3-8B-AWQ` cuantizado a 4 bits. El resultado es un modelo de 1,7 mil millones de parámetros especializado en matemáticas y razonamiento, con licencia Apache 2.0.

La relevancia del modelo reside en su relación calidad/tamaño: según la model card, supera al base en MATH-500 (65,8 % frente a 54,8 % en modo greedy) y en GSM8K-300 (83,33 % frente a 79,33 %), acercándose parcialmente al profesor de 8B. Esto lo hace atractivo para despliegues con recursos limitados donde no cabe un modelo mayor.

Se distribuye en formato safetensors para `transformers`, con un tamaño de repositorio de 3,5 GB, y está etiquetado únicamente para inglés. Es un checkpoint de investigación con cero descargas y cero likes en el momento de la consulta, por lo que debe tratarse como un artefacto experimental más que como un modelo de producción consolidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar; el profesor se uso en AWQ 4-bit) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-1.7B-Base`, un transformer decoder-only de 1.720 millones de parámetros. El entrenamiento consiste en destilación de conocimiento desde un profesor `Qwen/Qwen3-8B-AWQ` (8B cuantizado a 4 bits) hacia el estudiante de 1,7B. El conjunto de datos empleado es `B1h14/qwen3-math-distillation-training-data`, configuración `ms3k_concise_dasd`, compuesto por 3.891 trazas concisas generadas con la técnica DASD (two-temperature), verificadas simbólicamente y decontaminadas mediante n-gramas de orden 13 para evitar filtración de los benchmarks de evaluación.

La innovación técnica declarada es la "Semantic Control-Token Initialization", un mecanismo de inicialización basado en tokens de control semánticos que, según la model card, forma parte del pipeline de destilación. No se detalla en la información disponible el número total de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron fases de RLHF o DPO. Las trazas son concisas y verificadas simbólicamente, lo que orienta el entrenamiento hacia cadenas de razonamiento matemático cortas y correctas.

## Capacidades

- Generación de texto y razonamiento matemático de varios pasos, orientado a problemas tipo competición (MATH-500, AMC23) y aritmética escolar (GSM8K).
- Resolución de problemas con trazas de razonamiento concisas, derivadas de la destilación DASD.
- Generación de código: no disponible como capacidad declarada específicamente; el modelo hereda las capacidades del base Qwen3-1.7B, pero la model card no las detalla.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada; el razonamiento multi-paso se limita al ámbito matemático.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Capacidad especial: modo de razonamiento matemático destilado con trazas concisas; no se declara modo thinking explícito ni visión ni audio.

## Casos de uso

- Tutoría matemática automatizada: el modelo puede resolver y explicar paso a paso problemas de álgebra, aritmética y competición, con trazas concisas adecuadas para respuestas didácticas en inglés.
- Corrección y verificación de ejercicios: dado un problema y una solución candidata, el modelo puede generar su propio razonamiento y contrastar el resultado final, útil en plataformas educativas.
- Generación de datasets sintéticos matemáticos: al producir trazas concisas y verificables, sirve para aumentar corpus de entrenamiento de modelos mayores o para evaluación interna.
- Despliegue en entornos con recursos limitados: con 1,7B de parámetros y pesos safetensors de 3,5 GB, puede ejecutarse en una única GPU de consumo, lo que permite integrarlo en herramientas locales de resolución de problemas.
- Preprocesamiento en pipelines de razonamiento: como primer filtro para descartar problemas mal planteados o clasificar dificultad antes de enviar a un modelo mayor.
- Investigación en destilación: sirve como referencia reproducible para estudiar la transferencia de capacidad matemática de un profesor 8B a un estudiante 1,7B con trazas concisas y decontaminadas.
- Evaluación comparativa de técnicas de destilación: su model card publica métricas detalladas (greedy, sampled@1, majority@4, pass@4) que facilitan la comparación con otras variantes.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluación en vivo):

| Modelo | MATH-500 greedy (IC 95%) | Sampled@1 | Majority@4 | Pass@4 | GSM8K-300 | AMC23 G / maj@4 / p@4 |
|---|---:|---:|---:|---:|---:|---:|
| Base 1.7B (0-shot) | 54,8 % (50,4–59,1 %) | 55,65 % | 64,2 % | 75,2 % | 79,33 % | 25,0 % / 37,5 % / 52,5 % |
| Base 1.7B (4-shot) | 39,0 % (34,8–43,3 %) | 34,30 % | 40,2 % | 58,6 % | 70,00 % | 12,5 % / 17,5 % / 27,5 % |
| Destilado 1.7B (este checkpoint) | 65,8 % (61,5–69,8 %) | 66,15 % | 74,0 % | 81,6 % | 83,33 % | 45,0 % / 52,5 % / 62,5 % |
| Profesor 8B-AWQ (4-bit) | 79,8 % (76,1–83,1 %) | 79,75 % | 83,6 % | 88,2 % | 92,00 % | 65,0 % / 70,0 % / 77,5 % |

No se han publicado otros benchmarks (MMLU, HumanEval u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16/bf16, aproximadamente 3,5 GB solo para pesos, más overhead de activaciones y KV cache; en cuantización de 8 bits, alrededor de 1,8 GB; en 4 bits, alrededor de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 6–8 GB de VRAM para fp16 (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090); A100 o H100 no son necesarias para este tamaño, aunque permiten mayor throughput en batching.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y GPUs con 8 GB o más en cuantización.
- Opciones de despliegue: `transformers` (formato nativo safetensors), `text-generation-inference` (etiqueta endpoints_compatible), vLLM y llama.cpp/Ollama previa conversión a GGUF (no se publica GGUF en el repo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MATH-500 greedy | GSM8K | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Este modelo (destilado 1.7B) | 1,72B | no disponible | 65,8 % | 83,33 % (GSM8K-300) | Apache 2.0 | Hugging Face |
| Qwen3-1.7B-Base (0-shot) | 1,72B | no disponible | 54,8 % | 79,33 % (GSM8K-300) | Apache 2.0 | Hugging Face |
| Qwen3-8B-AWQ (profesor, 4-bit) | 8B | no disponible | 79,8 % | 92,00 % (GSM8K-300) | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos reportados en la model card; no se dispone de datos de otros modelos matemáticos pequeños en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el ajuste se centra en matemáticas y razonamiento; puede degradar el rendimiento en tareas generales respecto al base Qwen3-1.7B.
- Idioma: solo se declara inglés; el rendimiento en castellano u otros idiomas no está evaluado y probablemente sea limitado.
- Riesgo de alucinación: como todo modelo generativo, puede producir razonamientos plausibles con resultados incorrectos; la verificación simbólica del dataset de entrenamiento no garantiza corrección en inferencia.
- Sesgos: no se documentan análisis de sesgos; al derivar de Qwen3, hereda los sesgos del corpus original, no evaluados en esta ficha.
- Contexto: la longitud de contexto no se especifica en la información disponible; no debe asumirse la del base sin verificación.
- Licencia: Apache 2.0 permite uso comercial, pero al ser un checkpoint experimental con cero descargas y sin validación externa, se recomienda evaluarlo en el dominio objetivo antes de producción.
- Madurez: publicado en diciembre de 2026, sin tracción comunitaria ni revisiones independientes; tratar como artefacto de investigación.
- Reproducibilidad: la model card no detalla hiperparámetros completos ni el número de tokens de entrenamiento, lo que dificulta replicar el resultado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/B1h14/qwen3-1.7b-math-dasd-final-submission
- Dataset de destilación: https://huggingface.co/datasets/B1h14/qwen3-math-distillation-training-data
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-8B-AWQ
