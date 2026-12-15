# alphaedge-ai/mmBERT-base-nob-32768

## Resumen

mmBERT-base-nob-32768 es una versión recortada (trimmed) del codificador multilingüe jhu-clsp/mmBERT-base, adaptada específicamente al noruego bokmål (nb) mediante reducción del vocabulario. Lo publica el usuario alphaedge-ai y aplica la técnica de trimming descrita por Hugging Face para eliminar los tokens del vocabulario original poco o nada utilizados en el idioma objetivo, pasando de 256.000 a 32.768 tokens. El resultado es un modelo un 55,86 % más pequeño (135,5 M de parámetros frente a 306,9 M del original) con una huella de memoria notablemente menor.

La relevancia de este modelo radica en que permite desplegar un codificador multilingüe moderno en entornos con recursos limitados y en un único idioma, manteniendo un comportamiento esperado similar al del modelo base en noruego bokmål. Al ser un modelo de tipo encoder para feature-extraction y fill-mask, está pensado para tareas de representación de texto, clasificación, búsqueda semántica o extracción de características, no para generación de texto.

La reducción de vocabulario se realizó minando 200.000 textos del conjunto lbourdois/fineweb-2-trimming. El modelo conserva la arquitectura ModernBERT del original y se distribuye bajo licencia MIT en formato safetensors compatible con la librería transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 135.497.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el sufijo 32768 corresponde al tamaño de vocabulario, no al contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | noruego bokmål (nb) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,5 GB |
| Tarea (pipeline) | fill-mask / feature-extraction |
| Modelo base | jhu-clsp/mmBERT-base |
| Vocabulario | 32.768 tokens (original: 256.000) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base jhu-clsp/mmBERT-base, un codificador transformer multilingüe con atención de tipo RoPE y mejoras de eficiencia propias de ModernBERT. No se ha reentrenado desde cero: la adaptación consiste en un recorte del vocabulario (trimming) que elimina los tokens no utilizados en noruego bokmål, reduciendo el tamaño de la matriz de embeddings y, con ello, el número total de parámetros de 306,9 M a 135,5 M.

El proceso de selección de tokens se basó en el minado de 200.000 textos del dataset lbourdois/fineweb-2-trimming. No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición completa del dataset original, ni si hubo fases de RLHF o DPO (en un encoder de este tipo no es habitual). Tampoco se detallan innovaciones adicionales más allá de la propia técnica de trimming.

## Capacidades

- Extracción de características (embeddings) para representación de texto en noruego bokmål.
- Relleno de máscaras (fill-mask) para predicción de tokens enmascarados.
- Clasificación de texto y tareas derivadas de representaciones (sentimiento, tópicos, etc.), siempre que se añada una cabeza de clasificación.
- Búsqueda semántica y recuperación de información mediante embeddings.
- Procesamiento de texto en noruego bokmål con un vocabulario optimizado para ese idioma.
- No soporta generación de texto libre, tool calling, agentes ni razonamiento multi-paso, al ser un encoder.
- Capacidades multilingües muy limitadas: el recorte de vocabulario degrada el rendimiento en idiomas distintos del noruego bokmål.

## Casos de uso

- Búsqueda semántica en corpus en noruego bokmål: generar embeddings con el modelo y usar similitud coseno para recuperar documentos relevantes; el vocabulario reducido acelera la tokenización y reduce memoria.
- Clasificación de documentos noruegos: añadir una cabeza lineal sobre las representaciones del encoder para tareas como detección de spam, categorización de noticias o análisis de sentimiento.
- Relleno de máscaras en herramientas de edición o corrección: usar la tarea fill-mask para sugerir tokens faltantes en textos en bokmål.
- Sistemas de moderación de contenido: clasificar comentarios o publicaciones en noruego bokmål con un modelo ligero desplegable en CPU.
- Extracción de características para pipelines de NLP downstream: servir como backbone congelado o fine-tuneado en tareas específicas de bokmål.
- Despliegue en entornos con recursos limitados: al ocupar aproximadamente 0,5 GB en safetensors y 135,5 M de parámetros, es viable en CPU o en GPUs de gama baja para inferencia por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo recortado "debería comportarse de forma similar al original" en noruego bokmål, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en precisión completa (fp32/fp16) para los 135,5 M de parámetros; menos aún con cuantización.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; también funciona en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: transformers (AutoModel/AutoTokenizer), y potencialmente ONNX o cuantización posterior; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI (orientados a modelos generativos).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-nob-32768 | 135,5 M | 32.768 | nb | MIT | Versión recortada para bokmål |
| jhu-clsp/mmBERT-base | 306,9 M | 256.000 | multilingüe | no disponible en la informacion | Modelo base original |
| Modelos encoder noruegos (p. ej. NB-BERT) | no disponible en la informacion | no disponible | nb | no disponible | Alternativas específicas para noruego |

La comparativa se limita al modelo base del que deriva, ya que no se dispone de datos de otros encoders noruegos en la información proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en noruego bokmål, por lo que el rendimiento en otros idiomas puede degradarse notablemente.
- Es un modelo encoder: no genera texto ni soporta razonamiento multi-paso, tool calling o comportamiento de agente.
- Riesgo de alucinación no aplica en el mismo sentido que en modelos generativos, pero las predicciones fill-mask pueden ser incorrectas en contextos ambiguos.
- No se han publicado benchmarks que validen el rendimiento tras el trimming; la afirmación de comportamiento "similar al original" no está cuantificada.
- La licencia MIT permite uso comercial, pero conviene revisar las condiciones del modelo base jhu-clsp/mmBERT-base (no detalladas en la información disponible).
- El sufijo "32768" del nombre hace referencia al tamaño de vocabulario, no a la longitud de contexto; no confundir con ventanas de contexto de 32K.
- El modelo tiene muy pocas descargas (30) y ningún like en el momento de la consulta, lo que sugiere poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-nob-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT (arXiv): https://arxiv.org/abs/2509.06888
