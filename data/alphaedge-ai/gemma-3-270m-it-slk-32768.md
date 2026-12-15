# alphaedge-ai/gemma-3-270m-it-slk-32768

## Resumen

`gemma-3-270m-it-slk-32768` es una variante recortada del modelo instructivo `google/gemma-3-270m-it` de Google, publicada por el usuario `alphaedge-ai`. El recorte se ha realizado mediante la técnica de *trimming* de vocabulario: se ha reducido el vocabulario original de 262.144 tokens a 32.768 tokens, seleccionando los tokens más relevantes para el eslovaco a partir de 200.000 textos del conjunto `lbourdois/fineweb-2-trimming`. El resultado es un modelo un 54,76% más pequeño en número de parámetros (121.297.536 frente a 268.098.176) y con un tamaño de repositorio de aproximadamente 0,2 GB.

El modelo está orientado a generación de texto conversacional en eslovaco (`sk`) y conserva la arquitectura `gemma3_text` del modelo base, por lo que sigue siendo compatible con la librería `transformers` y con el formato de pesos `safetensors`. Su relevancia práctica radica en que permite desplegar un modelo conversacional en eslovaco con una huella de memoria muy reducida, apto para entornos con recursos limitados, a costa de perder cobertura multilingüe al haberse eliminado del vocabulario los tokens poco frecuentes en eslovaco.

La información disponible no detalla la longitud de contexto efectiva ni los detalles de entrenamiento posteriores al recorte, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma3_text` (transformer decoder-only, heredada de `google/gemma-3-270m-it`) |
| Parametros totales | 121.297.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio distribuye pesos en safetensors; no se documentan cuantizaciones precalculadas) |
| Idiomas soportados | eslovaco (`sk`) |
| Licencia | Gemma Terms of Use (`gemma`) |
| Formato de pesos | safetensors |

Datos adicionales del repositorio: tamaño del repo 0,2 GB, pipeline `text-generation`, librería `transformers`, etiquetas `trimmed`, `conversational`, `text-generation-inference` y `endpoints_compatible`. Vocabulario reducido a 32.768 tokens (reducción del 87,50% respecto a los 262.144 del modelo original).

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-270m-it`, un transformer decoder-only de la familia Gemma 3 con 268.098.176 parámetros y un vocabulario de 262.144 tokens. Sobre esa base se aplica la técnica de *trimming* descrita en el blog de Hugging Face "Introduction to Trimming": se analiza la frecuencia de tokens en un corpus de 200.000 textos en eslovaco procedentes de `lbourdois/fineweb-2-trimming` y se conservan únicamente los 32.768 tokens más relevantes, eliminando el resto del vocabulario junto con las filas correspondientes de la matriz de embeddings y de la capa de salida (lm_head).

El resultado es un modelo con 121.297.536 parámetros, un 54,76% menos que el original, y un vocabulario un 87,50% menor. No se documenta en la información disponible si hubo un reentrenamiento posterior al recorte, ni detalles sobre datos de ajuste instruccional, RLHF o DPO más allá de los heredados del modelo base `-it`. Tampoco se especifican innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en eslovaco, con plantilla de chat aplicable mediante `apply_chat_template`.
- Razonamiento y respuesta a instrucciones heredadas del ajuste instructivo del modelo base Gemma 3.
- Generación de código y matemáticas básicas: capacidad heredada del modelo base, aunque no se documenta su rendimiento tras el recorte de vocabulario.
- Soporte multilingüe limitado: el modelo está optimizado para eslovaco y, según la model card, puede no funcionar bien en otros idiomas porque se eliminaron tokens poco frecuentes en la selección.
- No se documenta soporte de tool calling, function calling, agentes o modos de razonamiento extendido en la información disponible.
- No se documentan capacidades de visión ni audio; el pipeline es únicamente `text-generation`.

## Casos de uso

- Asistentes conversacionales en eslovaco para atención al cliente: el modelo puede gestionar diálogos multi-turno mediante la plantilla de chat, con una huella de memoria muy reducida (repo de 0,2 GB) que permite desplegarlo en infraestructura modesta.
- Generación de texto en aplicaciones web eslovacas: integrable vía `transformers` o mediante endpoints compatibles con text-generation-inference, adecuado para resúmenes, respuestas automáticas o redacción asistida en eslovaco.
- Prototipado rápido en local: al tener 121 millones de parámetros y pesos en safetensors, puede cargarse en GPU de consumo para experimentar con prompts y plantillas de chat sin gran inversión de hardware.
- Clasificación y etiquetado de textos en eslovaco: uso como modelo generativo para tareas de extracción o reformulación de información en corpus eslovacos, aprovechando el vocabulario optimizado para ese idioma.
- Filtrado y moderación de contenido en eslovaco: generación de respuestas controladas o resúmenes de conversaciones en un idioma concreto, con menor coste computacional que el modelo original.
- Educación y experimentación con técnicas de trimming: el modelo sirve como caso práctico para estudiar cómo afecta la reducción de vocabulario al tamaño y al comportamiento de un modelo Gemma 3, comparándolo con el original de 262.144 tokens.
- Despliegue en entornos con restricciones de memoria: aplicaciones embebidas o servidores de baja capacidad donde el modelo original de 268 millones de parámetros no cabría con holgura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 121.297.536 parámetros en safetensors (aproximadamente 0,2 GB de repo), la inferencia en precisión nativa ocuparía del orden de 0,5 GB en fp16/bf16, aunque no se documenta la precisión exacta de los pesos.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, el modelo es apto para GPU de consumo, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: sí, por el reducido número de parámetros (121 millones), aunque no se detallan modelos concretos ni requisitos mínimos.
- Opciones de despliegue: `transformers` (documentado en la model card), `text-generation-inference` y endpoints compatibles (según las etiquetas del repositorio). No se documenta compatibilidad con llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/gemma-3-270m-it-slk-32768` | 121.297.536 | 32.768 | no disponible | Gemma Terms of Use | Hugging Face (33 descargas) |
| `google/gemma-3-270m-it` | 268.098.176 | 262.144 | no disponible | Gemma Terms of Use | Hugging Face |
| Otras variantes trimmed de Gemma 3 270m | no disponible | no disponible | no disponible | Gemma Terms of Use | no disponible |

El modelo comparado directamente es su base `google/gemma-3-270m-it`, del que se diferencia por el recorte de vocabulario (32.768 frente a 262.144 tokens) y de parámetros (121,3 millones frente a 268,1 millones). No se dispone de datos de benchmarks que permitan comparar el rendimiento entre ambos.

## Limitaciones y advertencias

- El modelo está optimizado exclusivamente para eslovaco; la model card advierte de que puede no funcionar bien en otros idiomas al haberse eliminado tokens poco frecuentes del vocabulario.
- Al reducir el vocabulario a 32.768 tokens, cualquier texto que contenga caracteres o subpalabras fuera de ese conjunto se tokenizará de forma menos eficiente o incorrecta, lo que puede degradar la calidad en dominios técnicos, código o nombres propios.
- Riesgo de alucinación: no se documenta evaluación específica tras el recorte; al ser un modelo de 121 millones de parámetros, la capacidad de razonamiento y factualidad es limitada.
- Restricciones de licencia: el uso está sujeto a los Gemma Terms of Use, que incluyen condiciones de uso comercial y de redistribución; el modelo no está afiliado ni respaldado por Google.
- No se documenta la longitud de contexto efectiva, lo que dificulta planificar aplicaciones con ventanas largas.
- El modelo tiene un uso muy reducido en el Hub (33 descargas, 0 likes) y no se han publicado benchmarks ni evaluaciones independientes.
- No se documentan cuantizaciones precalculadas ni compatibilidad con motores de inferencia distintos de `transformers` y text-generation-inference.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-270m-it-slk-32768
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Gemma 3 Technical Report (arXiv:2503.19786): https://arxiv.org/abs/2503.19786
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
