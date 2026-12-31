# MediaAtlas/Skorec-35B-A3B-Slovenian

## Resumen

Škorec-35B-A3B-Slovenian es un ajuste fino del modelo Qwen/Qwen4-35B-A3B desarrollado por MediaAtlas, orientado a funcionar como asistente general en esloveno. El modelo base es una arquitectura MoE (mixture of experts) con 35.000 millones de parámetros totales, de los que se activan 3.000 millones por token, lo que permite mantener la calidad de un modelo grande con el coste de inferencia de uno mucho más pequeño.

La principal novedad frente a la versión anterior del mismo autor (Qwen4-35B-A3B-Slovenian v1) es que el modo de razonamiento vuelve a funcionar: mediante el parámetro `reasoning_effort` (valores `off`, `low`, `high` y `xhigh`) el modelo puede activar o desactivar el razonamiento explícito antes de responder. También conserva las capacidades de tool calling, añade visión y MTP (multi-token prediction) y lleva una identidad propia ("Škorec", un ave eslovena) adquirida mediante un conjunto específico de conversaciones.

El modelo se publica bajo licencia Apache 2.0, con pesos en formato safetensors y pipeline `image-text-to-text`, por lo que puede desplegarse tanto en tareas de texto como de imagen y vídeo. El repositorio ocupa 113,7 GB en el Hub y ha sido creado el 30 de diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) basada en Qwen4 (`qwen4_moe`) |
| Parámetros totales | 56.823.261.843 (56,8 B según metadatos del Hub; 35 B nominales en la model card) |
| Parámetros activos | 3 B por token |
| Longitud de contexto | 24.576 tokens en entrenamiento de instrucciones (contexto máximo del base no disponible) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | Esloveno (sl), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (pesos completos, fusionados, sin adaptador; incluye visión y MTP) |

## Arquitectura y entrenamiento

Škorec se construye sobre Qwen4-35B-A3B, un transformer MoE con 35 B de parámetros totales y 3 B activos por token según la model card. El checkpoint contiene los pesos completos y fusionados (no es un adaptador LoRA), e incluye tanto la torre de visión (imagen y vídeo) como las cabezas MTP para decodificación especulativa. Los pesos se basan en Qwen/Qwen4-35B-A3B con la actualización de MTP del 7 de diciembre de 2026.

El entrenamiento consta de tres fases. Primero, un preentrenamiento continuado sobre Wikipedia en esloveno, Wikipedia traducida automáticamente y datos de identidad, usando LoRA en BF16 de rango 256 que posteriormente se fusionó en la base. En segundo lugar, un ajuste de instrucciones (v2) sobre una mezcla de datos de v1 más una traducción al esloveno del conjunto Nemotron post-training, que incluye conversaciones, matemáticas y STEM con y sin razonamiento; las conversaciones se empaquetaron en secuencias de hasta 24.576 tokens, una época y lr 5e-5. Por último, una fase de identidad con unos 2.000 diálogos sobre Škorec y 7.900 conversaciones adicionales para evitar olvido catastrófico (dos épocas, lr 3e-5). No se modificaron las embeddings de tokens, la tabla de n-gramas, el router de expertos, la visión ni el MTP.

Cabe destacar que Škorec no es una continuación de los pesos de v1: ambos parten del mismo preentrenamiento continuado, pero el ajuste de instrucciones se rehízo desde cero.

## Capacidades

- Generación de texto y razonamiento explícito, controlable mediante `reasoning_effort` (`off`, `low`, `high`, `xhigh`).
- Resolución de problemas matemáticos, con un pass@1 de 0,749 y pass@4 de 0,908 en 500 problemas matemáticos en esloveno (temperatura 0,6, k=4).
- Tool calling y function calling, con una tasa de selección de herramienta de 0,813 en un conjunto held-out de 2.413 pasos; el modelo nunca produce llamadas inválidas según la model card.
- Uso en agentes y razonamiento multi-paso: se miden escenarios de agentes Nemotron y herramientas MCP reales (Toucan).
- Capacidades multilingües limitadas a esloveno e inglés; el autor advierte que los datos de entrenamiento de herramientas están mayoritariamente en inglés.
- Conocimiento morfológico del esloveno: 0,690 en el test Sloleks estricto.
- Traducción en ambos sentidos: en→sl con BLEU 23,36 y chrF 47,18; sl→en con BLEU 27,64 y chrF 48,49 sobre opus-100 (n=500).
- Visión: soporte de imágenes y vídeo (pipeline `image-text-to-text`).
- Decodificación especulativa mediante MTP, con una velocidad de aproximadamente 137 tok/s en un solo GPU y unos 1.200 tok/s con 32 peticiones concurrentes en vLLM sin MTP.
- Identidad propia ("Škorec", MediaAtlas).

## Casos de uso

- Asistencia al cliente en esloveno: el modelo sostiene conversaciones multi-turno con hasta 24.576 tokens de entrenamiento en contexto, suficiente para gestionar historiales de ticket largos y consultas encadenadas sin perder el hilo.
- Agentes de automatización con herramientas: al activar solo 3 B de parámetros por token y nunca producir llamadas inválidas, resulta adecuado para bucles de agente en producción en los que se encadenan varias invocaciones a APIs (MCP, herramientas internas) por tarea.
- Traducción automática esloveno-inglés en flujos editoriales: los resultados BLEU/chrF sobre opus-100 permiten usarlo como motor de traducción para contenidos de calidad media (documentación, noticias, comunicación interna).
- Automatización de tareas administrativas locales: con 0,813 en selección de herramienta y 0,647 en argumentos estrictos, puede encargarse de formularios, solicitudes y consultas estructuradas en esloveno en entornos públicos o de gobierno.
- Análisis de imágenes y vídeo con preguntas en esloveno: el modelo conserva el soporte de visión (`image-text-to-text`), útil para descripción de material visual, extracción de información de capturas o accesibilidad.
- Tutoría educativa de matemáticas y STEM en esloveno: con el modo de razonamiento activado obtiene 0,749 de acierto en problemas numéricos, por lo que puede resolver ejercicios paso a paso y explicar el procedimiento.
- Procesamiento morfológico y normalización lingüística: con 0,690 en Sloleks, puede servir como componente de lematización, análisis de formas o corrección ortográfica en pipelines NLP para esloveno.
- Despliegue con bajo uso de memoria: la tabla de n-gramas (20 B de valores) puede residir en SSD, lo que permite servir el modelo en máquinas con menos RAM de la habitual para un modelo de 56,8 B de parámetros.

## Benchmarks y rendimiento

Los resultados proceden de la model card y comparan el modelo base Qwen4-35B-A3B, la versión v1 y Sraka v3 (27 B). Salvo indicación contraria, el razonamiento está desactivado y la decodificación es greedy.

**Comprensión y morfología**

| Métrica | Qwen4-35B-A3B | v1 | Škorec | Sraka v3 (27B) |
|---|---:|---:|---:|---:|
| SLE loglik (n=500, 0-shot) | 0,603 | 0,654 | 0,651 | 0,671 |
| SLE generativo | 0,796 | 0,842 | 0,829 | 0,874 |
| SI-NLI loglik (4-shot) | 0,748 | 0,759 | 0,702 | 0,848 |
| SI-NLI generativo (F1) | 0,794 | 0,796 | 0,791 | 0,838 |
| Sloleks (estricto, n=300) | 0,213 | 0,703 | 0,690 | 0,467 |

**Tool calling (held-out, n=2.413 pasos)**

| Métrica | Qwen4-35B-A3B | v1 | Škorec | Sraka v3 |
|---|---:|---:|---:|---:|
| Selección de herramienta | 0,700 | 0,821 | 0,813 | 0,745 |
| Argumentos (estricto) | 0,549 | 0,651 | 0,647 | 0,588 |

Desglose por fuente (base / Škorec / Sraka v3):

| Fuente | Pasos | Selección de herramienta | Argumentos |
|---|---:|---|---|
| Llamadas simples (hermes) | 347 | 0,86 / 0,97 / 0,98 | 0,77 / 0,90 / 0,95 |
| ToolACE | 125 | 0,76 / 0,94 / 0,87 | 0,59 / 0,80 / 0,78 |
| Agentes multi-paso (Nemotron) | 585 | 0,61 / 0,74 / 0,69 | 0,39 / 0,47 / 0,44 |
| Herramientas MCP reales (Toucan) | 439 | 0,69 / 0,82 / 0,79 | 0,35 / 0,44 / 0,40 |

**Matemáticas (n=500, evaluación held-out, k=4, temperatura 0,6)**

| Métrica | Valor |
|---|---:|
| pass@1 | 0,749 |
| pass@4 | 0,908 |

**Traducción (opus-100, n=500, BLEU / chrF)**

| Versión | en→sl | sl→en |
|---|---|---|
| v1 | 23,20 / 47,56 | 28,66 / 49,41 |
| Škorec | 23,36 / 47,18 | 27,64 / 48,49 |

## Requisitos de hardware

- VRAM estimada: no se indica en la model card. Con pesos completos de 113,7 GB en BF16 y 56,8 B de parámetros, la inferencia en FP16/BF16 requiere al menos dos GPU de 80 GB o una GPU con esa capacidad y cuantización adicional; los requisitos exactos por cuantización no están publicados.
- GPU recomendadas: no disponibles explícitamente. El autor reporta pruebas en vLLM con una sola GPU para las cifras de rendimiento.
- GPU consumer: no se especifica; un modelo de 56,8 B de parámetros no suele caber en tarjetas de 24 GB al estilo RTX 4090 sin cuantización agresiva, y no hay datos publicados sobre esa combinación.
- Despliegue: vLLM (imagen `vllm/vllm-openai:qwen4`, compatible con visión y MTP), transformers (librería declarada en el Hub), y opciones de bajo consumo de RAM en las que la tabla de n-gramas de 20 B de valores permanece en SSD.
- Rendimiento reportado: 137 tok/s en un solo GPU (un usuario) y aproximadamente 1.200 tok/s con 32 peticiones concurrentes en vLLM sin MTP; la latencia individual no se publica.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos/token | Idiomas | Contexto | Licencia | Rendimiento relativo |
|---|---|---|---|---|---|---|
| Škorec-35B-A3B-Slovenian | 56,8 B (35 B nominales) | 3 B | sl, en | 24.576 en entrenamiento | Apache 2.0 | Referencia de esta comparativa |
| Qwen/Qwen4-35B-A3B (base) | 35 B | 3 B | sl, en | no disponible | no disponible | Inferior en SLE, Sloleks y tool calling; base de entrenamiento |
| MediaAtlas/Qwen4-35B-A3B-Slovenian (v1) | mismo base | 3 B | sl, en | no disponible | no disponible | Mejor en SLE generativo (0,842) y SI-NLI; sin razonamiento funcional; peor velocidad en tool calling |
| Sraka v3 (27B) | 27 B | no disponible | sl (probable) | no disponible | no disponible | Mejor en SLE generativo (0,874), SI-NLI (0,848) y Sloleks (0,467); peor en tool calling y argumentos |

La comparativa muestra un compromiso claro: Škorec domina en tool calling, argumentos de herramienta y matemáticas con razonamiento, mientras que Sraka v3 mantiene ventaja en comprensión lectora pura y morfología.

## Limitaciones y advertencias

- Comprensión de texto y razonamiento inferior a Sraka v3 y GaMS-27B (según el propio autor); en SI-NLI loglik el modelo raramente elige la clase "neutral" (recall 0,18).
- Las pruebas de agentes miden solo el siguiente paso, no el éxito de la tarea completa. Los argumentos en tareas largas siguen siendo un punto débil (0,44-0,47 en Toucan y Nemotron).
- Los datos de entrenamiento para herramientas están mayoritariamente en inglés, lo que puede afectar a la calidad en esloveno en dominios poco representados.
- Razonamiento largo: en matemáticas, el 12,5 % de las respuestas alcanzó el límite de 60.000 tokens por bucle de razonamiento. Conviene fijar límites de longitud o usar `reasoning_effort: low`.
- Identidad: el modelo a veces se presenta como "MediaAtlas Ltd." en lugar de "MediaAtlas d.o.o.".
- Idiomas: soporte limitado a esloveno e inglés; se desconoce el comportamiento en castellano u otras lenguas.
- Licencia Apache 2.0: permite uso comercial y deriva con atribución; no se han publicado restricciones adicionales.
- Riesgo de alucinación: no hay datos específicos en la información disponible; la model card no reporta tasas de alucinación.
- Sesgos conocidos: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/MediaAtlas/Skorec-35B-A3B-Slovenian
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión anterior v1: https://huggingface.co/MediaAtlas/Qwen4-35B-A3B-Slovenian
- Dataset Nemotron-Post-Training-v2-Slovenian: https://huggingface.co/datasets/MediaAtlas/Nemotron-Post-Training-v2-Slovenian
- Dataset Nemotron-Post-Training-v1-Slovenian: https://huggingface.co/datasets/MediaAtlas/Nemotron-Post-Training-v1-Slovenian
- Modelo Sraka v3 (comparativa): https://huggingface.co/MediaAtlas/Sraka-v3
