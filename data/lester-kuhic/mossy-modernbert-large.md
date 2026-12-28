# lester-kuhic/mossy-ModernBERT-large

## Resumen

mossy-ModernBERT-large es un modelo encoder-only bidireccional de tipo BERT modernizado, publicado en el Hub de Hugging Face bajo el identificador `lester-kuhic/mossy-ModernBERT-large`. Se trata de una variante derivada de ModernBERT-large, el modelo desarrollado por Answer.AI y LightOn, con 395,9 millones de parámetros y una ventana de contexto nativa de hasta 8192 tokens. Su tarea principal es masked language modeling (fill-mask) y, tras fine-tuning, se emplea como backbone para retrieval, clasificación, QA y búsqueda semántica sobre documentos largos.

El modelo incorpora las mejoras arquitectónicas de ModernBERT: Rotary Positional Embeddings (RoPE) para contexto largo, atención alternada local-global para eficiencia en entradas extensas, y unpadding junto con Flash Attention para acelerar la inferencia. Fue preentrenado sobre 2 billones de tokens de inglés y código, lo que explica su buen comportamiento tanto en recuperación de texto como en recuperación de código.

La relevancia de esta ficha radica en que se trata de un repositorio recién creado (28 de diciembre de 2026), con cero descargas y cero likes, y cuyo contenido se corresponde con la arquitectura ModernBERT-large original. Para consumidores en producción conviene verificar la procedencia y la integridad de los pesos frente al checkpoint oficial de Answer.AI antes de adoptarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only bidireccional (ModernBERT), con RoPE, atención alternada local-global, unpadding y Flash Attention |
| Parametros totales | 395.881.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 8192 tokens (contexto nativo) |
| Tipos de cuantizacion | no disponible en la model card; admite bfloat16 y ONNX según los tags del repositorio |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, pytorch, onnx |
| Capas | 28 (según la descripción de ModernBERT-large en la model card) |
| Pipeline | fill-mask |
| Librería | transformers (>= 4.48.0 recomendado para ModernBERT nativo) |
| Tamaño del repositorio | 7,5 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ModernBERT-large: un transformer encoder-only de 28 capas y 395 millones de parámetros que sustituye los embeddings posicionales absolutos de BERT por Rotary Positional Embeddings (RoPE), lo que habilita una ventana de contexto nativa de 8192 tokens sin reentrenamiento posicional. Para mantener la eficiencia en secuencias largas, emplea atención alternada local-global, de modo que la mitad de las capas operan con atención local de ventana reducida y la otra mitad con atención global. Además, incorpora técnicas de unpadding (eliminación del relleno para procesar solo tokens reales) y está optimizado para Flash Attention 2, lo que reduce el coste computacional en inferencia con lotes de secuencias de longitud variable.

Según la model card de referencia, ModernBERT se preentrenó sobre 2 billones de tokens de un corpus de inglés y código. La inclusión de código en la mezcla de entrenamiento es la causa de que el backbone alcance resultados destacados en tareas de recuperación de código (CodeSearchNet y StackQA), además de texto. No se detalla en la información disponible si hubo fases de RLHF o DPO, algo poco habitual en modelos encoder-only, ni la composición exacta del dataset más allá de la mención a inglés y código. Como en todos los modelos MLM, el entrenamiento se realiza mediante predicción de tokens enmascarados.

## Capacidades

- Generación de texto limitada a masked language modeling (fill-mask): predice tokens enmascarados en una secuencia.
- Representaciones contextuales bidireccionales aptas para fine-tuning en clasificación de secuencias, NER y question answering extractivo.
- Recuperación de información (retrieval) en configuraciones single-vector (estilo DPR) y multi-vector (estilo ColBERT).
- Recuperación de código y búsqueda semántica híbrida texto-código, gracias a la inclusión de código en el preentrenamiento.
- Procesamiento de documentos largos gracias a su contexto nativo de hasta 8192 tokens.
- Soporte de Flash Attention 2 para aceleración en GPU compatibles.
- Exportación a ONNX para despliegue en entornos sin PyTorch.
- No dispone de tool calling, function calling, modo agente ni razonamiento multi-paso nativo, al ser un encoder-only.
- Capacidades multilingües: no soportadas; el modelo está entrenado solo para inglés.
- No dispone de capacidades de visión, audio ni thinking mode.

## Casos de uso

- Búsqueda semántica en corpus documentales largos: el modelo puede indexar y recuperar fragmentos de hasta 8192 tokens, lo que permite trabajar con contratos, informes o artículos completos sin troceado agresivo.
- Recuperación de código en herramientas de desarrollo: al haberse entrenado con código, puede construir índices que relacionen consultas en lenguaje natural con fragmentos de código, útil en asistentes de búsqueda interna.
- Clasificación de documentos extensos: tras fine-tuning en la cabeza de clasificación, sirve para tareas como detección de spam, moderación o categorización de tickets sin perder información por truncado.
- Resolución de preguntas extractivas (question answering): como backbone de un modelo QA, localiza la respuesta dentro de pasajes largos aprovechando RoPE y la atención global.
- Reranking en pipelines RAG: actuando como cross-encoder, reordena los candidatos devueltos por un retriever bi-encoder, mejorando la precisión del contexto enviado a un generador.
- Extracción de entidades en documentos largos (NER): el contexto extendido permite mantener coherencia de entidades a lo largo de informes completos, reduciendo fragmentaciones.
- Rellenado de campos en formularios o textos parcialmente enmascarados: el pipeline fill-mask predice valores faltantes en plantillas o registros estructurados de texto.
- Deduplicación y similitud entre documentos: los embeddings normalizados del encoder permiten calcular similitud coseno para agrupar documentos casi idénticos en grandes volúmenes.

## Benchmarks y rendimiento

La model card incluye resultados de evaluación de la familia ModernBERT (no específicamente de este repo derivado). La tabla compara modelos base y large en tareas de recuperación (BEIR con DPR y ColBERT, MLDR out-of-domain e in-domain), NLU (GLUE) y recuperación de código (CSN = CodeSearchNet, SQA = StackQA).

**Modelos base:**

| Modelo | BEIR (DPR) | MLDR_OOD (DPR) | MLDR_ID (DPR) | BEIR (ColBERT) | MLDR_OOD (ColBERT) | GLUE | CSN | SQA |
|---|---|---|---|---|---|---|---|---|
| BERT | 38.9 | 23.9 | 32.2 | 49.0 | 28.1 | 84.7 | 41.2 | 59.5 |
| RoBERTa | 37.7 | 22.9 | 32.8 | 48.7 | 28.2 | 86.4 | 44.3 | 59.6 |
| DeBERTaV3 | 20.2 | 5.4 | 13.4 | 47.1 | 21.9 | 88.1 | 17.5 | 18.6 |
| NomicBERT | 41.0 | 26.7 | 30.3 | 49.9 | 61.3 | 84.0 | 41.6 | 61.4 |
| GTE-en-MLM | 41.4 | 34.3 | 44.4 | 48.2 | 69.3 | 85.6 | 44.9 | 71.4 |
| ModernBERT | 41.6 | 27.4 | 44.0 | 51.3 | 80.2 | 88.4 | 56.4 | 73.6 |

**Modelos large:** la tabla de la información disponible aparece truncada; solo se muestran las filas iniciales (BERT y RoBERTa), sin los resultados completos de ModernBERT-large. En el texto de la model card se indica que ModernBERT-large queda en segundo lugar en GLUE, solo por detrás de Deberta-v3-large, y que alcanza resultados state-of-the-art en recuperación de código sobre CodeSearchNet y StackQA. No hay datos de benchmarks específicos del checkpoint `lester-kuhic/mossy-ModernBERT-large`.

## Requisitos de hardware

- VRAM estimada para inferencia: con 395,9 millones de parámetros, en bfloat16/fp16 el requisito es de unos 0,8 GB de pesos más el overhead de activaciones; con secuencias largas de 8192 tokens y atención sin Flash Attention, el consumo puede crecer notablemente.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para batch pequeño en fp16; para throughput alto o secuencias de 8192 tokens, A100, H100, L40S o RTX 4090 son adecuadas. En GPUs con soporte Ampere o superior se recomienda instalar `flash-attn` para activar Flash Attention 2, tal como indica la model card.
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4060, RTX 4070, RTX 4090 y GPUs con 4-8 GB de VRAM para inferencia en batch 8 o menor y contextos moderados.
- Opciones de despliegue: `transformers` (>= 4.48.0) con `AutoModelForMaskedLM` o pipeline `fill-mask`; exportación a ONNX Runtime para CPU; integración con servidores de inferencia tipo TGI o vLLM (aunque su soporte de modelos encoder-only es limitado); llama.cpp no aplica al no existir conversión GGUF oficial.
- Latencia y throughput estimados: no disponible en la información proporcionada. Con Flash Attention 2 y bfloat16 cabe esperar latencias bajas para secuencias cortas, pero estos datos no están publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GLUE | BEIR (DPR) | BEIR (ColBERT) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| mossy-ModernBERT-large (este repo) | 395,9 M | 8192 | no disponible a nivel de repo (derivado de ModernBERT-large) | no disponible a nivel de repo | no disponible a nivel de repo | Apache-2.0 | Hugging Face (0 descargas) |
| ModernBERT-large (Answer.AI / LightOn) | 395 M | 8192 | segundo tras DeBERTa-v3-large en GLUE | no disponible (tabla truncada) | no disponible (tabla truncada) | Apache-2.0 | Hugging Face oficial |
| ModernBERT-base | 149 M | 8192 | 88,4 | 41,6 | 51,3 | Apache-2.0 | Hugging Face oficial |
| BERT-base | 110 M | 512 | 84,7 | 38,9 | 49,0 | Apache-2.0 (original) | Amplia disponibilidad |
| GTE-en-MLM (base) | no disponible | no disponible | 85,6 | 41,4 | 48,2 | no disponible | Hugging Face |
| NomicBERT (base) | no disponible | no disponible | 84,0 | 41,0 | 49,9 | no disponible | Hugging Face |

Frente a BERT-base, ModernBERT-base mejora en BEIR, MLDR, GLUE y, sobre todo, en recuperación de código (CSN 56,4 frente a 41,2; SQA 73,6 frente a 59,5). Frente a GTE-en-MLM, ModernBERT-base es superior en NLU y código, aunque GTE-en-MLM lidera MLDR out-of-domain y MLDR in-domain en DPR. La comparación directa contra ModernBERT-large oficial requiere los datos completos de la fila large, que no figuran por truncamiento en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: al ser un modelo entrenado solo con inglés y código, su comportamiento en otros idiomas es pobr; se espera sesgo hacia contenidos anglosajones y hacia código de lenguajes dominantes.
- Riesgo de alucinación: en fill-mask el modelo puede predecir tokens plausibles pero incorrectos, especialmente en dominios especializados o en huecos ambiguos. No debe usarse como fuente de conocimiento sin validación.
- Limitaciones de contexto: aunque el contexto nativo es de 8192 tokens, la eficiencia y la calidad degradan en entradas muy largas frente a ventanas estándar de 512.
- Licencia: Apache-2.0 permite uso comercial con atribución y sin garantías; conviene conservar el fichero de licencia del repositorio.
- Repositorio no verificado: `lester-kuhic/mossy-ModernBERT-large` tiene 0 descargas, 0 likes y fue creado el 28 de diciembre de 2026. El tamaño del repositorio (7,5 GB) es notablemente superior al esperado para un checkpoint de ~1 GB en bfloat16, lo que sugiere la inclusión de múltiples formatos (pytorch, onnx, safetensors). Se recomienda contrastar checksums con el ModernBERT-large oficial de Answer.AI antes de usar en producción.
- Modelo MLM, no generativo: no debe usarse como generador de texto libre ni como agente conversacional.
- No dispone de mecanismos de seguridad (RLHF, filtros de contenido) por su naturaleza encoder-only.
- La documentación de la model card menciona explícitamente Flash Attention 2 como recomendación de eficiencia; sin ella, el rendimiento en contextos largos puede caer de forma significativa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lester-kuhic/mossy-ModernBERT-large
- ModernBERT-large oficial: https://huggingface.co/answerdotai/ModernBERT-large
- ModernBERT-base oficial: https://huggingface.co/answerdotai/ModernBERT-base
- Blog de lanzamiento de ModernBERT: https://huggingface.co/blog/modernbert
- Pre-print arXiv: https://arxiv.org/abs/2412.13663
- Answer.AI: https://answer.ai
- LightOn: https://lighton.ai
