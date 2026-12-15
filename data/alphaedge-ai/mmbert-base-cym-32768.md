# alphaedge-ai/mmBERT-base-cym-32768

## Resumen

mmBERT-base-cym-32768 es una version podada (trimmed) del encoder multilingue jhu-clsp/mmBERT-base, especializada en gales (cym) y publicada por alphaedge-ai. El proceso de trimming reduce el vocabulario original de 256.000 tokens a 32.768, eliminando los tokens poco frecuentes en gales, lo que disminuye el numero total de parametros un 55,86% (de 306.939.648 a 135.497.472) y el tamano del repositorio hasta 0,5 GB.

El modelo mantiene la arquitectura ModernBERT del original y se distribuye con pipeline de fill-mask y feature-extraction, pensado para tareas de representacion y enmascarado en gales. Su relevancia radica en que permite desplegar un encoder multilingue moderno en entornos con memoria limitada o en inferencia en CPU, a costa de perder cobertura en otros idiomas. La licencia es MIT y los pesos estan en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 135.497.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors; relacion base_model: quantized) |
| Idiomas soportados | gales (cy) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT de jhu-clsp/mmBERT-base, un encoder transformer multilingue entrenado con aprendizaje de idiomas con annealing (annealed language learning), segun el paper arXiv:2509.06888. Sobre ese modelo base se aplica una reduccion de vocabulario mediante la tecnica de trimming documentada en el blog de Hugging Face.

El vocabulario se mina a partir de 200.000 textos del dataset lbourdois/fineweb-2-trimming, seleccionando los 32.768 tokens mas relevantes para el gales. No se indica en la informacion disponible si hubo un reentrenamiento posterior del encoder tras el podado, ni datos sobre RLHF, DPO o composicion detallada del dataset de entrenamiento original.

## Capacidades

- Extraccion de caracteristicas (embeddings) para textos en gales mediante la cabecera de feature-extraction.
- Relleno de mascaras (fill-mask) para prediccion de tokens enmascarados en gales.
- Codificacion de texto para tareas downstream: clasificacion, similitud semantica, recuperacion o NER, siempre que se anada una cabeza especifica.
- Procesamiento de secuencias largas heredado de ModernBERT, aunque la longitud de contexto concreta no esta disponible en la informacion proporcionada.
- Soporte nativo en la libreria transformers con AutoModel y AutoTokenizer.
- No se documentan capacidades de generacion, tool calling, agentes, vision ni audio; es un encoder, no un modelo generativo.

## Casos de uso

- Clasificacion de textos en gales: usar los embeddings del modelo como entrada a un clasificador ligero para moderacion de contenido, deteccion de spam o categorizacion de documentos en corpus galeses, aprovechando su tamano reducido (135M de parametros) para despliegue en CPU.
- Busqueda semantica en gales: generar embeddings de documentos y consultas para un indice vectorial; el modelo es adecuado porque conserva el vocabulario especifico del gales y reduce el coste de almacenamiento frente al mmBERT-base completo.
- Relleno de mascaras en herramientas de edicion o correccion: predecir tokens faltantes en textos galeses para asistencia linguistica o generacion de ejercicios.
- Extraccion de entidades nombradas en gales: anadir una cabeza de token classification sobre el encoder para procesar noticias o documentos administrativos en gales.
- Sistemas de recuperacion aumentada (RAG) en gales: usar el modelo como bi-encoder para recuperar pasajes relevantes en una base documental galesa antes de pasar la consulta a un LLM generativo.
- Analisis de similitud y deduplicacion de corpus: calcular similitud coseno entre embeddings para detectar duplicados o agrupar documentos en un pipeline de curación de datos en gales.
- Clasificacion de resenas o encuestas: procesar opiniones en gales con un clasificador de sentimiento entrenado sobre los embeddings del modelo, con requisitos de memoria muy bajos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo podado "deberia comportarse de forma similar al original" con 32.768 tokens, sin cifras concretas de MMLU, GLUE ni evaluaciones en gales.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,54 GB para los 135,5M de parametros (0,5 GB de repo).
- VRAM estimada en fp16/bf16: aproximadamente 0,27 GB.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y tambien en CPU.
- GPU recomendadas: no requiere GPU dedicada; para lotes grandes se puede usar cualquier GPU con al menos 1 GB de VRAM.
- Opciones de despliegue: transformers (AutoModel/AutoTokenizer), y en general cualquier runtime compatible con safetensors; no se documentan recetas especificas para vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos generativos y no a encoders de este tipo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-cym-32768 | 135.497.472 | 32.768 | no disponible | MIT | Hugging Face |
| jhu-clsp/mmBERT-base | 306.939.648 | 256.000 | no disponible | no disponible en la informacion | Hugging Face |
| Modelos encoder solo en gales (p. ej. variantes de XLM-R o BERT gales) | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo podado reduce un 55,86% los parametros y un 87,20% el vocabulario respecto a jhu-clsp/mmBERT-base, a cambio de perder cobertura en idiomas distintos del gales. No se dispone de datos de benchmarks que permitan comparar el rendimiento real frente al original u otras alternativas.

## Limitaciones y advertencias

- El podado del vocabulario elimina tokens poco frecuentes en gales; el modelo puede rendir peor en otros idiomas distintos del gales, tal como advierte la propia model card.
- Riesgo de alucinacion no aplica en sentido generativo, pero si puede haber predicciones erroneas en fill-mask cuando el contexto contiene tokens fuera del vocabulario conservado.
- No se han publicado benchmarks que confirmen el rendimiento en gales frente al modelo original; la afirmacion de comportamiento similar es una expectativa del autor, no un dato verificado.
- La longitud de contexto no esta documentada en la informacion disponible; conviene verificar la configuracion del tokenizer y del modelo antes de usarlo con secuencias largas.
- Es un encoder, no un modelo generativo: no sirve para chat, generacion de texto libre ni tool calling.
- La licencia MIT permite uso comercial, pero el modelo base jhu-clsp/mmBERT-base tiene su propia licencia que conviene revisar antes de produccion.
- El modelo tiene muy pocas descargas (26) y ningun like en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-cym-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Paper mmBERT: https://arxiv.org/abs/2509.06888
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
