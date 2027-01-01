# flyeagle111/DT-OCR-1.0

## Resumen

DT-OCR-1.0 es un modelo de reconocimiento optico de caracteres (OCR) para documentos, especializado en texto impreso, tablas y formulas matematicas. Lo desarrolla Ant Digital Technologies y es un ajuste fino de Qwen3.5, con un total de 852.985.920 parametros (aproximadamente 0,85B), lo que lo situa en la categoria de modelos ligeros de vision-lenguaje.

El modelo resuelve un problema concreto: la extraccion estructurada de contenido documental. En lugar de devolver texto plano, reconoce directamente elementos individuales (texto, tablas en formato OTSL convertible a HTML, formulas en LaTeX) sobre recortes de imagen, y puede combinarse con PP-DocLayoutV4 para el analisis de pagina completa, incluyendo deteccion de regiones y orden de lectura, con exportacion a Markdown y JSON estructurado.

Su relevancia actual reside en la combinacion de precision y eficiencia: declara 97,83 de puntuacion global en OmniDocBench v1.6 y 94,07 en Real5-OmniDocBench, con un rendimiento de 4,09 paginas por segundo en una unica GPU A800 a concurrencia 160 (6,77 paginas/s con el framework HPS), lo que lo hace apto para procesamiento documental a gran escala con hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (image-text-to-text), ajuste fino de Qwen3.5 (tag `qwen3_5`) |
| Parametros totales | 852.985.920 (aproximadamente 0,85B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; inferencia documentada en bfloat16/float32) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

DT-OCR-1.0 es un modelo multimodal de tipo image-text-to-text construido como ajuste fino de Qwen3.5, con 852.985.920 parametros. El pipeline declarado en el Hub es `image-text-to-text` y se carga mediante `AutoModelForImageTextToText` y `AutoProcessor` de Hugging Face `transformers`, lo que confirma una arquitectura de modelo de lenguaje con codificador visual integrado y plantilla de chat conversacional (el ejemplo de uso aplica `apply_chat_template` con el parametro `enable_thinking=False`, es decir, admite las etiquetas think de Qwen pero permite desactivarlas).

El entrenamiento se orienta a tres tareas de reconocimiento a nivel de elemento, cada una activada mediante un prompt especifico: extraccion de texto, analisis de tablas a marcado OTSL y transcripcion de formulas a LaTeX. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre el uso de RLHF o DPO. Tampoco se detalla si se empleo decodificacion especulativa u otra optimizacion de inferencia. La model card anuncia un informe tecnico como proximo ("Technical Report, coming soon"), por lo que los detalles de entrenamiento no estan publicados en la informacion disponible.

## Capacidades

- Reconocimiento de texto impreso en imagenes, con salida en texto plano o Markdown.
- Reconocimiento de tablas con salida en marcado OTSL (`<fcel>`, `<ecel>`, `<lcel>`, `<ucel>`, `<xcel>`, `<nl>`), convertible a HTML mediante la utilidad `dtocr.postprocess.otsl.convert_otsl_to_html`.
- Reconocimiento de formulas matematicas con salida en LaTeX.
- Analisis de documentos de pagina completa cuando se combina con PP-DocLayoutV4: deteccion de regiones, orden de lectura y exportacion a Markdown (tablas HTML y formulas LaTeX) y JSON estructurado.
- Interfaz conversacional con plantilla de chat y soporte de modo de razonamiento desactivable (etiquetas think de Qwen).
- Soporte multilingue limitado a ingles y chino.
- Compatibilidad con `transformers` y con servido de alta concurrencia en vLLM.
- No se documentan capacidades de tool calling, function calling, agentes ni audio en la informacion disponible.

## Casos de uso

- Digitalizacion masiva de archivos administrativos: el modelo extrae texto de recortes de documento con una tasa de 4,09 paginas/s en una A800 (6,77 paginas/s con HPS), lo que permite procesar lotes de decenas de miles de paginas al dia en una sola GPU.
- Conversion de informes financieros a datos estructurados: la tarea `table` devuelve marcado OTSL convertible a HTML, adecuado para reconstruir balances y tablas de resultados en pipelines ETL.
- Extraccion de formulas en literatura cientifica y tecnica: la tarea `formula` transcribe expresiones a LaTeX, util para digitalizar articulos, libros de texto y documentacion tecnica en repositorios editables.
- Construccion de corpus de entrenamiento para LLM: el pipeline completo con PP-DocLayoutV4 genera Markdown y JSON con orden de lectura, lo que facilita convertir PDF en datos limpios para preentrenamiento o ajuste fino.
- Automatizacion de ingestion documental en back office: integrado via vLLM, el modelo puede atender peticiones concurrentes de reconocimiento de bloques en un servicio de clasificacion y extraccion documental.
- Procesamiento de documentacion tecnica bilingue ingles-chino: al cubrir ambos idiomas, es adecuado para manuales, patentes y catalogos con contenido mixto en esos dos idiomas.
- Revision de contratos y formularios escaneados: el reconocimiento a nivel de elemento sobre recortes permite extraer campos y clausulas sin necesidad de un modelo de mayor tamano.

## Benchmarks y rendimiento

OmniDocBench v1.6 (1.651 paginas), donde el modelo declara el primer puesto de la comparativa:

| Modelo | Overall (mayor mejor) | Text Edit (menor mejor) | Formula CDM (mayor mejor) | Table TEDS (mayor mejor) | Table TEDS-S (mayor mejor) |
|---|---:|---:|---:|---:|---:|
| DT-OCR-1.0 | 97,83 | 0,0251 | 98,90 | 97,11 | 98,75 |

Real5-OmniDocBench, donde el modelo declara el segundo puesto entre 18 modelos comparados:

| Modelo | Overall (mayor mejor) | Text (mayor mejor) | Formula CDM (mayor mejor) | Table TEDS (mayor mejor) | Table TEDS-S (mayor mejor) |
|---|---:|---:|---:|---:|---:|
| DT-OCR-1.0 | 94,07 | 96,18 | 91,20 | 94,81 | 97,14 |

Rendimiento y precision combinados:

| Metrica | Valor |
|---|---|
| Media de las dos benchmarks | 95,95 |
| Throughput (concurrencia 160, GPU A800, inferencia sincrona) | 4,09 paginas/s |
| Throughput con HPS (PaddleX High Stability Serving) | 6,77 paginas/s con media de 95,94 |

Nota de la model card: DT-OCR-1.0 y PaddleOCR-VL-1.8 se evaluaron bajo el setup propio del autor; las puntuaciones de los otros 16 modelos de Real5-OmniDocBench provienen de la model card de PaddleOCR-VL-1.8. Las tablas completas con el resto de modelos solo se referencian como imagenes en la model card y no estan disponibles como datos numericos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: con 852.985.920 parametros en bfloat16, los pesos ocupan aproximadamente 1,7 GB (tamano del repo: 1,7 GB), mas el estado de KV cache y las activaciones del codificador visual; el pico real no esta documentado.
- GPU recomendadas: el autor mide throughput en una unica A800; no se publican mediciones en otras GPU.
- Cabe en GPU de consumo: por tamano de pesos (aproximadamente 1,7 GB en bf16) es compatible con GPU de consumo con suficiente VRAM, aunque no se han publicado pruebas especificas en RTX 4090 u otras.
- Opciones de despliegue: `transformers` (probado con `transformers==5.9.0`, `torch==2.10.0`, `torchvision==0.25.0`, `pillow>=10.4`), vLLM (probado con `vllm==0.17.0`, `transformers==5.9.0`, `mistral_common==1.10.0`) y HPS de PaddleX para servido de alta estabilidad. No se menciona soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 4,09 paginas/s con concurrencia 160 en una A800 con inferencia sincrona, y 6,77 paginas/s con HPS. No se publica latencia por peticion ni throughput en GPU de consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DT-OCR-1.0 | 852.985.920 | no disponible | 97,83 en OmniDocBench v1.6; 94,07 en Real5-OmniDocBench | apache-2.0 | Hugging Face (`flyeagle111/DT-OCR-1.0` y `inclusionAI/DT-OCR-1.0`) y GitHub |
| PaddleOCR-VL-1.8 | no disponible | no disponible | evaluado en Real5-OmniDocBench bajo el setup del autor de DT-OCR-1.0; su puntuacion concreta no figura en la informacion disponible | no disponible | Hugging Face |
| Otros 16 modelos de la comparativa de Real5-OmniDocBench | no disponible | no disponible | no disponible (puntuaciones solo referenciadas como imagen) | no disponible | no disponible |

El ranking declarado situa a DT-OCR-1.0 primero en OmniDocBench v1.6 y segundo en Real5-OmniDocBench, ademas de liderar la comparativa de precision y throughput combinados. Los datos numericos de los modelos competidores no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al estar entrenado principalmente con datos en ingles y chino, es previsible un rendimiento inferior en otros idiomas.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en tareas OCR, el riesgo tipico es la generacion de texto inexistente en imagenes de baja calidad.
- Limitaciones de contexto e idioma: la longitud de contexto no esta especificada; los idiomas soportados son exclusivamente ingles y chino.
- Restricciones de licencia: licencia apache-2.0, que permite uso comercial con atribucion y aviso de cambios; debe conservarse el texto de la licencia.
- Preprocesado en produccion: el ejemplo oficial reduce imagenes mayores de 2048x2048 con `thumbnail` antes de la inferencia, lo que puede degradar la precision en documentos muy grandes o con letra pequena.
- Salida de tablas: la tarea `table` emite OTSL, no HTML; para HTML o parseo de pagina completa es necesario usar el pipeline `dtocr` y su funcion de conversion.
- Validacion de versiones: las pruebas se realizaron con versiones concretas de `transformers`, `torch`, `torchvision`, `vllm` y `mistral_common`; otras combinaciones no estan verificadas.
- Trazabilidad de benchmarks: las puntuaciones de Real5-OmniDocBench no son homogeneas, ya que 16 de los modelos comparados proceden de la model card de PaddleOCR-VL-1.8 y no del setup del autor.
- Madurez del repositorio: el informe tecnico esta anunciado pero no publicado, y el checkpoint del Hub tiene 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/flyeagle111/DT-OCR-1.0
- Hugging Face (repositorio de inclusionAI): https://huggingface.co/inclusionAI/DT-OCR-1.0
- GitHub: https://github.com/ant-research/DT-OCR
- Model card de PaddleOCR-VL-1.8 (referencia de resultados Real5-OmniDocBench): https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
