# Aikimi/Huihui-Qwen4-35B-A3B-Abliterated-JP-GGUF

## Resumen

Huihui-Qwen4-35B-A3B-Abliterated-JP-GGUF es una adaptación al japonés del modelo Qwen4-35B-A3B en su variante "abliterated" de huihui-ai, distribuida en formato GGUF por el usuario Aikimi. El modelo parte de una arquitectura Mixture of Experts (MoE) de 35B parámetros totales con aproximadamente 3B activos por token, y añade un ajuste fino orientado a mejorar la calidad del japonés conversacional y de lectura comprensiva, además de reducir la aparición de caracteres simplificados chinos en textos japoneses.

La relevancia de esta ficha radica en que documenta un caso de ajuste fino ligero sobre un modelo abliterated (con los mecanismos de rechazo atenuados), empaquetado en seis cuantizaciones GGUF distintas y validado con métricas de perplejidad sobre conjuntos japoneses (JaQuAD y JSQuAD). El autor reporta reducciones de perplejidad de entre el 8,96% y el 17,43% respecto al modelo base Huihui, con intervalos de confianza del 95% que excluyen el cero en las cuantizaciones de mayor precisión (UD-IQ4_XS, UD-Q3_K_XL y UD-IQ4_NL).

El modelo se distribuye bajo licencia Apache 2.0, soporta japonés e inglés, y está pensado para su uso con llama.cpp. El repositorio ocupa 115 GB e incluye pesos divididos en dos partes por cuantización, donde la segunda parte contiene una tabla Engram común de 10,73 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), basada en Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (según metadatos del Hub) |
| Parametros activos | Aproximadamente 3B (denominación A3B) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de arranque usa -c 4096) |
| Tipos de cuantizacion | UD-IQ4_XS, UD-Q3_K_XL, UD-IQ2_M, UD-IQ2_S, UD-IQ2_XS, UD-IQ4_NL |
| Idiomas soportados | Japonés (ja), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), dividido en dos partes por cuantización |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B, con 35B parámetros totales y aproximadamente 3B activos por token. La variante Huihui de origen modifica las capas 3 a 31 para reducir la tasa de rechazo de respuestas (abliteration). Sobre esa base, Aikimi aplica un ajuste fino selectivo: modifica los pesos del experto compartido de la capa 39 y su mezcla de salida, la mezcla final de rutas en la salida y una parte de los pesos de salida correspondientes al vocabulario. En las cuantizaciones UD-Q3_K_XL, UD-IQ2_M y UD-IQ2_XS se inicializa la capa de salida con un 35% de los pesos de la versión japonesa previa del mismo autor.

El entrenamiento se realizó en Google Colab y los pesos ajustados se reescribieron en los seis formatos GGUF. Los datos de entrenamiento incluyen Aya Dataset (instrucciones y respuestas en japonés), OpenAssistant Conversations (diálogo ja/en), JaQuAD (continuación de artículos y lectura comprensiva), Databricks Dolly 15k en su versión japonesa, además de problemas de redacción y cálculo creados por el autor y ejemplos generados por el modelo original. Para reducir la aparición de caracteres simplificados chinos se añadió un término de penalización en la pérdida sobre 1.487 caracteres simplificados y 21.852 tokens que los contienen. La evaluación se realizó con llama.cpp b13145.

## Capacidades

- Generación de texto conversacional en japonés e inglés, con soporte multi-turno mediante el modo de chat de llama.cpp.
- Lectura comprensiva y extracción de respuestas a partir de un texto (evaluado con JaQuAD y JSQuAD).
- Continuación de artículos y predicción de texto en japonés.
- Redacción con restricciones (longitud, palabras obligatorias), aunque con cumplimiento parcial según las pruebas del autor.
- Reducción de la mezcla de caracteres simplificados chinos en la salida japonesa (reducción medida del 91% al 97% en la probabilidad agregada de seleccionar esos tokens).
- Capacidad de razonamiento y matemáticas heredada del modelo base, aunque el autor reporta un fallo en un problema de cálculo de presupuesto (respondió "320 yenes de exceso" frente a la respuesta correcta "quedan 50 yenes").
- No se documenta en la información disponible soporte explícito de tool calling, function calling, agentes o visión.

## Casos de uso

- Asistente conversacional en japonés: el modelo mantiene diálogos multi-turno con contexto configurable (el ejemplo usa 4096 tokens) y está ajustado específicamente para producir japonés natural, lo que lo hace adecuado para chatbots orientados a usuarios japoneses.
- Extracción de respuestas desde documentos: las pruebas con JSQuAD muestran 54 aciertos exactos sobre 64 preguntas de extracción, lo que lo hace útil para tareas de question answering sobre textos japoneses.
- Generación de contenido editorial en japonés: la mejora de perplejidad en continuación de artículos (13,666 frente a 14,483 del modelo base) lo hace apto para borradores y completado de textos.
- Corrección de estilo y normalización de caracteres: la penalización sobre caracteres simplificados reduce la mezcla de formas chinas en la salida japonesa, útil en pipelines de publicación que requieren consistencia ortográfica.
- Despliegue en hardware de consumo: las cuantizaciones IQ2 (12-14 GiB para la parte 1) permiten ejecutar el modelo en GPUs de gama alta para consumidores, con la tabla Engram en CPU.
- Prototipado e investigación sobre modelos abliterated: sirve como caso de estudio de ajuste fino ligero sobre modelos con rechazo atenuado, con métricas reproducibles de perplejidad y evaluación documentada.
- Traducción y adaptación de contenido entre inglés y japonés: el soporte bilingüe ja/en permite tareas de adaptación, aunque no se documentan métricas específicas de traducción.

## Benchmarks y rendimiento

| Evaluación | Formato | Modelo base Huihui | Versión japonesa previa | Este modelo |
|---|---|---|---|---|
| PPL japonés (84 ejemplos) | UD-IQ4_XS | — | — | −17,43% vs base (−22,42 a −13,58%) |
| PPL japonés (84 ejemplos) | UD-Q3_K_XL | — | — | −14,25% vs base (−18,11 a −11,18%) |
| PPL japonés (84 ejemplos) | UD-IQ2_M | — | — | −9,87% vs base (−12,80 a −7,69%) |
| PPL japonés (84 ejemplos) | UD-IQ2_S | — | — | −8,96% vs base (−12,24 a −6,39%) |
| PPL japonés (84 ejemplos) | UD-IQ2_XS | — | — | −9,46% vs base (−12,17 a −7,40%) |
| PPL japonés (97 ejemplos) | UD-IQ4_NL | — | — | −13,45% vs base (−15,77 a −11,22%) |
| PPL japonés fijo | UD-IQ4_XS | 16,970 | 14,970 | 14,013 |
| PPL JSQuAD (128 preguntas) | — | 14,483 | 13,814 | 13,666 |
| Extracción exacta JSQuAD (64 preguntas) | — | 47/64 | 52/64 | 54/64 |
| Extracción JaQuAD | — | 11/16 | — | 10/16 |
| Redacción con restricciones (6 preguntas) | — | 4/6 | — | 4/6 |
| Problema de cálculo de presupuesto | — | — | — | Fallo (respuesta incorrecta) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: la parte 1 de cada cuantización ocupa entre 12,06 GiB (UD-IQ2_XS) y 20,10 GiB (UD-IQ4_NL); la parte 2 (tabla Engram) ocupa 10,73 GiB y puede residir en CPU.
- El ejemplo de arranque del autor usa `-ngl 99` con `-ot per_layer_token_embd=CPU`, lo que indica que la tabla Engram se descarga a CPU y el resto del modelo se envía a GPU.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, las cuantizaciones IQ2 cabrían en GPUs de consumo de 24 GB (RTX 4090, RTX 3090) si se mantiene la tabla Engram en CPU, mientras que las IQ4 requerirían GPUs de 24-32 GB o superiores (A100, H100) para mayor holgura.
- Opciones de despliegue: llama.cpp (versión b13145 evaluada), con soporte de `llama-cli` y modo conversacional `-cnv`. No se documentan otros backends (vLLM, TGI, Ollama) en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen4-35B-A3B-Abliterated-JP (este) | 35B totales / ~3B activos | No disponible | Apache 2.0 | GGUF en Hugging Face | Ajuste japonés sobre Huihui abliterated |
| Huihui-Qwen4-35B-A3B-abliterated (base) | 35B totales / ~3B activos | No disponible | Apache 2.0 | GGUF en Hugging Face | Sin ajuste japonés; mayor perplejidad en ja |
| Qwen4-35B-A3B (original) | 35B totales / ~3B activos | No disponible | Apache 2.0 | Pesos originales en Hugging Face | Sin abliteration; rechaza más solicitudes |
| Aikimi/Qwen4-35B-A3B-JP-GGUF (versión japonesa previa) | 35B totales / ~3B activos | No disponible | Apache 2.0 | GGUF en Hugging Face | Ajuste japonés anterior; este modelo mejora en IQ4 y Q3 |

## Limitaciones y advertencias

- El modelo es una variante abliterated: los mecanismos de rechazo están atenuados, lo que puede facilitar la generación de contenido que el modelo original rechazaría. El autor solo evaluó la ausencia de rechazo en seis solicitudes benignas y no evaluó respuestas a solicitudes dañinas.
- Riesgo de alucinación inherente al modelo base; el autor documenta un fallo concreto en un problema aritmético de presupuesto.
- El ajuste fino es ligero (capa 39, mezcla de salida y parte del vocabulario), por lo que las mejoras se concentran en perplejidad y estilo, no en capacidades nuevas.
- En las cuantizaciones IQ2, la mejora frente a la versión japonesa previa no es estadísticamente significativa (los intervalos de confianza del 95% incluyen el cero).
- El cumplimiento de restricciones en redacción es parcial: en las pruebas del autor, solo 4 de 6 preguntas cumplieron todas las condiciones, y una pieza de 100-150 caracteres quedó en 93.
- El soporte de idiomas se limita a japonés e inglés; no se documenta rendimiento en castellano ni en otros idiomas.
- La ventana de contexto no se especifica en la información disponible; el ejemplo de uso configura 4096 tokens.
- El autor declina responsabilidad sobre el uso y las consecuencias de los contenidos generados.
- La licencia Apache 2.0 permite uso comercial, pero el carácter abliterated puede requerir revisión adicional según el contexto de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aikimi/Huihui-Qwen4-35B-A3B-Abliterated-JP-GGUF
- Modelo base Huihui: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión japonesa previa del autor: https://huggingface.co/Aikimi/Qwen4-35B-A3B-JP-GGUF
- Licencia del modelo: https://huggingface.co/Aikimi/Huihui-Qwen4-35B-A3B-Abliterated-JP-GGUF/blob/main/LICENSE
- Datos de evaluación: https://huggingface.co/Aikimi/Huihui-Qwen4-35B-A3B-Abliterated-JP-GGUF/blob/main/evaluation.json
- llama.cpp b13145: https://github.com/ggml-org/llama.cpp/releases/tag/b13145
- Aya Dataset: https://huggingface.co/datasets/CohereForAI/aya_dataset
- OpenAssistant Conversations: https://huggingface.co/datasets/OpenAssistant/oasst1
- JaQuAD: https://huggingface.co/datasets/SkelterLabsInc/JaQuAD
- Databricks Dolly 15k japonés: https://huggingface.co/datasets/kunishou/databricks-dolly-15k-ja
- JGLUE (JCommonsenseQA, JSQuAD): https://github.com/yahoojapan/JGLUE
- JSQuAD en Hugging Face: https://huggingface.co/datasets/sbintuitions/JSQuAD
