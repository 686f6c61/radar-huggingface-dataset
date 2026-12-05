# elrashid/Llama-3.2-3B-Instruct-HQQ-2bit

## Resumen

Llama-3.2-3B-Instruct-HQQ-2bit es una versión cuantizada a 2 bits del modelo alpindale/Llama-3.2-3B-Instruct, publicado por el usuario elrashid. Se ha generado con la herramienta HQQ (Half-Quadratic Quantization) en su versión 0.2.8.post1, empleando un tamano de grupo de 64 y aritmética en bfloat16. El resultado es un conjunto de pesos guardados que ocupa aproximadamente 1,7 GB en el repositorio, frente a los cerca de 6 GB que ocuparía el modelo original en bfloat16.

El modelo subyacente es un transformer decoder-only de la familia Llama 3.2, con 3.000 millones de parámetros, ajustado para instrucciones. La cuantización a 2 bits busca reducir de forma agresiva los requisitos de memoria y facilitar el despliegue en hardware modesto, a costa de una posible pérdida de calidad que el autor no documenta con métricas.

La relevancia de esta ficha es limitada: se trata de un artefacto de cuantización sin benchmarks publicados, sin descargas ni valoraciones, y con una model card mínima que no detalla el proceso de evaluación. Es útil para quien necesite ejecutar Llama 3.2 3B Instruct con muy poca VRAM, pero no debe considerarse una referencia de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.000 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128.000 tokens) |
| Tipos de cuantizacion | 2 bits con HQQ, tamano de grupo 64, aritmética bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | no disponible (repo de 1,7 GB; probablemente safetensors, no confirmado) |

## Arquitectura y entrenamiento

El modelo base alpindale/Llama-3.2-3B-Instruct es un transformer decoder-only de 3.000 millones de parámetros, derivado de Llama 3.2 3B Instruct de Meta y ajustado para instrucciones. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si se aplicaron técnicas de RLHF o DPO en esta variante concreta.

La innovación de esta versión es exclusivamente la cuantización HQQ a 2 bits con grupo de 64. Según la model card, el método cuantiza el modelo fuente en memoria en cada carga y los archivos publicados son una copia guardada de esos pesos cuantizados; los mismos pesos pueden regenerarse desde el modelo fuente con la misma herramienta y ajustes. La aritmética se realiza en bfloat16. No se documentan técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base Llama 3.2 3B Instruct.
- Seguimiento de instrucciones en formato conversacional (modelo Instruct).
- Generación de código y resolución de tareas matemáticas básicas, según las capacidades del modelo base.
- Soporte multilingüe limitado al del modelo base (no documentado en esta ficha).
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explícito en la información proporcionada.
- No se documentan capacidades de visión ni audio.
- Las capacidades reales pueden degradarse respecto al modelo base debido a la cuantización a 2 bits, extremo que el autor no cuantifica.

## Casos de uso

- Prototipado en equipos con poca VRAM: permite cargar un modelo de 3B en GPUs de gama baja o incluso en CPU, gracias a los aproximadamente 1,7 GB de pesos cuantizados, para pruebas rápidas de pipelines de generación de texto.
- Asistentes conversacionales locales sin conexión: el reducido tamaño facilita ejecutar un chatbot de instrucciones en portátiles o dispositivos edge, aceptando una calidad inferior a la del modelo original.
- Generación de texto en entornos con restricciones de memoria: útil en contenedores o instancias cloud pequeñas donde no cabe el modelo en bfloat16.
- Evaluación de técnicas de cuantización: sirve como referencia para comparar HQQ a 2 bits frente a otras cuantizaciones (GGUF Q4, AWQ, GPTQ) sobre el mismo modelo base.
- Filtrado y clasificación de texto en lote: tareas de etiquetado o resumen simple donde la latencia y el coste de memoria priman sobre la precisión máxima.
- Educación y experimentación: permite a investigadores reproducir el proceso de cuantización HQQ con los ajustes documentados (grupo 64, bfloat16) y comparar los pesos regenerados con los publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 2 GB para los pesos a 2 bits, más overhead de activaciones y caché KV; el total práctico puede situarse entre 2 y 4 GB según longitud de contexto y batch.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; tarjetas como RTX 3050, RTX 4060, T4 o superiores son suficientes. Para mayor throughput, A100 o H100 no aportan ventaja proporcional a este tamaño.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs consumer modernas con 4 GB o más; también es viable en CPU con suficiente RAM.
- Opciones de despliegue: al ser pesos HQQ, requiere soporte de la librería hqq (versión 0.2.8.post1 según la model card) junto con transformers; no se garantiza compatibilidad directa con llama.cpp, Ollama o vLLM, que no se documentan para este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-HQQ-2bit (este) | 3B | no disponible | 2 bits HQQ | llama3.2 | Hugging Face, 0 descargas |
| alpindale/Llama-3.2-3B-Instruct (base) | 3B | 128.000 tokens | bfloat16 | llama3.2 | Hugging Face |
| Llama 3.2 3B Instruct (original Meta) | 3B | 128.000 tokens | bfloat16 | llama3.2 | Hugging Face, ampliamente usado |

La comparativa de rendimiento no está disponible: no hay benchmarks publicados para esta variante cuantizada que permitan contrastar la pérdida de calidad frente al modelo base.

## Limitaciones y advertencias

- La cuantización a 2 bits es agresiva y puede degradar de forma notable la coherencia, el razonamiento y la fidelidad de las respuestas frente al modelo en bfloat16; el autor no publica métricas de degradación.
- Riesgo de alucinación inherente al modelo base, potencialmente amplificado por la cuantización.
- No se documentan sesgos conocidos específicos de esta variante; hereda los del modelo Llama 3.2 3B Instruct.
- Idiomas soportados no documentados; el comportamiento multilingüe puede verse afectado por la cuantización.
- Licencia llama3.2: el uso comercial está sujeto a los términos de la licencia de Llama 3.2 de Meta, que incluyen restricciones y obligaciones de atribución; conviene revisarla antes de un despliegue en producción.
- El repositorio no tiene descargas ni valoraciones, y la model card es mínima; no hay evidencia de validación por parte de la comunidad.
- El formato de pesos no está confirmado y la compatibilidad con runtimes habituales (llama.cpp, Ollama, vLLM) no está garantizada; requiere la librería hqq.
- No apto como referencia de calidad sin una evaluación propia previa a producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elrashid/Llama-3.2-3B-Instruct-HQQ-2bit
- Modelo base: https://huggingface.co/alpindale/Llama-3.2-3B-Instruct
- Modelo original de Meta: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Librería HQQ: https://github.com/mobiusml/hqq
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
