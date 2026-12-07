# lugman/Llama-3.2-1B-MuSiQue-Haiku-5.5-Flow-2K-SFT-Seed42

## Resumen

Llama-3.2-1B-MuSiQue-Haiku-5.5-Flow-2K-SFT-Seed42 es un ajuste fino supervisado (SFT) del modelo meta-llama/Llama-3.2-1B-Instruct, publicado por el usuario lugman en Hugging Face. El modelo está especializado en razonamiento multi-salto (multi-hop) sobre el conjunto de datos MuSiQue, con preguntas de 2 y 3 saltos y soluciones paso a paso generadas por Claude Haiku 5.5. El entrenamiento se realizó sobre 2.000 ejemplos del config `flow` del dataset lugman/MuSiQue-Haiku-5.5-Flow-2K, con semilla 42 y tres épocas, de las cuales las ramas `epoch-1` y `epoch-2` contienen los pesos intermedios.

Se trata de un modelo pequeño, con 1.235.814.400 parámetros totales (aproximadamente 1,2 mil millones), construido sobre la arquitectura transformer decoder-only de Llama 3.2. Su relevancia radica en explorar hasta qué punto un modelo de este tamaño puede adquirir habilidades de razonamiento multi-paso mediante destilación de trazas de razonamiento de un modelo mayor (Claude Haiku 5.5), un enfoque habitual en la investigación sobre reasoning distillation.

El modelo está pensado para investigación y experimentación, no para producción general. Su licencia es la Llama 3.2 Community License y su único idioma declarado es el inglés. El repositorio ocupa 7,4 GB, lo que sugiere la presencia de múltiples checkpoints (pesos base y ramas de época) en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de Llama-3.2-1B-Instruct, 128K según el modelo base, no confirmado en la ficha) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | en (inglés) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-1B-Instruct, un transformer decoder-only denso de aproximadamente 1,2 mil millones de parámetros con atención causal estándar y normalización RMSNorm. El ajuste fino es un SFT clásico sobre 2.000 preguntas de MuSiQue (2 y 3 saltos), cada una acompañada de una solución paso a paso redactada por Claude Haiku 5.5. El dataset empleado es el config `flow` de lugman/MuSiQue-Haiku-5.5-Flow-2K, que contiene las trazas "tal como fueron escritas" por el modelo profesor.

El entrenamiento se ejecutó durante tres épocas con semilla 42. El repositorio publica los pesos tras la primera y la segunda época en las ramas `epoch-1` y `epoch-2`, además de los pesos finales en la rama principal. No se documentan en la información disponible detalles sobre hiperparámetros (tasa de aprendizaje, batch size, precisión), composición exacta del dataset más allá de las 2.000 preguntas, ni si hubo etapas de RLHF o DPO posteriores al SFT. Tampoco se describe ninguna innovación arquitectónica adicional: se trata de un fine-tuning estándar sobre la arquitectura Llama 3.2.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Instruct.
- Razonamiento multi-salto (multi-hop) sobre preguntas que requieren encadenar 2 o 3 pasos de inferencia, gracias al entrenamiento específico en MuSiQue.
- Generación de soluciones paso a paso (chain-of-thought) en el estilo de las trazas de Claude Haiku 5.5.
- Razonamiento matemático básico (evaluado en MATH, con resultados limitados).
- Generación de código a nivel introductorio (evaluado en MBPP).
- Seguimiento de instrucciones (evaluado en IFEval).
- Razonamiento de sentido común y científico a nivel de primaria/secundaria (evaluado en ARC-Challenge).
- Soporte de tool calling / function calling: no disponible de forma explícita en la información proporcionada (el modelo base Llama 3.2 Instruct lo soporta, pero no se confirma que se conserve tras el ajuste).
- Capacidades de agente y multi-step reasoning: parcialmente, limitadas al razonamiento multi-salto entrenado; no se documentan capacidades agénticas generales.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Investigación en destilación de razonamiento: el modelo sirve como caso de estudio para medir cuánto razonamiento multi-salto puede absorber un modelo de 1,2B parámetros a partir de trazas de un profesor mayor, comparando las ramas `epoch-1`, `epoch-2` y final.
- Evaluación de pipelines de razonamiento multi-hop: permite reproducir experimentos sobre MuSiQue con un modelo pequeño y de bajo coste computacional, útil para validar métricas F1 y exact match antes de escalar a modelos mayores.
- Generación de cadenas de razonamiento paso a paso: adecuado para prototipar sistemas que necesitan explicar cómo se llega a una respuesta encadenando evidencia de varios pasos.
- Baseline para comparativas de fine-tuning: al estar entrenado con semilla fija (42) y publicar checkpoints intermedios, es útil como referencia reproducible en estudios de ablation sobre número de épocas.
- Experimentos educativos sobre SFT: su tamaño reducido permite ejecutar el ajuste completo o la inferencia en hardware modesto, lo que lo hace apto para cursos y talleres de fine-tuning.
- Prototipado de asistentes de preguntas y respuestas sobre documentos: aunque limitado, puede emplearse para validar arquitecturas de QA multi-documento antes de migrar a modelos mayores.
- Pruebas de cuantización y despliegue: sirve para medir el impacto de distintas cuantizaciones en tareas de razonamiento, dado su reducido tamaño.

## Benchmarks y rendimiento

Resultados publicados por el autor (media de tres ejecuciones de evaluación, en porcentaje):

| Benchmark | Métrica | Puntuación |
|---|---|---|
| MuSiQue | F1 | 43,0 |
| MuSiQue | exact match | 34,6 |
| MATH | accuracy | 10,1 |
| IFEval | accuracy | 35,6 |
| ARC-Challenge | accuracy | 32,6 |
| MBPP | pass rate | 33,4 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos ni desgloses por número de saltos (2 vs 3).

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 2,5 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, unos 3-4 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,3-1,5 GB; en 4 bits: alrededor de 0,8-1 GB (estimaciones, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente. Cabe holgadamente en RTX 3060 12 GB, RTX 4060, RTX 4070, RTX 4090; también en GPUs de datacenter (A100, H100) aunque sobredimensionadas para este tamaño.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs con 4 GB o más de VRAM en FP16, y en GPUs integradas o CPU con cuantización.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; llama.cpp, Ollama y vLLM no están confirmados por el autor pero son compatibles con arquitecturas Llama 3.2 previa conversión a GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-MuSiQue-Haiku-5.5-Flow-2K-SFT-Seed42 | 1,24B | no disponible | Razonamiento multi-hop (MuSiQue) | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-1B-Instruct | 1,24B | 128K | Instrucciones generales | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K | Instrucciones generales | llama3.2 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | 32K | Instrucciones generales multilingües | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos directos entre estos modelos en la información proporcionada; los valores de la tabla de benchmarks anterior corresponden únicamente a este modelo.

## Limitaciones y advertencias

- Entrenado exclusivamente en inglés; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Especializado en un dominio muy concreto (MuSiQue, 2.000 preguntas); el riesgo de sobreajuste y de degradación en tareas generales es alto.
- Riesgo elevado de alucinación en preguntas fuera de distribución, dado el tamaño reducido del modelo y el ajuste sobre un dataset limitado.
- Los benchmarks publicados son modestos (MATH 10,1%, IFEval 35,6%, MBPP 33,4%), lo que indica capacidades generales limitadas.
- No se documentan evaluaciones de sesgo, toxicidad ni seguridad; el modelo hereda los sesgos del modelo base y de los datos de Claude Haiku 5.5.
- La licencia Llama 3.2 Community License impone restricciones de uso comercial y obligaciones de atribución; conviene revisar sus términos antes de cualquier despliegue en producción.
- El repositorio incluye múltiples checkpoints (ramas `epoch-1` y `epoch-2`), lo que puede confundir sobre cuál es el modelo final; verificar la rama antes de descargar.
- No se documentan hiperparámetros de entrenamiento ni composición detallada del dataset, lo que dificulta la reproducibilidad.
- El modelo base declara 128K de contexto, pero no se confirma que el ajuste fino preserve esa ventana; asumir un contexto efectivo menor en la práctica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Llama-3.2-1B-MuSiQue-Haiku-5.5-Flow-2K-SFT-Seed42
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/MuSiQue-Haiku-5.5-Flow-2K
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Dataset original MuSiQue: no disponible en la información proporcionada
- Paper de MuSiQue: no disponible en la información proporcionada
- Repositorio de código: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
