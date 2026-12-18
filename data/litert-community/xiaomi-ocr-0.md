# litert-community/Xiaomi-OCR-0

## Resumen

Xiaomi-OCR-0 es un modelo de vision-lenguaje especializado en OCR y parsing de documentos, desarrollado por Xiaomi (publicado el 30 de septiembre de 2026) y convertido al formato LiteRT-LM por la comunidad litert-community para su ejecucion en dispositivos edge. Con 0,8 mil millones de parametros, el modelo parte de Qwen3.5-0.8B-Base y combina un codificador visual de 12 capas con un decodificador de texto hibrido Qwen3.5 (18 capas GatedDeltaNet y 6 capas de atencion). Su proposito es transformar una pagina de documento en Markdown estructurado, con tablas en formato OTSL, formulas en LaTeX y extraccion de campos con nombre en JSON.

La relevancia de esta conversion radica en que permite ejecutar OCR de calidad sobre documentos en smartphones y equipos de escritorio sin conexion a la nube. El repositorio ofrece pesos cuantizados en int8 (1,31 GB) y una variante con operadores composite de GPU (1,27 GB), con un contexto total de 4.096 tokens. En una Galaxy S26, una peticion de parrafo tarda unos 10 segundos y una pagina completa unos 13 segundos sobre CPU, incluyendo la creacion del motor. El modelo soporta ingles y chino, y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language: codificador visual de 12 capas + decodificador de texto hibrido Qwen3.5 (18 capas GatedDeltaNet + 6 capas de atencion) |
| Parametros totales | 0,8B (aproximadamente 800 millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (una imagen de 768x1344 consume 1.008 tokens de imagen) |
| Tipos de cuantizacion | int8 en capas lineales del decodificador y tabla de embeddings; fp16 en el codificador visual; int8 en el adaptador visual |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM), dos variantes: `Xiaomi-OCR-0_int8.litertlm` (1,31 GB) y `Xiaomi-OCR-0_int8_gpu_composite_litert-lm-0.20.1.litertlm` (1,27 GB) |

## Arquitectura y entrenamiento

El modelo es una conversion a LiteRT-LM del original `xiaomi-research/Xiaomi-OCR-0`, realizada con la herramienta `hf-to-litertlm` para LiteRT-LM 0.19.0. La arquitectura combina un codificador visual de 12 capas con un decodificador de texto hibrido basado en Qwen3.5-0.8B-Base, que alterna 18 capas GatedDeltaNet (mecanismo de atencion lineal con estado recurrente) con 6 capas de atencion clasica. En la variante int8, las 36 proyecciones de decay y gate de las capas GatedDeltaNet permanecen en coma flotante, mientras que el resto de capas lineales se cuantizan a int8. La variante con composite de GPU anade grafos con operadores composite de LiteRT para la recurrencia GatedDeltaNet, la convolucion corta, las escrituras en la KV-cache y la atencion.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El modelo original fue entrenado por Xiaomi y posteriormente cuantizado y empaquetado para LiteRT-LM. La resolucion de entrada es fija: cada peticion procesa una imagen de 768x1344 pixeles (formato vertical 4:7) que se convierte en 1.008 tokens de imagen. El script de ejemplo aplica orientacion EXIF, centra la imagen sobre un lienzo blanco y redimensiona antes de la inferencia.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre paginas de documento, con salida en Markdown.
- Reconocimiento de tablas y conversion a formato OTSL.
- Reconocimiento de formulas matematicas y conversion a LaTeX.
- Extraccion de informacion clave (KIE): extraccion de campos con nombre en formato JSON a partir de imagenes de recibos, facturas u otros documentos.
- Parsing de regiones de texto, tabla y formula dentro de una misma pagina.
- Procesamiento de una imagen por peticion con cinco prompts predefinidos: `document` (por defecto), `text`, `table`, `formula` y `kie`.
- Soporte de prompts personalizados mediante `--prompt`.
- Capacidades multilingues limitadas a ingles y chino.
- Ejecucion en dispositivo (on-device) mediante LiteRT-LM en Android, iOS, macOS y Linux x86.
- No se menciona soporte de tool calling, agentes o modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Digitalizacion de documentos en movil: una aplicacion Android o iOS puede capturar una foto de una pagina y obtener Markdown estructurado sin conexion, usando el archivo int8 en CPU (10-13 segundos por pagina en Galaxy S26) o GPU en iPhone (20-22 segundos en iPhone 18 Pro).
- Extraccion de datos de recibos y facturas: con la tarea `kie` y una lista de claves (por ejemplo `store_name,date,total`), el modelo devuelve un JSON con los campos solicitados, integrable en flujos de contabilidad o gastos.
- Conversion de tablas a formato estructurado: la tarea `table` produce tablas en OTSL, adecuadas para su posterior conversion a CSV, Excel o bases de datos.
- Transcripcion de formulas matematicas: la tarea `formula` convierte formulas de libros o apuntes a LaTeX, util para herramientas de edicion cientifica o generacion de contenido educativo.
- Pipeline de ingestion documental en edge: el modelo puede desplegarse en equipos x86 Linux o Mac para procesar lotes de documentos localmente, sin enviar datos sensibles a servicios en la nube.
- Aplicaciones de accesibilidad: lectura de documentos impresos en voz alta o en texto plano mediante la tarea `text`, ejecutandose integramente en el dispositivo.
- Digitalizacion de archivos historicos o administrativos en ingles y chino: el soporte bilingue permite procesar documentos en ambos idiomas con un unico modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento disponibles son tiempos de inferencia medidos por el autor de la conversion:

| Dispositivo | Backend | Tiempo por peticion |
|---|---|---|
| Galaxy S26 | CPU | 10-13 s (parrafo ~10 s, pagina ~13 s) |
| Galaxy S26 | GPU | 42-62 s |
| Pixel 11 Pro | CPU | 20-26 s |
| Pixel 11 Pro | GPU | 92-155 s (cache desactivada) |
| iPhone 18 Pro | GPU (Metal) | 20-22 s |
| Mac M4 Max | GPU | no disponible (tiempo concreto) |

En las pruebas de correctitud, la variante GPU paso 14 de 14 pruebas de region en Mac frente a 11 de 14 en CPU. Una pagina manuscrita densa fallo en Mac, Pixel 11 Pro e iPhone 18 Pro, y el modelo original tambien falla en esa imagen a ese tamano.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo int8 ocupa 1,31 GB en disco; la variante GPU composite ocupa 1,27 GB. La memoria en ejecucion es del orden de 1,5-2 GB, aunque no se especifica un valor exacto en la informacion disponible.
- GPU recomendadas: no se detallan GPU de escritorio concretas. Se ha probado en Mac M4 Max (GPU Metal), Galaxy S26 (GPU), Pixel 11 Pro (GPU) e iPhone 18 Pro (GPU Metal).
- Cabe en dispositivos consumer: si, esta disenado para smartphones (Galaxy S26, Pixel 11 Pro, iPhone 18 Pro) y equipos de escritorio (Mac M4 Max, x86 Linux).
- Opciones de despliegue: LiteRT-LM (versiones 0.19.0 a 0.21.0 segun variante), API Kotlin `litertlm-android` 0.19.0, script Python `ocr_xiaomi.py` con `litert-lm`, `pillow` y `huggingface_hub`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 10-13 s por pagina en Galaxy S26 CPU; 20-26 s en Pixel 11 Pro CPU; 20-22 s en iPhone 18 Pro GPU. En Android, la CPU es 4-6 veces mas rapida que la GPU por el coste de creacion del motor. En iPhone, se recomienda GPU porque una prueba en CPU fue detenida por iOS durante la creacion del motor.
- Nota de version: la variante GPU composite requiere LiteRT-LM 0.20.1 o 0.20.2; en x86 Linux con LiteRT-LM 0.21.0 y ajustes CPU por defecto mostro errores (palabras duplicadas y respuestas truncadas), por lo que en CPU se recomienda `Xiaomi-OCR-0_int8.litertlm`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural, el modelo se basa en Qwen3.5-0.8B-Base y esta especializado en OCR, por lo que sus alternativas naturales serian modelos de vision-lenguaje de tamano similar orientados a documentos, pero no se incluyen datos comparativos verificables en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Formato | Datos comparativos |
|---|---|---|---|---|---|
| Xiaomi-OCR-0 (LiteRT-LM) | 0,8B | 4.096 tokens | Apache 2.0 | `.litertlm` | Referencia |
| Alternativas de OCR VLM de ~0,8B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; no se garantiza el rendimiento en castellano ni en otros idiomas.
- Resolucion de entrada fija de 768x1344 (vertical 4:7); LiteRT-LM redimensiona sin mantener el aspecto y sin leer la orientacion EXIF, por lo que es necesario aplicar el padding adecuado (el script `ocr_xiaomi.py` lo hace).
- Una imagen y un prompt consumen 1.030-1.100 de los 4.096 tokens de contexto, dejando un maximo de aproximadamente 3.000 tokens para la respuesta.
- Una pagina manuscrita densa falla en Mac, Pixel 11 Pro e iPhone 18 Pro, y el modelo original tambien falla a ese tamano de imagen.
- En x86 Linux con LiteRT-LM 0.21.0 y ajustes CPU por defecto, la variante GPU composite produjo palabras duplicadas y respuestas truncadas o repetitivas; usar la variante int8 estandar en CPU.
- En Android, la GPU es 4-6 veces mas lenta que la CPU debido al coste de creacion del motor; en iPhone, la CPU puede ser detenida por iOS durante la creacion del motor.
- Se recomienda crear un Engine por peticion; no se detalla el motivo exacto en la informacion disponible.
- Riesgo de alucinacion en OCR: no se han publicado tasas de error ni evaluaciones de fidelidad; el modelo puede generar texto incorrecto en imagenes de baja calidad o manuscritas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es de Xiaomi y la conversion es de la comunidad litert-community; conviene verificar las condiciones del modelo original.
- Requiere Python 3.10 o superior para `litert-lm` 0.20.0 y 0.20.1; el Python 3.9.6 integrado en macOS no es compatible.
- El modelo no incluye capacidades de tool calling, agentes ni razonamiento multi-paso segun la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/Xiaomi-OCR-0
- Modelo base original: https://huggingface.co/xiaomi-research/Xiaomi-OCR-0
- Herramienta de conversion hf-to-litertlm: https://github.com/john-rocky/hf-to-litertlm
- Script de ejemplo ocr_xiaomi.py: https://github.com/john-rocky/hf-to-litertlm/blob/main/xiaomiocr_work/ocr_xiaomi.py
- LiteRT-LM (Google AI Edge): https://github.com/google-ai-edge/LiteRT-LM
- Aplicacion Android de ejemplo receipt_to_json: https://github.com/google-ai-edge/litert-samples/tree/main/samples/litert_lm/receipt_to_json
