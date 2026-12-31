# inclusionAI/DT-OCR-1.0

## Resumen

DT-OCR-1.0 es un modelo ligero de OCR y parsing de documentos de aproximadamente 0,85 mil millones de parametros, desarrollado por Ant Digital Technologies (inclusionAI) y afinado a partir de Qwen3.5. Resuelve tres tareas de reconocimiento a nivel de elemento sobre imagenes recortadas: extraccion de texto impreso, transcripcion de formulas matematicas a LaTeX y reconstruccion de estructuras de tabla en formato OTSL.

Su relevancia actual radica en la combinacion de precision y eficiencia: declara 97,83 de puntuacion global en OmniDocBench v1.6 (primer puesto de la comparativa del autor) y 94,07 en Real5-OmniDocBench (segundo de 18 modelos), con un rendimiento de 4,09 paginas por segundo en una A800 y hasta 6,77 paginas por segundo con el framework HPS. Para un modelo sub-1B es un resultado competitivo frente a soluciones de parsing documental de mayor tamano.

El checkpoint esta pensado para dos modos de uso: inferencia directa elemento a elemento con `transformers` o vLLM, y parsing de pagina completa emparejandolo con el detector de layout PP-DocLayoutV4 en el repositorio companero, que exporta Markdown y JSON estructurado. La licencia Apache 2.0 y el soporte en ingles y chino lo hacen directamente desplegable en entornos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de vision-lenguaje (VLM) derivado de Qwen3.5, afinado para reconocimiento de documentos |
| Parametros totales | 852.985.920 (~0,85 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (en inferencia se usa `max_new_tokens=16384`) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el ejemplo usa bfloat16/float32) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,7 GB) |
| Tasks / prompts | `text`, `table` (OTSL), `formula` (LaTeX) |
| Resolucion de imagen | Redimensionado a 2048x2048 si se supera |

## Arquitectura y entrenamiento

DT-OCR-1.0 se construye como un modelo multimodal de imagen-texto a texto afinado sobre Qwen3.5. La model card no detalla la arquitectura interna del VLM base (backbone de texto, encoder visual, configuracion de capas) ni el numero de tokens de entrenamiento, la composicion del dataset o si se aplico RLHF/DPO; esos datos no estan disponibles. Si se indica explicitamente que es un afinamiento de Qwen3.5 orientado a OCR documental.

El diseno operativo del checkpoint es de reconocimiento a nivel de elemento: se invoca con un prompt de tarea concreto (`Extract the text in the image.`, `Parse the table in the image into OTSL.` o `Identify the formula in the image and represent it using LATEX format.`) y devuelve texto plano, marcado OTSL o LaTeX. Para parsing de pagina completa se combina con PP-DocLayoutV4 en el pipeline del repositorio, que detecta regiones y orden de lectura, reconoce cada bloque y exporta Markdown (tablas HTML y formulas LaTeX) y JSON estructurado. La decodificacion es determinista (`do_sample=False`) en el ejemplo de referencia, y la plantilla de chat admite `enable_thinking=False`.

## Capacidades

- Extraccion de texto impreso en imagenes recortadas, devolviendo texto plano o Markdown.
- Reconocimiento de tablas y salida en marcado OTSL (`<fcel>`, `<ecel>`, `<lcel>`, `<ucel>`, `<xcel>`, `<nl>`), convertible a HTML mediante `dtocr.postprocess.otsl.convert_otsl_to_html`.
- Transcripcion de formulas matematicas a formato LaTeX.
- Parsing de pagina completa en combinacion con PP-DocLayoutV4 (deteccion de layout, orden de lectura y exportacion a Markdown/JSON).
- Soporte de conversacion multimodal (pipeline `image-text-to-text`, plantilla de chat).
- Soporte de despliegue en alta concurrencia con vLLM (probado con `vllm==0.17.0`) y en `transformers` (`transformers==5.9.0`).
- Integracion con HPS (High Stability Serving de PaddleX) para maximizar rendimiento.
- Capacidades multilingues limitadas a ingles y chino.
- No se documentan tool calling, agentes, razonamiento multi-paso, vision general ni audio en la informacion disponible.

## Casos de uso

- Digitalizacion de facturas y albaranes: invocar el modelo con prompt de tabla sobre el recorte de cada bloque para obtener OTSL, convertirlo a HTML/JSON y alimentar un ERP o un sistema de contabilidad sin OCR clasico.
- Conversion de articulos academicos y libros tecnicos a Markdown: usar el pipeline con PP-DocLayoutV4 para segmentar la pagina y transcribir formulas a LaTeX, util para gestionar notas, repositorios de documentacion o bases de datos bibliograficas.
- Ingestion de documentos para RAG: extraer texto y tablas en Markdown/JSON estructurado antes de trocear y vectorizar, mejorando la calidad de las recuperaciones frente a OCR plano.
- Revision de documentacion financiera o informes tecnicos con tablas complejas: la precision en TEDS-S (98,75 en OmniDocBench) hace util el modelo para conservar la estructura de tablas al reparsear informes.
- Procesamiento masivo en batch: a 4,09 paginas/s (6,77 paginas/s con HPS) en una A800, es adecuado para digitalizar grandes volumenes de documentacion con coste de inferencia bajo.
- Extraccion de formulas en aplicaciones educativas o editoriales: transcripcion automatica de formulas impresas a LaTeX para editores cientificos o plataformas de e-learning.
- Recepcion de formularios y documentos escaneados con tipografia mixta en ingles y chino: util en empresas con documentacion bilingue, aunque el soporte se limita a esos dos idiomas.

## Benchmarks y rendimiento

OmniDocBench v1.6 (1.651 paginas):

| Modelo | Overall ↑ | Text Edit ↓ | Formula CDM ↑ | Table TEDS ↑ | Table TEDS-S ↑ |
|:---|---:|---:|---:|---:|---:|
| DT-OCR-1.0 | 97,83 | 0,0251 | 98,90 | 97,11 | 98,75 |

Real5-OmniDocBench:

| Modelo | Overall ↑ | Text ↑ | Formula CDM ↑ | Table TEDS ↑ | Table TEDS-S ↑ |
|:---|---:|---:|---:|---:|---:|
| DT-OCR-1.0 | 94,07 | 96,18 | 91,20 | 94,81 | 97,14 |

Throughput y precision: 95,95 de media en los dos benchmarks a 4,09 paginas/s con concurrencia 160 en una A800; con HPS asciende a 6,77 paginas/s con 95,94 de media. La medida se realizo en inferencia sincrona en una unica A800.

No se publican resultados individuales de MMLU, HumanEval o GSM8K, ya que el modelo esta especializado en OCR documental y no en tareas generales de lenguaje.

## Requisitos de hardware

- VRAM estimada: en bfloat16, un modelo de 0,85 B parametros ronda los 1,7 GB de pesos, mas overhead del encoder visual y del contexto de imagen; para imagenes a 2048x2048 y generaciones largas conviene reservar varios GB adicionales (no proporcionado por el autor).
- GPU de referencia en las pruebas: A800 (inferencia sincrona, concurrencia 160, 4,09 paginas/s).
- GPU recomendadas: A800/H100/A100 para maxima concurrencia; cualquier GPU con suficiente VRAM para bfloat16 (por ejemplo, RTX 4090 o similares) puede servir en cargas menores.
- Cabe en GPU consumer: si, dado el tamano del modelo; conviene vigilar la memoria para imagenes grandes y respuestas de hasta 16384 tokens.
- Opciones de despliegue: `transformers` (`AutoModelForImageTextToText`), vLLM (probado con 0.17.0), HPS (PaddleX) para alto rendimiento; no se mencionan GGUF ni Ollama en la informacion disponible.
- Throughput: 4,09 paginas/s (concurrencia 160) y 6,77 paginas/s con HPS, medidos en una A800; latencia por pagina no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documental | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DT-OCR-1.0 | ~0,85 B | No disponible | 97,83 OmniDocBench v1.6; 94,07 Real5 | Apache 2.0 | Hugging Face y GitHub |
| PaddleOCR-VL-1.8 | No disponible | No disponible | Referencia indirecta (participa en la comparativa) | No disponible | No disponible |
| Otros 16 modelos comparados en Real5-OmniDocBench | No disponible | No disponible | Sin datos individuales | No disponible | No disponible |

La model card compara DT-OCR-1.0 con 18 modelos en Real5-OmniDocBench y con un conjunto amplio en OmniDocBench v1.6, pero no detalla nombres, tamanos ni licencias de todos ellos. PaddleOCR-VL-1.8 es el unico modelo comparable identificado de forma nominal; su puntuacion y especificaciones no se aportan de forma directa.

## Limitaciones y advertencias

- Es un modelo especializado en OCR y parsing documental; no debe usarse como modelo generalista de razonamiento, codigo o matematicas.
- Soporte limitado a ingles y chino; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- La salida de tablas es OTSL; requiere conversion a HTML (`convert_otsl_to_html`) para algunos flujos, lo que anade una dependencia del toolkit `dtocr`.
- No se documentan sesgos conocidos ni tasas de alucinacion; en OCR la alucinacion se manifiesta como texto inventado o formulas mal transcritas, por lo que conviene validar en dominios sensibles.
- Para parsing de pagina completa es necesario emparejarlo con PP-DocLayoutV4; el checkpoint por si solo solo reconoce elementos recortados.
- La model card referencia un Technical Report "Coming Soon"; la documentacion de arquitectura y entrenamiento puede estar incompleta.
- Riesgo operativo: las pruebas se hicieron con versiones muy concretas (`transformers==5.9.0`, `torch==2.10.0`, `vllm==0.17.0`); conviene fijar dependencias en produccion.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar obligaciones de atribucion y la licencia del modelo base Qwen3.5 y del pipeline PP-DocLayoutV4.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inclusionAI/DT-OCR-1.0
- Repositorio GitHub: https://github.com/ant-research/DT-OCR
- Model card de referencia PaddleOCR-VL-1.8: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Technical Report: anunciado como proximo, no disponible
- Paper asociado: no disponible
