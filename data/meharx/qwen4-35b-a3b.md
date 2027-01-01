# meharx/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje multimodal (texto e imagen) de tipo causal con codificador de visión, desarrollado dentro de la familia Qwen y distribuido en el repositorio de Hugging Face `meharx/Qwen4-35B-A3B` bajo licencia Apache 2.0. Emplea la arquitectura Qwen4, que combina attention lineal (Gated DeltaNet) con sparse attention y una capa MoE de 256 expertos, de los cuales se activan 8 enrutados más 1 compartido. El modelo declara 35.000 millones de parámetros con 3.000 millones activos, a los que se suman 20.000 millones de parámetros de n-gram embeddings y 2.000 millones del módulo MTP. Las metadatas del Hub informan de 56.823.261.843 parámetros totales en los pesos y un tamaño de repositorio de 113,7 GB.

Su relevancia radica en la ventana de contexto nativa de 1.048.576 tokens, posible gracias al diseño híbrido de attention y a un presupuesto de sparse attention de 512 bloques o 2048 tokens, con una huella de caché reducida. Está orientado a cargas agenticas de larga duración (desarrollo frontend, modelado 3D, automatización de flujos de trabajo) y a una mayor eficiencia de tokens, con un modo de pensamiento más conciso por nivel de esfuerzo. El pipeline declarado es `image-text-to-text`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: Gated DeltaNet (attention lineal) + Qwen Sparse Attention + MoE, con codificador de visión y MTP |
| Parámetros totales | 35B (35.000 millones) en el LM, más 20B de n-gram embedding y 2B de MTP; 56.823.261.843 según metadatos del Hub |
| Parámetros activos | 3B |
| Longitud de contexto | 1.048.576 tokens de forma nativa |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Hugging Face Transformers) |

Detalles estructurales adicionales: dimensión oculta de 2048, 40 capas, layout 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)), token embedding de 248320 (con padding), n-gram embedding de 10.000.000 entradas (bigramas y trigramas en la capa 2), MoE con 256 expertos (8 enrutados + 1 compartido) y dimensión intermedia de experto de 512, gated residual con 4 ramas y rank de cuello de botella de 256, y MTP de 1 capa entrenado con múltiples pasos.

## Arquitectura y entrenamiento

El modelo es un LM causal con codificador de visión, entrenado en dos fases: preentrenamiento y postentrenamiento. Su bloque de attention alterna Gated DeltaNet y Qwen Sparse Attention: el primero usa 32 cabezas de attention lineal para V y 16 para QK con dimensión de cabeza 128; el segundo usa 16 cabezas para Q y 2 para KV con dimensión de cabeza 256, RoPE de dimensión 64 y un indexador MQA con 4 cabezas de query y 1 cabeza de clave compartida de dimensión 128, con un presupuesto de 512 bloques o 2048 tokens. La mezcla de expertos activa 9 expertos por token (8 enrutados y 1 compartido) sobre 256 disponibles. Se añaden n-gram embeddings de bigramas y trigramas para mejorar la calidad sin incrementar el coste de cómputo ni la memoria del acelerador, y un módulo MTP de una capa para acelerar la generación.

La model card indica una actualización del módulo MTP el 7 de diciembre de 2026 para mejorar la velocidad de generación, sin cambios en los pesos principales. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas concretas de RLHF o DPO. Sí se menciona un entrenamiento orientado a flujos de trabajo profesionales e industriales y una mayor eficiencia de tokens, con niveles de esfuerzo de razonamiento mejor separados.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen y texto, pipeline `image-text-to-text`) mediante el codificador de visión.
- Razonamiento de largo horizonte y tareas agenticas sostenidas, orientadas a flujos de conocimiento profesional.
- Programación y desarrollo web o de frontend, además de modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Contexto de hasta 1.048.576 tokens de forma nativa, adecuado para documentos extensos, repositorios de código y sesiones multi-turno largas.
- Generación acelerada mediante decodificación especulativa con el módulo MTP.
- Compatibilidad con ecosistemas de inferencia de producción: Hugging Face Transformers, vLLM, SGLang y TokenSpeed.
- Uso de n-gram embeddings para capturar asociaciones de bigramas y trigramas sin coste adicional de memoria.
- Niveles de esfuerzo de razonamiento diferenciados, con pensamiento más conciso.
- Soporte de tool calling y function calling: no disponible de forma explícita en la información proporcionada (la card menciona herramientas integradas solo en el servicio Qwen Cloud).
- Idiomas específicos: no disponibles.

## Casos de uso

- Atención al cliente y asistentes conversacionales: el contexto nativo de más de un millón de tokens permite mantener historiales extensos y documentación de producto dentro de la misma ventana sin resúmenes agresivos, reduciendo la pérdida de información en conversaciones largas.
- Agentes de automatización de flujos de trabajo: el entrenamiento orientado a tareas de largo horizonte permite encadenar múltiples pasos con menor número de rondas de interacción, lo que se traduce en menor coste por tarea completada.
- Desarrollo de frontend y creatividad visual: al combinar la entrada de imagen con generación de código, resulta adecuado para tareas que parten de capturas o maquetas y producen componentes, estilos o código de interfaz.
- Modelado 3D y desarrollo de videojuegos asistidos: el modelo está entrenado para trabajar con software y herramientas profesionales, lo que permite asistir en la creación y depuración de activos y scripts dentro de esas herramientas.
- Análisis de documentos largos con imágenes: informes con tablas, gráficos y anexos se pueden procesar en una sola pasada gracias a la ventana de 1.048.576 tokens y al pipeline `image-text-to-text`.
- Procesamiento de repositorios de código completos: la longitud de contexto reduce la necesidad de trocear el repositorio, permitiendo razonar sobre dependencias y cambios entre archivos.
- Despliegue propio con alta concurrencia: al activar solo 3B de parámetros por token, el modelo ofrece un coste por inferencia menor que un denso equivalente, compatible con SGLang, vLLM y TokenSpeed.
- Evaluación de tareas profesionales: los conjuntos de benchmarks declarados (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360, ChartoGraphy) indican un enfoque en tareas de trabajo real.

## Benchmarks y rendimiento

La model card publica los resultados de benchmarks únicamente en una imagen (`score.png`), por lo que los valores numéricos no están disponibles en el texto proporcionado. Los benchmarks citados son:

| Benchmark | Resultado numérico | Fuente declarada |
|---|---|---|
| Terminal Bench 4.1 | No disponible | Artificial Analysis |
| FrontierCode-AA 2.0 | No disponible | Artificial Analysis |
| AA-Briefcase v1.1 | No disponible | Artificial Analysis |
| AutomationBench-AA | No disponible | Artificial Analysis |
| APEX-Agents v1.1 | No disponible | Leaderboard de Mercor |
| Work360 | No disponible | Benchmark propio |
| ChartoGraphy | No disponible | Evaluación propia (min_pixels 4096×32×32) |

No se han publicado resultados numéricos de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia de tamaño, el repositorio ocupa 113,7 GB en safetensors y los metadatos del Hub indican 56.823.261.843 parámetros, por lo que el despliegue en precisión completa no cabe en GPU de consumo.
- GPU recomendadas: no especificadas en la información disponible. Por el volumen de pesos, el despliegue en precisión de entrenamiento apunta a aceleradores de centro de datos (A100, H100 o superiores); no hay confirmación explícita en la card.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue confirmadas: Hugging Face Transformers, vLLM, SGLang y TokenSpeed. La card recomienda versiones recientes de los frameworks y motores de servicio dedicados para producción.
- Latencia y throughput: no disponibles. La card indica que la eficiencia y el throughput varían significativamente entre frameworks, y que la actualización del módulo MTP del 7 de diciembre de 2026 mejora la velocidad de generación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B totales, 3B activos | 1.048.576 tokens | Apache 2.0 | Arquitectura Qwen4 con Gated DeltaNet, sparse attention y n-gram embeddings |
| Qwen4-Max | No disponible | No disponible | No disponible | Modelo insignia de la serie Qwen4, ultraesparso, orientado a agentes de largo horizonte |
| Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | Generación anterior de la familia; primera adopción comunitaria de la arquitectura Qwen4 |
| Alternativas de 30-40B densos o MoE | No disponible | No disponible | No disponible | No se proporcionan datos comparativos en la información disponible |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la documentación.
- Riesgo de alucinación: no evaluado en la información proporcionada; aplica el riesgo habitual de los modelos de lenguaje, agravado por la ventana de contexto de un millón de tokens, donde la atención a información lejana puede degradarse.
- Idiomas soportados: no declarados; no se garantiza el rendimiento multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar que la atribución y el aviso de licencia se mantienen en el despliegue y en la redistribución.
- Despliegue: los pesos suman 113,7 GB en safetensors y 56,8B parámetros efectivos en los metadatos, lo que exige infraestructura de centro de datos o cuantización no documentada.
- Dependencia de frameworks: la card advierte de que la eficiencia y el throughput varían significativamente según el motor de inferencia y recomienda versiones recientes, por lo que el rendimiento observado puede diferir por versión.
- Calidad de los artefactos: el repositorio está publicado por un tercero (`meharx`) con 0 descargas y 0 likes y fecha de creación el mismo día de la consulta; no se ha verificado la integridad de los pesos frente a los publicados por el autor original.
- El módulo MTP se ha actualizado de forma independiente a los pesos principales; mezclar artefactos de versiones distintas puede afectar a la velocidad de generación.
- Las herramientas integradas oficiales mencionadas solo están disponibles en Qwen Cloud, no en el despliegue local con los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/meharx/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio Qwen Cloud: https://www.qwencloud.com
- Ficha de Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Imagen de resultados de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
- SGLang: https://www.sglang.io/
- Cookbook de Qwen4-35B-A3B en SGLang: https://docs.sglang.io/cookb
- Leaderboard de APEX-Agents: https://www.mercor.com/apex/apex-agents-leaderboard/
- Artificial Analysis: https://artificialanalysis.ai/
