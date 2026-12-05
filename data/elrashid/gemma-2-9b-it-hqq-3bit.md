# elrashid/gemma-2-9b-it-HQQ-3bit

## Resumen

`elrashid/gemma-2-9b-it-HQQ-3bit` es una versión cuantizada a 3 bits del modelo `google/gemma-2-9b-it` de Google DeepMind, generada por el usuario elrashid mediante la librería HQQ (Half-Quadratic Quantization) en su versión 0.2.8.post1. No se trata de un modelo nuevo ni de un fine-tuning, sino de una copia de los pesos del Gemma 2 de 9.000 millones de parámetros con cuantización de 3 bits y tamaño de grupo 64, guardada en disco para su reutilización. El repositorio ocupa 5,7 GB.

La relevancia de esta ficha es práctica: permite ejecutar un modelo de 9B en hardware con mucha menos VRAM que la versión original en bfloat16 (que rondaría los 18 GB), a costa de una pérdida de calidad que el autor no documenta. HQQ es una técnica de cuantización post-entrenamiento que no requiere calibración con datos y que descompone los pesos en un componente de baja precisión más un residuo, lo que la hace rápida de aplicar y razonablemente precisa.

Es importante señalar que se trata de un artefacto de cuantización de terceros, no oficial de Google, con cero descargas y cero likes en el momento de redactar esta ficha, y sin model card detallada más allá de los parámetros de la herramienta empleada. Toda la información sobre capacidades, entrenamiento y benchmarks debe atribuirse al modelo base original, no a esta cuantización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2, modelo base) |
| Parámetros totales | 9.000 millones (aproximado, modelo base) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en esta ficha (el modelo base Gemma 2 soporta 8.192 tokens) |
| Tipos de cuantización | 3 bits con HQQ, group size 64, aritmética en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Gemma (términos de uso de Google) |
| Formato de pesos | no disponible explícitamente; guardado con transformers 5.20.2 (probablemente safetensors, no confirmado) |

## Arquitectura y entrenamiento

Esta ficha describe una cuantización, no un entrenamiento. El modelo subyacente es Gemma 2 9B instruct, un transformer decoder-only de Google con atención por ventanas alternas y soft-capping en la atención, entrenado originalmente por Google con datos multilingües y ajustado por instrucciones. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF o DPO del modelo base.

La innovación técnica de este artefacto es la aplicación de HQQ (Half-Quadratic Quantization) con tamaño de grupo 64 sobre los pesos en bfloat16. Según la model card, la cuantización se realiza en memoria en cada carga del modelo y los ficheros publicados son una copia guardada de los pesos ya cuantizados; el autor indica que los mismos pesos pueden regenerarse desde el modelo fuente con la misma herramienta y configuración. No se documentan métricas de degradación por la cuantización.

## Capacidades

Las capacidades listadas corresponden al modelo base Gemma 2 9B instruct, ya que la cuantización no añade ni elimina funcionalidades, solo reduce la precisión numérica de los pesos:

- Generación de texto y razonamiento general en modo conversacional (instruct).
- Generación de código y resolución de problemas matemáticos de complejidad media.
- Soporte multilingüe heredado del modelo base (idiomas concretos no disponibles en esta ficha).
- Razonamiento multi-turno dentro de la ventana de contexto del modelo base.
- No se documenta soporte explícito de tool calling o function calling en la información disponible.
- No se documenta modo thinking, visión ni audio.
- La cuantización a 3 bits puede degradar tareas sensibles a la precisión numérica (matemáticas, código largo).

## Casos de uso

- Despliegue en GPU de consumo con VRAM limitada: con 3 bits y group size 64, el peso ronda los 5,7 GB en disco, lo que permite cargar el modelo en tarjetas de 8-12 GB, algo inviable con los ~18 GB del modelo en bfloat16.
- Prototipado e investigación de técnicas de cuantización: sirve para comparar la calidad de HQQ a 3 bits frente a otras técnicas (GPTQ, AWQ, GGUF Q4) sobre el mismo modelo base.
- Experimentación en entornos con presupuesto de memoria ajustado: útil en notebooks con GPU única para pruebas de prompts y evaluación cualitativa.
- Generación de texto asistida en local para desarrolladores que quieran un 9B instruct sin depender de la nube, aceptando la pérdida de precisión.
- Evaluación comparativa de pipelines de inferencia: permite medir latencia y throughput de un 9B cuantizado frente al original en el mismo hardware.
- Base para experimentos de destilación o evaluación de robustez frente a cuantización agresiva, dado que el autor documenta los parámetros exactos para reproducir la cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de calidad, perplejidad ni comparaciones con el modelo original en bfloat16.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB para los pesos a 3 bits, más overhead de activaciones, KV cache y el componente de cuantización HQQ; en la práctica, se recomienda reservar 8-10 GB para contexto moderado.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090, A10, L4; también cabe en GPUs de 8 GB con contexto reducido.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 8 GB o más, siempre que el framework soporte HQQ.
- Opciones de despliegue: al estar guardado con transformers 5.20.2 y requerir HQQ 0.2.8.post1, la vía natural es transformers con la integración de HQQ; no se confirma compatibilidad con vLLM, llama.cpp u Ollama, que habitualmente esperan otros formatos (GGUF, safetensors estándar).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| elrashid/gemma-2-9b-it-HQQ-3bit | ~9B | no disponible | 3 bits HQQ | Gemma | Hugging Face, 0 descargas |
| google/gemma-2-9b-it (original) | ~9B | 8.192 tokens | bfloat16 | Gemma | Hugging Face, ampliamente usado |
| Versiones GGUF de Gemma 2 9B (p. ej. Q4_K_M) | ~9B | 8.192 tokens | 4 bits (llama.cpp) | Gemma | Amplia disponibilidad, compatible con Ollama y llama.cpp |
| Mistral 7B Instruct (alternativa de tamaño similar) | ~7B | 32.000 tokens | varias | Apache 2.0 | Hugging Face |

La comparación con Mistral 7B se incluye por tamaño y categoría, no por equivalencia de rendimiento; no se dispone de datos de benchmarks para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Artefacto de terceros: no es una publicación oficial de Google; la responsabilidad sobre la calidad de la cuantización recae en el autor del repositorio.
- Sin métricas de degradación: no se documenta la pérdida de calidad respecto al modelo en bfloat16, que a 3 bits puede ser notable en matemáticas, código y tareas de razonamiento largo.
- Sin descargas ni validación comunitaria: cero descargas y cero likes implican ausencia de evidencia empírica de funcionamiento por parte de terceros.
- Dependencia de versiones concretas: requiere HQQ 0.2.8.post1, torch 2.13.0 y transformers 5.20.2 según la model card; otras versiones pueden no cargar los pesos correctamente.
- Licencia Gemma: el uso comercial está sujeto a los términos de uso de Google para Gemma, que incluyen restricciones de uso aceptable y obligaciones de atribución; conviene revisarlos antes de producción.
- Idiomas no documentados: la model card no especifica los idiomas soportados, por lo que no se puede garantizar el comportamiento multilingüe sin pruebas propias.
- Riesgo de alucinación: inherente al modelo base instruct; la cuantización agresiva puede incrementarlo en tareas factuales.
- No confirmado para producción: sin benchmarks ni pruebas de estabilidad, no se recomienda su uso en sistemas críticos sin evaluación previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/elrashid/gemma-2-9b-it-HQQ-3bit
- Modelo base: https://huggingface.co/google/gemma-2-9b-it
- Librería HQQ: https://github.com/mobiusml/hqq
- Términos de licencia Gemma: https://ai.google.dev/gemma/terms
