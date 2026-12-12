# davidheineman/r1-1.5b-reuse-tree-center-8-questions

## Resumen

Este repositorio contiene un adaptador LoRA (PEFT) sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, desarrollado por el usuario davidheineman en el contexto de investigación etiquetado como "science-of-rl-data" (ciencia de los datos para aprendizaje por refuerzo). No se trata de un modelo independiente, sino de un ajuste fino de bajo rango pensado como "teacher" (profesor) dentro de un experimento de reutilización de datos, entrenado con 4.096 respuestas sobre un conjunto de 8 preguntas.

El adaptador se enmarca en una línea de trabajo que estudia cómo reutilizar datos de entrenamiento en pipelines de RL, comparando estrategias de selección de ejemplos (en este caso, "Tree center"). Su relevancia es fundamentalmente metodológica y de investigación: sirve para analizar el efecto de la reutilización de datos y de la selección de preguntas en el comportamiento de modelos pequeños destilados de razonamiento.

El modelo base subyacente, DeepSeek-R1-Distill-Qwen-1.5B, es un transformer denso de aproximadamente 1.500 millones de parámetros derivado de Qwen2.5, destilado a partir de DeepSeek-R1 y con capacidad de razonamiento por cadenas de pensamiento. El adaptador hereda esa arquitectura y ese tamaño, aunque el repositorio solo publica los pesos LoRA (0,1 GB), no los pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (hereda la del base DeepSeek-R1-Distill-Qwen-1.5B); adaptador LoRA sobre capas lineales |
| Parametros totales | ~1.500 millones en el modelo base; el adaptador LoRA añade un número reducido de parámetros (no disponible el recuento exacto) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base, no confirmada) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; al ser un adaptador LoRA, la cuantización se aplica típicamente al modelo base (p. ej. 4-bit u 8-bit) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base en formato transformers |

## Arquitectura y entrenamiento

El adaptador se aplica mediante PEFT sobre el modelo denso DeepSeek-R1-Distill-Qwen-1.5B, que emplea una arquitectura transformer estándar con atención completa. El ajuste se realiza con LoRA, que congela los pesos del modelo base e introduce matrices de bajo rango entrenables en determinadas capas, lo que reduce drásticamente el coste de entrenamiento y el tamaño del artefacto publicado (0,1 GB).

Según la model card, se trata de "un LoRA teacher final para Tree center, entrenado para 4.096 respuestas con un pool de 8 preguntas". Esto indica un experimento de reutilización de datos en el que un conjunto muy reducido de preguntas (8) se reutiliza para generar 4.096 respuestas de entrenamiento, presumiblemente mediante muestreo o generación repetida. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon RLHF, DPO u otras técnicas de alineación. La etiqueta "science-of-rl-data" sugiere que el objetivo es estudiar la dinámica de los datos en el aprendizaje por refuerzo más que producir un modelo de propósito general.

## Capacidades

- Generación de texto condicionada por el modelo base DeepSeek-R1-Distill-Qwen-1.5B.
- Razonamiento por cadenas de pensamiento, heredado del base destilado de DeepSeek-R1 (etiquetas think).
- Especialización orientada al conjunto de 8 preguntas del experimento "Tree center"; su comportamiento fuera de ese dominio no está caracterizado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (depende del base, no confirmado para este adaptador).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingües: no disponible en la informacion proporcionada.
- Capacidades especiales (visión, audio): no disponibles; el base es solo texto.

## Casos de uso

- Investigación sobre reutilización de datos en RL: el adaptador sirve como "teacher" de referencia para comparar cómo distintas estrategias de selección y reutilización de preguntas afectan al aprendizaje, permitiendo reproducir el experimento "Tree center" con 8 preguntas y 4.096 respuestas.
- Estudio de destilación y ajuste eficiente: al ser un LoRA de 0,1 GB sobre un base de 1,5B, es adecuado para experimentos académicos con recursos limitados que analicen el efecto del ajuste de bajo rango.
- Análisis de sobreajuste a conjuntos pequeños: con solo 8 preguntas, el adaptador es un caso de estudio útil para medir memorización frente a generalización en modelos pequeños de razonamiento.
- Reproducción de pipelines de PEFT: el código de carga con `PeftModel` y `transformers` permite integrarlo en flujos de evaluación estandarizados sin infraestructura adicional.
- Evaluación comparativa de "teachers": puede emplearse como profesor en esquemas de destilación hacia modelos aún más pequeños, comparando su señal con la de otros adaptadores de la misma familia.
- Docencia y experimentación: sirve para ilustrar en entornos académicos cómo se construye y evalúa un adaptador LoRA sobre un modelo de razonamiento destilado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el base de 1,5B en precisión completa (fp16/bf16) requiere aproximadamente 3 GB de VRAM; en cuantización 8-bit en torno a 2 GB y en 4-bit alrededor de 1-1,5 GB (estimaciones para el base, no confirmadas para este adaptador).
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente para el base en fp16; A100/H100 no son necesarias para este tamaño.
- Cabe en GPU consumer: sí, con holgura, incluso en tarjetas de gama media.
- Opciones de despliegue: transformers + PEFT (carga del adaptador según la model card); el base puede servirse con vLLM, TGI o llama.cpp tras fusionar el adaptador, aunque la fusión no está documentada en la información disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (r1-1.5b-reuse-tree-center-8-questions) | ~1,5B (base) + LoRA | No disponible | Sin benchmarks publicados | No disponible | Hugging Face (0 descargas) |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | ~1,5B | No disponible en esta ficha | Benchmarks publicados por DeepSeek (no incluidos aquí) | No disponible en esta ficha | Hugging Face (modelo base público) |
| Qwen2.5-1.5B | ~1,5B | 32K (según documentación de Qwen, no verificada aquí) | Benchmarks públicos de Qwen (no incluidos aquí) | No disponible en esta ficha | Hugging Face |

La comparación directa con alternativas no puede completarse con rigor porque la información proporcionada no incluye resultados de benchmarks ni la licencia del adaptador. El adaptador no es comparable en rendimiento general con modelos completos, ya que está especializado en un experimento concreto de 8 preguntas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al heredar el base, puede reproducir sesgos del modelo DeepSeek-R1-Distill-Qwen-1.5B y de sus datos de destilación.
- Riesgo de alucinación: presente, como en cualquier modelo generativo; no se ha evaluado específicamente para este adaptador.
- Limitaciones de contexto o idioma: no disponibles; el adaptador está entrenado sobre un conjunto muy reducido (8 preguntas), por lo que su generalización fuera de ese dominio es dudosa y probablemente deficiente.
- Restricciones de licencia para uso comercial: la licencia no está disponible, por lo que no puede asumirse su uso comercial sin verificar los términos del autor y del modelo base.
- Caveat para producción: es un artefacto de investigación con 0 descargas y 0 likes, sin benchmarks ni documentación de evaluación; no debe desplegarse en producción sin una validación exhaustiva.
- El adaptador requiere cargar el modelo base por separado; no es un modelo autónomo y su comportamiento depende enteramente del base.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/davidheineman/r1-1.5b-reuse-tree-center-8-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
