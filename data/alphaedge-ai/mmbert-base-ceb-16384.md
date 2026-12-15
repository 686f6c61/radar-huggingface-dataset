# alphaedge-ai/mmBERT-base-ceb-16384

## Resumen

mmBERT-base-ceb-16384 es una versión recortada (trimmed) del modelo de codificación multilingüe jhu-clsp/mmBERT-base, adaptada específicamente al idioma cebuano (código ISO `ceb`). El recorte consiste en reducir el vocabulario original de 256.000 tokens a 16.384 tokens, eliminando los tokens poco frecuentes en cebuano, lo que reduce el tamaño del modelo un 59,96% (de 306.939.648 a 122.914.560 parámetros) y su huella de memoria de forma significativa. Lo publica el usuario alphaedge-ai sobre la base del trabajo de trimming documentado por Loïck Bourdois y el equipo de Hugging Face.

El modelo es un encoder tipo ModernBERT orientado a `feature-extraction` y `fill-mask`, con licencia MIT y pesos en formato safetensors. Su relevancia radica en que permite desplegar un encoder multilingüe moderno en entornos con recursos limitados para tareas en cebuano (embeddings, clasificación, extracción de características, relleno de máscaras) con un coste computacional y de almacenamiento mucho menor que el modelo original.

La contrapartida es explícita en la model card: al eliminar tokens no usados en cebuano, el modelo probablemente rinda peor en otros idiomas. Está pensado, por tanto, para aplicaciones monolingües en cebuano y no como sustituto general del mmBERT-base completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 122.914.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión original; el recorte es de vocabulario, no de cuantización numérica) |
| Idiomas soportados | cebuano (`ceb`) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Vocabulario | 16.384 tokens (frente a 256.000 del original) |
| Tamano del repo | 0,5 GB |
| Modelo base | jhu-clsp/mmBERT-base |
| Pipeline | fill-mask / feature-extraction |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del mmBERT-base original: un encoder transformer moderno con atención de contexto largo y mejoras de eficiencia propias de la familia ModernBERT. Sobre esa base, la operación aplicada es un recorte de vocabulario (trimming): se minaron 173.644 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes en cebuano y se conservaron únicamente 16.384 entradas del vocabulario original de 256.000. Esto reduce los parámetros de 306.939.648 a 122.914.560 (59,96% menos) y el tamaño del repositorio a 0,5 GB.

No se ha realizado un reentrenamiento completo desde cero: el modelo es una versión "quantized" en el sentido de que se ha reducido la matriz de embeddings y la capa de salida del vocabulario, manteniendo el resto de pesos del mmBERT-base. La model card indica que el rendimiento debería ser similar al original en cebuano, pero advierte de que puede degradarse en otros idiomas. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre si hubo fases de RLHF/DPO (mmBERT es un encoder, por lo que normalmente no aplica).

## Capacidades

- Generación de representaciones (embeddings) de texto en cebuano para tareas de `feature-extraction`.
- Relleno de máscaras (`fill-mask`) para predicción de tokens enmascarados.
- Codificación de texto para clasificación, similitud semántica, recuperación y clustering.
- Soporte de contexto largo heredado de la arquitectura ModernBERT (longitud exacta no disponible en la información proporcionada).
- Capacidad multilingüe limitada: el vocabulario recortado está optimizado para cebuano, por lo que el rendimiento en otros idiomas puede ser pobre.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento (es un encoder, no un modelo generativo de chat).

## Casos de uso

- Clasificación de textos en cebuano: el modelo puede usarse como encoder para extraer embeddings y entrenar un clasificador ligero (por ejemplo, detección de spam, categorización de noticias o análisis de sentimiento) con un coste de inferencia muy reducido gracias a sus 122,9 M de parámetros.
- Búsqueda semántica y recuperación de documentos en cebuano: los embeddings del modelo permiten indexar y recuperar pasajes relevantes en un corpus cebuano, con un modelo de 0,5 GB desplegable en CPU o GPU modesta.
- Relleno de máscaras para asistencia de escritura: la tarea `fill-mask` permite sugerir tokens faltantes en textos cebuano, útil en correctores o herramientas de autocompletado.
- Extracción de características para pipelines de NLP: integrar el modelo como backbone en tareas de NER, etiquetado de secuencias o parsing, aprovechando la reducción de vocabulario para acelerar el preprocesado.
- Despliegue en entornos con recursos limitados: al ser un 59,96% más pequeño que el mmBERT-base, es adecuado para servir en edge, contenedores pequeños o instancias CPU en producción.
- Procesamiento de corpus cebuano a gran escala: la menor huella de memoria permite procesar lotes grandes de documentos en un pipeline de minería de datos o análisis lingüístico.
- Investigación lingüística sobre cebuano: el modelo sirve como base para estudios de representaciones léxicas y semánticas en esta lengua de bajos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un encoder de 122,9 M de parámetros en safetensors (repo de 0,5 GB), la inferencia en FP32 requiere aproximadamente 0,5 GB de memoria; en FP16/BF16 alrededor de 0,25 GB, más el overhead de activaciones.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es más que suficiente; también funciona en GPU de datacenter (A100, H100) sin aprovechar su capacidad.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con más de 1 GB de VRAM, y también en CPU.
- Opciones de despliegue: `transformers` (librería indicada en la model card), y por compatibilidad con el formato safetensors y la arquitectura ModernBERT, potencialmente `optimum`, `ONNX Runtime` o `vLLM`/`TGI` para serving de encoders (no confirmado en la información proporcionada).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-ceb-16384 | 122.914.560 | 16.384 | no disponible | MIT | Hugging Face |
| jhu-clsp/mmBERT-base | 306.939.648 | 256.000 | no disponible | no disponible en la ficha | Hugging Face |
| Modelos encoder monolingües para cebuano (p. ej. variantes de BERT/RoBERTa) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación principal es con su modelo base jhu-clsp/mmBERT-base: el recorte reduce parámetros un 59,96% y vocabulario un 93,60%, a cambio de perder cobertura multilingüe. No se dispone de datos de benchmarks para comparar el rendimiento efectivo entre ambos.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; al derivar de un modelo entrenado con datos web (fineweb-2), es probable que herede sesgos del corpus original.
- Riesgo de alucinación: al ser un encoder (no generativo), el riesgo de alucinación textual es bajo; sin embargo, las predicciones de `fill-mask` pueden ser incorrectas o sesgadas.
- Limitaciones de contexto o idioma: el vocabulario está recortado a 16.384 tokens para cebuano, por lo que el rendimiento en otros idiomas puede degradarse notablemente, tal y como advierte la model card.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificación y redistribución con atribución; no obstante, conviene revisar la licencia del modelo base jhu-clsp/mmBERT-base, no detallada en la información proporcionada.
- Caveats para producción: el modelo tiene muy pocas descargas (6) y 0 likes en el momento de la consulta, lo que sugiere poca validación comunitaria; no hay benchmarks publicados que respalden el rendimiento; la longitud de contexto y los tipos de cuantización no están documentados.
- Al ser un modelo "trimmed", no se ha reentrenado tras el recorte de vocabulario, por lo que puede haber una ligera degradación en tareas sensibles al vocabulario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-ceb-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
