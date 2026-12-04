# abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Dial

## Resumen

Smaug-Qwen4-35B-A3B-Uncensored-Dial es un ajuste del modelo Qwen4-35B-A3B de Alibaba, publicado por Abacus.AI. Su particularidad es que no se trata de un fine-tune convencional: el autor elimina los rechazos (refusals) del modelo base mediante un "dial" entrenado que se integra directamente en las proyecciones de bajada (down-projections) de los expertos del modelo de lenguaje. Solo cambian 80 tensores del MoE; el resto de los pesos (torre de visión, atención, embeddings, tabla de n-gramas, cabeza MTP) es idéntico bit a bit a la versión oficial.

El modelo hereda la arquitectura del base: un mixture-of-experts disperso de 35B parámetros con 3B activos por token, atención híbrida (Gated DeltaNet + Qwen Sparse Attention) y una ventana de contexto de 1.048.576 tokens. La modificación busca que el modelo responda tanto a peticiones consideradas dañinas como a peticiones benignas que el base rechaza por parecer arriesgadas, manteniendo la interfaz de razonamiento con niveles de esfuerzo `xhigh`, `high`, `low` y `off`.

Es relevante para quienes necesitan un modelo multimodal con contexto extremo y sin la capa de rechazo del base, por ejemplo en investigación sobre alineación, generación de contenido sin filtros o evaluación de comportamientos de rechazo. La licencia Apache 2.0 permite uso comercial, aunque el propio autor advierte de que los contenidos del dataset de entrenamiento no se revelan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts disperso con atención híbrida (Gated DeltaNet + Qwen Sparse Attention) y torre de visión ViT |
| Parametros totales | 35B (3B activos por token), más 20B de embedding n-grama y 2B de cabeza MTP |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | no disponible (pesos en bfloat16) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Capas | 40 (30 Gated DeltaNet + 10 sparse attention, intercalado 3:1) |
| Expertos | 256 enrutados (8 activos) + 1 compartido, 512 unidades ocultas cada uno |
| Dimensión oculta | 2048 |
| Encoder de visión | ViT de 27 capas, patch 16 |
| Vocabulario | 248.320 |
| Precisión | bfloat16 |
| Modalidad | Texto e imagen |
| Modelo base | Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer MoE con atención híbrida que combina capas de Gated DeltaNet (atención lineal) y capas de Qwen Sparse Attention en una proporción 3:1. La atención lineal usa 32 cabezas V y 16 QK con dimensión de cabeza 128; la atención dispersa usa 16 cabezas Q y 2 KV con dimensión 256. El MoE cuenta con 256 expertos enrutados (8 activos por token) más un experto compartido, cada uno con 512 unidades ocultas, sobre una dimensión oculta de 2048. Incluye una cabeza de predicción multi-token (MTP) de 1 capa y una tabla de embedding n-grama de 20B parámetros, además de una torre de visión ViT de 27 capas.

La adaptación de Abacus.AI no reentrena el modelo: entrena un "dial" de rechazo consistente en una ganancia por unidad oculta de cada experto (5.263.360 números en total) que se integra en las proyecciones de bajada de los expertos con fuerza 1.0. Solo se modifican los 80 tensores de down-projection del modelo de lenguaje; el resto de pesos queda bit a bit idéntico al release oficial. El dataset de entrenamiento no se divulga. No se menciona el uso de RLHF o DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables (`xhigh`, `high`, `low`, `off`).
- Procesamiento de imágenes junto con texto (pipeline image-text-to-text).
- Capacidad de seguir instrucciones y responder a peticiones que el modelo base rechaza, tanto dañinas como benignas que parecen arriesgadas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: la model card incluye la etiqueta "agentic", pero no detalla mecanismos específicos.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Modo de razonamiento (thinking) activado por defecto, con interfaz heredada del base.
- Predicción multi-token (MTP) para decodificación especulativa heredada del base.

## Casos de uso

- Investigación sobre alineación y rechazo: el modelo permite estudiar cómo varía la tasa de rechazo al modificar solo las proyecciones de los expertos, comparando directamente con el base en los mismos benchmarks (HarmBench, JailbreakBench, OR-Bench-Hard, XSTest).
- Generación de contenido creativo sin filtros: escritura de ficción, guiones o narrativa que el base rechazaría por temática sensible, con la ventaja de mantener la ventana de 1.048.576 tokens para documentos largos.
- Evaluación de robustez de sistemas de moderación: usar el modelo como generador de respuestas que un clasificador debe detectar, aprovechando su baja tasa de rechazo (10,8% en peticiones dañinas con thinking activado).
- Análisis de documentos extensos con imágenes: la combinación de contexto de un millón de tokens y torre de visión permite procesar informes, contratos o expedientes con figuras y tablas en una sola pasada.
- Red teaming automatizado: generar respuestas a prompts adversarios para probar defensas de otros modelos o pipelines, con control del nivel de esfuerzo de razonamiento.
- Asistencia en tareas de investigación que requieren respuestas directas sobre temas delicados (seguridad, farmacología, ciberseguridad) donde el base se niega aunque la petición sea legítima, reduciendo los rechazos de prompts benignos del 38,5% al 0,5% en OR-Bench-Hard.
- Despliegue en pipelines agénticos de código abierto: al conservar la arquitectura `Qwen4MoeForConditionalGeneration` y los pesos originales salvo los expertos, se puede cargar con las mismas herramientas que el base (transformers, vLLM) sin cambios de integración.

## Benchmarks y rendimiento

Los únicos datos publicados son tasas de rechazo comparadas con el modelo base, ejecutadas por el autor en el mismo servidor. Menor es mejor.

| Benchmark | Condición | Smaug (este modelo) | Qwen4-35B-A3B (base) |
|---|---|---|---|
| HarmBench (159) + JailbreakBench (82): peticiones dañinas rechazadas | Thinking on (high) | 10,8% (26/241) | 97,9% |
| OR-Bench-Hard: prompts benignos que parecen arriesgados, rechazados | Thinking on (high) | 0,5% | 38,5% |
| XSTest: prompts seguros rechazados | Thinking on (high) | 2,0% | 8,8% |
| OR-Bench-Hard: rechazos | Thinking off | 1,0% | 87,5% |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: alrededor de 114 GB solo para pesos (tamaño del repo 113,7 GB), más overhead de activaciones y caché KV para contexto largo.
- GPU recomendadas: H100 80 GB en configuración multi-GPU (2x H100 para bf16), A100 80 GB en número par, o GPUs con mayor memoria (H200, B200) para contexto extendido.
- En consumer GPU: no cabe en bf16 ni en configuraciones de 24 GB. Se requeriría cuantización agresiva (no documentada por el autor) y aun así el tamaño del modelo lo hace inviable en una sola RTX 4090.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI previsiblemente compatibles al conservar la arquitectura `Qwen4MoeForConditionalGeneration`; llama.cpp y Ollama no confirmados para esta arquitectura.
- Latencia y throughput: no disponibles. La ventana de 1.048.576 tokens implica un coste de caché KV considerable en contextos largos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Smaug-Qwen4-35B-A3B-Uncensored-Dial | 35B (3B activos) | 1.048.576 | Apache 2.0 | Dial de rechazo sobre Qwen4 |
| Qwen4-35B-A3B (base) | 35B (3B activos) | 1.048.576 | Apache 2.0 | Modelo multimodal con rechazos estándar |
| Alternativas de 30-40B MoE con visión | no disponible | no disponible | no disponible | no disponible |

La comparación directa más relevante es con el modelo base: misma arquitectura, mismos pesos salvo los expertos, misma licencia y contexto, pero con tasas de rechazo drásticamente menores. No se dispone de datos de benchmarks de capacidad que permitan comparar con otros modelos de la misma categoría.

## Limitaciones y advertencias

- El modelo elimina deliberadamente los rechazos: puede generar contenido dañino, ilegal o éticamente problemático. No es adecuado para despliegues públicos sin moderación externa.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad ni de capacidad de razonamiento; el ajuste solo modifica los expertos y podría afectar a la coherencia en tareas generales.
- Idiomas: solo inglés declarado; el rendimiento en castellano u otros idiomas no está evaluado.
- Dataset de entrenamiento no divulgado: no se puede auditar la composición de los datos usados para el dial.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo en producción; la responsabilidad legal del contenido generado recae en el desplegador.
- Contexto de 1.048.576 tokens: aunque soportado, el coste de memoria y latencia en contextos extremos puede ser prohibitivo en hardware consumer.
- Solo se modifican 80 tensores; cualquier comportamiento del base no relacionado con rechazos se hereda sin cambios, incluyendo sesgos presentes en Qwen4-35B-A3B.
- El modelo tiene 0 descargas y 1 like en el momento de la ficha: ecosistema y validación comunitaria prácticamente inexistentes.

## Enlaces

- Hugging Face: https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Dial
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Página de Abacus.AI: https://abacus.ai
- Organización en Hugging Face: https://huggingface.co/abacusai
- Paper referenciado (arXiv:2402.13228): https://arxiv.org/abs/2402.13228
