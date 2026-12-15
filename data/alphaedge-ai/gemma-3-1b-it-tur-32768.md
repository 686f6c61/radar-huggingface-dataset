# alphaedge-ai/gemma-3-1b-it-tur-32768

## Resumen

`alphaedge-ai/gemma-3-1b-it-tur-32768` es una variante podada ("trimmed") del modelo `google/gemma-3-1b-it`, optimizada específicamente para turco mediante la reducción del vocabulario del tokenizador de 262.144 a 32.768 tokens. El resultado es un modelo un 26,43 % más pequeño en número de parámetros (735.644.800 frente a 999.885.952) y con una huella de memoria notablemente inferior, manteniendo supuestamente un comportamiento similar al original en tareas en turco.

La poda se realizó con el método de trimming descrito en el blog de Hugging Face, usando 200.000 textos del conjunto `lbourdois/fineweb-2-trimming` para determinar qué tokens del vocabulario son prescindibles en turco. El modelo conserva la arquitectura `gemma3_text` de la familia Gemma 3 (transformer decoder-only con atención multi-cabeza estándar en el modelo de 1B, sin visión) y se distribuye en formato safetensors listo para `transformers` y TGI.

Su relevancia radica en que permite desplegar un modelo conversacional de ~736M parámetros con una ventana de contexto de 32.768 tokens en entornos con recursos muy limitados (CPU, GPUs de gama baja o dispositivos edge), a costa de perder cobertura multilingüe fuera del turco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`gemma3_text`), derivada de Gemma 3 1B |
| Parametros totales | 735.644.800 (frente a 999.885.952 del original; -26,43 %) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (según el nombre del modelo y la model card) |
| Tipos de cuantizacion | No disponible (el repo solo publica pesos en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Turco (`tr`) como idioma objetivo; el resto de idiomas queda degradado por la poda del vocabulario |
| Licencia | Gemma Terms of Use (`license: gemma`) |
| Formato de pesos | safetensors (librería `transformers`) |
| Tamano del repositorio | 1,5 GB |
| Vocabulario | 32.768 tokens (reducción del 87,50 % respecto a 262.144) |
| Modelo base | `google/gemma-3-1b-it` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `google/gemma-3-1b-it`: un transformer decoder-only de la familia Gemma 3, con normalización RMSNorm, atención con RoPE y una ventana de contexto de 32.768 tokens. No es un modelo MoE ni híbrido SSM; es un modelo denso de ~736M parámetros tras la poda.

El proceso de "trimming" no reentrena los pesos desde cero: se selecciona un subconjunto de 32.768 tokens del vocabulario original de 262.144, se eliminan las filas correspondientes de la matriz de embeddings de entrada y de la capa de salida (lm_head) y se reindexan los IDs. La selección de tokens se apoya en 200.000 textos del dataset `lbourdois/fineweb-2-trimming` (fineweb-2) para estimar la frecuencia de uso en turco. El modelo base ya venía ajustado con instrucciones (sufijo `-it`), por lo que conserva el formato de chat de Gemma 3 y el comportamiento conversacional del original. No se documenta en la información disponible si hubo un paso adicional de fine-tuning tras la poda, ni detalles sobre RLHF/DPO específicos de esta variante.

## Capacidades

- Generación de texto conversacional en turco, con plantilla de chat compatible con `apply_chat_template` de Gemma 3.
- Razonamiento básico y respuesta a instrucciones heredados del modelo `-it` original, aunque con capacidad reducida por el tamaño (1B).
- Generación de código y matemáticas a nivel básico, limitada por el tamaño del modelo y por la poda del vocabulario (los tokens de código poco frecuentes en turco pueden haberse eliminado).
- Ventana de contexto larga de 32.768 tokens, útil para documentos extensos en turco.
- Capacidades multilingües muy restringidas: el vocabulario podado elimina tokens de otros idiomas, por lo que el rendimiento fuera del turco se degrada de forma significativa.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking ni visión en la información disponible.

## Casos de uso

- Atención al cliente en turco: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 32.768 tokens, suficiente para incluir historial de tickets o documentación de producto, y su tamaño reducido permite desplegarlo en infraestructura modesta.
- Procesamiento de documentos largos en turco: resumen, extracción de entidades o preguntas y respuestas sobre contratos, informes o artículos periodísticos que caben en la ventana de 32.768 tokens.
- Despliegue en edge o CPU: con ~736M parámetros y un vocabulario de 32.768 tokens, la matriz de embeddings y la lm_head ocupan mucho menos, lo que facilita la inferencia en portátiles, Raspberry Pi o GPUs consumer de gama baja.
- Clasificación y etiquetado de textos turcos: generación de etiquetas, categorías o respuestas estructuradas para pipelines de moderación o enrutamiento de contenido.
- Generación aumentada por recuperación (RAG) en turco: como generador final en un pipeline RAG con corpus turco, aprovechando el contexto largo para insertar varios fragmentos recuperados.
- Prototipado rápido de asistentes conversacionales: ideal para validar productos o demos en turco antes de escalar a modelos mayores, gracias a su bajo coste de inferencia y a la compatibilidad con TGI y `transformers`.
- Educación y experimentación: base ligera para estudiar técnicas de trimming de vocabulario y comparar el impacto de la poda en el rendimiento por idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta estadísticas de tamaño (vocabulario y parámetros) y no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones específicas en turco.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 1,5-2 GB solo para pesos, más overhead de activaciones y KV cache; con contexto de 32.768 tokens la KV cache puede añadir varios cientos de MB.
- En cuantización de 8 bits: ~0,8 GB de pesos; en 4 bits: ~0,4-0,5 GB de pesos (no se publican variantes cuantizadas oficiales, habría que generarlas con herramientas como `llama.cpp` o `bitsandbytes`).
- GPU recomendadas: cualquier GPU con ≥4 GB de VRAM para FP16 con contexto moderado (RTX 3050, RTX 4060, T4); para contexto completo de 32.768 tokens se recomienda ≥8 GB (RTX 3070/4070, L4, A10).
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna con ≥4 GB de VRAM, y también en CPU con cuantización.
- Opciones de despliegue: `transformers` (librería declarada), Text Generation Inference (tag `text-generation-inference` y `endpoints_compatible`), y previsiblemente `llama.cpp`/Ollama tras conversión a GGUF, aunque no se proporcionan artefactos oficiales.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `alphaedge-ai/gemma-3-1b-it-tur-32768` | 735,6 M | 32.768 | Turco (objetivo) | Gemma Terms of Use | Vocabulario podado a 32.768 tokens; -26,43 % de parámetros |
| `google/gemma-3-1b-it` | 999,9 M | 32.768 | Multilingüe (140+ idiomas según Gemma 3) | Gemma Terms of Use | Modelo base original, vocabulario de 262.144 tokens |
| `Qwen/Qwen2.5-0.5B-Instruct` | ~494 M | 32.768 | Multilingüe (29+ idiomas) | Apache 2.0 | Alternativa más pequeña y con licencia permisiva, pero sin optimización específica para turco |
| `HuggingFaceTB/SmolLM2-360M-Instruct` | ~362 M | 8.192 | Inglés principalmente | Apache 2.0 | Mucho más pequeño, contexto menor y sin soporte relevante de turco |

El modelo destaca frente al Gemma 3 1B original por su menor huella de memoria y su especialización en turco, a cambio de perder cobertura multilingüe. Frente a alternativas de tamaño similar, la ventaja es la optimización del vocabulario para turco; la desventaja es una licencia más restrictiva (Gemma Terms of Use) y la ausencia de benchmarks publicados que permitan comparar calidad.

## Limitaciones y advertencias

- La poda del vocabulario elimina tokens poco frecuentes en turco, por lo que el rendimiento en otros idiomas (incluido el español) se degrada de forma significativa; no debe usarse como modelo multilingüe.
- Riesgo de alucinación propio de un modelo de ~736M parámetros; la capacidad de razonamiento y de seguir instrucciones complejas es limitada.
- No se han publicado benchmarks que validen la afirmación de que el modelo "se comporta de forma similar al original" en turco; conviene evaluarlo en el caso de uso concreto antes de llevarlo a producción.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos antes de desplegar en producción.
- El modelo no está afiliado ni respaldado por Google, según indica la propia model card.
- No se proporcionan variantes cuantizadas oficiales (GGUF, AWQ, GPTQ), por lo que el despliegue en entornos con herramientas específicas requiere conversión manual.
- El tamaño del repositorio (1,5 GB) es mayor de lo que sugieren los 736M parámetros en FP16 (~1,47 GB), lo que es coherente, pero no se documenta si se incluyen ficheros adicionales.
- No hay información sobre sesgos específicos del modelo podado; los sesgos del modelo base Gemma 3 1B probablemente se mantienen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-1b-it-tur-32768
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Gemma 3 Technical Report (arXiv): https://arxiv.org/abs/2503.19786
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Imagen de estadísticas del trimming: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/gemma-3-1b-it-32768.png
