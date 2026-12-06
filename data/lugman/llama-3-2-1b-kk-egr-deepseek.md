# lugman/Llama-3.2-1B-KK-EGR-DeepSeek

## Resumen

Llama-3.2-1B-KK-EGR-DeepSeek es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-1B-Instruct publicado por el usuario lugman en Hugging Face. El modelo está especializado en la resolución de puzles lógicos del tipo "caballeros y escuderos" (Knights and Knaves), un problema clásico de razonamiento deductivo en el que cada personaje miente siempre o dice siempre la verdad. El ajuste se realizó sobre 3.000 puzles de entre 3 y 5 personas cuyas soluciones docentes fueron reescritas por DeepSeek v4.1 Flash mediante una técnica denominada Exemplar-Guided Rewriting (EGR).

La relevancia del modelo es acotada y experimental: no busca competir en capacidades generales, sino servir como banco de pruebas para estudiar cómo el estilo de las soluciones docentes (reescritas para imitar las respuestas del propio estudiante) afecta al aprendizaje de tareas de razonamiento lógico en modelos pequeños. Con 1.235.814.400 parámetros, es un modelo compacto que puede ejecutarse en hardware de consumo.

La ventana de contexto, el número de tokens de entrenamiento y la composición completa del dataset no se detallan en la información proporcionada. El modelo se distribuye bajo licencia llama3.2 y declara únicamente el idioma inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Llama 3.2 1B Instruct: un transformer decoder-only con normalización RMSNorm, activación SwiGLU, atención con RoPE y atención de grupo (GQA) en las capas de atención. No se trata de un modelo MoE ni híbrido; es un transformer denso de aproximadamente 1.230 millones de parámetros.

El entrenamiento consistió en un ajuste fino supervisado sobre 3.000 puzles Knights and Knaves de entre 3 y 5 personas. La innovación metodológica es la reescritura guiada por ejemplos (EGR): las soluciones del profesor, generadas por DeepSeek v4.1 Flash, se reescribieron para imitar el estilo de las respuestas del propio estudiante a la misma tarea, con el objetivo de reducir la discrepancia de estilo entre datos docentes y distribución del alumno. La semilla de entrenamiento fue 3407. El repositorio incluye las ramas `epoch-1` y `epoch-2` con los pesos tras la primera y la segunda de las tres épocas. No se especifican el número total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base instruct.
- Razonamiento deductivo especializado en puzles Knights and Knaves de 3 a 5 personas.
- Resolución de problemas matemáticos de nivel MATH (rendimiento bajo, 10.7 % de precisión).
- Seguimiento de instrucciones (IFEval, 46.3 % de precisión).
- Razonamiento científico de opción múltiple (ARC-Challenge, 44.9 %).
- Generación de código básico (MBPP, 34.6 % de pass rate).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita; el modelo está orientado a puzles de un solo paso deductivo.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación en razonamiento deductivo: el modelo sirve como sujeto de estudio para analizar cómo la reescritura de soluciones docentes (EGR) afecta al aprendizaje de tareas lógicas en modelos de 1B de parámetros.
- Generación de soluciones a puzles Knights and Knaves: dado un enunciado de 3 a 5 personajes, el modelo produce una solución paso a paso; es adecuado por su ajuste específico y su alta precisión relativa en ese rango (72.7 %).
- Banco de pruebas para evaluación de estilos docentes: comparar las ramas `epoch-1` y `epoch-2` permite estudiar el efecto del número de épocas en la retención de la tarea.
- Prototipado educativo: generar ejercicios resueltos de lógica proposicional para entornos de enseñanza, con la advertencia de que la precisión cae en puzles de 6 a 8 personas (38.9 %).
- Filtrado o clasificación de soluciones lógicas: usar el modelo como generador de candidatos que luego se validan con un verificador simbólico en pipelines de evaluación.
- Experimentos de destilación: emplear las soluciones del modelo como datos sintéticos para entrenar modelos aún más pequeños en tareas de lógica.
- Evaluación comparativa de fine-tunes: servir como referencia en estudios sobre ajuste fino de Llama 3.2 1B en dominios restringidos.

## Benchmarks y rendimiento

Resultados publicados en la model card (media de tres ejecuciones de evaluación, en porcentaje):

| Benchmark | Resultado |
|---|---|
| Knights and Knaves, 3-5 personas (accuracy) | 72.7 |
| Knights and Knaves, 6-8 personas (accuracy) | 38.9 |
| MATH (accuracy) | 10.7 |
| IFEval (accuracy) | 46.3 |
| ARC-Challenge (accuracy) | 44.9 |
| MBPP (pass rate) | 34.6 |

No se proporcionan resultados de MMLU, HumanEval ni GSM8K, ni comparaciones directas con el modelo base en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2.5 GB en fp16 (1.23B parámetros × 2 bytes) y alrededor de 1.3 GB en cuantización de 8 bits; en 4 bits, en torno a 0.8 GB más overhead.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con 4 GB o más (GTX 1650, RTX 3050, etc.).
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), vLLM, llama.cpp y Ollama mediante conversión a GGUF (no se proporcionan pesos GGUF en el repo).
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-KK-EGR-DeepSeek | 1.23B | no disponible | Knights and Knaves (3-5 personas) | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-1B-Instruct | 1.23B | 128k (según model card oficial) | Propósito general, instruct | llama3.2 | Hugging Face |
| Modelos de razonamiento lógico de 1B (genéricos) | ~1B | variable | Razonamiento general | variable | variable |

No se dispone de datos de benchmarks del modelo base en la información proporcionada para establecer una comparación cuantitativa directa. La comparativa con alternativas especializadas en lógica deductiva no está disponible.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente en inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- La precisión cae drásticamente en puzles de 6 a 8 personas (38.9 % frente a 72.7 % en 3-5), lo que indica poca generalización más allá del rango de entrenamiento.
- Riesgo de alucinación en tareas fuera de dominio: los resultados en MATH (10.7 %) y MBPP (34.6 %) son bajos y no deben tomarse como indicativos de capacidad general.
- Sesgos conocidos: no se documentan en la model card; al derivar de Llama 3.2 Instruct, puede heredar sesgos del modelo base.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial y de atribución que deben revisarse antes de un despliegue en producción.
- El modelo es experimental y de nicho; no se recomienda su uso en aplicaciones de producción generales sin una evaluación adicional.
- No se especifican la longitud de contexto ni los tipos de cuantización soportados, lo que limita la planificación de despliegues.
- El repositorio tiene 297 descargas y 0 likes, lo que sugiere escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Llama-3.2-1B-KK-EGR-DeepSeek
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/KK-Llama-3.2-1B-DeepSeek-V4.1-Flash-Rewrites
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
