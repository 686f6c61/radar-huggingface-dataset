# allenai/olmOCR-2-7B-1025-FP8

## Resumen

olmOCR-2-7B-1025-FP8 es la version cuantizada en FP8 del modelo olmOCR-2-7B-1025, desarrollado por el Allen Institute for AI (Ai2). Se trata de un modelo vision-lenguaje especializado en la extraccion de texto a partir de documentos PDF renderizados como imagenes, con especial enfasis en contenido cientifico complejo: ecuaciones matematicas, tablas, escaneos antiguos y maquetacion multicolumna. El modelo parte de Qwen2.5-VL-7B-Instruct como base y ha sido afinado especificamente para la tarea de OCR de alta fidelidad.

La relevancia de este modelo radica en su capacidad para convertir documentos PDF en texto estructurado (Markdown con metadatos YAML) a escala de millones de documentos, superando las limitaciones de las herramientas OCR tradicionales en contenido no textual como formulas y tablas. La version FP8 mantiene practicamente identicas las puntuaciones del modelo original en olmOCR-bench (82,4 frente a 82,3 de media global) mientras reduce los requisitos de memoria, lo que facilita su despliegue en infraestructura mas modesta.

El modelo esta pensado para integrarse en el toolkit olmOCR, que gestiona el renderizado de paginas, la rotacion automatica y los reintentos. Con licencia Apache 2.0 y 8.292 millones de parametros, se posiciona como una alternativa open source a servicios propietarios de OCR para pipelines de procesamiento documental a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (Qwen2.5-VL) |
| Parametros totales | 8.292.166.656 (8,29 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (compressed-tensors, generada con llmcompressor) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con transformers |

## Arquitectura y entrenamiento

El modelo se basa en Qwen2.5-VL-7B-Instruct, un transformer multimodal que procesa imagenes y texto conjuntamente. Sobre esta base, Ai2 realizo un ajuste fino supervisado (SFT) utilizando el dataset olmOCR-mix-1025, disenado especificamente para tareas de OCR documental. Posteriormente se aplico un entrenamiento de refuerzo con GRPO (Group Relative Policy Optimization) empleando el dataset olmOCR-synthmix-1025, con el objetivo de mejorar el rendimiento en ecuaciones matematicas, tablas y casos de OCR particularmente dificiles.

La version FP8 se genero mediante llmcompressor, una herramienta de compresion por cuantizacion. El modelo espera como entrada una unica imagen de documento renderizada de forma que su dimension mas larga sea de 1288 pixeles, acompanada de un prompt que incluye metadatos del documento (generado automaticamente por el toolkit olmOCR). La salida es texto estructurado con un encabezado YAML que indica idioma principal, validez de rotacion, correccion de rotacion y presencia de tablas o diagramas.

## Capacidades

- Extraccion de texto de imagenes de documentos PDF con salida en Markdown estructurado.
- Reconocimiento de ecuaciones matematicas complejas, potenciado mediante entrenamiento con RL (GRPO).
- Extraccion de tablas y preservacion de su estructura.
- Deteccion y correccion de rotacion de pagina (campos `is_rotation_valid` y `rotation_correction` en la salida).
- Identificacion de presencia de tablas y diagramas en la pagina.
- Manejo de maquetacion multicolumna y documentos con texto pequeno.
- Procesamiento de escaneos antiguos y documentos de baja calidad.
- Deteccion del idioma principal del documento.
- Generacion de metadatos YAML junto al contenido extraido.
- No se menciona soporte de tool calling ni de agentes multi-paso en la informacion disponible.
- Capacidad multilingue limitada: el modelo esta etiquetado unicamente para ingles.

## Casos de uso

- Digitalizacion masiva de articulos cientificos: el modelo extrae texto, formulas y tablas de PDFs de arXiv y publicaciones academicas, integrándose en el toolkit olmOCR con vLLM para procesar millones de documentos. Su entrenamiento especifico en contenido cientifico lo hace adecuado para preservar notacion matematica que los OCR tradicionales pierden.
- Conversion de escaneos historicos a texto: gracias a su capacidad de detectar y corregir rotacion, puede procesar documentos escaneados antiguos con orientaciones incorrectas, generando texto limpio con metadatos de la correccion aplicada.
- Construccion de corpus de entrenamiento: permite convertir grandes colecciones de PDF en texto estructurado utilizable como dataset para entrenar otros modelos de lenguaje, con la ventaja de preservar tablas y formulas en formato Markdown.
- Extraccion de tablas financieras o tecnicas: el modelo identifica y transcribe tablas manteniendo su estructura, lo que facilita su posterior parseo y carga en bases de datos o hojas de calculo.
- Indexacion y busqueda documental: al generar texto con metadatos YAML (idioma, tipo de contenido), los resultados pueden alimentar sistemas RAG o motores de busqueda que necesiten texto limpio y estructurado a partir de archivos PDF.
- Archivado digital de documentacion administrativa: organizaciones con grandes volumenes de documentos escaneados pueden usar el modelo para convertir sus archivos a texto buscable, aprovechando la licencia Apache 2.0 para uso comercial.
- Procesamiento de literatura cientifica para revisiones sistematicas: investigadores pueden extraer automaticamente contenido de cientos de papers, incluyendo ecuaciones y tablas, para su analisis posterior.

## Benchmarks y rendimiento

Resultados en olmOCR-bench usando el pipeline olmOCR v0.4.0:

| Categoria | olmOCR-2-7B-1025 | olmOCR-2-7B-1025-FP8 |
|---|---|---|
| ArXiv | 82,9 | 83,0 |
| Old Scans Math | 82,1 | 82,3 |
| Tables | 84,3 | 84,9 |
| Old Scans | 48,3 | 47,7 |
| Headers and Footers | 95,7 | 96,1 |
| Multi column | 84,3 | 83,7 |
| Long tiny text | 81,4 | 81,9 |
| Base | 99,7 | 99,7 |
| Overall | 82,3 ± 1,1 | 82,4 ± 1,1 |

La cuantizacion FP8 no degrada el rendimiento de forma apreciable; las diferencias entre ambas versiones estan dentro del margen de error. No se han publicado en la informacion disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 10,1 GB en FP8, por lo que se necesitan aproximadamente 10-12 GB de VRAM solo para los pesos, mas memoria adicional para el procesador de vision y las activaciones (estimacion orientativa de 14-18 GB en total para inferencia comoda).
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para inferencia en FP8. Una RTX 3090 (24 GB) tambien deberia ser suficiente.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB de VRAM como la RTX 4090 o RTX 3090, en formato FP8.
- Opciones de despliegue: el modelo esta disenado para usarse con el toolkit olmOCR, que emplea vLLM para inferencia eficiente a escala. Tambien es compatible con transformers (clase `Qwen2_5_VLForConditionalGeneration`) y aparece etiquetado para text-generation-inference y endpoints compatibles.
- Latencia y throughput: no se han publicado cifras concretas en la informacion disponible. El toolkit olmOCR esta optimizado para procesar millones de documentos con vLLM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| olmOCR-2-7B-1025-FP8 | 8,29 mil millones | no disponible | OCR documental (Qwen2.5-VL afinado) | Apache 2.0 | Hugging Face |
| olmOCR-2-7B-1025 | 8,29 mil millones | no disponible | OCR documental (version sin cuantizar) | Apache 2.0 | Hugging Face |
| Qwen2.5-VL-7B-Instruct | 7 mil millones (aprox.) | no disponible | Vision-lenguaje general | Apache 2.0 | Hugging Face |

La comparacion principal es con su modelo base sin cuantizar (mismo rendimiento, mayor huella de memoria) y con Qwen2.5-VL-7B-Instruct, del que hereda la arquitectura pero sin el ajuste especifico para OCR. No se dispone en la informacion proporcionada de comparaciones con otros modelos especializados en OCR como Nougat, GOT-OCR o Donut.

## Limitaciones y advertencias

- El modelo esta etiquetado unicamente para ingles; su rendimiento en otros idiomas no esta documentado y podria degradarse notablemente.
- El apartado "Old Scans" del benchmark muestra la puntuacion mas baja (47,7 en FP8), lo que indica dificultades con escaneos antiguos de baja calidad en comparacion con otras categorias.
- El modelo espera una unica imagen por pagina renderizada a 1288 pixeles en su dimension mas larga; desviarse de este formato puede afectar a la calidad de la extraccion.
- El uso optimo requiere el toolkit olmOCR, que gestiona el renderizado, la rotacion y los reintentos; el prompting manual puede dar resultados inferiores.
- Riesgo de alucinacion inherente a los modelos de lenguaje: puede generar texto que no aparece en el documento original, especialmente en regiones de baja legibilidad.
- La licencia Apache 2.0 permite uso comercial, pero la model card menciona que el modelo esta destinado a investigacion y educacion conforme a la politica de uso responsable de Ai2; conviene revisar dicha politica antes de desplegarlo en produccion.
- No se dispone de informacion sobre sesgos especificos del modelo en la documentacion proporcionada.
- Al ser una cuantizacion FP8, requiere hardware con soporte para operaciones en punto flotante de 8 bits para aprovechar sus ventajas; en GPUs sin dicho soporte el rendimiento puede no ser optimo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/allenai/olmOCR-2-7B-1025-FP8
- Modelo original sin cuantizar: https://huggingface.co/allenai/olmOCR-2-7B-1025
- Paper: https://olmocr.allenai.org/papers/olmocr.pdf
- Dataset SFT (olmOCR-mix-1025): https://huggingface.co/datasets/allenai/olmOCR-mix-1025
- Dataset RL (olmOCR-synthmix-1025): https://huggingface.co/datasets/allenai/olmOCR-synthmix-1025
- Benchmark (olmOCR-bench): https://huggingface.co/datasets/allenai/olmOCR-bench
- Codigo del toolkit: https://github.com/allenai/olmocr
- Demo: https://olmocr.allenai.org/
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
