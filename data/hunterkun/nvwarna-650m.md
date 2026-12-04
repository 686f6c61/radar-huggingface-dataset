# hunterkun/NvwaRNA-650M

## Resumen

Nüwa.RNA-650M es un checkpoint de 650 millones de parámetros del modelo fundacional de RNA Nüwa.RNA, presentado en NeurIPS 2026 por el autor Kun Huang y colaboradores (SAIS-LifeScience). Se trata de un encoder-only basado en la arquitectura FlexBERT (`FlexBertForMaskedLM`) que se pre-entrena con un marco de pre-entrenamiento multinivel guiado por estructura, integrando la estructura secundaria del RNA mediante enmascaramiento dual, sesgo de atención estructural con ruido y un objetivo de denoising estructural.

El modelo resuelve un problema clásico en bioinformática: obtener representaciones útiles de secuencias de RNA sin depender de herramientas externas de plegado en tiempo de inferencia. En inferencia, Nüwa.RNA-650M acepta únicamente la secuencia cruda de RNA (sin necesidad de un plegador externo), lo que simplifica su integración en pipelines de análisis genómico.

Es relevante ahora porque los modelos fundacionales de proteínas y ácidos nucleicos están desplazando a los enfoques basados en features hechos a mano en tareas de estructura secundaria, predicción funcional y anotación. Nüwa.RNA ofrece una ventana de contexto de 1.024 nucleótidos, tokenización por nucleótido único y licencia Apache-2.0, lo que facilita su uso comercial y su fine-tuning en tareas downstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FlexBERT encoder (`FlexBertForMaskedLM`), RoPE, RMSNorm |
| Parametros totales | 650.552.336 (~650M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 nucleotidos (max sequence length) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32 safetensors) |
| Idiomas soportados | no aplica (modelo de secuencias biologicas de RNA) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP32) |
| Capas | 33 |
| Hidden size | 1.280 |
| Cabezas de atencion | 20 |
| FFN intermediate size | 5.120 |
| Patron de atencion | Hibrido: local (ventana 128) + global (cada 3 capas) |
| Tokenizacion | Nucleotido unico (A, C, G, U/T, N) |
| Precision | FP32 |
| Tamano del repo | 2,6 GB |
| Descargas | 27 |
| Likes | 0 |

## Arquitectura y entrenamiento

Nüwa.RNA-650M es un transformer encoder-only de 33 capas con hidden size de 1.280, 20 cabezas de atención y FFN de 5.120, construido sobre FlexBERT. Emplea RoPE como codificación posicional y RMSNorm como normalización. El patrón de atención es híbrido: atención local con ventana de 128 nucleótidos combinada con atención global cada 3 capas, lo que reduce el coste computacional manteniendo acceso a dependencias de largo alcance dentro de la ventana de 1.024 tokens.

El pre-entrenamiento se guía por estructura secundaria de RNA mediante tres mecanismos: enmascaramiento dual de doble granularidad, sesgo de atención estructural con ruido (noisy structural attention bias) y un objetivo de denoising estructural. El modelo se entrenó con precisión FP32 y los pesos se distribuyen en safetensors. No se detalla en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO (no aplicables a un encoder de fill-mask). En CUDA con `flash-attn >= 2.5.7` el modelo usa FlashAttention-2 automáticamente; sin esa librería o en CPU recurre a PyTorch SDPA.

## Capacidades

- Generación de representaciones contextuales de secuencias de RNA (embeddings por posición y pooled por secuencia).
- Fill-mask sobre secuencias de RNA: predicción de nucleótidos enmascarados.
- Análisis de estructura secundaria zero-shot a partir de mapas de atención por capa (`output_attentions=True`).
- Fine-tuning downstream para tareas de clasificación, regresión y anotación sobre RNA.
- Procesamiento por lotes con padding y truncado hasta 1.024 nucleótidos.
- Inferencia sin herramienta externa de plegado: acepta secuencia cruda.
- Soporte de atención eficiente vía FlashAttention-2 en GPU CUDA.
- No soporta tool calling, function calling, agentes, visión, audio ni capacidades multilingües (no aplica a un modelo de secuencias biológicas).

## Casos de uso

- Predicción de estructura secundaria de RNA: el modelo permite extraer mapas de atención por capa para análisis zero-shot de apareamientos de bases, sin necesidad de ejecutar un plegador externo como ViennaRNA o RNAfold.
- Anotación funcional de transcritos: fine-tuning de la cabeza de clasificación sobre embeddings pooled (1280 dimensiones) para predecir familias de RNA no codificante, tipo de RNA o localización subcelular.
- Detección de variantes de impacto estructural: comparar embeddings de una secuencia wild-type frente a una mutante puntual para priorizar variantes que alteran la estructura secundaria en estudios de genómica clínica.
- Búsqueda y agrupamiento de secuencias de RNA: usar los embeddings pooled como features para clustering, deduplicación o búsqueda por similitud semántica en bases de datos de RNA (por ejemplo, Rfam o RNAcentral).
- Pre-entrenamiento de modelos downstream en biología sintética: usar Nüwa.RNA-650M como inicialización para tareas de diseño de RNA (aptámeros, riboswitches, guías CRISPR) con datasets pequeños, aprovechando el pre-entrenamiento estructural.
- Filtrado de calidad en pipelines de secuenciación: puntuar secuencias candidatas por plausibilidad estructural mediante la pérdida de fill-mask o la coherencia de las atenciones, como paso de control de calidad en librerías de RNA-seq.
- Investigación en interpretabilidad de modelos biológicos: analizar las cabezas de atención y las capas para estudiar cómo el modelo codifica motivos estructurales (hairpins, stems, loops) sin supervisión explícita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 2,6-3 GB solo para pesos, más activaciones y caché KV según longitud de secuencia y batch (estimación orientativa; no confirmada por el autor).
- GPU recomendadas: A100, H100, L40S o RTX 4090 para lotes grandes y secuencias de 1.024 nucleótidos; cualquier GPU con al menos 8 GB de VRAM debería manejar inferencia en lotes pequeños.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y superiores, en FP32 o convertido a FP16/BF16.
- Opciones de despliegue: transformers con `trust_remote_code=True`; FlashAttention-2 para inferencia sin padding en CUDA; SDPA como fallback en CPU. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables directamente a un encoder de fill-mask).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nüwa.RNA-650M | ~650M | 1.024 nt | FlexBERT encoder, atencion hibrida | Apache-2.0 | Hugging Face (hunterkun/NvwaRNA-650M) |
| Nüwa.RNA-1.6B | ~1.6B | no disponible | FlexBERT encoder | Apache-2.0 | Hugging Face (hunterkun/NvwaRNA-1.6B) |
| RNA-FM | ~100M | no disponible | BERT encoder | no disponible | Hugging Face / GitHub |
| RiNALMo | ~650M | no disponible | Transformer encoder | no disponible | Hugging Face / GitHub |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparación se limita a parámetros, contexto, licencia y disponibilidad. El checkpoint hermano Nüwa.RNA-1.6B es la alternativa natural dentro de la misma familia para tareas que requieran mayor capacidad.

## Limitaciones y advertencias

- Modelo encoder-only de fill-mask: no genera texto libre ni mantiene conversaciones; no debe evaluarse como un LLM.
- Ventana de contexto limitada a 1.024 nucleótidos; secuencias más largas requieren truncado o segmentación, lo que puede romper dependencias estructurales de largo alcance.
- Tokenización por nucleótido único: secuencias muy largas consumen muchos tokens y aumentan el coste de atención.
- Riesgo de sobreajuste a la distribución de entrenamiento: el rendimiento en familias de RNA poco representadas (por ejemplo, RNA modificados o estructuras no canónicas) no está documentado.
- No se detalla la composición del dataset de entrenamiento, por lo que no se pueden evaluar sesgos de representación taxonómica o funcional.
- Pesos publicados en FP32: el repositorio ocupa 2,6 GB; para despliegue en producción conviene convertir a FP16/BF16 y validar que no se degrada la calidad de las representaciones.
- Requiere `trust_remote_code=True` por el código personalizado (`custom_code`), lo que implica ejecutar código del autor; conviene auditar el repositorio antes de usarlo en producción.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre exactitud biológica; los resultados deben validarse experimentalmente.
- El modelo se presenta en NeurIPS 2026; a fecha de la ficha tiene 27 descargas y 0 likes, por lo que la validación por la comunidad es aún muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/hunterkun/NvwaRNA-650M
- Checkpoint 1.6B: https://huggingface.co/hunterkun/NvwaRNA-1.6B
- Paper (NeurIPS 2026): https://neurips.cc/virtual/2026/poster/155495
- Código: https://github.com/SAIS-LifeScience/NvwaRNA
- Contacto: huangkun@sais.org.cn
