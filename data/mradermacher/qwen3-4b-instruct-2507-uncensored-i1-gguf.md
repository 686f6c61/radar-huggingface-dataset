# mradermacher/Qwen3-4B-Instruct-2507-Uncensored-i1-GGUF

## Resumen
`mradermacher/Qwen3-4B-Instruct-2507-Uncensored-i1-GGUF` es una colección de cuantizaciones GGUF en formato i1 (imatrix) del modelo `hletrd/Qwen3-4B-Instruct-2507-Uncensored`, una variante abliterada y sin censura de Qwen3-4B-Instruct-2507, publicado por el usuario mradermacher. El modelo base es un transformer denso de 4.022.468.096 parámetros con licencia Apache 2.0 y soporte de la librería transformers; la versión GGUF permite ejecutarlo con llama.cpp, Ollama y otros motores compatibles con GGUF.

La relevancia de esta publicación radica en que ofrece un rango muy amplio de cuantizaciones (desde IQ1_S de 1,2 GB hasta Q6_K de 3,0 GB, además del fichero imatrix de 0,1 GB), lo que permite desplegar un modelo conversacional de 4B en hardware muy limitado, incluso en CPUs o GPUs integradas, manteniendo la compatibilidad con el ecosistema GGUF. El repositorio ocupa 48,0 GB en total porque incluye todos los ficheros de cuantización, no un único modelo.

El modelo está orientado a conversación ("conversational"), con etiquetas que indican `qwen3`, `abliterated`, `uncensored`, `vllm` y `endpoints_compatible`. No se dispone de datos de benchmarks ni de evaluaciones publicadas en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3-4B-Instruct-2507; detalles de capas no disponibles) |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, IQ4_NL, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; más fichero imatrix |
| Idiomas soportados | Inglés (según la model card: `language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1); el modelo base está en formato transformers |

## Arquitectura y entrenamiento
El modelo es una cuantización GGUF del modelo base `hletrd/Qwen3-4B-Instruct-2507-Uncensored`, que a su vez deriva de Qwen3-4B-Instruct-2507. La model card indica que se trata de cuantizaciones "weighted/imatrix" generadas con un fichero imatrix propio, lo que mejora la calidad de las cuantizaciones de baja precisión respecto a las cuantizaciones estándar. El proceso de conversión es de tipo `hf` y la versión de cuantización es la 2.

La etiqueta `abliterated` indica que el modelo base ha sido modificado mediante técnicas de abliteration para eliminar los mecanismos de rechazo del modelo original, y `uncensored` confirma que se ha reducido la censura en las respuestas. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas específicas del modelo base más allá de las propias de la familia Qwen3. Los detalles de arquitectura interna (número de capas, cabezas de atención, dimensión del modelo) no están disponibles en la información proporcionada.

## Capacidades
- Generación de texto conversacional multi-turno, orientada a diálogo.
- Razonamiento y respuesta a instrucciones propias de un modelo Instruct.
- Capacidad de código y matemáticas heredada de Qwen3-4B-Instruct-2507 (no verificada con benchmarks en la información disponible).
- Comportamiento sin censura y con menor tasa de rechazos gracias a la abliteration.
- Compatibilidad con endpoints y despliegue en vLLM (etiqueta `vllm` y `endpoints_compatible`).
- Soporte de cuantizaciones GGUF para inferencia en llama.cpp, Ollama y motores compatibles.
- Capacidades multilingües: la model card solo declara inglés; no hay datos de otros idiomas.
- No se dispone de información sobre tool calling, function calling, modo agente o modos de pensamiento (etiquetas think) en la información proporcionada.

## Casos de uso
- Asistente conversacional local en equipos con poca VRAM: con cuantizaciones Q4_K_M (2,6 GB) o Q5_K_M (3,0 GB) se puede ejecutar en GPUs de 4-8 GB o incluso en CPU, manteniendo respuestas coherentes para diálogo general.
- Generación de texto creativo sin restricciones temáticas: la versión abliterated reduce los rechazos, lo que resulta útil en proyectos de escritura creativa, guiones o ficción que requieren explorar temas sensibles.
- Prototipado rápido de aplicaciones de chat: el formato GGUF permite integrar el modelo en aplicaciones de escritorio o servidores locales con llama.cpp u Ollama sin necesidad de infraestructura GPU dedicada.
- Investigación sobre alineación y seguridad: permite estudiar el comportamiento de modelos abliterated frente a sus versiones alineadas, comparando tasas de rechazo y calidad de respuestas.
- Evaluación de técnicas de cuantización: el repositorio incluye un fichero imatrix y múltiples niveles de cuantización (desde IQ1_S hasta Q6_K), lo que facilita experimentos sobre el compromiso entre tamaño, velocidad y calidad.
- Despliegue en entornos con recursos limitados (edge computing, Raspberry Pi o mini-PCs): las cuantizaciones IQ2/IQ3 (1,3-2,3 GB) permiten ejecutar el modelo en hardware muy modesto para tareas de generación de texto no crítica.
- Integración en pipelines de inferencia compatibles con endpoints (vLLM/GGUF): para servicios internos de generación de texto con requisitos de privacidad, al ejecutarse en local.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente el tamaño del fichero GGUF más overhead. IQ1_S (1,2 GB) requiere ~1,5 GB; Q4_K_M (2,6 GB) requiere ~3-4 GB; Q6_K (3,0 GB) requiere ~4-5 GB.
- GPU recomendadas: cualquier GPU con 4-8 GB de VRAM es suficiente para cuantizaciones Q4/Q5; para Q6_K se recomienda 6-8 GB. No se requieren A100/H100, aunque el modelo puede ejecutarse en ellas.
- Cabe en GPU de consumo: sí, en RTX 3060 (12 GB), RTX 4060 (8 GB), RTX 4070, GTX 1660 (6 GB) con cuantizaciones Q4_Q5, y en GPUs integradas con cuantizaciones IQ2/IQ3.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (con soporte GGUF), y cualquier motor compatible con GGUF. El modelo base también es compatible con transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507-Uncensored-i1-GGUF (este) | 4,02B | No disponible | Apache 2.0 | GGUF | Abliterated, múltiples cuantizaciones |
| Qwen3-4B-Instruct-2507 (original) | 4,02B | No disponible | Apache 2.0 | Transformers/GGUF | Versión alineada de referencia |
| hletrd/Qwen3-4B-Instruct-2507-Uncensored | 4,02B | No disponible | Apache 2.0 | Transformers | Modelo base sin cuantizar de este repo |
| mradermacher/Qwen3-4B-Instruct-2507-Uncensored-GGUF | 4,02B | No disponible | Apache 2.0 | GGUF | Cuantizaciones estáticas (no i1) |

## Limitaciones y advertencias
- La abliteration y el etiquetado "uncensored" implican que el modelo puede generar contenido sensible, ofensivo o potencialmente dañino sin los filtros del modelo original; debe usarse con supervisión en producción.
- Riesgo de alucinación inherente a modelos de 4B, especialmente en tareas de conocimiento factual y razonamiento complejo.
- La model card solo declara inglés como idioma; el rendimiento en castellano u otros idiomas no está garantizado.
- No hay datos de benchmarks que permitan comparar la calidad frente al modelo original; la abliteration puede degradar el rendimiento en tareas estándar.
- Las cuantizaciones de baja precisión (IQ1/IQ2, Q2_K) tienen calidad muy reducida según las propias notas del autor ("for the desperate", "very low quality").
- Aunque la licencia es Apache 2.0, el uso comercial del modelo abliterated puede conllevar riesgos legales o de reputación si genera contenido inapropiado; se recomienda evaluar el cumplimiento normativo antes de desplegarlo.
- El repositorio ocupa 48,0 GB; descargar el conjunto completo no es necesario, basta con seleccionar la cuantización deseada.

## Enlaces
- Hugging Face (este repositorio): https://huggingface.co/mradermacher/Qwen3-4B-Instruct-2507-Uncensored-i1-GGUF
- Página de descarga del autor: https://hf.tst.eu/model#Qwen3-4B-Instruct-2507-Uncensored-i1-GGUF
- Modelo base sin cuantizar: https://huggingface.co/hletrd/Qwen3-4B-Instruct-2507-Uncensored
- Cuantizaciones estáticas del mismo modelo: https://huggingface.co/mradermacher/Qwen3-4B-Instruct-2507-Uncensored-GGUF
- README de referencia de TheBloke para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
