# bcckfdn/cevher3-test-19

## Resumen

cevher3-test-19 es un modelo de lenguaje de 1.256.312.832 parámetros (aproximadamente 1,26 mil millones) desarrollado por el usuario bcckfdn y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de generación de texto basado en la arquitectura Gemma3-SWA (sliding window attention) y entrenado principalmente para turco e inglés, con un enfoque conversacional. El modelo emplea la librería transformers y se distribuye en formato safetensors, con un tamaño de repositorio de 17,6 GB.

El modelo resuelve la necesidad de contar con un modelo compacto de aproximadamente 1,3 mil millones de parámetros que pueda ejecutarse en hardware modesto manteniendo una ventana de contexto de 8192 tokens, adecuada para conversaciones multi-turno y tareas de generación de texto en turco. Su relevancia radica en la escasez relativa de modelos abiertos con buen soporte del turco en este rango de tamaño, así como en su licencia permisiva que facilita el uso comercial.

La información pública disponible es limitada: la model card únicamente detalla la arquitectura y los hiperparámetros de entrenamiento (34 capas, dimensión oculta 1792, 28 cabezas de consulta y 4 de clave/valor, vocabulario de 65.536 tokens, 45.711 millones de tokens de entrenamiento y una pérdida de validación de 2,7163). No se han publicado resultados de benchmarks ni detalles sobre la composición del dataset o el proceso de alineación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma3-SWA (transformer con sliding window attention) |
| Parametros totales | 1.256.312.832 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones posteriores no publicadas) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Otros datos técnicos declarados: 34 capas, dimensión oculta 1792, 28 cabezas de consulta y 4 de clave/valor, vocabulario de 65.536 tokens, 45.711 millones de tokens de entrenamiento y mejor pérdida de validación de 2,7163.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Gemma3-SWA, una variante de transformer decoder-only que incorpora atención de ventana deslizante (sliding window attention) para reducir el coste computacional en secuencias largas. Cuenta con 34 capas, una dimensión oculta de 1792 y una configuración de atención con 28 cabezas de consulta frente a 4 cabezas de clave/valor (GQA con ratio 7:1), lo que reduce el uso de memoria en la caché KV durante la inferencia. El vocabulario es de 65.536 tokens y la ventana de contexto alcanza los 8192 tokens.

El entrenamiento se realizó sobre 45.711 millones de tokens, con una mejor pérdida de validación de 2,7163. No se dispone de información sobre la composición del dataset, la proporción entre turco e inglés, ni sobre si se aplicaron técnicas de ajuste fino supervisado, RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificación especulativa o mecanismos de atención lineal más allá del sliding window propio de la arquitectura Gemma3.

## Capacidades

- Generación de texto en turco e inglés, con orientación conversacional según los tags del modelo.
- Razonamiento y generación de texto general en el rango de tamaño de 1,3 mil millones de parámetros.
- Soporte de conversaciones multi-turno gracias a la ventana de contexto de 8192 tokens.
- Capacidades multilingües limitadas a turco e inglés.
- Integración con el ecosistema transformers y text-generation-inference (tags endpoints_compatible).
- No se ha documentado soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional en turco: el modelo puede gestionar diálogos multi-turno con hasta 8192 tokens de contexto, adecuado para chatbots de atención al cliente en mercados turcoparlantes.
- Generación de texto y redacción asistida en turco: útil para borradores de correos, resúmenes y contenido editorial donde se requiera un modelo ligero desplegable en hardware modesto.
- Traducción informal turco-inglés: aunque no está especializado en traducción, su bilingüismo permite tareas de paráfrasis y adaptación entre ambos idiomas.
- Prototipado rápido de aplicaciones NLP: su tamaño de 1,3 mil millones de parámetros y licencia Apache 2.0 permiten experimentar e integrar el modelo en pipelines de desarrollo sin costes de licencia.
- Fine-tuning específico de dominio: al ser un modelo pequeño y con licencia permisiva, sirve como base para ajuste fino en tareas concretas (clasificación, extracción, resumen) con recursos limitados.
- Despliegue en entornos con GPU de consumo: su tamaño permite ejecución en GPUs de gama media, lo que facilita demos locales y aplicaciones de borde donde no se dispone de infraestructura de centro de datos.
- Investigación en modelos compactos: útil para estudiar el comportamiento de arquitecturas con sliding window attention en rangos de tamaño pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta una pérdida de validación de 2,7163 tras el entrenamiento con 45.711 millones de tokens, sin métricas estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 5 GB solo para pesos, más caché KV y activaciones.
- VRAM estimada en bf16/fp16: alrededor de 2,5-3 GB para pesos, más overhead de inferencia.
- VRAM estimada en cuantización de 8 bits: aproximadamente 1,3-1,5 GB para pesos.
- VRAM estimada en cuantización de 4 bits: aproximadamente 0,7-1 GB para pesos.
- GPU recomendadas: cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070, RTX 4090; también en A100, H100 y L4 para despliegues de producción.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (tag endpoints_compatible), y previsiblemente llama.cpp u Ollama si se generan cuantizaciones GGUF (no publicadas oficialmente).
- Latencia y throughput estimados: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cevher3-test-19 | 1,26 B | 8192 | tr, en | Apache 2.0 | Hugging Face |
| Gemma 3 1B (Google) | ~1 B | 32k (aprox.) | multilingüe | Gemma license | Hugging Face |
| Llama 3.2 1B (Meta) | 1,24 B | 128k | multilingüe | Llama license | Hugging Face |
| Qwen2.5 1.5B | 1,5 B | 32k | multilingüe | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo del modelo cevher3-test-19 frente a estas alternativas, por lo que la comparación se limita a parámetros, contexto y licencia. La ventaja diferencial del modelo es su especialización declarada en turco y su licencia Apache 2.0, frente a licencias más restrictivas como las de Gemma o Llama.

## Limitaciones y advertencias

- No se han publicado evaluaciones de sesgo, toxicidad o alucinación; se desconoce el comportamiento del modelo en estos aspectos.
- Riesgo de alucinación inherente a modelos de este tamaño, especialmente en tareas de conocimiento factual.
- El soporte lingüístico se limita a turco e inglés; el rendimiento en otros idiomas es incierto.
- La ventana de contexto de 8192 tokens es inferior a la de alternativas como Llama 3.2 1B (128k) o Gemma 3 1B.
- No se documenta el proceso de alineación (RLHF/DPO), por lo que la calidad conversacional y la adherencia a instrucciones no están garantizadas.
- El nombre "test-19" y la ausencia de benchmarks sugieren que podría tratarse de una versión experimental o de prueba; conviene validar su comportamiento antes de usarlo en producción.
- Aunque la licencia Apache 2.0 permite uso comercial, no se ofrece garantía alguna sobre el modelo.
- El tamaño del repositorio (17,6 GB) es notablemente superior al esperado para 1,26 mil millones de parámetros en safetensors (aproximadamente 2,5 GB en bf16), lo que podría indicar la presencia de múltiples checkpoints o pesos en fp32.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bcckfdn/cevher3-test-19
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información disponible.
