# artificiallouis/SYNTHSCAN-NO-v4.2

## Resumen

SYNTHSCAN-NO-v4.2 es un clasificador de texto afinado (fine-tune) sobre XLM-RoBERTa-large, desarrollado por el usuario artificiallouis y publicado en Hugging Face bajo el identificador `artificiallouis/SYNTHSCAN-NO-v4.2`. Su propósito declarado es la detección de texto generado por IA ("ai-text-detection") en noruego, cubriendo las variantes bokmål (`nb`) y nynorsk (`nn`). El modelo se distribuye con la librería MLX de Apple, lo que indica que está orientado a inferencia en hardware Apple Silicon.

Se trata de un artefacto de investigación marcado explícitamente como **deprecated** en sus etiquetas, con 0 descargas y 0 likes en el momento de la consulta. El repo ocupa 2,3 GB, un tamaño coherente con los pesos en precisión completa de XLM-RoBERTa-large (~560 M parámetros) más artefactos auxiliares. El acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de poder descargarlo.

Su relevancia es limitada por el estado de deprecación y por la licencia `synthscan-research`, que restringe el uso a investigación. Resulta útil únicamente como referencia histórica o como base para experimentos de detección de texto sintético en lenguas escandinavas, no como componente de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa-large como modelo base) |
| Parametros totales | ~560 M (heredados de XLM-RoBERTa-large; cifra estimada, no publicada en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Noruego bokmål (`nb`), noruego nynorsk (`nn`) |
| Licencia | `synthscan-research` (licencia "other", orientada a investigación) |
| Formato de pesos | safetensors (repo con librería MLX; pesos PyTorch también citados en tags) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de `FacebookAI/xlm-roberta-large`, un encoder transformer multilingüe de la familia RoBERTa con vocabulario SentencePiece y ~560 M de parámetros. La tarea es de clasificación de texto (pipeline `text-classification`), presumiblemente con una cabeza de clasificación binaria o multiclase para distinguir texto humano de texto generado por IA. Los tags mencionan también `intfloat/multilingual-e5-large` como modelo base adicional, lo que sugiere que el pipeline pudo incorporar embeddings de e5 en alguna fase de entrenamiento o evaluación, aunque la model card no detalla cómo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas. La etiqueta `mlx` indica que los pesos se han convertido para ejecutarse con el framework MLX de Apple, pero no se documenta el proceso de conversión ni si existen versiones equivalentes en formatos estándar de PyTorch.

## Capacidades

- Clasificación de texto para detección de contenido generado por IA en noruego (bokmål y nynorsk).
- Salida de etiquetas de clasificación (probablemente probabilidades por clase; no se detalla el esquema exacto).
- Soporte multilingüe limitado a las dos variantes del noruego declaradas en los tags.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta modo de razonamiento (thinking) ni etiquetas think.

## Casos de uso

- Moderación de contenido en plataformas noruegas: el modelo puede clasificar textos enviados por usuarios para marcar posibles generaciones automáticas, aprovechando su especialización en bokmål y nynorsk.
- Investigación académica sobre detección de texto sintético: sirve como baseline o punto de comparación en estudios sobre detección de IA en lenguas escandinavas.
- Auditoría de medios digitales: clasificación por lotes de artículos o comentarios para estimar la proporción de contenido generado por IA en un corpus noruego.
- Filtrado de datasets de entrenamiento: eliminar muestras sintéticas de corpus noruegos antes de usarlos para entrenar otros modelos.
- Experimentación con MLX en Apple Silicon: al distribuirse en formato MLX, permite probar pipelines de clasificación localmente en Mac sin GPU dedicada.
- Evaluación de robustez de detectores: usado como referencia para medir cómo evolucionan los detectores frente a generadores más recientes en noruego.
- Docencia y formación: ejemplo práctico de fine-tuning de XLM-RoBERTa para una tarea de clasificación específica de bajo recurso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por el tamaño del repo (2,3 GB) y el backbone XLM-RoBERTa-large (~560 M parámetros), la inferencia en fp32 requeriría aproximadamente 2,2-2,5 GB de memoria, y en fp16/bf16 alrededor de 1,1-1,3 GB (estimación orientativa, no confirmada).
- GPU recomendadas: no disponible; al distribuirse en MLX, el objetivo principal es Apple Silicon (M1/M2/M3/M4). Para PyTorch, cualquier GPU con >=4 GB de VRAM sería suficiente en fp16.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 4 GB o más (GTX 1650, RTX 3050, RTX 4060, etc.), aunque no está verificado.
- Opciones de despliegue: MLX (librería declarada); para PyTorch, vLLM, TGI o llama.cpp no están confirmados como soportados, dado que es un encoder de clasificación y no un modelo generativo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|
| SYNTHSCAN-NO-v4.2 | ~560 M (XLM-RoBERTa-large) | No disponible | nb, nn | `synthscan-research` | Deprecated, gated |
| FacebookAI/xlm-roberta-large | ~560 M | 512 tokens | 100 idiomas | MIT | Activo, público |
| intfloat/multilingual-e5-large | ~560 M | 512 tokens | 100 idiomas | MIT | Activo, público |
| Detectores de IA multilingües genéricos (p. ej. basados en RoBERTa) | Variable | Variable | Variable | Variable | No disponible como referencia concreta |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparación se limita a parámetros, contexto, idiomas y licencia.

## Limitaciones y advertencias

- El modelo está etiquetado como **deprecated** por el propio autor; no se recomienda su uso en nuevos proyectos.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede bloquear despliegues automatizados.
- Licencia `synthscan-research`: restringe el uso comercial o lo condiciona a investigación; es imprescindible revisar los términos antes de cualquier uso en producción.
- Solo cubre noruego (`nb`, `nn`); no se ha validado para otros idiomas, incluido el español.
- No hay datos publicados de benchmarks, calibración, tasas de falsos positivos/negativos ni evaluación de sesgos.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas (falsos positivos sobre texto humano o falsos negativos sobre texto sintético), especialmente frente a generadores más recientes.
- No se documenta la longitud máxima de entrada soportada; asumiendo XLM-RoBERTa-large, cabría esperar 512 tokens, pero no está confirmado.
- El repo ocupa 2,3 GB, lo que sugiere artefactos adicionales no descritos en la model card.
- La presencia simultánea de `mlx` y `safetensors`/`pytorch` en los tags no garantiza que ambas versiones de pesos estén realmente incluidas y funcionen; conviene verificar el contenido del repo tras aceptar las condiciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/artificiallouis/SYNTHSCAN-NO-v4.2
- Modelo base XLM-RoBERTa-large: https://huggingface.co/FacebookAI/xlm-roberta-large
- Modelo base adicional citado: https://huggingface.co/intfloat/multilingual-e5-large
- Librería MLX: https://github.com/ml-explore/mlx
