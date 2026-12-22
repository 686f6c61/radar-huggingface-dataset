# infly/Infinity-Parser3-Preview

## Resumen

Infinity-Parser3-Preview es un modelo de vision-lenguaje (VLM) de 2B parametros especializado en parsing de documentos, desarrollado por infly. Se construye sobre el modelo base Qwen/Qwen3.5-2B mediante fine-tuning con un motor de datos sinteticos (Synthetic Data Engine 3.0) y un proceso de auto-mejora recursiva guiada por datos (Data-driven Recursive Self-Improvement, RSI). Su tarea principal es convertir imagenes de paginas de documentos (PNG/JPEG, o PDFs renderizados) en representaciones estructuradas: layout con bounding boxes, categorias de elementos, texto extraido y formato HTML/LaTeX para tablas y formulas.

El modelo se presenta como un preview temprano de la familia Infinity-Parser3, publicado para que la comunidad lo pruebe mientras se completa la version final. Su relevancia radica en que, con solo 2B parametros, lidera la tabla ParseBench-2 con una puntuacion global de 87.48, superando a modelos de hasta 35B como Infinity-Parser2-Pro (78.48) y a alternativas de 4-4.5B como OCRia-1 (85.24) y LightOnOCR-3-4B (78.38). Destaca especialmente en tablas (93.24) y visual grounding (92.47).

La arquitectura subyacente es la de Qwen3.5-2B, un transformer multimodal con soporte de entrada image-text-to-text, distribuido en formato safetensors y compatible con la libreria transformers (>=5.3.0) y qwen-vl-utils. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basada en Qwen3.5-2B |
| Parametros totales | 2.213.241.664 (~2.2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64K (segun la evaluacion en ParseBench-2) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 4.4 GB |
| Modelo base | Qwen/Qwen3.5-2B |
| Pipeline | image-text-to-text |
| Libreria | transformers (>=5.3.0), qwen-vl-utils (>=0.0.14) |
| Resolucion de imagen | min_pixels 32x64, max_pixels 4096x4096, image_patch_size 16 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura multimodal de Qwen3.5-2B, un transformer de vision-lenguaje que procesa imagenes y texto conjuntamente mediante un procesador que aplica un chat template y gestiona los inputs visuales con `process_vision_info` (image_patch_size=16). La entrada se compone de una imagen de pagina (renderizada a PNG/JPEG) y un prompt textual que describe el esquema de salida esperado; la salida es un unico objeto JSON con los elementos de layout, sus bounding boxes, categorias y contenido textual formateado en HTML o LaTeX segun corresponda.

El entrenamiento se realizo con Synthetic Data Engine 3.0 y un proceso de Data-driven Recursive Self-Improvement (RSI), tecnicas propietarias de infly orientadas a generar datos sinteticos de alta calidad y refinar iterativamente el modelo a partir de los resultados. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo soporta un modo de pensamiento controlable mediante el parametro `enable_thinking` del chat template (en los ejemplos se usa `enable_thinking=False`).

## Capacidades

- Parsing de documentos: extrae layout completo (bounding boxes, categorias como header, title, text, figure, table, formula, captions, footnotes, footer) y texto asociado a cada elemento.
- OCR y extraccion de texto: reconoce texto en imagenes de paginas, manteniendo el texto original sin traduccion.
- Formateo estructurado: genera tablas en HTML (preservando rowspan/colspan en td y th), formulas en LaTeX (inline con `$...$` y display con `$$...$$`), y texto en HTML con un conjunto restringido de etiquetas.
- Visual grounding: localiza elementos en la pagina con coordenadas [x1, y1, x2, y2] (puntuacion de 92.47 en ParseBench-2).
- Comprension de graficos y charts: puntuacion de 80.85 en la dimension Charts de ParseBench-2.
- Procesamiento de formularios: puntuacion de 88.07 en la dimension Forms.
- Orden de lectura: ordena los elementos de layout segun el orden de lectura humano.
- Conversacional: el pipeline es image-text-to-text con soporte de chat template y modo thinking desactivable.
- Multilingue limitado: soporta ingles (en) y chino (zh) segun los metadatos.
- No se menciona soporte de tool calling, function calling ni capacidades de agentes multi-paso en la informacion disponible.

## Casos de uso

- Digitalizacion de documentos financieros: el modelo puede procesar paginas de informes anuales (como el Form 10-K de Apple usado en la demo) y extraer tablas financieras en HTML estructurado, gracias a su puntuacion de 93.24 en la dimension Tables de ParseBench-2 y su capacidad de preservar rowspan/colspan.
- Extraccion de formularios: en flujos de onboarding o tramitacion administrativa, el modelo identifica campos de formulario y su contenido (puntuacion 88.07 en Forms), permitiendo convertir formularios escaneados en datos estructurados JSON.
- Conversion de PDFs a Markdown/HTML: integrado en pipelines de ingestion documental (RAG, busqueda empresarial), el modelo renderiza cada pagina como imagen y produce HTML con layout y texto, manteniendo el orden de lectura y las formulas en LaTeX.
- Procesamiento de articulos cientificos: extrae formulas en LaTeX (inline y display) y figuras con sus captions, adecuado para repositorios academicos que necesitan recuperar notacion matematica con fidelidad.
- Analisis de graficos y charts: con una puntuacion de 80.85 en Charts, el modelo puede extraer la estructura y el contenido textual de graficos en informes, aunque con menor fiabilidad que en tablas.
- Visual grounding para anotacion automatica: las coordenadas [x1, y1, x2, y2] y las categorias de layout permiten generar datasets de anotacion de documentos o alimentar sistemas de layout analysis.
- Atencion al cliente con documentos: en escenarios donde el usuario envia una factura o contrato, el modelo extrae el contenido estructurado para responder consultas, aunque su ventana de 64K y su tamano de 2B lo hacen adecuado para paginas individuales mas que para documentos completos de muchas paginas.

## Benchmarks y rendimiento

Resultados en ParseBench-2 (evaluacion con 4.317 paginas de 2.645 documentos, scorer parse-bench v2.3.0, conjunto ParseBench-2 v2.14, 4K max pixels / 64K context):

| Modelo | Parametros | Overall | Text | Formatting | Tables | Charts | Visual Grounding | Forms |
|---|---|---|---|---|---|---|---|---|
| Infinity-Parser3-Preview | 2B | 87.48 | 81.87 | 88.40 | 93.24 | 80.85 | 92.47 | 88.07 |
| OCRia-1 | 4B | 85.24 | 87.87 | 91.59 | 86.28 | 77.63 | 85.96 | 82.09 |
| KDL-Frontier-Parser-nano-v2 | 1B | 80.10 | 80.23 | 84.58 | 80.54 | 73.34 | 88.28 | 73.61 |
| Infinity-Parser2-Pro | 35B | 78.48 | 85.50 | 78.69 | 86.27 | 55.56 | 87.04 | 77.79 |
| LightOnOCR-3-4B | 4.5B | 78.38 | 84.30 | 81.44 | 78.25 | 62.83 | 84.25 | 79.20 |

Notas del autor: el overall es la media de las seis dimensiones; las puntuaciones de los baselines son las publicadas por sus autores (OCRia-1 desde su model card, el resto desde el leaderboard de ParseBench-2), por lo que las versiones del scorer pueden diferir entre filas. El modelo supera a Infinity-Parser2-Pro (35B) en 9.00 puntos overall, con la mayor ganancia en Charts (+25.29 puntos). El autor reconoce que aun va por detras de OCRia-1 en Text y Formatting.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 2.2B parametros en safetensors (repo de 4.4 GB), la inferencia en fp16/bf16 requiere aproximadamente 4.5-5 GB de VRAM, y en cuantizacion de 8 bits o 4 bits se reduce a unos 2.5-3 GB y 1.5-2 GB respectivamente (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: no disponible; por tamano, cabe en GPUs consumer como RTX 3060 12GB, RTX 4070, RTX 4090, y en GPUs de datacenter como A100 o H100.
- Cabe en consumer GPU: si, previsiblemente en cualquier GPU con 6 GB o mas de VRAM en fp16, y en GPUs de 4 GB con cuantizacion.
- Opciones de despliegue: transformers (>=5.3.0) con qwen-vl-utils (>=0.0.14), accelerate y Pillow, segun el quick start del autor; el tag del Hub indica `endpoints_compatible`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Overall ParseBench-2 | Licencia | Disponibilidad |
|---|---|---|---|---|
| Infinity-Parser3-Preview | 2B | 87.48 | Apache 2.0 | Hugging Face (preview) |
| OCRia-1 | 4B | 85.24 | no disponible | Hugging Face (llamaindex/OCRia-1) |
| KDL-Frontier-Parser-nano-v2 | 1B | 80.10 | no disponible | no disponible |
| Infinity-Parser2-Pro | 35B | 78.48 | no disponible | no disponible |
| LightOnOCR-3-4B | 4.5B | 78.38 | no disponible | no disponible |

Infinity-Parser3-Preview lidera la comparativa en overall, Tables, Charts, Visual Grounding y Forms, mientras que OCRia-1 (4B) le supera en Text (87.87 frente a 81.87) y Formatting (91.59 frente a 88.40). Frente a KDL-Frontier-Parser-nano-v2 (1B), el modelo de infly gana en todas las dimensiones salvo Visual Grounding (92.47 frente a 88.28, donde si gana; KDL obtiene 88.28). Frente a Infinity-Parser2-Pro (35B), la ganancia es de 9.00 puntos overall con 17.5 veces menos parametros.

## Limitaciones y advertencias

- Es un preview: el autor indica explicitamente que es una version temprana y que la version completa esta pendiente; no debe tratarse como un modelo final para produccion sin validacion.
- Rendimiento inferior en texto y formateo: el propio autor reconoce que va por detras de OCRia-1 en Text y Formatting, y que mejorarlos es su prioridad para el lanzamiento completo.
- Idiomas limitados: solo ingles (en) y chino (zh) segun los metadatos; no hay soporte declarado para castellano ni otros idiomas.
- Riesgo de alucinacion: como VLM generativo, puede inventar texto o estructura en documentos degradados o de baja resolucion; la salida debe validarse en pipelines criticos.
- Procesamiento pagina a pagina: el flujo de ejemplo procesa una pagina por imagen; para documentos multi-pagina hay que renderizar y procesar cada pagina por separado, lo que limita el throughput en documentos extensos.
- Comparaciones no homogeneas: las puntuaciones de los baselines provienen de distintas versiones del scorer, segun advierte el propio autor, por lo que la comparativa no es estrictamente equivalente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser un preview conviene revisar la licencia de la version final cuando se publique.
- Sin datos de cuantizacion ni de despliegue en motores de inferencia optimizados (vLLM, llama.cpp) en la informacion disponible.
- Dependencia de versiones concretas: transformers >=5.3.0 y qwen-vl-utils >=0.0.14, lo que puede requerir entornos actualizados.

## Enlaces

- Hugging Face: https://huggingface.co/infly/Infinity-Parser3-Preview
- Web del autor: https://inf.sg/
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Model card de OCRia-1 (baseline): https://huggingface.co/llamaindex/OCRia-1
- Leaderboard ParseBench-2: https://github.com/run-llama/ParseBench
- Dataset ParseBench-2: https://huggingface.co/datasets/llamaindex/ParseBench-2
- Pagina de ejemplo (Apple 10-K, pagina 23): https://huggingface.co/datasets/llamaindex/ParseBench-2/blob/main/tables/Apple%2010-k_page23.pdf
