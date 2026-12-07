# lugman/Qwen2.5-1.5B-KK-SGR-Astra-Agent-GPT-OSS-3K-SFT-Run1

## Resumen

Qwen2.5-1.5B-KK-SGR-Astra-Agent-GPT-OSS-3K-SFT-Run1 es un ajuste fino (SFT) del modelo Qwen2.5-1.5B-Instruct, publicado por el usuario lugman en Hugging Face. El modelo está especializado en la resolución de puzles lógicos del tipo "caballeros y bribones" (Knights and Knaves), un problema clásico de razonamiento deductivo en el que cada personaje miente siempre o dice siempre la verdad. El entrenamiento se realizó sobre 3.000 puzles de entre 3 y 5 participantes, con soluciones generadas por gpt-oss-120b y posteriormente reescritas mediante una técnica denominada Surprisal-Guided Rewriting (SGR), guiada por un modelo denominado GPT-6.2 Astra.

La relevancia del modelo es acotada: se trata de un experimento de investigación sobre destilación y reescritura de datos sintéticos aplicada a un modelo pequeño (1.540 millones de parámetros), no de un modelo de propósito general. La SGR busca acercar las reescrituras del profesor al estilo que el propio alumno produciría, reduciendo la discrepancia distribucional entre datos de entrenamiento y capacidades del modelo base.

Arquitectura transformer decoder-only de Qwen2.5, licencia Apache 2.0 y únicamente idioma inglés. El repositorio ocupa 9,3 GB e incluye ramas con los pesos tras la primera y la segunda época de las tres totales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 (~1,54 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base admite cuantizacion estandar) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only con atención por ventanas deslizantes y RoPE, atención GQA y tokenizador BPE multilingüe. El ajuste fino se realizó mediante SFT sobre 3.000 puzles Knights and Knaves de 3 a 5 personas. Las soluciones del profesor (gpt-oss-120b) fueron reescritas con la técnica Surprisal-Guided Rewriting bajo una instrucción diseñada por GPT-6.2 Astra, con el objetivo de que las respuestas se parezcan más a lo que el alumno escribiría de forma natural. La semilla de entrenamiento fue 3407 y el dataset asociado es `lugman/KK-Qwen2.5-1.5B-GPT-OSS-120B-Rewrites`, configuración `sgr-astra-run1`.

El entrenamiento constó de tres épocas; las ramas `epoch-1` y `epoch-2` del repositorio contienen los pesos tras la primera y la segunda época respectivamente. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO adicionales. La innovación destacable es la propia SGR como método de destilación de datos sintéticos.

## Capacidades

- Generación de texto y razonamiento deductivo, con especialización en puzles Knights and Knaves de 3 a 5 personas.
- Razonamiento matemático básico (MATH, 25,5 % de acierto).
- Generación de código a nivel básico (MBPP, 38,3 % de pass rate).
- Seguimiento de instrucciones limitado (IFEval, 35,9 % de acierto).
- Razonamiento de sentido común y científico elemental (ARC-Challenge, 65,1 %).
- Conversación multi-turno (pipeline `conversational` declarado en los tags).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles de forma general; el modelo está orientado a un dominio concreto.
- Capacidades multilingües: no, solo inglés.
- Capacidades especiales (visión, audio, modo thinking): no disponibles.

## Casos de uso

- Investigación en destilación de datos sintéticos: sirve como banco de pruebas para evaluar si la Surprisal-Guided Rewriting mejora la transferencia de un profesor grande (gpt-oss-120b) a un alumno pequeño (1,5 B) en tareas de razonamiento lógico.
- Generación de problemas de lógica para docencia: el modelo puede producir y resolver puzles de caballeros y bribones de 3 a 5 personas, útiles en materiales de introducción a la lógica proposicional.
- Evaluación comparativa de ajustes finos: al publicar las ramas `epoch-1` y `epoch-2`, permite estudiar el efecto del número de épocas sobre el rendimiento en un dataset pequeño (3.000 ejemplos).
- Prototipado de asistentes de razonamiento acotado: en entornos donde el dominio está restringido a puzles lógicos, el modelo puede integrarse en un chatbot de bajo coste computacional.
- Filtrado y verificación de datasets de lógica: puede usarse como clasificador o generador auxiliar para etiquetar puzles y comprobar consistencia de soluciones en pipelines de curación de datos.
- Reproducción de experimentos académicos: con semilla fija (3407) y dataset público, permite replicar el entrenamiento y comparar metodologías de reescritura de datos.
- Despliegue en hardware modesto: por su tamaño (1,5 B), es viable en GPUs de consumo para tareas de inferencia por lotes en investigación.

## Benchmarks y rendimiento

Media de tres ejecuciones de evaluación, en porcentaje:

| Benchmark | Resultado |
|---|---|
| Knights and Knaves, 3-5 personas (accuracy) | 60,3 |
| Knights and Knaves, 6-8 personas (accuracy) | 22,6 |
| MATH (accuracy) | 25,5 |
| IFEval (accuracy) | 35,9 |
| ARC-Challenge (accuracy) | 65,1 |
| MBPP (pass rate) | 38,3 |

No se proporcionan resultados del modelo base Qwen2.5-1.5B-Instruct en la información disponible para establecer la mejora relativa.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3,1 GB solo para pesos, más overhead de activaciones y KV cache (estimación típica de 4-5 GB en total).
- En cuantización de 8 bits: en torno a 1,6 GB de pesos; en 4 bits, alrededor de 0,8-1 GB.
- GPU recomendadas: cualquier GPU con 8 GB o más (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente; también A100 o H100 para despliegues por lotes.
- Cabe holgadamente en GPU de consumo, incluso en tarjetas de gama media con 6-8 GB.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), y por compatibilidad con el formato safetensors y la arquitectura Qwen2, también vLLM, llama.cpp u Ollama tras conversión a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia |
|---|---|---|---|---|
| Qwen2.5-1.5B-KK-SGR-Astra (este) | 1,54 B | no disponible | Puzles Knights and Knaves | Apache 2.0 |
| Qwen2.5-1.5B-Instruct (base) | 1,54 B | 32.768 tokens | Propósito general, instrucciones | Apache 2.0 |
| Qwen2.5-3B-Instruct | ~3 B | 32.768 tokens | Propósito general | Apache 2.0 |
| Llama-3.2-1B-Instruct | ~1,2 B | 128.000 tokens | Propósito general | Llama 3.2 Community License |

La comparación de rendimiento directo con estas alternativas no está disponible en la información proporcionada, ya que solo se publican los resultados del modelo ajustado en sus propios benchmarks.

## Limitaciones y advertencias

- El modelo está especializado en un dominio muy estrecho (puzles Knights and Knaves de 3 a 5 personas); su rendimiento cae drásticamente en puzles de 6 a 8 personas (22,6 % de acierto).
- Solo soporta inglés; no se han validado capacidades en castellano ni en otros idiomas.
- Riesgo elevado de alucinación y de degradación en tareas generales fuera del dominio de entrenamiento, al haber sido ajustado sobre solo 3.000 ejemplos.
- Los resultados de benchmarks son modestos (MATH 25,5 %, IFEval 35,9 %, MBPP 38,3 %) y no se comparan con el modelo base, por lo que no puede afirmarse una mejora general.
- No se documentan sesgos específicos, pero al derivar de Qwen2.5 hereda los sesgos del modelo base y de los datos sintéticos generados por gpt-oss-120b.
- La licencia Apache 2.0 permite uso comercial, pero la naturaleza experimental y el bajo rendimiento fuera de dominio desaconsejan su uso en producción sin validación previa.
- El repositorio incluye varias ramas de pesos (epoch-1, epoch-2); es necesario seleccionar explícitamente la rama deseada.
- No se especifican la longitud de contexto efectiva ni los detalles de cuantización recomendados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-KK-SGR-Astra-Agent-GPT-OSS-3K-SFT-Run1
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/KK-Qwen2.5-1.5B-GPT-OSS-120B-Rewrites
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
