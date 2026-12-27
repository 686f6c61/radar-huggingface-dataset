# artificiallouis/SYNTHSCAN-NO-v3

## Resumen

SYNTHSCAN-NO-v3 es un modelo de clasificación de texto derivado de `FacebookAI/xlm-roberta-large`, desarrollado por el usuario artificiallouis y orientado a la detección de texto generado por IA en noruego (`nb`) y noruego nynorsk (`nn`). Forma parte de la familia SYNTHSCAN, una línea de clasificadores de investigación con licencia propia (`synthscan-research`) y acceso restringido (gated) en Hugging Face.

El modelo se publica con la etiqueta `deprecated`, lo que indica que el autor lo considera obsoleto o sustituido por una versión posterior dentro de la misma familia. El repositorio ocupa aproximadamente 0,2 GB, coherente con los pesos de un encoder tipo RoBERTa large (~560 M de parámetros) en formato safetensors/PyTorch.

Su relevancia es acotada: se trata de una pieza de investigación de nicho para detección de texto sintético en lenguas escandinavas, con cero descargas y cero likes en el momento de la consulta, y sin resultados de benchmarks publicados. La ficha se redacta con la información disponible y marca explícitamente los datos ausentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (fine-tuning de `FacebookAI/xlm-roberta-large`) |
| Parametros totales | No disponible en la información proporcionada (el modelo base XLM-RoBERTa large tiene ~560 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base XLM-RoBERTa large soporta hasta 512 tokens; no confirmado para este fine-tuning) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Noruego bokmål (`nb`) y noruego nynorsk (`nn`) |
| Licencia | `synthscan-research` (licencia propia, etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors, PyTorch |

## Arquitectura y entrenamiento

El modelo es un clasificador de texto secuencial basado en el encoder XLM-RoBERTa large, fine-tuneado para una tarea de clasificación binaria o multiclase orientada a la detección de texto generado por IA (`ai-text-detection`). Los tags indican también la referencia a `intfloat/multilingual-e5-large` como modelo base adicional, lo que sugiere que el autor pudo usar embeddings de E5 en la construcción del pipeline o del dataset, aunque no se detalla el papel exacto de ese componente.

No se ha publicado información sobre el volumen de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO (poco habitual en clasificadores de este tipo) ni innovaciones técnicas específicas. El modelo no usa decodificación especulativa ni mecanismos de atención lineal: es un encoder estándar con cabeza de clasificación. La etiqueta `deprecated` sugiere que el autor ha abandonado su mantenimiento en favor de versiones posteriores de la familia SYNTHSCAN.

## Capacidades

- Clasificación de texto para detección de contenido generado por IA.
- Soporte limitado a dos variedades del noruego: bokmål (`nb`) y nynorsk (`nn`).
- Pipeline de Hugging Face: `text-classification`.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta modo de razonamiento (thinking mode), visión ni audio.
- No se documentan capacidades multilingües más allá de las dos lenguas declaradas, pese a que el modelo base XLM-RoBERTa es multilingüe.
- No es un modelo generativo: no produce texto, solo etiquetas o puntuaciones de clasificación.

## Casos de uso

- Moderación de contenido en plataformas editoriales noruegas: el clasificador puede etiquetar textos sospechosos de haber sido generados por IA antes de su publicación, aprovechando su especialización en `nb` y `nn`.
- Filtrado de reseñas y comentarios en foros: aplicar el modelo sobre flujos de texto entrante para marcar automáticamente contribuciones sintéticas y priorizar la revisión humana.
- Investigación académica sobre detección de texto sintético en lenguas de bajos recursos: el modelo sirve como línea base o punto de comparación en estudios sobre detectores para noruego.
- Auditoría de datasets: comprobar si un corpus noruego contiene muestras generadas por IA antes de usarlo para entrenar otros modelos, evitando contaminación de datos.
- Detección en entornos educativos: evaluar trabajos escritos en noruego para señalar posibles usos no declarados de asistentes generativos.
- Construcción de pipelines de análisis de medios: integrar el clasificador como etapa de preprocesado en sistemas que miden la proporción de contenido sintético en un corpus periodístico noruego.
- Nota: al estar marcado como `deprecated` y con acceso restringido, estos usos deben considerarse exploratorios y no aptos para producción sin validación adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 2,2 GB para los pesos de un encoder de ~560 M de parámetros; en fp16/bf16, aproximadamente 1,1 GB, más el overhead de activaciones.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM es suficiente; tarjetas como RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque para un encoder de este tamaño una GPU consumer es más que suficiente.
- Cabe holgadamente en GPU consumer (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU para cargas por lotes moderadas.
- Opciones de despliegue: `transformers` con pipeline `text-classification`, TorchServe, o exportación a ONNX. No se ha confirmado compatibilidad con vLLM, llama.cpp u Ollama (no son adecuados para un encoder de clasificación).
- Latencia y throughput: no disponibles; para un encoder de ~560 M en GPU moderna se espera un throughput alto (cientos o miles de documentos por segundo), pero no hay mediciones publicadas para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Acceso |
|---|---|---|---|---|---|
| SYNTHSCAN-NO-v3 | No disponible (~560 M por herencia de XLM-R large) | No disponible | Detección de texto IA en `nb`/`nn` | `synthscan-research` | Restringido (gated) |
| FacebookAI/xlm-roberta-large | ~560 M | 512 tokens | Representaciones multilingües (base) | MIT | Abierto |
| intfloat/multilingual-e5-large | ~560 M | 512 tokens | Embeddings multilingües | MIT | Abierto |
| Detectores de texto IA en inglés (p. ej. OpenAI RoBERTa detector, no listado aquí) | ~125-355 M | 512 tokens | Detección en inglés | Variable | Variable |

No se dispone de comparativas de rendimiento publicadas para SYNTHSCAN-NO-v3 frente a otros detectores. La comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Modelo marcado como `deprecated` por el autor: no se recomienda su uso en producción ni su integración en sistemas nuevos.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita su adopción y reproducibilidad.
- Licencia `synthscan-research`: restringe el uso comercial; hay que revisar los términos exactos antes de cualquier despliegue.
- Cobertura lingüística muy limitada: solo noruego bokmål y nynorsk, lo que descarta su uso en castellano u otras lenguas.
- Sin benchmarks publicados: no hay evidencia cuantitativa de precisión, recall ni tasa de falsos positivos.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y falsos negativos en la clasificación, con impacto en moderación automática.
- Sesgos desconocidos: al no documentarse el dataset de entrenamiento, no se pueden evaluar sesgos por dominio, género o registro.
- Sin mantenimiento ni soporte del autor: cero descargas y cero likes indican una adopción nula.
- No apto para tareas generativas ni para clasificación fuera de las dos lenguas declaradas.

## Enlaces

- Hugging Face: https://huggingface.co/artificiallouis/SYNTHSCAN-NO-v3
- Modelo base XLM-RoBERTa large: https://huggingface.co/FacebookAI/xlm-roberta-large
- Modelo base multilingual-e5-large: https://huggingface.co/intfloat/multilingual-e5-large
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información proporcionada.
