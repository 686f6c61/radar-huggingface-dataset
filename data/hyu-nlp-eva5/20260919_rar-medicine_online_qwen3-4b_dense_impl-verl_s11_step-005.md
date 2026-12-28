# hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-005

## Resumen

Este repositorio contiene un checkpoint experimental de Qwen3-4B-Instruct-2507 afinado mediante RL (veRL) en el marco de un run denominado `phase1-online-rubrics-medicine-full-dense-20260919-seed11`, en su paso 5 (`step-005`). Lo publica el usuario de Hugging Face `hyu-nlp-eva5`, un espacio aparentemente dedicado a experimentos de evaluación y entrenamiento, y no se trata de un modelo oficial de Alibaba ni de Qwen.

El modelo parte de la arquitectura densa de Qwen3-4B-Instruct-2507 (4.022.468.096 parámetros totales según los metadatos del Hub) y se ha especializado, según el nombre del run, en un escenario de "online rubrics" aplicado al dominio de medicina. La model card es mínima: no incluye datos de entrenamiento, benchmarks, idiomas ni instrucciones de uso más allá de indicar que la raíz del repositorio contiene un modelo en BF16 para inferencia y que existe una carpeta `original_checkpoint/` con los ficheros originales de veRL (solo parámetros).

Su relevancia es limitada y de carácter investigador: se trata de un artefacto intermedio de un proceso de RL, con 0 descargas y 0 likes en el momento de la consulta, licencia Apache 2.0 y una advertencia explícita de "research use only". Resulta útil para quien quiera reproducir o auditar la evolución de un pipeline de RL sobre Qwen3-4B en el dominio médico, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), derivado de Qwen/Qwen3-4B-Instruct-2507 |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en BF16) |
| Idiomas soportados | No disponibles en la informacion proporcionada |
| Licencia | Apache 2.0 (la model card indica ademas "research use only") |
| Formato de pesos | safetensors (raiz del repo en BF16) y checkpoint original de veRL en `original_checkpoint/` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B-Instruct-2507, un transformer denso de 4.022 millones de parámetros con atención estándar y modo conversacional instruct. Sobre esa base, este checkpoint parece haber sido sometido a un proceso de aprendizaje por refuerzo con veRL (framework de RL para LLM), dado que el repositorio incluye los ficheros originales del checkpoint veRL y el nombre del run menciona "online-rubrics" y "dense".

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el algoritmo de RL empleado (por ejemplo GRPO, PPO o DPO) ni posibles innovaciones técnicas. La model card únicamente señala que el checkpoint corresponde al paso 5 (`step-005`) del run, lo que sugiere que el proceso de RL continuaba en el momento de publicar el artefacto y que este es un estado intermedio, no final.

## Capacidades

- Generación de texto conversacional en inglés y otros idiomas, heredada del modelo base Qwen3-4B-Instruct-2507 (la model card no detalla idiomas concretos).
- Razonamiento y resolución de problemas de dominio general, heredados del modelo base.
- Posible especialización en evaluación mediante rúbricas aplicadas a contenido médico ("online rubrics" + "medicine" en el nombre del run), aunque no se documenta el alcance real de esta especialización.
- Modo instruct conversacional con etiquetas think del modelo base (la model card no menciona explícitamente su uso).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agentes o razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles; el pipeline es text-generation.

## Casos de uso

- Investigación en RL para LLM aplicado a medicina: el checkpoint sirve para estudiar la evolución del entrenamiento en el paso 5 y comparar la dinámica de recompensas con checkpoints posteriores del mismo run.
- Auditoría de pipelines veRL: al incluir `original_checkpoint/` con los ficheros originales, permite reproducir la carga en el framework de entrenamiento y verificar la conversión de pesos a safetensors BF16.
- Evaluación de rúbricas médicas: si el experimento "online rubrics" valida un método de puntuación iterativa, este modelo puede emplearse como generador de respuestas candidatas en ese dominio durante la fase de evaluación.
- Base para experimentos de fine-tuning posterior: al ser un derivado Apache 2.0 de Qwen3-4B, puede servir como punto de partida en proyectos de ajuste supervisado sobre datos médicos anotados.
- Comparación controlada con el modelo base: permite medir el efecto del paso 5 de RL frente a `Qwen/Qwen3-4B-Instruct-2507` en tareas médicas, aunque sin benchmarks publicados por el autor.
- Docencia y demostración de técnicas de RL: útil en cursos o talleres para ilustrar cómo se publican checkpoints intermedios de veRL y qué artefactos acompañan a un run.
- No se recomienda su uso en atención al cliente, generación de código en producción, asistentes clínicos reales ni despliegues comerciales, dada la ausencia de evaluación, la falta de documentación y la advertencia "research use only".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 8-9 GB solo para pesos (4.022 millones de parámetros × 2 bytes), más overhead de kv cache y activaciones; con cuantización a 8 bits, alrededor de 4-5 GB; a 4 bits, alrededor de 2.5-3 GB (estimaciones teóricas, no verificadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o cualquier GPU con 24 GB o más para BF16 sin cuantizar; RTX 3090/4090 (24 GB) permiten BF16 con contexto moderado.
- GPU de consumo: cabe en RTX 4090, RTX 3090 y, con cuantización 4 bits, en GPUs de 8-12 GB como RTX 4070 o RTX 3060 Ti.
- Opciones de despliegue: transformers (biblioteca declarada en el repositorio) y text-generation-inference (tags `text-generation-inference` y `endpoints_compatible`); compatibilidad con vLLM, llama.cpp u Ollama no está garantizada por el autor, aunque Qwen3-4B suele ser convertible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-005 | 4.022 M | No disponible | Sin benchmarks publicados | Apache 2.0 (research use only segun model card) | Repo HF, 0 descargas, 0 likes |
| Qwen/Qwen3-4B-Instruct-2507 (modelo base) | 4.022 M | No disponible en la informacion proporcionada | Benchmarks oficiales publicados por Qwen (no incluidos aqui) | Apache 2.0 | Ampliamente disponible y testeado |
| Qwen3-4B (version base previa a Instruct-2507) | 4.022 M | No disponible en la informacion proporcionada | Benchmarks oficiales publicados por Qwen | Apache 2.0 | Ampliamente disponible |
| Otros derivados médicos de Qwen3-4B | No disponible | No disponible | No disponible | Variable | Variable |

El único comparable directo documentado es el modelo base `Qwen/Qwen3-4B-Instruct-2507`, del que este checkpoint hereda arquitectura, tamaño y licencia. No constan otros modelos directamente comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al ser un fine-tuning de RL sobre un modelo general, puede heredar sesgos del modelo base y del dataset de rúbricas médicas empleado.
- Riesgo de alucinación: no evaluado; en el dominio médico, cualquier salida debe considerarse potencialmente incorrecta y no apta para decisiones clínicas.
- Limitaciones de contexto e idioma: no se documenta la longitud de contexto efectiva tras el RL ni los idiomas soportados; la model card no los precisa.
- Restricción de licencia: el metadato del Hub indica Apache 2.0, pero la model card añade "research use only"; esta contradicción debe resolverse antes de cualquier uso comercial.
- Checkpoint intermedio: corresponde al paso 5 de un run de RL, no a un modelo final, por lo que su calidad puede no representar el resultado del entrenamiento completo.
- Ausencia de evaluación: no hay benchmarks, evaluación humana ni guía de prompting publicados.
- Tamaño del repositorio: 25.7 GB, considerablemente superior al peso BF16 del modelo, probablemente por acumular el checkpoint veRL original además del BF16; conviene revisar la estructura antes de descargar.
- Uso en producción: no recomendado en ningún escenario clínico, sanitario o regulatorio sin validación independiente y auditoría del pipeline.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-005
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Framework veRL (referencia): https://github.com/volcengine/verl
- No se han encontrado otros enlaces (papers, blogs, demos) en la informacion proporcionada.
