# ahmadibrahim4geo/SIRAG-Arabic-OCR

## Resumen

SIRAG Arabic OCR v2.0 es un sistema de reconocimiento optico de caracteres (OCR) para arabe desarrollado por Ahmad Ibrahim dentro del ecosistema SIRAG Scientific Ecosystem. A diferencia de los OCR genericos, combina un lector neural de lineas con un motor de reconstruccion espacial 1-a-1 orientado a documentos arabes clasicos (turath), academicos y bilingues arabe-ingles, preservando tashkeel (diacriticos) y puntuacion coranica.

El paquete se distribuye en formato ONNX para ejecucion 100% offline en CPU e incluye un lector principal en FP16 (23,1 MB) y una variante cuantizada en INT8 (13,8 MB), ademas de modulos auxiliares de deteccion de lineas, layout de 20 clases, tablas, reconocimiento en ingles y emparejamiento de hemistiquios poeticos. Todo el repositorio ocupa aproximadamente 0,1 GB y se publica bajo licencia Apache 2.0.

Su relevancia radica en una mejora documentada del 85% en CER estricto frente a la version v1 en un benchmark de 1.000 lineas con 20 fuentes arabes, lo que lo convierte en una opcion practica para digitalizacion de patrimonio bibliografico arabe sin dependencias de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone visual estilo ConvNeXt (altura normalizada H=64) + encoder Transformer de 6 capas (d=384, 6 cabezas) + cabeza CTC |
| Parametros totales | No disponible en la informacion proporcionada (pesos FP32 de 44,9 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de reconocimiento de linea, no autoregresivo) |
| Tipos de cuantizacion | FP16 (v2.onnx), INT8 dynamic quantization (v2-int8.onnx), FP32 PyTorch (safetensors) |
| Idiomas soportados | Arabe (con tashkeel, puntuacion coranica, digitos arabigo-indicos y occidentales) e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (onnxruntime), safetensors (PyTorch) |

## Arquitectura y entrenamiento

El lector principal (`v2.onnx`) emplea un backbone visual compacto de estilo ConvNeXt sobre lineas normalizadas a altura 64, seguido de un encoder Transformer de 6 capas con dimension 384 y 6 cabezas de atencion, y una cabeza CTC que cubre el alfabeto arabe completo, diacriticos tashkeel, puntuacion coranica, digitos arabigo-indicos y occidentales, y caracteres latinos. El modelo se distribuye con pesos FP16 con calculo en FP32; existe tambien un checkpoint PyTorch FP32 en safetensors de 44,9 MB orientado a investigacion y fine-tuning.

El paquete integra ademas un pipeline completo: detector de lineas basado en PP-OCRv5 DBNet (`lines.onnx`, 4,6 MB), modelo de layout de 20 clases academicas y patrimoniales (`layout.onnx`, 163,8 MB), reconocedor de estructura de tablas basado en SLANet+ (`tables.onnx`, 7,4 MB), reconocedor auxiliar ingles/latin (`english.onnx`, 7,5 MB) y modelo de emparejamiento de hemistiquios para poesia arabe (`couplets.onnx`, 7,3 MB). El autor menciona un pipeline hibrido que combina extraccion digital de PDF con OCR neural y un motor de layout por bandas espaciales.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO; el benchmark se realizo sobre 1.000 lineas sinteticas generadas con 20 fuentes arabes y academicas mediante DirectWrite/HarfBuzz.

## Capacidades

- Reconocimiento de texto arabe impreso con tashkeel completo (diacriticos) y puntuacion coranica.
- Reconocimiento bilingue RTL/LTR de lineas mixtas arabe-ingles, incluyendo terminologia tecnica, siglas y citas.
- Manejo de digitos arabigo-indicos y occidentales.
- Deteccion de lineas de texto (PP-OCRv5 DBNet) y clasificacion de layout de pagina en 20 clases.
- Reconocimiento de estructura de tablas, incluidas celdas combinadas (`w:gridSpan`, `w:vMerge`).
- Emparejamiento de hemistiquios en poesia arabe (couplets).
- Reconstruccion espacial 1-a-1 hacia DOCX, PDF con buscador, HTML, EPUB, Markdown y texto plano.
- Preservacion de orden de pagina, portadas sin numeracion sintetica, listas numeradas y bandas multi-columna.
- Procesamiento 100% offline en CPU mediante ONNX Runtime.
- No se documentan capacidades de tool calling, agentes, vision general ni razonamiento multi-paso.

## Casos de uso

- Digitalizacion de fondo bibliografico arabe clasico (turath): el lector preserva tashkeel y puntuacion coranica con CER estricto del 1,00% en el benchmark sintetico, lo que reduce la revision manual posterior al escaneo.
- Conversion de libros academicos a DOCX refluible: el motor de layout 1-a-1 reconstruye portadas, listas numeradas y columnas multiples, generando documentos Word editables sin redibujar la pagina.
- Generacion de PDF con buscador a partir de escaneos: el flag `force_searchable_pdf` del pipeline hibrido permite indexar archivos historicos para su consulta posterior en archivos digitales.
- Reconocimiento de tablas en publicaciones cientificas: el modulo `tables.onnx` basado en SLANet+ detecta celdas y celdas combinadas, util para extraer datos tabulares a formatos estructurados.
- Procesamiento de articulos bilingues arabe-ingles: el reconocedor bilingue mantiene el 100% de lineas en el hold-out de lineas mixtas (9/9 frente a 3/9 de la version base), adecuado para revistas y actas con terminologia tecnica en latin.
- Digitalizacion de poesia arabe: el modelo `couplets.onnx` empareja hemistiquios, util para corpus poeticos con estructura de verso doble.
- Despliegue en entornos aislados: al ejecutarse en ONNX Runtime sobre CPU sin conexion, encaja en organismos con requisitos de confidencialidad o sin acceso a internet.
- Integracion en pipelines de digitalizacion masiva: el API `convert` admite `workers=4` y compresion de imagenes, apropiado para procesos por lotes en servidores sin GPU.

## Benchmarks y rendimiento

Benchmark sintetico mixto de 1.000 lineas sobre 20 fuentes arabes y academicas (DirectWrite/HarfBuzz):

| Metrica | Baseline (`v1.onnx`) | SIRAG `v2.onnx` | Mejora relativa |
|---|---:|---:|---:|
| CER estricto (con tashkeel y puntuacion) | 6,82% | **1,00%** | -85,3% |
| CER sin tashkeel | 5,56% | **0,88%** | -84,2% |
| CER sobre caracteres base | 4,57% | **0,85%** | -81,4% |

Hold-out bilingue RTL/LTR y tipografia subrayada:

| Metrica | Resultado |
|---|---|
| Retencion de lineas mixtas arabe + ingles tecnico en negrita/cursiva | 100% (9/9 frente a 3/9 del baseline) |
| Reduccion de artefactos de ligadura en lineas subrayadas y vocalizadas | 80% |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para la ejecucion por defecto, ya que los modelos se ejecutan en CPU via ONNX Runtime; el lector principal ocupa 23,1 MB en FP16 y 13,8 MB en INT8.
- Huella en disco del paquete completo: aproximadamente 0,1 GB (el modulo de layout de 163,8 MB es el mayor componente).
- GPU recomendadas: no especificadas; el autor disena el pipeline para CPU 100% offline.
- Compatibilidad con GPU de consumo: no documentada; el ejemplo de uso no requiere GPU.
- Opciones de despliegue: ONNX Runtime (libreria `onnxruntime`) como via oficial; existe un checkpoint PyTorch en safetensors para investigacion, pero no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el pipeline expone `workers=4` para paralelismo en conversion por lotes.
- Aplicacion de escritorio incluida (capturas de GUI principal y propiedades del motor) para uso local.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| SIRAG Arabic OCR v2.0 | No disponible (23,1 MB FP16) | No aplica (linea) | OCR arabe especializado con tashkeel + layout 1-a-1 | Apache 2.0 | ONNX, safetensors | CER estricto 1,00% en benchmark propio de 20 fuentes |
| PP-OCRv5 | No disponible en la informacion proporcionada | No aplica (linea) | OCR multilingue generico | No especifica en esta informacion | ONNX | Componente DBNet reutilizado por SIRAG para deteccion de lineas |
| Alternativas Arabic OCR genericas | No disponible | No disponible | OCR generico | No disponible | No disponible | No se han podido contrastar datos en la informacion disponible |

La comparativa con alternativas queda limitada porque la informacion proporcionada solo detalla el propio modelo y la dependencia tecnica de PP-OCRv5 DBNet; no se dispone de datos verificables de competidores directos en esta busqueda.

## Limitaciones y advertencias

- El benchmark publicado es sintetico (1.000 lineas generadas con DirectWrite/HarfBuzz), no evaluado sobre corpus reales de libros escaneados; el rendimiento en documentos con ruido, manchas o sesgo de escaneo podria degradarse.
- El modelo esta especializado en texto impreso arabe e ingles; no se documenta soporte para manuscritos ni para alfabetos distintos a arabe y latin.
- Los datos de entrenamiento, composicion del dataset y posible presencia de sesgos no se detallan; no es posible evaluar sesgos de dominio ni de fuentes especificas.
- El reconocedor de layout cubre 20 clases, por lo que tipos de pagina fuera de ese catalogo (formularios, planos, tablas complejas no estandar) podrian no clasificarse correctamente.
- El modo hibrido digital-OCR optimiza la extraccion de PDF digitales; en PDF solo-imagen dependera completamente del OCR neural.
- La licencia Apache 2.0 permite uso comercial sin restricciones, siempre que se incluya el archivo `NOTICE` con los avisos de componentes de terceros.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta: modelo nuevo (creado el 2026-12-27), sin adopcion publica ni validacion por terceros; evaluar en el propio dominio antes de produccion.
- Al ser un modelo CTC de lineas, no expone contexto largo ni generacion; la precision depende criticamente de la calidad de la deteccion de lineas previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmadibrahim4geo/SIRAG-Arabic-OCR
- Licencia Apache 2.0 (referencia en el repo): https://huggingface.co/ahmadibrahim4geo/SIRAG-Arabic-OCR/blob/main/LICENSE
- Aviso de terceros (NOTICE): https://huggingface.co/ahmadibrahim4geo/SIRAG-Arabic-OCR/blob/main/NOTICE
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
