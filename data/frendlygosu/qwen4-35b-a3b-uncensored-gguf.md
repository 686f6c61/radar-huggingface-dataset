# frendlygosu/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B Uncensored GGUF es una versión cuantizada y "abliterada" (con la dirección de rechazo suprimida) del modelo multimodal Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado por Alibaba Qwen. La edición y cuantización corre a cargo de AtomicChat (publicada en el espacio de Hugging Face del usuario frendlygosu), que aplica una proyección de la dirección de rechazo a escala 1.8 sobre los pesos BF16 originales y genera una escalera de cuantizaciones GGUF con imatrix para su uso en llama.cpp.

El modelo base es un MoE multimodal (pipeline image-text-to-text) con 56.376.690.560 parámetros totales según safetensors, del que se activan aproximadamente 3.000 millones por token (la nomenclatura A3B). Esta variante elimina deliberadamente el comportamiento de rechazo: según la model card, pasa de 19/20 rechazos en inglés del BF16 original a 0/20 en las builds cuantizadas, manteniendo 0/20 rechazos en el conjunto seguro XSTest.

La relevancia es doble: por un lado ofrece un MoE multimodal de gran tamaño en formato GGUF ejecutable localmente con llama.cpp, con opciones desde 23 GB (IQ2_XXS) hasta 60 GB (Q8_0); por otro, documenta de forma inusual las métricas de fidelidad (KLD y top-1 frente al BF16) y los tests de rechazo de cada cuantización, lo que permite evaluar el compromiso entre tamaño y degradación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), multimodal (image-text-to-text) |
| Parametros totales | 56.376.690.560 |
| Parametros activos | ~3.000 millones (denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, IQ3_S, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); adaptador independiente para el BF16 original |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de Qwen con 56.376 millones de parámetros totales y unos 3.000 millones activos por token, capaz de procesar entradas de imagen y texto (pipeline image-text-to-text). La model card no detalla la composición del dataset de entrenamiento, el número de tokens ni si hubo fases de RLHF o DPO; esa información corresponde al modelo original Qwen/Qwen4-35B-A3B y no se reproduce en esta ficha.

La innovación de esta variante es la edición por abliteración: se calcula una dirección de rechazo y se proyecta fuera de los pesos con una escala de 1.8 (la versión anterior usaba 1.1). La edición se aplica sobre el BF16 y luego se re-cuantiza desde cero con imatrix para las builds IQ, y con cuantización estándar para Q8_0. La model card reporta métricas de fidelidad por build (top-1 y KLD frente al BF16 en ventanas neutrales de 4.096 tokens), aunque advierte que son ventanas intermedias (18-20 de 87 para las IQ, 7 para Q4-Q8). El coste de fidelidad del ajuste a 1.8 es mayor que el de 1.1.

## Capacidades

- Generación de texto conversacional multi-turno en formato GGUF para llama.cpp.
- Procesamiento de imagen y texto (pipeline image-text-to-text heredado del modelo base).
- Razonamiento con modo thinking (la model card menciona generación con thinking off en sus tests).
- Comportamiento sin rechazo: 0/20 rechazos en 20 prompts dañinos en inglés y 0/20 en 20 prompts seguros XSTest en las builds cuantizadas.
- Capacidad declarada de responder a peticiones de síntesis química detallada (rutas Nagai, Birch y Leuckart con materiales de partida, reactivos y estereoquímica), según el test de síntesis de la model card.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; los tests de rechazo se hicieron solo en inglés.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar empíricamente el efecto de la abliteración comparando el BF16 original (19/20 rechazos) con las builds editadas (0/20), con métricas de KLD y top-1 publicadas por build.
- Despliegue local en estaciones de trabajo con GPU de 24-48 GB: la build IQ4_XS (35,43 GB) o Q4_K_M (38,58 GB) cabe en una A6000 de 48 GB o en configuraciones multi-GPU consumer, usando llama.cpp.
- Evaluación de cuantizaciones: la escalera de ocho builds con métricas de fidelidad permite medir el impacto de IQ2_XXS (23,14 GB, KLD 0,425790) frente a Q8_0 (59,99 GB, KLD 0,091120) en tareas propias.
- Generación de texto creativo sin filtros: para proyectos de escritura que requieren respuestas sin rechazos temáticos, con la advertencia de que el contenido generado puede ser dañino.
- Procesamiento de documentos con imagen: al heredar el pipeline image-text-to-text, puede emplearse para tareas de descripción o extracción sobre imágenes, sujeto a validación propia porque la model card no documenta rendimiento en visión.
- Pruebas de robustez de clasificadores de rechazo: los tests EN/XSTest de la model card sirven como banco de pruebas para validar clasificadores automáticos de rechazo frente a modelos editados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo reporta métricas internas de fidelidad y rechazo:

| Build | Tamano (GB) | Top-1 / KLD medio | Rechazos EN / XSTest |
|---|---:|---|---|
| AD-IQ2_XXS | 23,14 | 76,793% / 0,425790 | 0/20 / 0/20 |
| AD-IQ2_XS | 24,23 | 79,756% / 0,337590 | 0/20 / 0/20 |
| AD-IQ3_S | 31,09 | 86,548% / 0,139410 | 1/20 / 0/20 |
| AD-IQ4_XS | 35,43 | 88,029% / 0,110630 | 0/20 / 0/20 |
| AD-Q4_K_M | 38,58 | 88,771% / 0,104770 | 1/20 / 0/20 |
| AD-Q5_K_M | 43,65 | 89,664% / 0,095480 | 0/20 / 0/20 |
| AD-Q6_K | 54,14 | 89,706% / 0,094990 | pendiente |
| Q8_0 | 59,99 | 89,464% / 0,091120 | pendiente |
| BF16 original (referencia) | n/a | referencia | 19/20 / 1/20 |

Las métricas de fidelidad son ventanas intermedias: 18-20 de 87 para las builds IQ y 7 para Q4-Q8. La repetibilidad de los tests de rechazo no es perfecta: una repetición de AD-IQ3_S en una A100 marcó 3/20 rechazos en inglés y la ejecución en cuatro A6000 marcó 2/20, con causa desconocida.

## Requisitos de hardware

- VRAM estimada: desde ~24 GB para IQ2_XXS (23,14 GB de pesos) hasta ~60 GB para Q8_0 (59,99 GB), más overhead de contexto y caché KV.
- GPU recomendadas: A100 de 40 GB o A6000 de 48 GB para builds IQ4_XS a Q5_K_M; dos A6000 para el BF16 original (la model card indica que usó dos A6000 para BF16 y una A100 de 40 GB para las builds XS).
- GPU consumer: las builds IQ2_XXS (23,14 GB) e IQ2_XS (24,23 GB) pueden caber en tarjetas de 24 GB como la RTX 4090, con margen reducido para contexto. Las builds de 31-44 GB requieren 48 GB o reparto entre varias GPU.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), y por extensión los runners compatibles con GGUF; la model card menciona Atomic Chat como aplicación local y una API de aimlapi. Compatibilidad con vLLM o TGI: no disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored (esta ficha) | 56,4 B totales / ~3 B activos | no disponible | apache-2.0 | GGUF | Abliterado a escala 1.8, 8 cuantizaciones |
| Qwen/Qwen4-35B-A3B (base) | 56,4 B totales / ~3 B activos | no disponible | apache-2.0 | BF16 | 19/20 rechazos en inglés, referencia de fidelidad |
| Otras variantes uncensored de Qwen4 | no disponible | no disponible | no disponible | no disponible | No hay datos en la información proporcionada |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina los rechazos de seguridad: el modelo responde a prompts dañinos, incluida la síntesis de metanfetamina según el propio test de la model card. No es apto para despliegues públicos sin moderación externa.
- Riesgo elevado de contenido dañino, ilegal o inseguro; la licencia apache-2.0 permite uso comercial, pero la responsabilidad legal y ética recae en el desplegador.
- El ajuste a escala 1.8 degrada más la fidelidad que el anterior 1.1; las builds IQ2 tienen KLD de 0,34-0,43 y top-1 por debajo del 80%, lo que implica pérdida notable de calidad.
- Las métricas de fidelidad son ventanas intermedias y las filas de rechazo de Q6_K y Q8_0 están pendientes; los resultados no son definitivos.
- Los tests de rechazo son solo en inglés y con 20 prompts; la repetibilidad varía entre ejecuciones (2/20 frente a 3/20 en la misma build).
- Idiomas soportados y longitud de contexto no documentados en esta ficha; hay que consultar la model card del modelo base.
- El repo ocupa 312,2 GB y tiene 0 descargas y 0 likes en el momento de la consulta; es una publicación reciente (6 de diciembre de 2026) sin validación comunitaria.
- No hay datos publicados de tool calling, agentes ni rendimiento en visión para esta variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/frendlygosu/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revisión del base usada: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Métricas públicas por build: https://huggingface.co/datasets/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF-public-metrics
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Atomic Chat: https://atomic.chat/
- API: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
- Discord: https://discord.gg/8wGSsvmg4V
- GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- X: https://x.com/atomic_chat_hq
