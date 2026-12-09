# Lucasgitguy-co/LvW-Embed-GGUF

## Resumen

LvW-Embed es un modelo de embeddings multimodales derivado de google/embeddinggemma-2, desarrollado por el usuario Lucasgitguy-co. Su innovación principal consiste en sustituir el codificador visual original por uno reentrenado específicamente para leer el texto contenido en imágenes, de modo que una búsqueda por palabras clave sobre una página escaneada, una captura de pantalla, una diapositiva o un cartel devuelva la imagen correcta con mayor frecuencia. Los pesos de texto y audio permanecen intactos respecto al modelo base, por lo que un índice de texto construido con EmbeddingGemma 2 sigue siendo válido y los vectores de imagen caen en el mismo espacio de 768 dimensiones.

El modelo se distribuye en varios formatos (safetensors, ONNX, OpenVINO y GGUF) y esta ficha cubre la variante GGUF para llama.cpp. El repositorio GGUF contiene 271.002.648 parámetros en pesos de texto y un proyector visual separado (mmproj), con un tamaño total de repositorio de 2,6 GB. La licencia es Apache 2.0.

Es relevante ahora porque aborda un problema concreto de recuperación visual de documentos (visual document retrieval) y OCR semántico, un nicho donde la mayoría de los embeddings multimodales genéricos rinden peor en páginas densas. No obstante, el autor declara explícitamente que la puerta de calidad fijada antes del entrenamiento no se superó en varios criterios, lo que conviene tener en cuenta antes de adoptarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con codificador de texto (EmbeddingGemma 2) y codificador visual reentrenado; proyector multimodal separado |
| Parametros totales | 271.002.648 (pesos de texto, safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (configuración recomendada en llama-server) |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (texto); BF16 y Q8_0 (mmproj) |
| Idiomas soportados | Multilingüe (sin listado cerrado de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (también safetensors, ONNX y OpenVINO en otros repositorios) |

## Arquitectura y entrenamiento

El modelo parte de EmbeddingGemma 2 y conserva sin modificar sus pesos de texto y audio (el autor verifica que son idénticos bit a bit al modelo base). El cambio se concentra en el codificador visual, reentrenado mediante destilación de dos profesores: Granite Embedding 748M vision r2 (IBM), orientado a documentos y texto renderizado con modo multi-vector, y Mistral Multimodal Embed 1B, orientado a fotografías con texto incrustado. El resultado es un codificador visual que produce un único vector de 768 dimensiones por imagen, alineado con el espacio de embeddings de texto del modelo base.

Los datos de entrenamiento citados incluyen wikimedia/wikipedia, google/docci y lmms-lab-encoder/TextCaps. El presupuesto visual se controla mediante tokens suaves por imagen (280 o 560), configurables en llama.cpp con las banderas `--image-min-tokens` y `--image-max-tokens`; sin ellas, el modelo deriva del comportamiento probado (coseno 0,90 en una página de prueba). La integración con llama.cpp separa el modelo de texto y el proyector visual en ficheros distintos que deben cargarse conjuntamente.

## Capacidades

- Generación de embeddings de texto, imagen y audio en un espacio compartido de 768 dimensiones.
- Recuperación visual de documentos: búsqueda de texto dentro de imágenes (páginas escaneadas, capturas, diapositivas, carteles).
- OCR semántico: localización de imágenes que contienen una consulta textual dada.
- Similitud semántica de frases (sentence-similarity) y extracción de características.
- Recuperación multimodal texto-imagen e imagen-texto (TextCaps, COCO, DOCCI).
- Extracción de características de imagen (image-feature-extraction).
- Soporte multilingüe, con conjuntos de evaluación OCR en 17 idiomas.
- Compatibilidad con endpoints (tag endpoints_compatible) e integración con llama.cpp.
- No es un modelo generativo: no produce texto libre ni soporta tool calling ni razonamiento multi-paso.

## Casos de uso

- Búsqueda de texto en archivos escaneados: indexar páginas de PDF renderizadas como imágenes y recuperar la página que contiene un término o frase, aprovechando la mejora en R@1 de páginas completas (69,75 frente a 62,75 del base a 560 tokens).
- Recuperación de documentos visuales (ViDoRe): localizar la página o figura relevante en corpus de informes y artículos científicos, con mejoras destacadas en ArxivQA (66,69 frente a 63,93 nDCG@5 a 560).
- Gestión documental empresarial: buscar en capturas de pantalla, presentaciones y facturas escaneadas sin OCR previo, usando el modelo como extractor de embeddings en un pipeline de búsqueda vectorial.
- Moderación y catalogación de imágenes con texto: detectar y agrupar imágenes que contienen ciertas leyendas o marcas de agua mediante similitud de embeddings.
- Accesibilidad: generar índices de imágenes con texto para sistemas de búsqueda por voz o lectura asistida, apoyándose en el soporte multilingüe.
- Deduplicación y clustering de documentos visuales: agrupar páginas o diapositivas similares a partir de sus vectores de 768 dimensiones.
- Búsqueda multimodal en catálogos: recuperar fotografías de producto que contienen texto (etiquetas, precios) usando consultas textuales, con el presupuesto de 280 tokens recomendado para fotos.

## Benchmarks y rendimiento

Resultados medidos por el autor en un Apple M4, con el modelo safetensors. 280 y 560 son los presupuestos de tokens visuales por imagen. Los conjuntos OCR son 400 renders retenidos en 17 idiomas.

| Test | EmbeddingGemma 2 @280 | LvW-Embed @280 | EmbeddingGemma 2 @560 | LvW-Embed @560 |
|---|---:|---:|---:|---:|
| Líneas sueltas, query → image R@1 | 99,75 | 99,75 | 99,5 | 99,5 |
| Párrafos, query → image R@1 | 83,75 | 93 | 85 | 92,75 |
| Páginas completas, query → image R@1 | 54 | 55,25 | 62,75 | 69,75 |
| Páginas completas, query → image R@5 | 82,25 | 87,75 | 87,5 | 93,5 |
| Páginas completas, image → su texto R@1 | 91 | 95,25 | 95,75 | 95,75 |
| ViDoRe DocVQA nDCG@5 | 35,31 | 34,55 | 36,34 | 31,75 |
| ViDoRe InfoVQA nDCG@5 | 75,43 | 71,52 | 79,46 | 72,66 |
| ViDoRe ArxivQA nDCG@5 | 56,82 | 64,73 | 63,93 | 66,69 |
| ViDoRe TabFQuAD nDCG@5 | 85,49 | 89,02 | 88,25 | 87,05 |
| TextCaps val, text → image R@1 | 95,5 | 96,1 | no ejecutado | no ejecutado |
| TextCaps val, image → text R@1 | 94,9 | 95,9 | no ejecutado | no ejecutado |
| COCO 1k, text → image R@1 | 75,76 | 72,78 | no ejecutado | no ejecutado |
| COCO 1k, image → text R@1 | 87,8 | 89,6 | no ejecutado | no ejecutado |
| DOCCI 1k, text → image R@1 | 99,2 | 99 | no ejecutado | no ejecutado |
| DOCCI 1k, image → text R@1 | 98,6 | 98,8 | no ejecutado | no ejecutado |
| OCR media, query → image R@1 | 79,17 | 82,67 | 82,42 | 87,33 |
| ViDoRe media nDCG@5 | 63,26 | 64,95 | 67 | 64,54 |

Puerta de calidad fijada antes del entrenamiento: falló en OCR R@1 a 280 (82,67 frente a 84,17 requerido) y a 560 (87,33 frente a 87,42), y en ViDoRe a 560 (64,54 frente a 67). Pasó en ViDoRe a 280, COCO 1k, TextCaps val y en la identidad bit a bit de los pesos de texto y audio.

## Requisitos de hardware

- VRAM estimada: muy reducida. Texto en Q4_K_M ocupa 173 MB y en BF16 532 MB; el proyector visual ocupa 529 MB (Q8_0) o 937 MB (BF16). La combinación Q4_K_M + mmproj Q8_0 ronda 700 MB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100. Cabe en tarjetas con 2-4 GB de VRAM.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU (las mediciones del autor se hicieron en Apple M4).
- Opciones de despliegue: llama.cpp (llama-server con `--embedding`), y por los otros repositorios del autor también sentence-transformers, ONNX y OpenVINO. Compatible con endpoints.
- Configuración recomendada: `llama-server -m LvW-Embed-Q8_0.gguf --mmproj mmproj-LvW-Embed-Q8_0.gguf --embedding --image-min-tokens 560 --image-max-tokens 560 -c 8192 -ub 8192 -b 8192`.
- Latencia y throughput: no disponibles de forma numérica; las pruebas se ejecutaron en un Apple M4 sin cifras de latencia publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LvW-Embed (este) | 271 M (texto) + proyector visual | 8192 | Embedding multimodal con OCR reforzado | Apache 2.0 | GGUF, safetensors, ONNX, OpenVINO |
| google/embeddinggemma-2 | no disponible en la información | no disponible | Embedding multimodal base | no disponible | Hugging Face |
| ibm-granite/granite-embedding-748m-vision-r2 | 748 M | no disponible | Embedding visual multi-vector para documentos | no disponible | Hugging Face |
| mistralai/Mistral-Multimodal-Embed-1B | 1 B | no disponible | Embedding multimodal para fotos con texto | no disponible | Hugging Face |

En las pruebas del autor en L40S, EmbeddingGemma 2 @280 obtuvo 99,75 / 83,5 / 53,75 en línea/párrafo/página q→i R@1, 63,33 de ViDoRe medio, 95,5 en TextCaps t→i, 75,56 en COCO t→i y 99,3 en DOCCI t→i; Mistral Multimodal Embed 1B obtuvo 98,25 / 80,25 / 53 y 59,6 de ViDoRe medio. Los datos de Granite en esa tabla no están completos en la información disponible.

## Limitaciones y advertencias

- La puerta de calidad fijada antes del entrenamiento no se superó: la mejora media de OCR quedó por debajo del objetivo de +5 y ViDoRe cayó a 560 tokens. El autor lo declara explícitamente.
- ViDoRe DocVQA e InfoVQA empeoran respecto al base (31,75 frente a 36,34 en DocVQA a 560; 72,66 frente a 79,46 en InfoVQA a 560).
- COCO text → image R@1 baja de 75,76 a 72,78 a 280 tokens.
- Es un modelo de embeddings, no generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Requiere fijar manualmente `--image-min-tokens` y `--image-max-tokens`; sin ello los embeddings derivan del comportamiento probado.
- La cuantización Q4_K_M reduce la paridad con el modelo safetensors (coseno 0,98 en página renderizada, 0,97 en foto con texto).
- El codificador visual se entrenó con dos profesores concretos; su comportamiento fuera de los dominios cubiertos (documentos renderizados y fotos con texto) no está documentado.
- No hay información sobre sesgos demográficos, culturales o lingüísticos específicos más allá de la cobertura multilingüe de las pruebas OCR.
- Riesgo de alucinación no aplica en sentido generativo, pero la recuperación puede devolver imágenes incorrectas en dominios alejados del entrenamiento.
- Uso comercial permitido por Apache 2.0, sin restricciones adicionales declaradas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay validación independiente de los resultados.

## Enlaces

- Modelo GGUF: https://huggingface.co/Lucasgitguy-co/LvW-Embed-GGUF
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Variante safetensors: https://huggingface.co/Lucasgitguy-co/LvW-Embed
- Variante ONNX: https://huggingface.co/Lucasgitguy-co/LvW-Embed-ONNX
- Variante OpenVINO: https://huggingface.co/Lucasgitguy-co/LvW-Embed-OpenVINO
- Profesor visual (documentos): https://huggingface.co/ibm-granite/granite-embedding-748m-vision-r2
- Profesor visual (fotos): https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset DOCCI: https://huggingface.co/datasets/google/docci
- Dataset TextCaps: https://huggingface.co/datasets/lmms-lab-encoder/TextCaps
