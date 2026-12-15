# alphaedge-ai/mmBERT-small-mya-32768

## Resumen

mmBERT-small-mya-32768 es una versión recortada (trimmed) del encoder multilingüe jhu-clsp/mmBERT-small, publicada por alphaedge-ai y optimizada para el idioma birmano (código ISO `my`). El recorte se ha realizado mediante reducción del vocabulario: se ha pasado de 256.000 tokens a 32.768, lo que elimina el 87,20% de las entradas del vocabulario y reduce el tamaño del modelo un 61,01%, de 140.493.696 a 54.772.608 parámetros.

El modelo conserva la arquitectura ModernBERT del original y está pensado para tareas de extracción de características y fill-mask en birmano, con una huella de memoria mucho menor que el modelo base. Es relevante porque permite desplegar un encoder multilingüe moderno en entornos con recursos limitados cuando solo se necesita un idioma concreto, a costa de perder cobertura en el resto de idiomas.

La reducción se hizo minando 200.000 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens realmente usados en birmano. El resultado es un modelo de 54,7 millones de parámetros, con licencia MIT y formato safetensors, orientado a inferencia ligera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 54.772.608 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el sufijo 32768 corresponde al tamaño de vocabulario, no al contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | birmano (`my`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del base jhu-clsp/mmBERT-small: un encoder transformer con mejoras modernas respecto a BERT clásico (atención con rotatory embeddings, capas normalizadas y diseño optimizado para eficiencia). No se ha reentrenado desde cero: se ha aplicado la técnica de trimming, que consiste en reducir el vocabulario del tokenizador y recortar las filas correspondientes de la matriz de embeddings, eliminando los tokens poco frecuentes en birmano.

El proceso de selección de tokens se basó en 200.000 textos del dataset lbourdois/fineweb-2-trimming. No se dispone de información sobre el número total de tokens de entrenamiento del modelo original ni sobre si hubo fases de RLHF o DPO (los encoders de este tipo normalmente no las usan). Tampoco se documentan innovaciones adicionales más allá del propio recorte de vocabulario.

## Capacidades

- Extracción de características (feature-extraction) para representaciones de texto en birmano.
- Relleno de máscaras (fill-mask) para predicción de tokens enmascarados.
- Codificación de texto para tareas downstream: clasificación, NER, similitud semántica o recuperación, siempre que se usen embeddings del encoder.
- Soporte de tokenización específica para birmano con un vocabulario reducido de 32.768 tokens.
- No incluye generación de texto autoregresiva, tool calling, agentes ni capacidades multimodales: es un encoder, no un modelo generativo.
- Capacidad multilingüe muy limitada: el recorte elimina tokens de otros idiomas, por lo que su uso fuera del birmano no está recomendado por el autor.

## Casos de uso

- Clasificación de texto en birmano: usar los embeddings del encoder como entrada a un clasificador ligero (por ejemplo, detección de spam o categorización de noticias) aprovechando su reducido tamaño de 54,7 M de parámetros.
- Búsqueda semántica en corpus birmanos: generar embeddings de documentos y consultas para un motor de recuperación vectorial, con un coste de memoria muy inferior al del modelo base.
- Extracción de entidades nombradas (NER): afinar el encoder con una cabeza de token classification para identificar personas, organizaciones y lugares en textos birmanos.
- Relleno de huecos en textos para corrección o autocompletado asistido: la pipeline fill-mask permite predecir tokens enmascarados en frases birmanas.
- Sistemas de moderación de contenido en birmano: clasificar comentarios o publicaciones con un modelo pequeño desplegable en CPU o GPU de gama baja.
- Preprocesamiento para pipelines de NLP multilingües centrados en birmano: sustituir el encoder grande por esta versión recortada cuando el resto de idiomas no sean necesarios, reduciendo el consumo de VRAM y el tiempo de carga.
- Prototipado rápido en entornos con recursos limitados: al ocupar 0,2 GB en el repositorio, cabe en portátiles y contenedores pequeños para experimentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 220 MB para los pesos (54,7 M de parámetros), más overhead de activaciones; en fp16/bf16 bajaría a unos 110 MB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; también funciona en CPU sin problemas por su tamaño reducido.
- Cabe en GPU consumer: sí, en cualquier RTX, GTX o incluso iGPU con memoria suficiente; el repositorio completo ocupa 0,2 GB.
- Opciones de despliegue: transformers (librería nativa), y potencialmente ONNX o inferencia en CPU mediante los backends estándar; no se documentan recetas específicas para vLLM, llama.cpp, Ollama ni TGI (son orientados a modelos generativos).
- Latencia y throughput estimados: no disponibles; por el tamaño, se espera inferencia en milisegundos en GPU y decenas de milisegundos en CPU para secuencias cortas, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-mya-32768 | 54,7 M | 32.768 | birmano | MIT | Versión recortada del mmBERT-small |
| jhu-clsp/mmBERT-small | 140,5 M | 256.000 | multilingüe | no disponible en la informacion | Modelo base original, mayor cobertura idiomática |
| jhu-clsp/mmBERT-base | no disponible en la informacion | no disponible | multilingüe | no disponible en la informacion | Versión base más grande de la familia mmBERT |

La comparativa se limita a la familia mmBERT porque no se dispone de datos de otros encoders birmanos en la información proporcionada. La diferencia clave frente al base es el tamaño (61% menor) y la cobertura idiomática (solo birmano).

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens de otros idiomas: el rendimiento fuera del birmano puede degradarse notablemente, tal como advierte el autor.
- Riesgo de alucinación: al ser un encoder y no un modelo generativo, no genera texto libre, pero sí puede producir predicciones erróneas en fill-mask si el contexto es ambiguo.
- Sesgos conocidos: no se documentan sesgos específicos; el modelo hereda los del corpus de entrenamiento original y del dataset de minado.
- Restricciones de licencia: MIT permite uso comercial, pero conviene revisar las condiciones del modelo base jhu-clsp/mmBERT-small y del dataset lbourdois/fineweb-2-trimming.
- Caveat para producción: el sufijo 32768 del nombre indica el tamaño del vocabulario, no la longitud de contexto; no confundir ambos parámetros al configurar el pipeline.
- No hay benchmarks publicados que validen el rendimiento tras el recorte; se recomienda evaluar en la tarea concreta antes de desplegar.
- El modelo tiene 28 descargas y 0 likes en el momento de la consulta: es un artefacto reciente con poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-mya-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT (arXiv): https://arxiv.org/abs/2509.06888
