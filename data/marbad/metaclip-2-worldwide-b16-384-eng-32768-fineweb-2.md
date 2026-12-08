# MarBad/metaclip-2-worldwide-b16-384-eng-32768-fineweb-2

## Resumen

MarBad/metaclip-2-worldwide-b16-384-eng-32768-fineweb-2 es una variante con vocabulario recortado del modelo multimodal MetaCLIP 2 Worldwide B/16 a 384 píxeles, desarrollado originalmente por Meta (Facebook). El autor del derivado, MarBad, ha reducido el vocabulario del tokenizador de texto a 32.768 tokens seleccionados por frecuencia sobre el corpus fineweb-2, manteniendo intactos el resto de pesos del modelo base. El objetivo es disponer de un codificador de texto más compacto sin alterar las representaciones para los textos que quedan cubiertos por el nuevo vocabulario.

Se trata de un modelo de alineación imagen-texto (contrastivo, estilo CLIP) con arquitectura transformer de dos torres: un codificador visual tipo ViT-B/16 a resolución 384 y un codificador de texto. El checkpoint publicado contiene 141.392.896 parámetros en formato safetensors y ocupa 0,6 GB en el repositorio, lo que refleja la reducción de tamaño respecto al modelo base tras el recorte del vocabulario (la matriz de embeddings de texto es la parte que se elimina parcialmente).

La relevancia de esta ficha es acotada: no es un modelo nuevo entrenado desde cero, sino un experimento de destilación de vocabulario sobre un CLIP de segunda generación. Resulta útil para quienes necesiten embeber texto con un tokenizador más pequeño en entornos con restricciones de memoria o para estudiar el impacto del recorte de vocabulario en tareas de recuperación multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de dos torres (ViT-B/16 visual + codificador de texto), contrastivo tipo CLIP |
| Parametros totales | 141.392.896 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponibles (solo safetensors en el repo) |
| Idiomas soportados | no disponibles (el vocabulario se recorta sobre fineweb-2, de cobertura multilingue, pero la model card no declara idiomas) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base facebook/metaclip-2-worldwide-b16-384 es un CLIP de segunda generación con backbone visual ViT-B/16 a 384 píxeles y un codificador de texto transformer, entrenado de forma contrastiva sobre pares imagen-texto a gran escala con la metodología MetaCLIP 2 (curado de datos a partir de CLIP y recetas de filtrado multilingüe). El derivado de MarBad no reentrena el modelo: aplica un recorte de vocabulario al tokenizador de texto, conservando 32.768 tokens seleccionados por frecuencia de aparición en fineweb-2, y ajusta en consecuencia la matriz de embeddings de texto. El resto de pesos permanece idéntico al modelo base.

La model card afirma que los textos íntegramente cubiertos por el nuevo vocabulario producen exactamente los mismos vectores que la base. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO (en un modelo contrastivo de este tipo no es lo habitual). Tampoco se detalla el procedimiento exacto de remapeo de índices del tokenizador ni si se realizó algún ajuste fino posterior al recorte.

## Capacidades

- Codificación de imágenes y de texto en un espacio compartido para similitud imagen-texto (zero-shot classification, retrieval).
- Búsqueda y recuperación multimodal imagen-texto y texto-imagen.
- Clasificación zero-shot mediante prompts de texto.
- Generación de embeddings visuales y textuales para pipelines de búsqueda semántica.
- El recorte de vocabulario reduce el coste del codificador de texto para textos cubiertos por el nuevo vocabulario.
- No se documentan capacidades de tool calling, agentes, visión generativa, audio ni modo de razonamiento; no es un modelo generativo de lenguaje.
- Cobertura multilingüe: no declarada explícitamente en la model card; el recorte se basa en fineweb-2, corpus con presencia multilingüe, pero no se garantiza el comportamiento en idiomas distintos del inglés.

## Casos de uso

- Búsqueda semántica de imágenes en catálogos: usar el codificador visual para indexar imágenes y el de texto recortado para las consultas, reduciendo el coste de memoria del lado texto en un motor de búsqueda interno.
- Clasificación zero-shot de imágenes: definir clases mediante prompts de texto y asignar etiquetas sin entrenamiento adicional, útil en moderación de contenido o etiquetado de datasets.
- Filtrado y deduplicación de datasets multimodales: calcular similitudes imagen-texto para descartar pares mal alineados antes de entrenar otros modelos.
- Recuperación aumentada (RAG) sobre documentos con figuras: indexar capturas y descripciones con embeddings compartidos para responder consultas que mezclan texto e imagen.
- Prototipado de sistemas de recomendación visual: comparar la similitud entre la descripción de un producto y su fotografía para validar el emparejamiento.
- Investigación sobre compresión de vocabulario: servir como checkpoint de referencia para medir la degradación de rendimiento al recortar el tokenizador de un CLIP, comparándolo con el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 0,6 GB en safetensors (fp32/fp16 según pesos); en fp16 se puede ejecutar con menos de 1 GB de VRAM para el modelo, más el espacio de activaciones según el tamaño de lote.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para lotes pequeños; RTX 3060/4060 o superiores son suficientes. Para lotes grandes o indexación masiva, A100/H100 o RTX 4090 aceleran el throughput.
- Cabe holgadamente en GPU de consumo: sí, en cualquier GPU moderna con 4 GB o más.
- Opciones de despliegue: transformers (carga directa de safetensors), ONNX Runtime tras exportación, y frameworks de búsqueda vectorial que integren codificadores CLIP (por ejemplo, integraciones tipo open_clip o sentence-transformers si el tokenizador recortado es compatible). No se documenta soporte específico de vLLM, llama.cpp ni Ollama, que no están orientados a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-b16-384-eng-32768-fineweb-2 | 141.392.896 | no disponible | no disponible | Variante con vocabulario recortado a 32.768 tokens |
| facebook/metaclip-2-worldwide-b16-384 | mayor que el derivado (vocabulario completo) | no disponible | no disponible en la información | Modelo base original de Meta |
| CLIP ViT-B/32 (OpenAI) | ~151 M | 77 tokens de texto | MIT (según versión) | Referencia clásica de alineación imagen-texto, resolución menor |
| SigLIP base (Google) | ~203 M (ViT-B) | no disponible | Apache 2.0 (según versión) | Alternativa contrastiva con pérdida sigmoide |

La comparación de rendimiento cuantitativo no está disponible: no se han publicado métricas para el derivado ni se dispone de resultados del modelo base en la información proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario puede degradar el rendimiento en textos que contengan tokens eliminados; la model card solo garantiza equivalencia exacta para textos íntegramente cubiertos por el nuevo vocabulario.
- No se documenta la licencia del derivado; antes de uso comercial debe verificarse la licencia del modelo base facebook/metaclip-2-worldwide-b16-384 y la del checkpoint publicado.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria del comportamiento real del checkpoint.
- No se especifican idiomas soportados ni el impacto del recorte en idiomas distintos del inglés.
- Como modelo contrastivo, no genera texto: no debe usarse para tareas generativas ni de razonamiento.
- Riesgo de sesgos heredados del corpus de entrenamiento del modelo base (pares imagen-texto de internet), no evaluado en esta variante.
- No hay información sobre calibración, robustez ante dominios desplazados ni evaluación de alucinación (no aplica en sentido estricto a un modelo de embeddings, pero sí el riesgo de falsos positivos en similitud).
- La fecha de creación del repositorio (2026-12-08) y la ausencia de documentación adicional aconsejan tratar el checkpoint como experimental.

## Enlaces

- Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-b16-384-eng-32768-fineweb-2
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-b16-384
- Corpus fineweb-2 (referencia del recorte de vocabulario): no disponible enlace directo en la información proporcionada.
