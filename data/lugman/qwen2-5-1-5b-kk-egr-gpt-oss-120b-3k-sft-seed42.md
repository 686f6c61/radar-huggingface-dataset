# lugman/Qwen2.5-1.5B-KK-EGR-GPT-OSS-120B-3K-SFT-Seed42

## Resumen

Qwen2.5-1.5B-KK-EGR-GPT-OSS-120B-3K-SFT-Seed42 es un ajuste fino supervisado del modelo Qwen/Qwen2.5-1.5B-Instruct, publicado por el usuario lugman en Hugging Face. El modelo está especializado en la resolución de puzles lógicos de tipo caballeros y escuderos (Knights and Knaves) con entre 3 y 5 personas, un dominio muy acotado de razonamiento deductivo donde cada personaje miente o dice la verdad de forma consistente.

El entrenamiento se realizó sobre 3.000 puzles de este tipo cuyas soluciones fueron reescritas por gpt-oss-120b mediante una técnica denominada Exemplar-Guided Rewriting (EGR): cada solución del profesor se reformula imitando el estilo de las respuestas del propio estudiante a la misma tarea. La semilla de entrenamiento es la 42 y el conjunto de datos asociado es lugman/KK-Qwen2.5-1.5B-GPT-OSS-120B-Rewrites (configuración `egr`).

Se trata de un experimento de destilación de estilo y razonamiento sobre una base de 1.540 millones de parámetros, no de un modelo de propósito general. Su interés radica en mostrar cómo un modelo pequeño puede mejorar en una tarea de razonamiento simbólico concreta mediante datos sintéticos reescritos por un modelo mayor, y sirve como referencia para estudiar transferencia de capacidades en dominios restringidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino supervisado (SFT) sobre Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-1.5B-Instruct, valor no confirmado en la model card) |
| Tipos de cuantizacion | no disponible en la model card; pesos en safetensors (compatibles con cuantizacion posterior via GPTQ/AWQ/GGUF, no documentada por el autor) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de 1.540 millones de parámetros con atención causal estándar. Sobre esa base se aplica un ajuste fino supervisado (SFT) con 3.000 ejemplos de puzles Knights and Knaves de 3 a 5 personas. No se documenta en la model card el uso de RLHF, DPO ni otras fases de alineación adicionales.

La innovación metodológica es el Exemplar-Guided Rewriting (EGR): las soluciones del profesor (gpt-oss-120b) no se usan en bruto, sino que se reescriben para que imiten el estilo de las respuestas que el propio estudiante produce ante la misma tarea. El objetivo es reducir la discrepancia de distribución entre el estilo del profesor y el del alumno, facilitando la destilación. El repositorio incluye las ramas `epoch-1` y `epoch-2` con los pesos tras la primera y segunda de las tres épocas de entrenamiento, lo que permite inspeccionar la evolución del ajuste. La semilla de entrenamiento es la 42.

## Capacidades

- Generación de texto y razonamiento deductivo en puzles Knights and Knaves de 3 a 5 personas, tarea principal del ajuste.
- Razonamiento lógico simbólico con restricciones de veracidad (cada personaje miente o dice la verdad).
- Generación de texto conversacional, heredada de la base Instruct.
- Capacidad residual de matemáticas y código, aunque degradada respecto a la base (ver benchmarks).
- Seguimiento de instrucciones básico (IFEval 29,2 %), limitado.
- Soporte de tool calling / function calling: no disponible en la model card.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma específica; el modelo está orientado a una tarea acotada.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Evaluación de técnicas de destilación: sirve como caso de estudio reproducible (semilla 42, dataset público) para medir cuánto mejora un modelo de 1,5B en una tarea de razonamiento concreto al reescribir los datos del profesor con EGR.
- Investigación en razonamiento simbólico: banco de pruebas para analizar cómo un modelo pequeño representa restricciones lógicas de veracidad y mentira en puzles de 3 a 5 personas.
- Generación de datos sintéticos para puzles lógicos: el modelo puede producir soluciones con el estilo del estudiante, útiles para aumentar datasets de entrenamiento de otros modelos pequeños.
- Comparación de épocas de entrenamiento: las ramas `epoch-1` y `epoch-2` permiten estudiar el sobreajuste y la evolución de la precisión entre épocas en un dominio acotado.
- Docencia y demostraciones: ejemplo práctico de ajuste fino SFT sobre Qwen2.5 con licencia Apache 2.0, apto para talleres sobre destilación y datos sintéticos.
- Prototipado de asistentes de lógica: base para construir un asistente especializado en puzles de caballeros y escuderos en entornos de investigación, no para producción general.

## Benchmarks y rendimiento

Media de tres ejecuciones de evaluación, en porcentaje, según la model card del autor.

| Benchmark | Resultado |
|---|---|
| Knights and Knaves, 3-5 personas (accuracy) | 60,1 |
| Knights and Knaves, 6-8 personas (accuracy) | 22,2 |
| MATH (accuracy) | 28,0 |
| IFEval (accuracy) | 29,2 |
| ARC-Challenge (accuracy) | 63,0 |
| MBPP (pass rate) | 39,0 |

No se proporcionan resultados de la base Qwen2.5-1.5B-Instruct en la misma tabla, por lo que no es posible cuantificar la mejora atribuible al ajuste con los datos disponibles.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,1 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica unos 4-6 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,6-2 GB para pesos; en 4 bits, en torno a 1 GB para pesos.
- GPU recomendadas: cualquier GPU consumer moderna con 6 GB o más (RTX 3060, RTX 4060, RTX 4070, RTX 4090) para fp16; GPU de datacenter (A100, H100) innecesarias por tamaño, útiles solo para evaluación por lotes a gran escala.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU con 6 GB o más en fp16 y con 4 GB o más en cuantización de 4 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; llama.cpp, Ollama y vLLM no están documentados por el autor pero son viables tras conversión a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-KK-EGR-GPT-OSS-120B-3K-SFT-Seed42 | 1,54B | no disponible | Knights and Knaves 3-5 personas | apache-2.0 | Hugging Face, 137 descargas |
| Qwen2.5-1.5B-Instruct (base) | 1,54B | no disponible en esta ficha | Propósito general, instrucciones | apache-2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-0.5B-Instruct | 0,49B | no disponible en esta ficha | Propósito general, instrucciones | apache-2.0 | Hugging Face |
| Qwen2.5-3B-Instruct | 3,09B | no disponible en esta ficha | Propósito general, instrucciones | apache-2.0 | Hugging Face |

La comparación con la base Qwen2.5-1.5B-Instruct es la más relevante: el ajuste sacrifica capacidades generales (MATH 28,0 %, IFEval 29,2 %, MBPP 39,0 %) a cambio de especializarse en puzles de 3 a 5 personas (60,1 %). No se dispone de cifras de la base en la misma tabla para cuantificar el intercambio.

## Limitaciones y advertencias

- Dominio muy restringido: el ajuste se limita a puzles Knights and Knaves de 3 a 5 personas; el rendimiento cae a 22,2 % en puzles de 6 a 8 personas, lo que indica escasa generalización fuera del rango entrenado.
- Riesgo de alucinación: como todo modelo generativo, puede producir cadenas de razonamiento plausibles pero incorrectas, especialmente fuera del dominio de entrenamiento.
- Capacidades generales degradadas: MATH, IFEval y MBPP muestran valores bajos, por lo que no es adecuado como modelo de propósito general ni para código en producción.
- Idioma: solo se declara inglés; no hay evidencia de soporte multilingüe.
- Sesgos: no se documentan evaluaciones de sesgo en la model card; al derivar de Qwen2.5-1.5B-Instruct, puede heredar los sesgos de la base y de los datos sintéticos de gpt-oss-120b.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene verificar las condiciones de la base y del dataset asociado antes de un despliegue productivo.
- Datos sintéticos: las soluciones del profesor provienen de gpt-oss-120b y fueron reescritas; pueden contener errores propagados del profesor o artefactos de estilo.
- Sin datos de contexto, cuantización ni tool calling en la model card: estos aspectos deben validarse empíricamente antes de integrar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-KK-EGR-GPT-OSS-120B-3K-SFT-Seed42
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/KK-Qwen2.5-1.5B-GPT-OSS-120B-Rewrites
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio del modelo base Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Paper de Qwen2.5: https://arxiv.org/abs/2412.15115
