# Azmarah/xlmr-keybert-sinhala-keyword-extraction

## Resumen

xlmr-keybert-sinhala-keyword-extraction es un modelo de embeddings basado en XLM-RoBERTa, publicado por Azmarah, diseñado para alimentar el pipeline de extracción de palabras clave KeyBERT sobre texto en cingalés (sinhala). Forma parte del proyecto de investigación de fin de carrera BrandPulseAI (SLIIT, 2025) y se asocia a un artículo aceptado en ICCCNT 2025 sobre extracción de palabras clave y clasificación de aspectos en cingalés, inglés y contenido de código mixto.

El modelo no genera texto: es un extractor de características (pipeline feature-extraction) que produce representaciones vectoriales de tokens y frases, que KeyBERT utiliza después para calcular similitudes con candidatos a palabra clave. Con 277 millones de parámetros, se apoya en la arquitectura transformer de XLM-RoBERTa y está afinado específicamente sobre comentarios de clientes de banca en cingalés, un dominio y un idioma de bajos recursos.

Su relevancia es acotada pero clara: cubre un hueco poco atendido (procesamiento de lenguaje natural en cingalés) y sirve como referencia reproducible para experimentación académica. El autor lo declara explícitamente como prototipo de investigación no apto para producción, con un conjunto de datos pequeño y específico de dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa), usado como extractor de embeddings para KeyBERT |
| Parametros totales | 277.454.594 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican variantes GGUF) |
| Idiomas soportados | cingales (si) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1,1 GB |
| Pipeline | feature-extraction |
| Etiquetas | keybert, xlm-roberta, keyword-extraction, sinhala, low-resource |

## Arquitectura y entrenamiento

La base es XLM-RoBERTa, un transformer encoder multilingüe con 277 millones de parámetros. El modelo se emplea como codificador de embeddings: dado un documento y una lista de palabras candidatas, KeyBERT compara la similitud coseno entre el embedding del documento y los de cada candidato para ordenar y seleccionar palabras clave. El ajuste se realizó sobre un corpus de comentarios de banca en cingalés, según indica la model card, que remite al artículo para los detalles de entrenamiento y resultados.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo etapas de ajuste fino supervisado, RLHF o DPO. Tampoco se detalla la longitud máxima de secuencia utilizada. La model card describe el modelo como un prototipo de investigación entrenado con un conjunto de datos pequeño y específico de dominio, lo que condiciona su capacidad de generalización.

## Capacidades

- Extracción de palabras clave en cingalés mediante embeddings y similitud coseno con KeyBERT.
- Generación de embeddings de documento y de frase para tareas de recuperación o agrupamiento.
- Procesamiento de texto de opinión de clientes en el dominio bancario.
- Capacidad multilingüe heredada de la base XLM-RoBERTa, aunque el ajuste se centra en cingalés.
- No incluye generación de texto, tool calling, razonamiento multi-paso, visión ni audio.
- No se documentan modos especiales como thinking mode.

## Casos de uso

- Análisis de opiniones de clientes bancarios en cingalés: extraer los términos recurrentes de quejas y sugerencias para alimentar paneles de calidad de servicio.
- Investigación académica en PNL de bajos recursos: servir de punto de partida reproducible para experimentos de extracción de palabras clave en cingalés.
- Etiquetado asistido de datos: generar candidatos a palabra clave que un anotador humano revise después, reduciendo el coste de anotación manual.
- Construcción de taxonomías de aspectos: agrupar palabras clave extraídas para derivar categorías de aspectos (tarifas, atención, app móvil) en un corpus de banca.
- Recuperación de información en cingalés: usar los embeddings del modelo para búsqueda semántica sobre documentos en ese idioma.
- Prototipado de sistemas de escucha social: procesar comentarios en cingalés y extraer temas dominantes antes de escalar a un modelo de producción.
- Análisis exploratorio de corpus: agrupar documentos por similitud de embeddings para descubrir segmentos de opinión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al artículo (arXiv:2504.10679) para los resultados de evaluación, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 1,1 GB de pesos más memoria de activaciones; con 2-4 GB de VRAM es suficiente para lotes pequeños.
- En fp16 o bf16 el modelo ocupa aproximadamente 0,55 GB, por lo que cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU para volúmenes moderados.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; A100 o H100 solo tienen sentido para procesamiento masivo por lotes.
- Despliegue: transformers con pipeline de feature-extraction, integración directa con KeyBERT, o servidores de embeddings como TGI. No se publican pesos GGUF, por lo que llama.cpp y Ollama no son opciones directas sin conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Azmarah/xlmr-keybert-sinhala-keyword-extraction | 277 M | no disponible | Embeddings para KeyBERT en cingalés | no disponible | Hugging Face |
| xlm-roberta-base (FacebookAI) | 278 M | 512 tokens | Encoder multilingüe genérico | MIT | Hugging Face |
| KeyBERT con sentence-transformers multilingüe | variable | variable | Extracción de palabras clave genérica | según modelo base | Hugging Face |

La ventaja diferencial frente a xlm-roberta-base es el ajuste específico sobre banca en cingalés; frente a soluciones genéricas de KeyBERT, la especialización de dominio e idioma. No se dispone de datos de rendimiento comparativo para cuantificar la mejora.

## Limitaciones y advertencias

- Prototipo de investigación: el autor indica explícitamente que no está pensado para uso en producción.
- Entrenado con un conjunto de datos pequeño y específico del dominio bancario; puede no generalizar a otros dominios, a ortografía informal ni a texto de código mixto.
- Licencia no disponible: no se puede asumir permiso para uso comercial sin consultar al autor.
- Riesgo de sesgo derivado del corpus de entrenamiento (opiniones de clientes de banca de una región concreta).
- Posible degradación en textos con errores ortográficos o variantes dialectales del cingalés.
- No se documentan la longitud de contexto ni el comportamiento con secuencias largas.
- Escasa adopción (3 descargas, 0 likes) y sin validación independiente conocida; conviene tratar los resultados con cautela.
- Al ser un modelo de embeddings, no genera texto ni razona; cualquier alucinación provendría de las palabras clave candidatas introducidas en el pipeline, no del modelo en sí.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Azmarah/xlmr-keybert-sinhala-keyword-extraction
- Artículo (arXiv): https://arxiv.org/abs/2504.10679
