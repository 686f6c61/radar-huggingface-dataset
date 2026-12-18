# DreamStarPaint/Poetry-Loop-Transformer

## Resumen

Poetry-Loop-Transformer es un modelo de lenguaje de tipo transformer con pesos compartidos (weight-shared looped transformer) desarrollado por el usuario DreamStarPaint, orientado a la generación de poesía clásica china (concretamente verso regulado 七律, de 7 caracteres por verso y 8 versos). Su propuesta arquitectónica consiste en sustituir las cuatro capas independientes de un transformer estándar por un único bloque aplicado cuatro veces con los mismos pesos, reduciendo el número de parámetros de 12,11 M a 7,68 M.

El modelo se plantea como punto de referencia experimental dentro de un proyecto comparativo de cinco modelos: sirve para medir el coste aislado del "looping" (reutilización de pesos) frente a un transformer estándar de cuatro capas y frente a variantes más sofisticadas como QCL-Loop-Transformer. La tarea es condicional: a partir de etiquetas temáticas discretas (taxonomía de 100 etiquetas) y una forma métrica fija, el modelo genera título y cuerpo que deben respetar patrón tonal, esquema de rima, paralelismo entre pareados y tema solicitado.

El repositorio ocupa 0,1 GB, no tiene descargas ni likes registrados, y la model card no declara pipeline, idiomas ni licencia en los metadatos de Hugging Face (aunque el README menciona Apache 2.0). La relevancia es principalmente de investigación: cuantifica el compromiso entre profundidad efectiva y número de parámetros en un dominio acotado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con pesos compartidos (weight-shared looped transformer): 1 bloque aplicado 4 veces |
| Parametros totales | 7,68 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 65 tokens (longitud de secuencia del corpus) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Chino clásico (corpus chinese-poetry); no se declaran otros idiomas |
| Licencia | Apache 2.0 segun el README del autor; no declarada en metadatos de Hugging Face |
| Formato de pesos | No disponible |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only con un único bloque reutilizado cuatro veces con pesos compartidos. Mantiene el mismo flujo residual, el mismo orden de subcapas y las mismas dimensiones de tensor que un transformer estándar de cuatro capas; la única diferencia es que no aprende cuatro conjuntos de matrices de proyección distintos, sino uno solo aplicado iterativamente. El vocabulario es de 8.016 tokens y las secuencias tienen longitud fija de 65 tokens con el formato `<d> etiquetas <e> <t> título <p> cuerpo <eos>`, con el tramo de etiquetas al principio de la secuencia.

El entrenamiento se realizó sobre 362.012 secuencias de entrenamiento y 200 secuencias de validación extraídas de `chinese-poetry/chinese-poetry` (413.356 registros brutos), con semilla de partición 20261129. Los resultados se reportan a 3.000 y 20.000 pasos de entrenamiento. No se menciona en la información disponible el uso de RLHF, DPO ni datos sintéticos. La innovación técnica destacable es precisamente la reutilización de pesos como mecanismo de regularización implícito: el modelo muestra una brecha de etiqueta (label gap) de +0,139 a 20.000 pasos, la más alta de los cinco modelos comparados, frente a +0,050 del transformer estándar y +0,060 de QCL.

## Capacidades

- Generación de texto en chino clásico con restricciones métricas: verso regulado 七律 (7 caracteres por verso, 8 versos).
- Condicionamiento por etiquetas temáticas discretas de una taxonomía de 100 etiquetas.
- Generación de título y cuerpo coordinados con el tema solicitado.
- Respeto de esquema de rima y paralelismo entre pareados (según la formulación de la tarea).
- Modelado de lenguaje autoregresivo con vocabulario de 8.016 tokens.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Generación asistida de poesía clásica china con forma métrica fija: dado un conjunto de etiquetas temáticas, el modelo produce título y poema 七律 que cumplen el patrón tonal y la rima, útil como herramienta de composición asistida o de estudio de formas métricas.
- Investigación sobre eficiencia de parámetros: el modelo sirve como línea base para medir el coste aislado del weight sharing frente a un transformer de cuatro capas independientes, permitiendo aislar el efecto del looping en experimentos comparativos.
- Estudio de condicionamiento tardío: con su brecha de etiqueta que pasa de +0,019 a 3.000 pasos a +0,139 a 20.000 pasos, es un caso de estudio para analizar cómo los mecanismos de condicionamiento emergen con el presupuesto de entrenamiento.
- Docencia y divulgación sobre arquitecturas transformer: al tener 7,68 M de parámetros y un único bloque repetido, es viable ejecutarlo y diseccionarlo en entornos educativos con recursos limitados.
- Generación de datos sintéticos de poesía para aumento de corpus: el modelo puede producir secuencias etiquetadas que alimenten pipelines de entrenamiento o evaluación de otros modelos de poesía china.
- Prototipado de sistemas de búsqueda o recomendación temática de poesía: las etiquetas de 100 clases permiten indexar y generar poemas por tema en aplicaciones culturales o educativas.
- Evaluación comparativa de arquitecturas: integrado en el protocolo del proyecto (NLL a 3k y 20k pasos, ranking subjetivo sobre 8 modelos), sirve para validar metodologías de comparación entre arquitecturas con presupuestos de entrenamiento variables.

## Benchmarks y rendimiento

| Modelo | Parametros | NLL @3k | NLL @20k | Ranking subjetivo @20k |
|---|---:|---:|---:|---:|
| Standard Transformer (4 capas independientes) | 12,11 M | 5,2668 | 4,4811 | 1.º de 8 |
| Loop Transformer (1 bloque × 4) | 7,68 M | 5,2862 | 4,5787 | 2.º de 8 |

El modelo logra una reducción del 37 % en parámetros con una penalización de NLL del 2,2 % a 20.000 pasos. La brecha de etiqueta (label gap) a 20.000 pasos es de +0,139, la más alta de los cinco modelos del proyecto (+0,050 para el transformer estándar y +0,060 para QCL); a 3.000 pasos es de +0,019. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (7,68 M de parámetros, aproximadamente 30 MB en fp32); en la práctica el cuello de botella es el vocabulario y el runtime, no los pesos.
- GPU recomendadas: cualquier GPU consumer moderna es sobrada; el modelo cabe en CPU y en GPUs integradas.
- Cabe en consumer GPU: sí, en cualquier GPU con al menos unos cientos de MB de VRAM, e incluso en CPU.
- Opciones de despliegue: no se especifican en la información disponible; al ser un modelo pequeño de 7,68 M de parámetros sería compatible con runtimes de PyTorch estándar, y previsiblemente con llama.cpp u ONNX si se exportan los pesos, aunque no se confirma.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | NLL @20k | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Standard Transformer (4 capas) | 12,11 M | 65 tokens | 4,4811 | No disponible | Referencia del mismo proyecto |
| Loop Transformer (este modelo) | 7,68 M | 65 tokens | 4,5787 | Apache 2.0 (README) | Hugging Face, ModelScope |
| QCL-Loop-Transformer | No disponible | 65 tokens | No disponible (label gap +0,060) | No disponible | Referencia del mismo proyecto |

Los tres modelos pertenecen al mismo proyecto comparativo y comparten tarea, corpus y protocolo de evaluación. No se dispone de datos de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: solo chino clásico y una única forma métrica (七律); no es un modelo de propósito general.
- Contexto fijo de 65 tokens, insuficiente para tareas de contexto largo.
- Vocabulario pequeño (8.016 tokens) limitado al corpus de poesía china.
- Riesgo de alucinación y de violaciones métricas: el modelo puede generar secuencias que no cumplan patrón tonal, rima o paralelismo, aunque la evaluación reportada sugiere calidad razonable.
- Condicionamiento débil en entrenamientos cortos: a 3.000 pasos la brecha de etiqueta es solo +0,019, por lo que el seguimiento de etiquetas temáticas es poco fiable con presupuestos bajos.
- Licencia: el README indica Apache 2.0, pero los metadatos de Hugging Face no la declaran; conviene verificar antes de uso comercial.
- Sin datos de cuantización, formato de pesos ni pipeline declarados, lo que dificulta la integración directa en producción.
- Repositorio sin descargas ni likes: no hay evidencia de uso comunitario ni de validación externa.
- El ranking subjetivo (2.º de 8) proviene de una evaluación interna del proyecto, no de una comparación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/DreamStarPaint/Poetry-Loop-Transformer
- ModelScope: https://www.modelscope.cn/models/DreamStarPaint/Poetry-Loop-Transformer
- Demo en ModelScope Studio: https://modelscope.cn/studios/DreamStarPaint/Poetry-Loop-Transformer-demo
- Dataset AetherPoem-Poem-Corpus: https://www.modelscope.cn/datasets/DreamStarPaint/AetherPoem-Poem-Corpus
- Corpus fuente chinese-poetry: https://github.com/chinese-poetry/chinese-poetry
