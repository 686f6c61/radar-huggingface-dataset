# alphaedge-ai/mt5-base-sin-32768

## Resumen

`alphaedge-ai/mt5-base-sin-32768` es una versión recortada (trimmed) de `google/mt5-base`, optimizada para el idioma cingalés (sinhala, código `si`) mediante reducción del vocabulario. El autor, alphaedge-ai, aplica la técnica de trimming descrita por Hugging Face para eliminar del vocabulario original de 250.112 tokens todos aquellos que no son frecuentes en cingalés, dejando 32.768 tokens (una reducción del 86,90 % en vocabulario y del 57,32 % en parámetros: de 582.401.280 a 248.560.896).

El modelo mantiene la arquitectura mT5 original (transformer encoder-decoder text-to-text) y conserva los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>`, por lo que sigue siendo compatible con las tareas estándar de mT5 (span corruption, fill-mask, generación condicionada). Su interés práctico es que reduce el tamaño del repositorio a 2,0 GB y el footprint de memoria, manteniendo un rendimiento esperado similar al original en cingalés, a costa de degradar el rendimiento en otros idiomas.

Es relevante para despliegues en producción con recursos limitados que necesiten procesamiento de texto en cingalés, ya que permite servir un modelo multilingüe grande con una fracción de los parámetros y del coste de inferencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5) |
| Parámetros totales | 248.560.896 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base mT5 soporta hasta 512 tokens de entrada/salida en configuración estándar, no confirmado en la model card) |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantización posterior posible con herramientas externas) |
| Idiomas soportados | cingalés (`si`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mT5 de `google/mt5-base`: un transformer encoder-decoder con mecanismo de atención completo, preentrenado originalmente con el objetivo de span corruption sobre el corpus mC4 multilingüe. La modificación aplicada por alphaedge-ai es exclusivamente de vocabulario: se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens más relevantes en cingalés, y se recortó el vocabulario de 250.112 a 32.768 tokens.

No se realizó un reentrenamiento completo del modelo tras el recorte; la model card indica que el modelo recortado "debería comportarse de forma similar al original" en cingalés, pero no detalla si hubo fine-tuning posterior, destilación o ajuste de embeddings tras la reducción. Tampoco se especifica si hubo RLHF, DPO u otras etapas de alineación (mT5 es un modelo preentrenado sin alineación). Se conservan los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>` para mantener la compatibilidad con el tokenizador y las tareas de mT5.

## Capacidades

- Generación de texto condicionada (text-to-text) en cingalés.
- Relleno de máscaras (fill-mask) y tareas de span corruption con tokens `<extra_id_N>`.
- Comprensión y generación en cingalés con vocabulario optimizado para ese idioma.
- Compatibilidad con el ecosistema `transformers` (AutoModel, AutoTokenizer) y con endpoints de Hugging Face.
- Capacidad multilingüe muy limitada: al eliminar tokens de otros idiomas, el rendimiento fuera del cingalés se degrada según la propia model card.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento (etiquetas think).

## Casos de uso

- Procesamiento de texto en cingalés en entornos con recursos limitados: el modelo ocupa 2,0 GB y 248,5 M de parámetros, lo que permite desplegarlo en CPU o GPU de gama media para tareas de resumen, traducción o generación de texto en cingalés.
- Relleno de máscaras y corrección de texto: la pipeline `fill-mask` permite completar palabras o frases en cingalés, útil para sistemas de autocompletado o normalización de texto.
- Clasificación y etiquetado de documentos en cingalés: usando el encoder de mT5 como extractor de características para tareas downstream (sentimiento, categorización) con fine-tuning ligero.
- Generación de respuestas en asistentes de bajo coste: al ser un modelo text-to-text pequeño, puede servir como base para chatbots o sistemas de preguntas y respuestas en cingalés tras fine-tuning específico.
- Traducción automática cingalés-inglés (o viceversa): mT5 está preentrenado para tareas text-to-text y el recorte de vocabulario preserva los tokens del cingalés, aunque el rendimiento en el idioma destino depende de los tokens conservados.
- Investigación sobre trimming de vocabulario: el modelo sirve como caso de estudio reproducible para evaluar el impacto de la reducción de vocabulario en modelos multilingües, con el dataset de minería y la metodología documentados.
- Prototipado rápido en Hugging Face Endpoints: la etiqueta `endpoints_compatible` permite desplegarlo como endpoint gestionado sin infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de tamaño (vocabulario y parámetros) y la reducción porcentual, sin resultados de evaluación en tareas como MMLU, HumanEval, GSM8K ni benchmarks específicos de cingalés.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1 GB para los pesos (248,5 M de parámetros × 4 bytes), más overhead de activaciones y tokenizador; en fp16/bf16, alrededor de 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050, T4) es suficiente; también cabe en CPU para inferencia por lotes pequeños.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) con margen amplio.
- Opciones de despliegue: `transformers` (AutoModel/AutoTokenizer), Hugging Face Inference Endpoints (etiqueta `endpoints_compatible`), y potencialmente `llama.cpp`/`Ollama` tras conversión a GGUF (no documentado por el autor). vLLM y TGI no están confirmados para arquitecturas encoder-decoder mT5 en la información disponible.
- Latencia y throughput estimados: no disponibles. Al ser un modelo de 248,5 M de parámetros, se espera una latencia baja en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/mt5-base-sin-32768` | 248.560.896 | 32.768 | no disponible | Apache 2.0 | Hugging Face |
| `google/mt5-base` | 582.401.280 | 250.112 | 512 (estándar mT5) | Apache 2.0 | Hugging Face |
| `google/mt5-small` | 300.000.000 (aprox.) | 250.112 | 512 (estándar mT5) | Apache 2.0 | Hugging Face |
| `google/mt5-large` | 1.200.000.000 (aprox.) | 250.112 | 512 (estándar mT5) | Apache 2.0 | Hugging Face |

El modelo recortado ofrece un 57,32 % menos de parámetros que `google/mt5-base` y un vocabulario un 86,90 % menor, a cambio de perder cobertura multilingüe. Frente a `mt5-small`, tiene menos parámetros (248,5 M frente a ~300 M) pero está especializado en cingalés. No hay datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- Rendimiento degradado en idiomas distintos del cingalés: la model card advierte explícitamente de que los tokens no comunes en el idioma seleccionado fueron eliminados, por lo que el modelo "puede no funcionar bien para otros idiomas".
- Riesgo de alucinación: como todo modelo generativo preentrenado sin alineación, puede producir texto plausible pero incorrecto; no hay datos de evaluación de fidelidad.
- Sin benchmarks publicados: no hay evidencia cuantitativa de que el rendimiento en cingalés sea equivalente al de `google/mt5-base`, solo la afirmación del autor.
- Contexto limitado: no se documenta la longitud de contexto efectiva tras el recorte; el mT5 estándar trabaja con secuencias de hasta 512 tokens.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero el modelo base `google/mt5-base` también es Apache 2.0, por lo que no hay conflicto de licencias.
- Modelo con muy poca tracción (9 descargas, 0 likes en el momento de la consulta): no hay validación comunitaria ni informes de producción.
- No se documenta si hubo fine-tuning tras el recorte, lo que introduce incertidumbre sobre la calidad real de las representaciones de los embeddings recortados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-sin-32768
- Modelo base: https://huggingface.co/google/mt5-base
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de introducción a trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mT5: https://arxiv.org/abs/2010.11934
- Imagen de estadísticas del trimming: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/mt5-base-32768.png
