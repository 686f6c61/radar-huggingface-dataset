# EdwinS9/Qwen3.8-35B-A3B-GGUF

## Resumen

Qwen3.8-35B-A3B es un ajuste fino (fine-tune) especializado en código del modelo Qwen3.6-35B-A3B, desarrollado por el usuario EdwinS9. El modelo se ha entrenado sobre respuestas generadas por Qwen3.8-27B, aplicando una destilación de conocimiento orientada a mejorar la capacidad de resolución de problemas de programación. Este repositorio concreto contiene los pesos en formato GGUF, convertidos desde los pesos bf16 originales mediante llama.cpp (commit cd959bae9), pensados para su despliegue en entornos de inferencia local.

La arquitectura es un transformer de tipo Mixture of Experts (MoE) con 34.660.610.688 parámetros totales, de los cuales aproximadamente 3.000 millones están activos por token (según la nomenclatura A3B). El modelo está pensado exclusivamente para texto: el proyector de visión no se incluye en esta conversión. La licencia es Apache-2.0, heredada tanto del modelo base como de Qwen3.8-27B.

La relevancia de esta ficha radica en dos factores: por un lado, el modelo reporta una tasa de acierto del 54,9 % en un conjunto de 317 problemas de prueba, frente al 22,1 % de Qwen3.6-35B-A3B, lo que supone una mejora sustancial en tareas de código; por otro, su velocidad de generación es 2,9 veces superior a la de Qwen3.8-27B en cuantización de 4 bits, lo que lo convierte en una opción atractiva para despliegues locales con requisitos de latencia ajustados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) |
| Parámetros totales | 34.660.610.688 |
| Parámetros activos | ~3.000 millones (nomenclatura A3B) |
| Longitud de contexto | 32.768 tokens (configuración recomendada en llama.cpp) |
| Tipos de cuantización | Q4_K_M (21,2 GB), Q8_0 (36,9 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (convertido desde bf16 con llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 34.660 millones de parámetros totales y aproximadamente 3.000 millones activos por token. Esta configuración permite un cómputo por token relativamente bajo en comparación con modelos densos del mismo tamaño, lo que se traduce en una mayor velocidad de generación. El modelo base es Qwen3.6-35B-A3B, y el ajuste fino se ha realizado sobre respuestas generadas por Qwen3.8-27B, es decir, mediante destilación de conocimiento desde un modelo mayor hacia uno con menor coste de inferencia por token.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card indica que los resultados, el método y las limitaciones se documentan en la model card del modelo principal (EdwinS9/Qwen3.8-35B-A3B). Los pesos GGUF se convirtieron desde bf16 con llama.cpp en el commit cd959bae9, y no se evaluaron por separado: las puntuaciones reportadas provienen de la versión AWQ.

## Capacidades

- Generación de texto y razonamiento general, con especial énfasis en tareas de programación.
- Resolución de problemas de código: la model card reporta una tasa de acierto del 54,9 % en 317 problemas de prueba, frente al 22,1 % del modelo base Qwen3.6-35B-A3B.
- Modo de razonamiento (thinking mode) activado por defecto según la configuración recomendada (thinking on).
- Soporte de conversación multi-turno (tag conversational en el repositorio).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades de código y matemáticas inferidas del ajuste fino, aunque no se detallan métricas específicas de matemáticas.
- No incluye capacidades de visión: el proyector de visión no está incluido en esta conversión GGUF.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistencia a la programación en local: el modelo puede integrarse en editores o IDE mediante llama.cpp u Ollama para autocompletar y generar código, aprovechando su especialización en código y su velocidad de generación (2,9 veces superior a Qwen3.8-27B en 4 bits).
- Revisión y corrección de código en pipelines de CI/CD: con 32.768 tokens de contexto, puede analizar fragmentos extensos de código y detectar errores o proponer correcciones antes de fusionar cambios.
- Generación de pruebas unitarias: dado un módulo de código, el modelo puede producir casos de prueba, aprovechando su entrenamiento sobre respuestas de un modelo mayor en tareas de resolución de problemas.
- Despliegue en estaciones de trabajo con GPU de consumo: la cuantización Q4_K_M (21,2 GB) permite ejecutar el modelo en GPUs con 24 GB de VRAM, como la RTX 4090, lo que facilita su uso en entornos de desarrollo sin infraestructura de servidor.
- Prototipado rápido de asistentes conversacionales técnicos: su soporte multi-turno y su modo de razonamiento permiten construir chatbots especializados en soporte técnico o documentación de APIs.
- Educación y aprendizaje de programación: el modelo puede explicar soluciones y guiar a estudiantes en la resolución de ejercicios, con la ventaja de ejecutarse localmente y sin coste por token.
- Inferencia de bajo coste en producción: al tener solo ~3.000 millones de parámetros activos por token, el coste computacional por petición es menor que el de un modelo denso de 35B, lo que lo hace adecuado para servicios con alto volumen de consultas de código.

## Benchmarks y rendimiento

| Benchmark | Qwen3.6-35B-A3B | Qwen3.8-35B-A3B | Qwen3.8-27B |
|---|---|---|---|
| Tasa de acierto en 317 problemas de prueba | 22,1 % | 54,9 % | 68,8 % |
| Velocidad de generación (4 bits, relativa) | no disponible | 2,9x respecto a Qwen3.8-27B | 1x (referencia) |

Los datos de la tabla provienen de la model card del modelo principal. La model card advierte que los archivos GGUF no se evaluaron por separado y que las puntuaciones corresponden a la versión AWQ. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M requiere aproximadamente 21,2 GB de pesos, más overhead de contexto; Q8_0 requiere aproximadamente 36,9 GB.
- GPU recomendadas: para Q4_K_M, una RTX 4090 (24 GB) o A100/H100 son suficientes; para Q8_0 se recomienda A100 40 GB, H100 o GPUs con al menos 40 GB de VRAM.
- Cabe en GPU de consumo: sí, la cuantización Q4_K_M cabe en una RTX 4090 (24 GB) y en GPUs con 24 GB o más. La Q8_0 no cabe en GPUs de consumo habituales de 24 GB.
- Opciones de despliegue: llama.cpp (llama-server), Ollama (requiere Modelfile con renderer y parser qwen3.5), LM Studio.
- Latencia y throughput: la model card indica que la velocidad de generación en 4 bits es 2,9 veces superior a la de Qwen3.8-27B, pero no se proporcionan valores absolutos de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | Tasa de acierto (317 problemas) | Licencia | Formato |
|---|---|---|---|---|---|---|
| Qwen3.8-35B-A3B (este) | 34,66B | ~3B | 32.768 | 54,9 % | Apache-2.0 | GGUF |
| Qwen3.6-35B-A3B | no disponible | ~3B | no disponible | 22,1 % | Apache-2.0 | no disponible |
| Qwen3.8-27B | 27B (denso) | 27B | no disponible | 68,8 % | Apache-2.0 | no disponible |

La comparativa se limita a los modelos mencionados en la información proporcionada. Qwen3.8-27B obtiene una tasa de acierto superior (68,8 %) pero es un modelo denso con mayor coste computacional por token y menor velocidad de generación (2,9 veces más lento en 4 bits según la model card). Qwen3.6-35B-A3B es el modelo base del ajuste fino y obtiene una tasa de acierto muy inferior (22,1 %).

## Limitaciones y advertencias

- Los archivos GGUF no se evaluaron por separado; las puntuaciones reportadas corresponden a la versión AWQ y pueden no reflejar exactamente el rendimiento de las cuantizaciones GGUF.
- El modelo es solo texto: no incluye el proyector de visión, por lo que no puede procesar imágenes.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación ni limitaciones idiomáticas específicas.
- El uso de Ollama requiere un Modelfile con renderer y parser qwen3.5; un `ollama run` directo no configura la plantilla de chat correctamente.
- La configuración recomendada exige thinking on, temperatura 1.0, top_p 0.95, top_k 20, min_p 0 y espacio para al menos 16k tokens nuevos, lo que incrementa el consumo de contexto y memoria.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base y del modelo generador (Qwen3.8-27B) en sus respectivas model cards.
- No hay información sobre el número de tokens de entrenamiento ni la composición del dataset, lo que limita la evaluación de posibles sesgos o contaminación de benchmarks.

## Enlaces

- Repositorio GGUF: https://huggingface.co/EdwinS9/Qwen3.8-35B-A3B-GGUF
- Modelo principal (bf16/AWQ): https://huggingface.co/EdwinS9/Qwen3.8-35B-A3B
- Imagen de resultados: https://huggingface.co/EdwinS9/Qwen3.8-35B-A3B/resolve/main/assets/results.png
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
