# alphaedge-ai/mmBERT-base-bul-32768

## Resumen

mmBERT-base-bul-32768 es una versión recortada (trimmed) del codificador multilingüe jhu-clsp/mmBERT-base, adaptada específicamente al búlgaro mediante reducción de vocabulario. El modelo lo publica alphaedge-ai y conserva la licencia MIT del modelo original. La operación de trimming reduce el vocabulario de 256.000 a 32.768 tokens (un 87,20 % menos) y el total de parámetros de 306.939.648 a 135.497.472 (un 55,86 % menos), lo que se traduce en un repositorio de solo 0,5 GB y una huella de memoria mucho menor.

El modelo resuelve el problema del coste innecesario de un vocabulario masivo cuando solo se va a trabajar con un idioma: al eliminar los tokens poco frecuentes en búlgaro, se obtiene un encoder de extracción de características y fill-mask mucho más ligero, adecuado para despliegue en entornos con recursos limitados. Es relevante ahora porque el recorte de vocabulario se ha consolidado como técnica práctica para especializar encoders multilingües sin reentrenar desde cero.

La arquitectura subyacente es ModernBERT (encoder transformer), con 135,5 millones de parámetros totales y una ventana de contexto que, por el nombre del modelo, apunta a 32.768 tokens, aunque este dato no se detalla explícitamente en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 135.497.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (inferido del nombre del modelo; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | búlgaro (bg) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, heredado de jhu-clsp/mmBERT-base. No se ha entrenado desde cero: se ha obtenido mediante trimming del vocabulario del modelo base, reduciendo el vocabulario de 256.000 a 32.768 tokens y eliminando los tokens poco frecuentes en búlgaro. La minería de tokens se realizó sobre 200.000 textos del dataset lbourdois/fineweb-2-trimming.

La model card indica que el modelo recortado debería rendir de forma similar al original en búlgaro, con una huella de memoria mucho menor, pero advierte de que puede degradarse en otros idiomas porque se han eliminado tokens que no son habituales en el idioma seleccionado. No se detallan en la información disponible el número de tokens de entrenamiento del modelo base, la composición del dataset original ni si hubo fases de RLHF o DPO (en un encoder de este tipo no sería lo habitual).

## Capacidades

- Extracción de características (feature-extraction) y representaciones contextuales para texto en búlgaro.
- Relleno de máscaras (fill-mask), tarea declarada en el pipeline del modelo.
- Codificación de secuencias largas gracias a la ventana de contexto de ModernBERT (32.768 tokens según el nombre del modelo).
- Uso como backbone para tareas posteriores: clasificación, NER, similitud semántica o reranking, mediante fine-tuning.
- Capacidad multilingüe muy limitada: el vocabulario recortado está optimizado para búlgaro y puede degradarse en otros idiomas.
- No dispone de generación de texto autoregresiva, tool calling, modo thinking ni capacidades de visión o audio, al ser un encoder.

## Casos de uso

- Clasificación de textos en búlgaro: el modelo sirve como encoder base para fine-tuning en tareas de moderación de contenido, análisis de sentimiento o categorización de documentos, con un coste de memoria muy inferior al del modelo original.
- Búsqueda semántica y reranking en búlgaro: generar embeddings de documentos y consultas para motores de recuperación, aprovechando la ventana de contexto larga para indexar pasajes extensos sin truncar.
- Extracción de entidades nombradas (NER) en corpus búlgaros: fine-tuning sobre el encoder para detectar personas, organizaciones y localizaciones en textos administrativos o periodísticos.
- Relleno de máscaras para asistencia de escritura: uso directo del pipeline fill-mask para sugerir palabras en herramientas de edición en búlgaro.
- Procesamiento de documentos largos: clasificación o etiquetado de contratos, informes o artículos completos gracias a la ventana de 32.768 tokens, evitando la fragmentación en trozos.
- Despliegue en entornos con recursos limitados: al ocupar 0,5 GB en safetensors y 135,5 millones de parámetros, es viable en CPU o en GPUs de gama baja para servicios de inferencia de baja latencia en búlgaro.
- Investigación sobre trimming de vocabulario: el modelo sirve como referencia reproducible para estudiar el impacto del recorte de vocabulario en el rendimiento por idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,54 GB solo para pesos (135,5 millones de parámetros), más overhead de activaciones; en fp16/bf16 alrededor de 0,27 GB.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo es apto para RTX 3090, RTX 4090, A100, H100 e incluso GPUs de gama baja como RTX 3060.
- Cabe en GPU de consumo sin problema y también en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: transformers (librería declarada), y por compatibilidad con safetensors y arquitectura ModernBERT, también infraestructuras estándar de serving de encoders; no se confirman en la información disponible integraciones específicas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-bul-32768 | 135.497.472 | 32.768 (inferido) | búlgaro | MIT | Versión trimmed del mmBERT-base |
| jhu-clsp/mmBERT-base | 306.939.648 | no disponible | multilingüe | no disponible | Modelo original; vocabulario de 256.000 tokens |
| Otros encoders multilingües (p. ej. XLM-R base) | no disponible en la información | no disponible | multilingüe | no disponible | Alternativa habitual, sin datos comparativos aquí |

La comparativa se limita al modelo base del que deriva, ya que no se han proporcionado datos de rendimiento ni especificaciones de alternativas.

## Limitaciones y advertencias

- El vocabulario recortado está optimizado para búlgaro; el rendimiento en otros idiomas puede degradarse notablemente, según advierte la propia model card.
- No se han publicado benchmarks que confirmen que el rendimiento en búlgaro sea equivalente al del modelo original; la afirmación de la model card es una expectativa, no un dato medido.
- Al ser un encoder, no genera texto libre ni soporta tool calling, agentes o razonamiento multi-paso.
- Riesgo de sesgos heredados del corpus de entrenamiento del modelo base (fineweb-2 y datos de mmBERT), no evaluados en la información disponible.
- La longitud de contexto de 32.768 tokens se infiere del nombre del modelo y no está confirmada explícitamente en la model card.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base jhu-clsp/mmBERT-base, cuya licencia no se detalla en la información proporcionada.
- El modelo tiene muy poca adopción en el Hub (23 descargas, 0 likes), por lo que no hay evidencia comunitaria de su comportamiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-bul-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
