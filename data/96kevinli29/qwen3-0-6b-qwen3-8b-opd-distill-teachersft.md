# 96kevinli29/Qwen3-0.6B-Qwen3-8B-OPD-Distill-TeacherSFT

## Resumen

Qwen3-0.6B-Qwen3-8B-OPD-Distill-TeacherSFT es un modelo de lenguaje de 596 millones de parámetros derivado de Qwen3-0.6B-Base mediante un proceso de destilación on-policy a partir de Qwen3-8B en modo thinking. Lo desarrolla Hongyang Li junto con la Sea-Fill Community y se publica bajo licencia Apache 2.0. El objetivo es transferir capacidad de razonamiento matemático de cadena larga desde un profesor de 8B a un alumno de 0,6B que pueda ejecutarse en hardware modesto.

El modelo arranca de un ajuste supervisado fino sobre soluciones generadas por el propio Qwen3-8B (el checkpoint intermedio Qwen3-0.6B-Qwen3-8B-SFT) y después aplica destilación on-policy con divergencia KL reversa token a token, usando las log-probabilidades top-64 del profesor sobre problemas de DAPO-Math-17k. La innovación principal es demostrar que la destilación on-policy a pequeña escala mejora sustancialmente la fiabilidad de un solo intento (pass@1) sin elevar de forma clara el techo de capacidad (pass@120).

Es relevante porque documenta con mediciones estrictas el compromiso entre consistencia y cobertura en modelos pequeños con presupuestos de respuesta muy largos (hasta 30.720 tokens), un régimen poco explorado. El entrenamiento se realizó con el framework verl durante 142 pasos, con respuestas limitadas a 7.168 tokens durante la fase de destilación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), no disponible el detalle exacto de capas y dimensiones |
| Parámetros totales | 596.049.920 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (configuración de ejemplo en vLLM con max_model_len=32768) |
| Tipos de cuantización | no disponible en la información proporcionada (pesos en safetensors, apto para cuantización posterior vía herramientas estándar) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Qwen3 con 596 millones de parámetros, inicializado desde Qwen3-0.6B-Base. El post-entrenamiento consta de dos fases con un único profesor (Qwen3-8B en modo thinking): primero un SFT sobre soluciones del profesor, y después destilación on-policy en la que el alumno genera sus propias respuestas y cada token se entrena hacia el profesor mediante KL reversa por token, usando las log-probabilidades top-64 del profesor. La destilación se ejecutó durante 142 pasos sobre 13.597 problemas de DAPO-Math-17k, con respuestas limitadas a 7.168 tokens y semilla 1, usando el framework verl.

El formato de chat es la plantilla de Qwen: el turno del asistente contiene un bloque de razonamiento delimitado por etiquetas think seguido de la solución final con la respuesta en `\boxed{}`. El token de fin de secuencia se fija a `<|im_end|>`. El sufijo de prompt recomendado es "Please reason step by step, and put your final answer within \boxed{}." La innovación destacable es la aplicación de destilación on-policy a escala muy pequeña con presupuestos de generación largos, midiendo explícitamente pass@1 frente a pass@120 para separar fiabilidad de capacidad máxima.

## Capacidades

- Generación de texto y razonamiento matemático de cadena larga (long-CoT) en modo thinking.
- Resolución de problemas aritméticos, algebraicos y de competición (GSM8K, AMC23, AIME 2026) con respuesta final en `\boxed{}`.
- Razonamiento multi-paso con bloque de pensamiento delimitado por etiquetas think antes de la respuesta.
- Tareas de razonamiento simbólico y algorítmico evaluadas en BBH (conteo de objetos, ordenación de palabras, lenguajes de Dyck).
- Generación en inglés; no se declara soporte multilingüe.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes, visión ni audio.
- Compatible con text-generation-inference y endpoints compatibles según los tags del repositorio.

## Casos de uso

- Resolución de problemas matemáticos de competición en local: el modelo puede abordar problemas de tipo AMC o AIME con presupuestos de hasta 30.720 tokens, adecuado para entornos sin GPU de gran memoria donde un modelo de 8B no cabe.
- Tutoría matemática paso a paso: el bloque de razonamiento explícito permite mostrar al usuario la cadena de deducción completa antes de la respuesta final en `\boxed{}`, útil en herramientas educativas.
- Generación de soluciones de referencia para conjuntos de datos: con pass@1 de 55,8 en GSM8K, puede producir borradores de solución que luego se filtren o verifiquen, reduciendo coste frente a usar el profesor de 8B.
- Verificación y ampliación de datasets de razonamiento: la métrica pass@120 documentada (92,0 en GSM8K) indica que el modelo resuelve casi todos los problemas de GSM8K al menos una vez en 120 intentos, útil para minería de soluciones con filtrado por respuesta correcta.
- Experimentación en investigación sobre destilación: sirve como punto de comparación reproducible (semilla 1, hiperparámetros documentados) para estudiar el equilibrio entre pass@1 y pass@120 en modelos pequeños.
- Despliegue en entornos con recursos limitados: con 1,2 GB de repositorio en safetensors, cabe en GPUs de consumo para inferencia en precisión reducida, permitiendo prototipado rápido de pipelines de razonamiento matemático.
- Evaluación de robustez de cadenas largas: útil para estudiar el comportamiento de modelos pequeños cuando el presupuesto de tokens se agota antes de cerrar el razonamiento, un fenómeno documentado por los autores.

## Benchmarks y rendimiento

Modo thinking, temperatura 0,6, puntuación estricta (la respuesta debe terminar, cerrar el bloque think y dar la respuesta correcta). Presupuesto de 30.720 tokens para AMC23 y AIME 2026, y 8.192 para GSM8K (200 problemas) y BBH (750 problemas, 8 muestras cada uno). Celdas en pass@1 / pass@120 (%) para GSM8K y AMC23, y pass@1 / pass@8 para BBH.

| Modelo | GSM8K | AMC23 | BBH |
|---|---|---|---|
| Qwen3-0.6B-Base | 9,1 / 87,0 | 4,7 / 62,5 | 0,3 / 2,5 |
| Qwen3-0.6B-Qwen3-8B-SFT | 34,2 / 95,0 | 6,3 / 55,0 | 10,2 / 28,3 |
| Qwen3-0.6B-Qwen3-8B-OPD-Distill-TeacherSFT (este modelo) | 55,8 / 92,0 | 15,6 / 52,5 | 18,4 / 30,4 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en fp16/bf16 para los pesos; en la práctica, entre 3 y 5 GB con caché KV para contextos de 32.768 tokens, aunque la cifra exacta no está publicada.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para contextos largos; A100 o H100 no son necesarias, pero permiten mayor throughput y contextos completos con más margen.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, entre otras con 8 GB o más.
- Opciones de despliegue: vLLM (ejemplo oficial con max_model_len=32768), text-generation-inference (tag text-generation-inference), transformers; llama.cpp u Ollama no están documentados en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K pass@1 | AMC23 pass@1 | Licencia |
|---|---|---|---|---|---|
| Este modelo (OPD-Distill-TeacherSFT) | 596 M | 32.768 | 55,8 | 15,6 | Apache 2.0 |
| Qwen3-0.6B-Qwen3-8B-SFT | 596 M | 32.768 (heredado) | 34,2 | 6,3 | Apache 2.0 |
| Qwen3-0.6B-Base | 596 M | 32.768 (heredado) | 9,1 | 4,7 | Apache 2.0 |

La comparación se limita a los checkpoints de la misma familia incluidos en la model card; no se dispone de datos de benchmarks de otros modelos de 0,6B en la información proporcionada.

## Limitaciones y advertencias

- Entrenamiento exclusivamente matemático: no está ajustado para seguridad conversacional ni para uso de herramientas.
- Riesgo de alucinación en dominios fuera de las matemáticas, dado que el post-entrenamiento se centra en DAPO-Math-17k.
- En problemas difíciles, algunas respuestas agotan el presupuesto de tokens antes de cerrar el razonamiento y dar la respuesta, lo que se contabiliza como fallo en la evaluación estricta.
- El techo de capacidad (pass@120) no mejora de forma clara frente al SFT: en AMC23 baja de 55,0 a 52,5 y en GSM8K de 95,0 a 92,0, por lo que la ganancia se concentra en pass@1.
- Soporte únicamente en inglés; no se declara multilingüismo.
- Sin datos publicados sobre sesgos demográficos o sociales.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrece garantía de idoneidad para producción en dominios sensibles.
- El token de fin de secuencia está fijado a `<|im_end|>`; es necesario configurar las secuencias de parada adecuadas para evitar generaciones truncadas o desbordadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-0.6B-Qwen3-8B-OPD-Distill-TeacherSFT
- Checkpoint base SFT: https://huggingface.co/96kevinli29/Qwen3-0.6B-Qwen3-8B-SFT
- Paper: https://arxiv.org/abs/2609.37326
- Dataset DAPO-Math-17k: https://huggingface.co/datasets/BytedTsinghua-SIA/DAPO-Math-17k
- Organización Qwen: https://huggingface.co/Qwen
- Sea-Fill Community: https://huggingface.co/SeaFill2025
