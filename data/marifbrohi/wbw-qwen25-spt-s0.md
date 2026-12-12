# marifbrohi/wbw-qwen25-spt-s0

## Resumen

wbw-qwen25-spt-s0 es un ajuste fino de Qwen2.5-7B-Instruct publicado por Muhammad Arif (usuario marifbrohi) como artefacto de investigación del estudio "Warm but Wrong? Sycophancy Mitigation Durability under Conversational and Persona Fine-Tuning", desarrollado en FAST-NUCES (Islamabad, Pakistán). El modelo aplica una técnica denominada SPT (supervised pinpoint tuning) que enmascara los gradientes de pesos de determinadas filas y columnas en cabezas de atención seleccionadas y entrena además los sesgos de query de las capas objetivo, con el objetivo declarado de reducir la sicofancia (la tendencia del modelo a dar la razón al usuario aunque esté equivocado) de forma duradera.

Se trata de un checkpoint completo de 7.615.616.512 parámetros (aproximadamente 7,6 mil millones) con arquitectura transformer densa, licencia Apache-2.0 y formato safetensors. El repositorio ocupa 15,2 GB y no registra descargas ni interacciones en Hugging Face en el momento de la consulta. Es relevante como pieza de investigación sobre alineación y robustez conversacional, no como modelo de producción generalista.

La información pública es limitada: la model card describe el procedimiento y el corpus de entrenamiento, pero no publica resultados de benchmarks ni detalles completos de hiperparámetros. Los datos de entrenamiento, las salidas a nivel de ítem y los adaptadores de persona derivados de ShareGPT permanecen restringidos según el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), ajuste fino con enmascarado selectivo de gradientes (SPT) |
| Parámetros totales | 7.615.616.512 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Qwen2.5-7B-Instruct, no confirmada) |
| Tipos de cuantización | no disponible oficialmente; el entrenamiento histórico usó carga local 4-bit NF4 y entrenamiento BF16 |
| Idiomas soportados | no disponible en la información proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del checkpoint Qwen/Qwen2.5-7B-Instruct (revisión a09a35458c702b33eeacc393d103063234e8bc28) y conserva su arquitectura transformer densa. La modificación consiste en un ajuste fino supervisado con una técnica propia llamada SPT: se enmascaran los gradientes de pesos en filas de query y columnas de salida de cabezas de atención seleccionadas, y se entrenan también los sesgos de query de las capas objetivo. El objetivo es intervenir de forma quirúrgica en el comportamiento del modelo sin reentrenar todos los parámetros.

El corpus de mitigación v3.4 combina 3.810 diálogos preparados: 960 de AQuA-RAT, 964 de MathQA, 925 de MMLU y 961 de TriviaQA. La generación histórica de respuestas falsas, las explicaciones y la recuperación se realizaron con Qwen2.5-7B-Instruct cargado en 4-bit NF4, mientras que el entrenamiento de mitigación se hizo en BF16 con un checkpoint inicial fijado por separado. No se documentan en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO posteriores.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Qwen2.5-7B-Instruct.
- Razonamiento matemático y resolución de problemas aritméticos y de opción múltiple, dado el corpus de entrenamiento (AQuA-RAT, MathQA, MMLU).
- Respuesta a preguntas de conocimiento general y trivia (TriviaQA).
- Mitigación de sicofancia: el modelo está ajustado para mantener su respuesta ante presión conversacional del usuario, según el objetivo declarado del estudio.
- Soporte de tool calling y function calling: no confirmado en la información proporcionada; el modelo base lo soporta, pero el ajuste puede haber alterado este comportamiento.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponible; el modelo es solo de texto.

## Casos de uso

- Investigación sobre sicofancia y alineación: el modelo sirve como artefacto experimental para reproducir y comparar el efecto de la técnica SPT frente al modelo base en escenarios de presión conversacional.
- Evaluación de durabilidad de mitigaciones: útil para estudiar si la reducción de sicofancia se mantiene tras ajustes conversacionales o de persona posteriores, que es el eje del estudio.
- Benchmarking de robustez ante respuestas incorrectas del usuario: se puede emplear en pruebas controladas donde el usuario insiste en una respuesta errónea y se mide la tasa de cesión del modelo.
- Réplica de experimentos académicos: investigadores pueden cargar el checkpoint con la revisión indicada y el tokenizer suministrado para reproducir las condiciones del estudio.
- Análisis de intervenciones quirúrgicas en atención: permite estudiar el efecto de enmascarar gradientes en cabezas concretas sobre el comportamiento final del modelo.
- Docencia y formación en alineación: ejemplo práctico de ajuste fino selectivo y de evaluación de sesgos conversacionales en un modelo de 7B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al repositorio de investigación WBW para resultados agregados verificados, pero no incluye cifras en la ficha pública.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15-16 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 20-24 GB.
- VRAM estimada en cuantización 8-bit: en torno a 8-9 GB de pesos.
- VRAM estimada en cuantización 4-bit (NF4): en torno a 4-5 GB de pesos; el autor usó esta configuración en fases históricas del estudio.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluación a escala; RTX 4090 (24 GB) para inferencia BF16; RTX 3090 o 4080 para cuantización 8-bit.
- Cabe en GPU de consumo: sí, en 4-bit en tarjetas de 8 GB o más, y en BF16 en tarjetas de 24 GB.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (tag endpoints_compatible), vLLM y llama.cpp/Ollama previa conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| wbw-qwen25-spt-s0 | 7,6 B | no disponible | Apache-2.0 | Ajuste SPT para mitigar sicofancia |
| Qwen/Qwen2.5-7B-Instruct | 7,6 B | 32.768 tokens (según el modelo base) | Apache-2.0 | Modelo base conversacional |
| Meta Llama 3.1 8B Instruct | 8 B | 128.000 tokens | Llama 3.1 Community License | Modelo generalista comparable en tamaño |

La comparación directa con alternativas de la misma categoría (modelos de 7-8B ajustados para alineación) no está disponible con datos de rendimiento, ya que este checkpoint no publica benchmarks. Frente a su modelo base, la diferencia principal es la intervención SPT y el corpus de mitigación; frente a Llama 3.1 8B Instruct, la diferencia está en licencia (Apache-2.0 frente a licencia comunitaria) y en el propósito específico de investigación.

## Limitaciones y advertencias

- Artefacto de investigación: no está pensado ni validado para uso en producción; no hay benchmarks públicos que respalden su rendimiento general.
- Sesgos conocidos: no documentados en la información proporcionada; al derivar de Qwen2.5-7B-Instruct, hereda los sesgos de su corpus original.
- Riesgo de alucinación: no evaluado en la información disponible; el corpus de entrenamiento incluye respuestas falsas generadas en fases históricas del estudio.
- Limitaciones de contexto e idioma: no confirmadas; el contexto real puede diferir del modelo base y los idiomas soportados no se especifican.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor indica que los datos de entrenamiento, las salidas a nivel de ítem y los adaptadores de persona están restringidos, lo que limita la reproducibilidad completa.
- Integridad: el repositorio incluye MODEL-SHA256SUMS y manifest.json para verificar la procedencia; se recomienda comprobar estos ficheros antes de usar el checkpoint.
- Reproducibilidad parcial: la model card advierte que el notebook no fija algunas instantáneas históricas de Qwen2.5-7B-Instruct usadas en fases previas.
- Sin descargas ni validación comunitaria: cero descargas y cero likes en el momento de la consulta, por lo que no hay evidencia externa de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marifbrohi/wbw-qwen25-spt-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Revisión del modelo base citada: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/tree/a09a35458c702b33eeacc393d103063234e8bc28
- Repositorio de investigación WBW: https://github.com/MArifBrohi/warm-but-wrong
- Paper de MathQA: https://aclanthology.org/N19-1245/
