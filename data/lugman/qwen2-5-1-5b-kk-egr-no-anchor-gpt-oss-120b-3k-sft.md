# lugman/Qwen2.5-1.5B-KK-EGR-No-Anchor-GPT-OSS-120B-3K-SFT

## Resumen

Qwen2.5-1.5B-KK-EGR-No-Anchor-GPT-OSS-120B-3K-SFT es un ajuste fino supervisado (SFT) del modelo Qwen2.5-1.5B-Instruct desarrollado por el usuario lugman. El modelo está especializado en la resolución de puzles lógicos de tipo "caballeros y bribones" (Knights and Knaves, KK), un problema clásico de razonamiento deductivo en el que hay que determinar quién miente y quién dice la verdad a partir de afirmaciones cruzadas entre varios personajes.

El ajuste se ha realizado sobre 3.000 puzles de KK con entre 3 y 5 personajes, cuyas soluciones docentes fueron reescritas por el modelo gpt-oss-120b mediante una técnica denominada Exemplar-Guided Rewriting (EGR), sin la regla de anclaje que fijaba el formato del primer ejemplo del alumno. El resultado es un modelo pequeño (1.543 millones de parámetros) que mejora de forma notable su capacidad de razonamiento deductivo estructurado respecto al modelo base, a costa de degradar otras capacidades generales.

La relevancia de este modelo es fundamentalmente experimental: demuestra que un ajuste fino dirigido sobre datos sintéticos reescritos por un profesor grande puede mejorar una tarea de razonamiento concreta en un modelo de 1.5B, aunque el coste sea un deterioro medible en matemáticas, seguimiento de instrucciones y generación de código. La licencia Apache 2.0 y su reducido tamaño lo hacen fácilmente desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 1.543.714.304 (1.5B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens, pero no se confirma para este ajuste) |
| Tipos de cuantizacion | no disponible de forma explicita; al ser pesos safetensors en formato transformers, admite cuantizacion estandar (GGUF, AWQ, GPTQ) mediante herramientas externas |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de 1.5B parámetros con atención causal estándar y RoPE. Sobre esta base se aplicó un ajuste fino supervisado (SFT) con 3.000 ejemplos de puzles Knights and Knaves de 3 a 5 personajes. Las soluciones docentes de esos ejemplos fueron generadas originalmente por gpt-oss-120b y posteriormente reescritas mediante Exemplar-Guided Rewriting (EGR) en la configuración `egr-no-anchor`, que elimina la restricción de que el primer ejemplar del alumno determine la apertura y el diseño de la respuesta.

El entrenamiento se realizó con semilla 3407 y consta de tres épocas; el repositorio incluye las ramas `epoch-1` y `epoch-2` con los pesos tras la primera y la segunda época. No se especifica en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset más allá de los 3.000 puzles, ni si se aplicaron técnicas de RLHF o DPO posteriores. La innovación principal es metodológica: el uso de un profesor grande (gpt-oss-120b) para reescribir las soluciones y guiar el formato de razonamiento del modelo pequeño, sin anclar el estilo al primer ejemplo.

## Capacidades

- Razonamiento deductivo estructurado sobre puzles Knights and Knaves de 3 a 5 personajes, con una precisión declarada del 58,4 %.
- Generación de texto conversacional en inglés, heredada del modelo base Instruct.
- Razonamiento matemático básico (24,5 % en MATH), muy por debajo de modelos generalistas del mismo tamaño.
- Seguimiento de instrucciones limitado (33,0 % en IFEval).
- Generación de código básica (37,3 % de pass rate en MBPP).
- Conocimiento general y razonamiento científico moderado (57,8 % en ARC-Challenge).
- Soporte de tool calling / function calling: no disponible de forma específica en la información proporcionada (el modelo base lo soporta parcialmente, pero no se confirma para este ajuste).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma específica; el ajuste se centra en un único tipo de razonamiento de un solo turno.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación sobre razonamiento deductivo: el modelo sirve como banco de pruebas para estudiar cómo el ajuste fino con datos reescritos por un profesor grande afecta a tareas de lógica formal, comparando las ramas `epoch-1` y `epoch-2`.
- Generación de explicaciones de puzles Knights and Knaves: útil para crear material docente o soluciones paso a paso de puzles de 3 a 5 personajes, donde el modelo alcanza su mejor rendimiento.
- Evaluación de técnicas de destilación: permite medir el impacto de Exemplar-Guided Rewriting frente a otros métodos de generación de datos sintéticos en modelos pequeños.
- Prototipado rápido en entornos con recursos limitados: al ocupar unos 3 GB en fp16 (y menos de 1 GB en cuantización de 4 bits), puede desplegarse en una GPU consumer para experimentos de razonamiento lógico.
- Filtrado o clasificación de soluciones de puzles: puede usarse como generador de candidatos de respuesta que luego se validan con un verificador simbólico, aprovechando su especialización en el dominio.
- Estudio de degradación de capacidades tras SFT especializado: útil para analizar el olvido catastrófico comparando sus resultados en MATH, IFEval y MBPP con los del modelo base.
- Base para nuevos ajustes: al ser Apache 2.0 y de pequeño tamaño, sirve como punto de partida para fine-tunings posteriores en tareas de lógica o matemáticas discretas.

## Benchmarks y rendimiento

Media de tres ejecuciones de evaluación, en porcentaje.

| Benchmark | Resultado |
|---|---|
| Knights and Knaves, 3-5 personas (accuracy) | 58,4 |
| Knights and Knaves, 6-8 personas (accuracy) | 20,6 |
| MATH (accuracy) | 24,5 |
| IFEval (accuracy) | 33,0 |
| ARC-Challenge (accuracy) | 57,8 |
| MBPP (pass rate) | 37,3 |

No se han publicado en la información disponible resultados comparativos directos con el modelo base Qwen2.5-1.5B-Instruct ni con otras alternativas en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,1 GB solo para los pesos, más overhead de activaciones y caché KV (en torno a 4-5 GB en total según longitud de contexto).
- VRAM estimada en cuantización de 8 bits: aproximadamente 1,6 GB para pesos.
- VRAM estimada en cuantización de 4 bits: aproximadamente 0,8-1 GB para pesos.
- GPU recomendadas: cualquier GPU consumer moderna con 6 GB o más (RTX 3060, RTX 4060, RTX 4090) es suficiente en fp16; para 4 bits basta con 4 GB.
- Cabe en GPU consumer: sí, en todas las GPU con al menos 4-6 GB de VRAM.
- Opciones de despliegue: transformers (nativo), text-generation-inference (etiqueta `text-generation-inference` en el repo), vLLM, llama.cpp y Ollama tras conversión a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-KK-EGR-No-Anchor-GPT-OSS-120B-3K-SFT | 1,5B | no disponible | Knights and Knaves (3-5 personas) | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct (base) | 1,5B | 32.768 tokens | Uso general, instrucciones | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B (base preentrenado) | 1,5B | 32.768 tokens | Uso general | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks del modelo base en la información proporcionada para establecer una comparación cuantitativa directa. Cualitativamente, el ajuste sacrifica rendimiento general (MATH, IFEval, MBPP) a cambio de una mejora específica en puzles KK de 3 a 5 personajes.

## Limitaciones y advertencias

- El modelo está especializado en un único tipo de puzle lógico; su rendimiento cae drásticamente en puzles de 6 a 8 personajes (20,6 % de precisión frente al 58,4 % en 3-5).
- Degradación clara de capacidades generales respecto al modelo base: MATH al 24,5 %, IFEval al 33,0 % y MBPP al 37,3 %, valores bajos para un modelo de 1.5B Instruct.
- Riesgo de alucinación en razonamientos fuera del dominio de entrenamiento y en tareas de conocimiento general.
- Soporte únicamente en inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- El dataset de entrenamiento es sintético y generado por un profesor (gpt-oss-120b), lo que puede introducir sesgos o errores sistemáticos en las soluciones reescritas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no está pensado para producción generalista; su uso comercial en tareas ajenas al dominio sería arriesgado.
- No se documentan medidas de seguridad, alineación ni filtros de contenido específicos para este ajuste.
- El repositorio ocupa 9,3 GB por incluir múltiples ramas de épocas; conviene descargar solo la rama principal para despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-KK-EGR-No-Anchor-GPT-OSS-120B-3K-SFT
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/KK-Qwen2.5-1.5B-GPT-OSS-120B-Rewrites
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
