# lion-ai/Radstral-1B

## Resumen

Radstral-1B es un modelo de embeddings multimodales especializado en imagen médica radiológica, desarrollado por lion-ai. Parte del modelo base mistralai/Mistral-Multimodal-Embed-1B y se ha afinado mediante aprendizaje contrastivo (etiqueta mistral_contrastive) para alinear representaciones de imágenes de radiología (radiografía de tórax, TC y RM) con texto clínico en inglés, español y polaco. Su tarea principal es la extracción de características y la clasificación de imágenes zero-shot, lo que permite recuperar o etiquetar estudios radiológicos sin entrenamiento específico por tarea.

Con 1.241.620.225 parámetros totales y un repositorio de 5,0 GB en formato safetensors, el modelo se posiciona en la franja de los 1B, lo que lo hace viable en hardware de gama alta consumer con cuantización. Su relevancia actual radica en la escasez de modelos de embeddings abiertos y multilingües orientados específicamente al dominio radiológico, un nicho donde la mayoría de las soluciones son propietarias o monolingües en inglés.

El modelo está publicado bajo licencia Apache 2.0, pero el acceso en Hugging Face es restringido (gated): es necesario aceptar las condiciones del autor antes de descargar los pesos. No se han publicado resultados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Mistral-Multimodal-Embed-1B), afinado con aprendizaje contrastivo |
| Parametros totales | 1.241.620.225 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; se asume compatibilidad con cuantizaciones estándar de transformers, sin confirmar) |
| Idiomas soportados | Inglés, español, polaco |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (custom_code, requiere transformers) |

## Arquitectura y entrenamiento

Radstral-1B se construye sobre mistralai/Mistral-Multimodal-Embed-1B, un modelo de embeddings multimodales de ~1,2B parámetros. El afinado se realizó con una estrategia de aprendizaje contrastivo (mistral_contrastive) sobre un corpus propio de imágenes radiológicas y texto clínico, según indican los datasets referenciados lion-ai/Radstral-1B-Train y lion-ai/Radstral-1B-Eval. El objetivo es que las representaciones de imágenes (radiografía de tórax, TC, RM) queden alineadas en el mismo espacio vectorial que sus descripciones textuales, habilitando recuperación cruzada imagen-texto y clasificación zero-shot.

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron etapas de RLHF o DPO. El modelo incluye código personalizado (custom_code), por lo que la carga requiere confiar en la implementación del autor o revisar el código remoto antes de ejecutarlo. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Extracción de características (feature extraction) de imágenes radiológicas: radiografía de tórax, tomografía computarizada (TC) y resonancia magnética (RM).
- Generación de embeddings multimodales imagen-texto en un espacio compartido, aptos para búsqueda y recuperación semántica.
- Clasificación de imágenes zero-shot mediante similitud con prompts textuales.
- Soporte multilingüe en inglés, español y polaco para las consultas de texto asociadas a las imágenes.
- Integración con la librería transformers y pipeline zero-shot-image-classification.
- No se documenta soporte de tool calling, function calling, agentes ni modos de razonamiento multi-paso; es un modelo de embeddings, no generativo conversacional.

## Casos de uso

- Búsqueda de estudios radiológicos por texto: indexar embeddings de radiografías, TC y RM y recuperar los estudios más similares a una consulta clínica en inglés, español o polaco, aprovechando el espacio vectorial compartido.
- Etiquetado zero-shot de hallazgos: clasificar imágenes de tórax o TC frente a un conjunto de etiquetas textuales (por ejemplo, "derrame pleural", "neumotórax") sin reentrenar, útil para triaje preliminar.
- Organización de archivos PACS: agrupar y deduplicar estudios por similitud visual-semántica para facilitar la gestión de grandes volúmenes de imagen médica.
- Filtrado y curaduría de datasets: detectar duplicados o casos atípicos comparando embeddings dentro de un corpus de entrenamiento o validación.
- Sistemas de recuperación aumentada (RAG) sobre informes radiológicos: combinar el embedding de la imagen con el texto del informe para construir índices multimodales consultables.
- Investigación multilingüe: permitir que investigadores hispanohablantes o polacos consulten corpus de imagen médica etiquetados originalmente en inglés sin traducción manual.
- Preanotación asistida: generar candidatos de etiqueta para que radiólogos revisen, reduciendo el tiempo de anotación en proyectos de aprendizaje supervisado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): en torno a 5 GB solo para pesos, más memoria para activaciones; en fp16/bf16 aproximadamente 2,5 GB de pesos.
- En cuantización de 8 bits se estima alrededor de 1,3 GB de pesos; en 4 bits, en torno a 0,7 GB, aunque no se confirma compatibilidad oficial con dichas cuantizaciones.
- GPU recomendadas: A100 o H100 para lotes grandes y throughput alto; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16 con lotes moderados.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más de VRAM en fp16; en 4-8 bits podría ejecutarse en GPUs de 6 GB.
- Opciones de despliegue: transformers (requerido por custom_code); no se confirma soporte en vLLM, llama.cpp, Ollama ni TGI, dado que es un modelo de embeddings con código personalizado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Acceso |
|---|---|---|---|---|---|
| Radstral-1B | 1,24B | No disponible | Radiología multimodal (X-ray, TC, RM) | Apache 2.0 | Gated |
| Mistral-Multimodal-Embed-1B (base) | ~1B | No disponible | Embeddings multimodales generales | No disponible | No disponible |
| CLIP / BiomedCLIP | ~0,1-0,4B | 77 tokens (CLIP) | Imagen médica general (BiomedCLIP) | MIT / Apache según variante | Abierto |

La comparación con CLIP y BiomedCLIP es orientativa: BiomedCLIP está especializado en imagen biomédica pero principalmente en inglés y con arquitectura más pequeña; Radstral-1B añade multilingüismo (es, pl) y un enfoque específico en radióloga. No se dispone de datos de rendimiento comparativo para cuantificar diferencias.

## Limitaciones y advertencias

- Modelo de acceso restringido (gated): es obligatorio aceptar las condiciones en Hugging Face antes de descargar los pesos.
- Incluye código personalizado (custom_code): revisar el código remoto antes de cargar el modelo para evitar ejecución de código no auditado.
- Es un modelo de embeddings, no generativo: no produce texto libre ni respuestas conversacionales; su uso está limitado a representaciones vectoriales y clasificación por similitud.
- Riesgo de alucinación en el sentido de falsos positivos en clasificación zero-shot: las etiquetas predichas pueden no corresponder a hallazgos reales y no deben usarse como diagnóstico sin validación clínica.
- Sesgos potenciales derivados del corpus de entrenamiento (composición demográfica, equipos y protocolos de imagen no documentados), que pueden degradar el rendimiento en poblaciones o centros distintos.
- Cobertura lingüística limitada a inglés, español y polaco; otras lenguas no están soportadas oficialmente.
- No apto para uso clínico directo sin validación regulatoria; la licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el cumplimiento normativo sanitario recae en el implementador.
- Sin benchmarks publicados: la calidad real frente a alternativas no está cuantificada, lo que dificulta la comparación objetiva en producción.
- Longitud de contexto no documentada: no se puede garantizar el manejo de informes clínicos largos en la parte textual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lion-ai/Radstral-1B
- Modelo base: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B
- Dataset de entrenamiento: https://huggingface.co/datasets/lion-ai/Radstral-1B-Train
- Dataset de evaluación: https://huggingface.co/datasets/lion-ai/Radstral-1B-Eval
