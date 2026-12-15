# EIDORA/CLIP_ViTB32_Multimodal

## Resumen

EIDORA/CLIP_ViTB32_Multimodal es un paquete ONNX que reúne los dos codificadores de CLIP ViT-B/32 (codificador de imagen y codificador de texto) y los combina mediante la operación `normalized_mean` de EIDORA para producir un único vector de 512 dimensiones por cada par imagen-texto. El modelo base es `openai/clip-vit-base-patch32`, fijado a la revisión `b97b0100e55e367c057773c2a614676470b0d575`, y el paquete está orientado a la extracción de características multimodales dentro del ecosistema EIDORA (versión mínima 0.2.0; la model card menciona también la 0.3.3 en una nota).

El problema que resuelve es la representación conjunta de un ítem a partir de su imagen y su descripción textual, útil para catálogos, búsqueda multimodal y agrupación de elementos emparejados. La fusión se realiza normalizando cada vector componente, promediándolos y normalizando de nuevo el resultado, de modo que la similitud entre elementos se calcula con similitud coseno sobre vectores L2-normalizados.

El paquete se distribuye en formato ONNX (opset 17) con un tamaño de repositorio de 0,6 GB, licencia no especificada en la información disponible y 94 descargas en el momento de la consulta. No se declaran idiomas soportados ni resultados de benchmarks propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-B/32: transformer de imagen (ViT-B/32) y transformer de texto |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 77 tokens de texto; imagen preparada a 224 x 224 píxeles |
| Tipos de cuantizacion | no disponible (el paquete se distribuye en ONNX; no se detallan variantes cuantizadas) |
| Idiomas soportados | no disponibles (el entrenamiento del checkpoint original está centrado en inglés) |
| Licencia | no disponible |
| Formato de pesos | ONNX (opset 17) |
| Dimension de embedding | 512 (un vector por par imagen-texto) |
| Fusion | EIDORA `normalized_mean`: normalizar, promediar y normalizar |
| Pooling | Proyección CLS de imagen y proyección end-of-text de texto |
| Comparacion | Normalización L2 y similitud coseno |
| Version del paquete | 0.2.0 |
| Version minima de EIDORA | 0.2.0 (la model card menciona 0.3.3 en una nota) |
| Execution providers declarados | CUDA, CoreML, CPU |
| Tamano del repositorio | 0,6 GB |

## Arquitectura y entrenamiento

El paquete contiene dos codificadores independientes: el transformer de imagen de CLIP ViT-B/32 y el transformer de texto de CLIP. La imagen se prepara redimensionando el lado corto a 224 píxeles, aplicando un recorte central de 224 x 224 con interpolación bicúbica, formato NCHW y redondeo de truncado en el resize; los píxeles se reescalan por 0,00392156862745098 y se normalizan con media `[0.48145466, 0.4578275, 0.40821073]` y desviación estándar `[0.26862954, 0.26130258, 0.27577711]`. El texto se tokeniza con el tokenizer CLIP empaquetado en `tokenizer/`, con padding y truncado a la derecha a 77 tokens, tokens especiales añadidos y sin prefijo ni sufijo automáticos.

Los tensores de entrada son `pixel_values` (float32, `[batch, 3, 224, 224]`) para imagen e `input_ids` y `attention_mask` (int64, `[batch, 77]`) para texto; ambos codificadores producen un tensor `embedding` float32 de `[batch, 512]`. La fusión `normalized_mean` normaliza cada vector componente, los promedia y normaliza el resultado, de modo que el vector final queda en la esfera unidad y se compara con similitud coseno.

Ambos componentes comparten el checkpoint CLIP original, entrenado conjuntamente con supervisión contrastiva sobre 400 millones de pares imagen-texto de internet, con sesgo hacia el inglés. La model card indica que el corpus completo no se publicó y que su composición a nivel de ítem no puede verificarse; no se declara fine-tuning adicional sobre datos emparejados para el paso de fusión de EIDORA.

## Capacidades

- Extracción de embeddings multimodales: genera un vector de 512 dimensiones por par imagen-texto combinando ambos codificadores.
- Extracción unimodal: si solo se selecciona una modalidad, EIDORA utiliza únicamente el codificador correspondiente (imagen o texto).
- Representación de ítems con imagen y descripción: pensado para elementos emparejados, como fotografías con notas de catálogo.
- Comparación por similitud coseno sobre vectores L2-normalizados.
- Procesamiento por lotes: los tensores de entrada admiten dimensión `batch`.
- Soporte de múltiples formatos de imagen: JPEG, PNG, BMP, GIF, TIFF y WebP; se lee el primer fotograma o página, se aplica la orientación almacenada, se convierte a RGB y se compone la transparencia sobre negro por defecto.
- Soporte de documentos de texto UTF-8 (y UTF-16/UTF-32 con BOM); Markdown, HTML, XML, CSV, JSON y JSONL se leen literalmente como documentos completos, sin eliminar marcado ni seleccionar columnas.
- Controles ajustables de preparación: modo de resize, interpolación, posición de recorte, tamaño del lado corto y fondo de transparencia en imagen; lado de truncado en texto.
- No es un modelo generativo: no produce texto, etiquetas, subtítulos ni OCR; solo representaciones vectoriales.
- No dispone de tool calling, modo agente, razonamiento multi-paso ni capacidades de visión generativa.

## Casos de uso

- Catálogos de producto con imagen y ficha: cada producto se representa con un único vector de 512 dimensiones calculado a partir de su fotografía y su descripción; la búsqueda y el agrupamiento se hacen por similitud coseno sobre ese vector combinado.
- Búsqueda multimodal en inventarios: para consultar un catálogo con una imagen y un texto de referencia, se genera el embedding combinado de la consulta y se compara con los vectores de los ítems almacenados.
- Deduplicación de fichas: ítems con imagen y descripción muy similares producen vectores cercanos, lo que permite detectar duplicados o casi duplicados en un catálogo antes de publicarlo.
- Agrupamiento y exploración de colecciones: proyectar los vectores combinados para organizar lotes de fotografías con notas asociadas y revisar visualmente los grupos; la model card advierte de que los grupos no implican que el texto describa correctamente la imagen.
- Enriquecimiento de pipelines de datos: generar representaciones de pares imagen-texto para alimentar un índice vectorial o un sistema de recomendación basado en similitud coseno.
- Control de calidad de descripciones: comparar el embedding combinado de un ítem con el de su imagen sola o su texto solo para detectar descripciones que se desvían del contenido visual, teniendo en cuenta que el promedio de vectores no establece consistencia factual.
- Procesamiento por lotes en servidor: el paquete ONNX con execution providers CUDA, CoreML y CPU permite ejecutar la extracción en GPU o CPU según el entorno de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 0,6 GB en disco y el paquete contiene dos codificadores ViT-B/32 en ONNX.
- GPU recomendadas: no se especifican modelos concretos; los execution providers declarados son CUDA, CoreML y CPU, y su disponibilidad depende del runtime, el sistema operativo y el hardware instalados.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; al tratarse de un ViT-B/32 en ONNX, el requisito de memoria es moderado, pero no se aportan cifras.
- Opciones de despliegue: runtime ONNX con EIDORA (versión mínima 0.2.0) y los execution providers CUDA, CoreML y CPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EIDORA/CLIP_ViTB32_Multimodal | no disponible | 77 tokens de texto; imagen 224 x 224 | ONNX (opset 17) | no disponible | Hugging Face, 94 descargas |
| openai/clip-vit-base-patch32 | no disponible | 77 tokens de texto; imagen 224 x 224 | no disponible en la información | no disponible en la información | Hugging Face (checkpoint base) |
| Otras alternativas multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es con el checkpoint base `openai/clip-vit-base-patch32`, del que este paquete deriva y al que añade la fusión `normalized_mean` de EIDORA y el empaquetado ONNX. No se dispone de datos de rendimiento ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El promedio de los vectores de imagen y texto no establece consistencia factual entre ambos: un texto ambiguo o una descripción que no corresponda a la imagen puede producir un embedding engañoso.
- Los sesgos de los datos de entrenamiento de CLIP (400 millones de pares de internet, centrados en inglés) afectan a los resultados; la composición completa del corpus no se ha publicado.
- El texto se trunca a 77 tokens por la derecha; las descripciones más largas se cortan sin aviso más allá del truncado.
- Las imágenes se recortan a 224 x 224 desde el centro tras redimensionar el lado corto; el recorte puede eliminar contenido relevante.
- Los documentos de texto se leen literalmente como documentos completos: no se elimina marcado ni se seleccionan columnas, por lo que hay que exportar una descripción por fichero.
- Se rechazan el texto vacío y los documentos de más de 2.000.000 de caracteres; se rechazan también múltiples entradas para el mismo ítem y modalidad.
- El emparejamiento de imagen y texto debe establecerse explícitamente en EIDORA; que los nombres de fichero coincidan no crea el par automáticamente.
- La licencia no está disponible en la información proporcionada, por lo que no puede confirmarse el uso comercial.
- La lista de execution providers declarados no garantiza que todos hayan sido probados en cada runtime, sistema operativo y hardware.
- El modelo no genera texto, etiquetas ni subtítulos; no debe esperarse OCR ni descripción automática de imágenes.
- No se declara fine-tuning adicional sobre datos emparejados para la fusión, por lo que el comportamiento de la combinación depende del checkpoint CLIP original.

## Enlaces

- Hugging Face: https://huggingface.co/EIDORA/CLIP_ViTB32_Multimodal
- Checkpoint base: https://huggingface.co/openai/clip-vit-base-patch32
- Revisión fijada del checkpoint base: https://huggingface.co/openai/clip-vit-base-patch32/blob/b97b0100e55e367c057773c2a614676470b0d575/README.md
- Paper de CLIP: https://proceedings.mlr.press/v139/radford21a.html
