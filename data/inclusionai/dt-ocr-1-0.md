# inclusionAI/DT-OCR-1.0

## Resumen

DT-OCR-1.0 es un modelo de reconocimiento optico de caracteres (OCR) para documentos desarrollado por Ant Digital Technologies (inclusionAI) y afinado a partir de Qwen3.5. Con 0,85 mil millones de parametros, resuelve un problema muy concreto: reconocer texto impreso, transcribir formulas matematicas a LaTeX y reconstruir la estructura de tablas complejas directamente sobre regiones recortadas de tipo `text`, `table` o `formula`.

Su relevancia actual radica en la relacion precision/tamano: alcanza 97,83 de puntuacion global en OmniDocBench v1.6 (primer puesto de la comparativa del autor) y 94,07 en Real5-OmniDocBench con un unico checkpoint de menos de 1B de parametros, lo que permite servir decenas de paginas por segundo en una sola GPU A800 (4,09 paginas/s con concurrencia 160; 6,77 paginas/s con el framework HPS).

Se distribuye bajo licencia Apache 2.0 con pesos en safetensors, admite inferencia via `transformers` (pipeline `image-text-to-text`) y vLLM, y esta pensado para combinarse con el detector de layout PP-DocLayoutV4 en el repositorio GitHub del proyecto para obtener un pipeline completo de parsing de documentos a Markdown y JSON.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text derivado de Qwen3.5 (detalles internos de atencion no disponibles) |
| Parametros totales | 852.985.920 (aproximadamente 0,85B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el ejemplo oficial usa bfloat16 o float32) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

DT-OCR-1.0 es un modelo multimodal de tipo image-text-to-text construido sobre Qwen3.5 mediante fine-tuning. El checkpoint esta especializado en tres tareas de reconocimiento a nivel de elemento, cada una activada por un prompt concreto: extraccion de texto (`Extract the text in the image.`), parsing de tablas a marcado OTSL (`Parse the table in the image into OTSL.`, con celdas `<fcel>`, `<ecel>`, `<lcel>`, `<ucel>`, `<xcel>` y saltos `<nl>`) y transcripcion de formulas a LaTeX (`Identify the formula in the image and represent it using LATEX format.`).

El uso previsto es en dos niveles: inferencia directa sobre recortes de regiones con `transformers` o vLLM, o parsing de pagina completa emparejandolo con PP-DocLayoutV4 (deteccion de regiones y orden de lectura) en el repositorio GitHub del proyecto, que exporta Markdown con tablas HTML y formulas LaTeX, ademas de JSON estructurado. El modelo admite el modo de plantilla conversacional con `enable_thinking=False` en el ejemplo oficial (etiquetas think desactivadas durante la generacion). No se han publicado en la informacion disponible datos sobre volumen de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Reconocimiento de texto impreso en imagenes, devolviendo texto plano o Markdown.
- Reconocimiento de tablas complejas con salida en marcado OTSL, convertible a HTML mediante `dtocr.postprocess.otsl.convert_otsl_to_html`.
- Reconocimiento de formulas matematicas y transcripcion a LaTeX.
- Procesamiento de imagenes de hasta 2048x2048 pixeles (el ejemplo oficial redimensiona con `thumbnail` a esa cota maxima).
- Inferencia conversacional con plantilla de chat (`apply_chat_template`) y pipeline `image-text-to-text`.
- Parsing de documento completo cuando se combina con el detector de layout PP-DocLayoutV4 en el pipeline `dtocr`, con exportacion a Markdown y JSON.
- Generacion determinista recomendada (`do_sample=False`, `max_new_tokens=16384`).
- Soporte multilingue limitado a ingles (en) y chino (zh).
- No se documentan capacidades de tool calling, agentes, vision general fuera de OCR ni audio en la informacion disponible.

## Casos de uso

- Digitalizacion masiva de archivo administrativo: con 4,09 paginas/s en una A800 a concurrencia 160 (y hasta 6,77 paginas/s con HPS), el modelo permite convertir fondos documentales escaneados a texto indexable en lotes de miles de paginas por hora.
- Extraccion de tablas financieras y contables: el prompt de tabla produce marcado OTSL que se convierte a HTML con el toolkit `dtocr`, lo que facilita volcar balanzas, facturas y estados de resultados a bases de datos estructuradas sin OCR generico con perdida de celdas.
- Conversion de articulos cientificos a LaTeX/Markdown: la transcripcion de formulas a LaTeX junto con la extraccion de texto permite reconstruir preprints y documentacion tecnica en formatos editables, combinado con PP-DocLayoutV4 para el orden de lectura.
- Pipeline RAG sobre documentos corporativos: el modelo alimenta la fase de ingesta convirtiendo PDFs en Markdown con tablas HTML y formulas LaTeX, y el JSON estructurado resultante se segmenta en trozos para un indice vectorial.
- Procesamiento de facturas y formularios en back office: al reconocer texto y tablas de forma conjunta en regiones recortadas, se pueden extraer lineas de detalle y totales para validacion automatica frente a sistemas ERP.
- Servicio OCR de alta concurrencia con vLLM: el soporte de vLLM (probado con `vllm==0.17.0`) y los datos de throughput con concurrencia 160 lo hacen adecuado para APIs de document AI con muchos usuarios simultaneos.
- Revision de documentacion tecnica con formulas (manuales de ingenieria, patentes): la salida LaTeX permite renderizado posterior y comparacion de contenido, mientras el texto se trata como Markdown convencional.
- Digitalizacion de documentacion en ingles y chino: es el unico par de idiomas soportado, por lo que encaja en entornos bilingues de comercio internacional o documentacion de proveedores asia-occidental.

## Benchmarks y rendimiento

Resultados publicados por el autor en OmniDocBench v1.6 (1.651 paginas):

| Modelo | Overall ↑ | Text Edit ↓ | Formula CDM ↑ | Table TEDS ↑ | Table TEDS-S ↑ |
|---|---:|---:|---:|---:|---:|
| DT-OCR-1.0 | 97,83 | 0,0251 | 98,90 | 97,11 | 98,75 |

Resultados publicados por el autor en Real5-OmniDocBench:

| Modelo | Overall ↑ | Text ↑ | Formula CDM ↑ | Table TEDS ↑ | Table TEDS-S ↑ |
|---|---:|---:|---:|---:|---:|
| DT-OCR-1.0 | 94,07 | 96,18 | 91,20 | 94,81 | 97,14 |

Rendimiento y precision combinados:

| Metrica | Valor |
|---|---|
| Media de los dos benchmarks (OmniDocBench v1.6 y Real5-OmniDocBench) | 95,95 |
| Throughput con vLLM, concurrencia 160, A800, inferencia sincrona | 4,09 paginas/s |
| Throughput con HPS (PaddleX High Stability Serving) | 6,77 paginas/s (media 95,94) |

Segun el autor, DT-OCR-1.0 ocupa el primer puesto en OmniDocBench v1.6 y el segundo entre 18 modelos comparados en Real5-OmniDocBench. La model card indica que DT-OCR-1.0 y PaddleOCR-VL-1.8 se evaluaron con su propio setup, mientras que las puntuaciones de los otros 16 modelos proceden de la model card de PaddleOCR-VL-1.8. No se proporcionan en la informacion disponible resultados individuales de los modelos comparados ni de benchmarks adicionales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: con 0,85B de parametros, en bfloat16 el peso ocupa aproximadamente 1,7 GB, mas la cache KV y los tensores de imagen; una GPU consumer de 8 GB deberia bastar en bfloat16, y 4-6 GB con cuantizacion de 8 o 4 bits (no se documentan checkpoints cuantizados oficiales).
- GPU recomendadas por el autor: A800 para las mediciones de throughput (4,09 paginas/s con vLLM; 6,77 paginas/s con HPS).
- Cabe en GPU consumer: si, por tamano (menos de 2 GB de pesos en bf16), en tarjetas tipo RTX 3060 8 GB o superiores; no hay datos oficiales de rendimiento en estas tarjetas.
- Opciones de despliegue: `transformers` (probado con `transformers==5.9.0`, `torch==2.10.0`, `torchvision==0.25.0`, `pillow>=10.4`), vLLM (probado con `vllm==0.17.0` y `mistral_common==1.10.0`) y el framework HPS de PaddleX para servir de alta estabilidad.
- Latencia y throughput: 4,09 paginas/s en A800 con vLLM y concurrencia 160 midiendo inferencia sincrona; 6,77 paginas/s con HPS.
- CPU: el ejemplo oficial contempla ejecucion en CPU con float32 si no hay CUDA, sin datos de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | OmniDocBench v1.6 | Real5-OmniDocBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DT-OCR-1.0 | 0,85B | no disponible | 97,83 | 94,07 | Apache 2.0 | Hugging Face, GitHub, vLLM |
| PaddleOCR-VL-1.8 | no disponible | no disponible | no disponible | evaluado por el autor de DT-OCR junto a DT-OCR-1.0; puntuacion no incluida en la informacion disponible | no disponible | Hugging Face (PaddlePaddle/PaddleOCR-VL-1.8) |
| Otros 16 modelos de Real5-OmniDocBench | no disponible | no disponible | no disponible | no disponible (puntuaciones en la model card de PaddleOCR-VL-1.8) | no disponible | no disponible |

La informacion disponible no incluye las puntuaciones numericas de los modelos comparados, solo el ranking declarado por el autor: primero en OmniDocBench v1.6 y segundo de 18 en Real5-OmniDocBench. La comparativa completa con cifras por modelo no esta disponible en esta ficha.

## Limitaciones y advertencias

- Idiomas: solo se declaran ingles (en) y chino (zh); el rendimiento en castellano u otros idiomas no esta garantizado ni documentado.
- Alcance: el checkpoint esta especializado en OCR de texto, tablas y formulas; no es un modelo de proposito general ni se documentan capacidades de razonamiento, codigo o tool calling.
- Parsing de pagina completa: requiere el detector de layout PP-DocLayoutV4 del repositorio GitHub; el checkpoint por si solo solo procesa regiones recortadas.
- Entrada de imagen: el ejemplo oficial redimensiona a un maximo de 2048x2048; imagenes de mayor resolucion o documentos con letra muy pequena pueden perder calidad tras el reescalado.
- Formato de tablas: la salida nativa es OTSL, no HTML; la conversion a HTML depende del toolkit `dtocr`, por lo que un uso directo con `transformers` exige postprocesado.
- Generacion: el ejemplo recomienda `do_sample=False`; no hay datos sobre temperatura o configuraciones creativas.
- Dependencias fragiles: el uso con vLLM requiere versiones muy concretas (`vllm==0.17.0`, `transformers==5.9.0`, `mistral_common==1.10.0`) y actualizar `transformers` en un segundo paso.
- Evaluacion: parte de las comparativas de Real5-OmniDocBench procede de la model card de un modelo de la competencia (PaddleOCR-VL-1.8) y DT-OCR-1.0 se evaluo con el setup del propio autor, lo que introduce un sesgo potencial en la comparacion.
- Riesgo de alucinacion: no se aportan datos especificos sobre tasas de error en documentos degradados; el Text Edit de 0,0251 en OmniDocBench v1.6 implica un margen de error no nulo en la transcripcion de texto.
- Licencia: Apache 2.0 permite uso comercial con atribucion; aun asi, conviene revisar las obligaciones del proyecto Qwen3.5 del que deriva.
- Adopcion temprana: el repositorio se creo el 28 de diciembre de 2026 con 0 descargas y 1 like en el momento de la consulta, por lo que el ecosistema de terceros y la validacion independiente son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/inclusionAI/DT-OCR-1.0
- Repositorio GitHub: https://github.com/ant-research/DT-OCR
- Model card de PaddleOCR-VL-1.8 (fuente de puntuaciones comparadas): https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Imagen comparativa OmniDocBench v1.6: https://huggingface.co/inclusionAI/DT-OCR-1.0/blob/main/docs/assets/omnidocbench-v1.6-comparison.png
- Imagen comparativa Real5-OmniDocBench: https://huggingface.co/inclusionAI/DT-OCR-1.0/blob/main/docs/assets/real5-omnidocbench-comparison.png
- Imagen comparativa de throughput y precision: https://huggingface.co/inclusionAI/DT-OCR-1.0/blob/main/docs/assets/throughput-comparison.png
