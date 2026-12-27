# Lucasgitguy-co/LvW-Embed

## Resumen
LvW-Embed es un modelo de embeddings multimodal publicado por el usuario Lucasgitguy-co, obtenido al reentrenar el codificador de visión de EmbeddingGemma 2 (google/embeddinggemma-2) para que lea el texto presente dentro de imágenes. El resultado es un modelo de la familia sentence-transformers con 744.371.512 parámetros que proyecta texto e imagen a un espacio común de 768 dimensiones, de modo que una búsqueda por palabras encuentra con más frecuencia páginas escaneadas, capturas de pantalla, diapositivas o carteles que contienen ese texto.

La propuesta técnica es conservadora en lo que respecta al texto: los pesos de texto y audio son exactamente los de EmbeddingGemma 2 y no se han tocado, por lo que un índice de texto existente sigue siendo válido y los vectores de imagen caen en el mismo espacio vectorial. Solo se ha reentrenado el codificador visual, destilando desde dos profesores: Granite Embedding 748M vision r2 (para texto renderizado y páginas) y Mistral Multimodal Embed 1B (para fotografías con texto).

Su relevancia práctica radica en la recuperación documental visual (ViDoRe, OCR de documentos, búsqueda sobre archivos escaneados) con un modelo de tamaño medio y licencia Apache 2.0. La propia model card advierte de que la puerta de publicación (release gate) fijada antes del entrenamiento no se superó: la mejora media en OCR quedó justo por debajo del objetivo de +5 y el rendimiento en ViDoRe cayó en el presupuesto de 560 tokens por imagen.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificador de texto tipo transformer más codificador de visión reentrenado (base: EmbeddingGemma 2, derivado de Gemma 2), con proyección a espacio vectorial común de 768 dimensiones |
| Parámetros totales | 744.371.512 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible de forma explícita; existen conversiones ONNX, OpenVINO y GGUF publicadas por el autor |
| Idiomas soportados | Multilingüe (etiqueta `multilingual`; los conjuntos OCR de evaluación cubren 17 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; además ONNX, OpenVINO y GGUF |

## Arquitectura y entrenamiento
LvW-Embed parte de google/embeddinggemma-2 y conserva intactos los pesos de texto y audio, sustituyendo únicamente el codificador de visión. El entrenamiento del nuevo codificador visual emplea destilación desde dos profesores: Granite Embedding 748M vision r2 (representación multi-vector, especializado en documentos) para texto renderizado y páginas, y Mistral Multimodal Embed 1B para fotografías que contienen texto. Los datos declarados incluyen `wikimedia/wikipedia`, `google/docci` y `lmms-lab-encoder/TextCaps`.

El modelo soporta presupuestos variables de tokens de imagen (soft tokens por imagen): 280 por defecto y 560 para páginas completas, configurables mediante `image_processor.max_soft_tokens`. El texto emplea las mismas plantillas que EmbeddingGemma 2 (`SearchQuery`, `Document` y otras definidas en `config_sentence_transformers.json`), y los vectores pueden truncarse a 512, 256 o 128 dimensiones con `truncate_dim`. No se indica en la información disponible si se aplicaron fases de RLHF o DPO.

## Capacidades
- Generación de embeddings multimodales: texto, imagen y audio comparten espacio vectorial de 768 dimensiones.
- Recuperación visual de documentos (visual document retrieval) y similitud entre frases e imágenes.
- OCR implícito: reconocimiento funcional del texto dentro de imágenes para búsqueda por palabras.
- Búsqueda e indexación de texto multilingüe (mismas capacidades y plantillas que EmbeddingGemma 2).
- Compatibilidad con índices de texto preexistentes de EmbeddingGemma 2 sin reindexar.
- Reducción de dimensionalidad configurable (512, 256, 128) para ahorro de memoria y almacenamiento.
- Integración directa con `sentence-transformers` (similaridad, codificación por lotes, normalización de embeddings).
- Extracción de características de imagen (`image-feature-extraction`) y de características generales (`feature-extraction`).
- No dispone de tool calling, agentes ni razonamiento multi-paso: no es un modelo generativo.

## Casos de uso
- Búsqueda sobre archivos escaneados: indexar facturas, contratos o formularios escaneados y recuperar la página que contiene un número de referencia o una fecha concretos, usando los 560 tokens de imagen para páginas completas.
- Gestión documental empresarial: crear un índice unificado donde convivan documentos de texto y diapositivas o PDF renderizados a imagen, aprovechando que los vectores de imagen reutilizan el espacio de EmbeddingGemma 2.
- Atención al cliente sobre capturas: localizar la captura de pantalla o el recorte de conversación que contiene una queja o un código de error, con la búsqueda introducida en lenguaje natural.
- Catalogación de archivo fotográfico con rótulos: dominios como carteles, señalética o fotos de producto con texto, alineando imágenes con descripciones textuales mediante los mismos prompts del modelo base.
- Recuperación aumentada para pipelines RAG multimodales: alimentar un sistema de recuperación que combine chunks de texto y páginas visuales, con vectores reducidos a 512 o 256 dimensiones para optimizar almacenamiento.
- Indexación de tablas y figuras de artículos: ViDoRe ArxivQA es uno de los conjuntos donde el modelo mejora sobre la base (66,69 frente a 63,93 nDCG@5 a 560 tokens), útil para buscar tablas dentro de artículos científicos.
- Despliegue en entornos sin GPU: gracias a las conversiones ONNX, OpenVINO y GGUF se puede ejecutar la inferencia en CPU para tareas de indexación por lotes fuera de línea.
- Procesos de deduplicación y similitud de documentos por contenido visual: comparar imágenes y textos en el mismo espacio para detectar páginas duplicadas o versiones de un mismo formulario.

## Benchmarks y rendimiento
Resultados declarados por el autor en la model card (no verificados). Presupuesto en soft tokens por imagen; los conjuntos OCR son 400 renders reservados en 17 idiomas; ViDoRe corresponde a los subconjuntos de test v1 con consulta simple y nDCG@5.

| Test | EmbeddingGemma 2 @280 | LvW-Embed @280 | EmbeddingGemma 2 @560 | LvW-Embed @560 |
|---|---:|---:|---:|---:|
| Líneas simples, query → image R@1 | 99,75 | 99,75 | 99,50 | 99,50 |
| Párrafos, query → image R@1 | 83,75 | 93,00 | 85,00 | 92,75 |
| Páginas completas, query → image R@1 | 54,00 | 55,25 | 62,75 | 69,75 |
| Páginas completas, query → image R@5 | 82,25 | 87,75 | 87,50 | 93,50 |
| Páginas completas, image → su texto R@1 | 91,00 | 95,25 | 95,75 | 95,75 |
| ViDoRe DocVQA nDCG@5 | 35,31 | 34,55 | 36,34 | 31,75 |
| ViDoRe InfoVQA nDCG@5 | 75,43 | 71,52 | 79,46 | 72,66 |
| ViDoRe ArxivQA nDCG@5 | 56,82 | 64,73 | 63,93 | 66,69 |
| ViDoRe TabFQuAD nDCG@5 | 85,49 | 89,02 | 88,25 | 87,05 |
| TextCaps val, text → image R@1 | 95,50 | 96,10 | no ejecutado | no ejecutado |
| TextCaps val, image → text R@1 | 94,90 | 95,90 | no ejecutado | no ejecutado |
| COCO 1k, text → image R@1 | 75,76 | 72,78 | no ejecutado | no ejecutado |
| COCO 1k, image → text R@1 | 87,80 | 89,60 | no ejecutado | no ejecutado |
| DOCCI 1k, text → image R@1 | 99,20 | 99,00 | no ejecutado | no ejecutado |
| DOCCI 1k, image → text R@1 | 98,60 | 98,80 | no ejecutado | no ejecutado |
| OCR medio, query → image R@1 | 79,17 | 82,67 | 82,42 | 87,33 |
| ViDoRe medio nDCG@5 | 63,26 | 64,95 | 67,00 | 64,54 |

Puerta de publicación fijada antes del entrenamiento (según el autor):

| Criterio | Objetivo | Resultado | Estado |
|---|---|---|---|
| OCR query→image R@1 (280) | ≥ base + 5 (84,17) | 82,67 | Fallido |
| OCR query→image R@1 (560) | ≥ base + 5 (87,42) | 87,33 | Fallido |
| ViDoRe nDCG@5 medio (280) | ≥ base (63,26) | 64,95 | Superado |
| ViDoRe nDCG@5 medio (560) | ≥ base (67,00) | 64,54 | Fallido |
| COCO 1k @280 | ≥ base - 1 (80,78) | 81,19 | Superado |
| TextCaps val @280 | ≥ base (95,20) | 96,00 | Superado |

No hay otros resultados de benchmarks en la información proporcionada. Se reportan asimismo las métricas de ViDoRe individuales con la etiqueta "nDCG@5, release gate FAILED" en el model-index del Hub.

## Requisitos de hardware
- No se publican cifras oficiales de VRAM ni de latencia en la información disponible.
- Estimación orientativa por tamaño (744,4 M de parámetros, no cifra oficial): en fp16 los pesos ocupan aproximadamente 1,5 GB, más el sobrecoste de activaciones y del procesador de imagen; en cuantización de 8 bits, del orden de 0,8 GB de pesos; en 4 bits, alrededor de 0,4 GB.
- El autor ejecutó toda la evaluación comparativa en un Apple M4 con el mismo código para ambos modelos, lo que indica que el modelo funciona en hardware de consumo con aceleración integrada.
- Con las cifras estimadas, cabe con holgura en GPU de consumo como RTX 3060, RTX 4060, RTX 4070 o RTX 4090, incluso en fp16 si se dispone de 4 GB o más de VRAM; las cuantizaciones GGUF permiten ejecución en CPU.
- Opciones de despliegue: `sentence-transformers` (referencia del autor), y formatos ONNX, OpenVINO y GGUF publicados para inferencia en CPU/GPU; no se mencionan soporte específico de vLLM ni TGI, orientados a modelos generativos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LvW-Embed | 744,4 M | No disponible | OCR medio R@1: 82,67 (@280) / 87,33 (@560); ViDoRe medio nDCG@5: 64,95 / 64,54 | Apache 2.0 | HF: safetensors, ONNX, OpenVINO, GGUF |
| google/embeddinggemma-2 (base) | No disponible en la información | No disponible | OCR medio R@1: 79,17 / 82,42; ViDoRe medio nDCG@5: 63,26 / 67,00 | No indicada en la información | HF: safetensors |
| Granite Embedding 748M vision r2 | ~748 M (según nombre) | No disponible | No disponible; usado como profesor de destilación | No indicada en la información | HF |
| Mistral Multimodal Embed 1B | ~1 B (según nombre) | No disponible | No disponible; usado como profesor de destilación | No indicada en la información | HF |

Nota: la comparativa con EmbeddingGemma 2 es directa porque LvW-Embed deriva de él y ambos se evaluaron con el mismo código y hardware.

## Limitaciones y advertencias
- La puerta de publicación falló: la ganancia media en OCR quedó justo por debajo del objetivo (+5) en ambos presupuestos (82,67 frente a 84,17 a 280 tokens; 87,33 frente a 87,42 a 560) y el ViDoRe medio a 560 tokens bajó de 67,00 a 64,54.
- Regresiones en recuperación documental: ViDoRe DocVQA cae de 36,34 a 31,75 nDCG@5 a 560 tokens y de 35,31 a 34,55 a 280; ViDoRe InfoVQA cae de 75,43 a 71,52 a 280 y de 79,46 a 72,66 a 560. No es apto como sustituto directo en tareas de QA documental visual.
- Regresión en COCO 1k text→image R@1 (75,76 a 72,78 a 280 tokens): el reentrenamiento del codificador visual penaliza parte de la alineación imagen-texto genérica.
- El texto y el audio se toman intactos de EmbeddingGemma 2, por lo que sus sesgos, riesgos de alucinación en la representación y limitaciones idiomáticas se heredan sin cambios.
- Riesgo de alucinación: no aplica como modelo generativo; el riesgo se traslada a la recuperación de documentos incorrectos cuando el texto renderizado es de baja calidad o muy pequeño.
- El autor no ha verificado los resultados (métricas marcadas como `verified: false`); las cifras proceden de su propio banco de pruebas en un único equipo (Apple M4).
- La longitud de contexto, los tipos de cuantización y el detalle del dataset de entrenamiento no están documentados en la información disponible.
- Licencia Apache 2.0: permite uso comercial y modificación siempre que se mantengan los avisos de atribución y la declaración de cambios; conviene revisar también las condiciones del modelo base si estas son más restrictivas.
- La model card se publica con muy pocas descargas (58) y sin "likes", lo que sugiere un nivel de validación comunitario mínimo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/LvW-Embed
- Conversión ONNX: https://huggingface.co/Lucasgitguy-co/LvW-Embed-ONNX
- Conversión OpenVINO: https://huggingface.co/Lucasgitguy-co/LvW-Embed-OpenVINO
- Conversión GGUF: https://huggingface.co/Lucasgitguy-co/LvW-Embed-GGUF
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Profesor de destilación (documentos): https://huggingface.co/ibm-granite/granite-embedding-748m-vision-r2
- Profesor de destilación (fotografías con texto): https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B
