# datalab-to/indra-ocr

## Resumen

Indra OCR es un sistema de OCR y parseo de documentos desarrollado por Datalab, distribuido como un conjunto de modelos ONNX que se ejecutan sobre ONNX Runtime en CPU, sin necesidad de PyTorch ni de GPU. El pipeline completo incluye deteccion de lineas de texto, reconocedores especializados por grupo de escritura, analisis de layout y orden de lectura, lectura de tablas y reconocimiento de matematicas como LaTeX. La variante por defecto ocupa aproximadamente 114 MB y cubre mas de 80 idiomas, escritura manual y paginas con cualquier angulo de rotacion.

El modelo resuelve la extraccion estructurada de informacion desde PDFs escaneados y digitales, formularios, articulos, libros y tablas, convirtiendolos en Markdown, texto plano o JSON con cajas delimitadoras, bloques de layout y niveles de confianza. Su relevancia actual radica en que ofrece un pipeline de document parsing de calidad competitiva ejecutable en CPU, lo que reduce costes de infraestructura frente a soluciones basadas en modelos de vision-lenguaje de gran tamano.

Los pesos se publican como modelos ONNX separados (deteccion, reconocedores, orden de lectura, orientacion, tablas y matematicas) que solo funcionan dentro del paquete `indra-ocr`, que los orquesta con su propio preprocesado y postprocesado. Existe tambien una variante `tiny` de menos de 1 MB, con pesos bajo licencia Apache 2.0, orientada a texto impreso en alfabeto latino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de modelos ONNX (deteccion de lineas, reconocedores por script, layout y orden de lectura, orientacion, tablas, matematicas) |
| Parametros totales | 1.250.566 (metadatos del Hub para el conjunto de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos ONNX; la variante `tiny` usa pesos INT4 opset-21 en tres de sus seis modelos |
| Idiomas soportados | en, fr, de, es, it, pt, nl, pl, ru, uk, el, hi, bn, zh (la model card indica 80+ idiomas en la variante por defecto) |
| Licencia | datalab-openrail-m (OpenRAIL-M modificada); la variante `tiny` es Apache 2.0; el codigo `indra-ocr` es Apache 2.0 |
| Formato de pesos | ONNX (con safetensors en los tags del repositorio) |

## Arquitectura y entrenamiento

Indra OCR no es un unico modelo transformer de imagen a texto, sino un pipeline de varios modelos ONNX especializados que se encadenan dentro del paquete `indra-ocr`. El flujo incluye un detector de lineas de texto, reconocedores especificos para cada grupo de escritura, un modulo de layout y orden de lectura, un clasificador de orientacion de pagina, un lector de tablas y un reconocedor de matematicas que produce LaTeX. La variante `tiny` consta de seis modelos ONNX que suman 975 KB y prescinde de matematicas, escritura manual y OCR de alfabetos no latinos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card menciona que el benchmark OmniParseBench no se uso en entrenamiento. La innovacion principal es la ejecucion exclusiva en CPU con ONNX Runtime, lo que elimina la dependencia de GPU y de PyTorch, junto con la separacion modular de tareas (deteccion, reconocimiento, layout, tablas, matematicas) que permite desactivar componentes como el lector de matematicas mediante `--no-math`.

## Capacidades

- Conversion de PDFs e imagenes a Markdown, texto plano o JSON con cajas delimitadoras, bloques de layout y confidencias.
- Deteccion de lineas de texto y reconocimiento en mas de 80 idiomas, incluyendo alfabetos latino, cirilico, griego, hindi, bengali y chino.
- Lectura de escritura manual.
- Procesamiento de paginas con cualquier angulo de rotacion mediante clasificacion de orientacion.
- Analisis de layout y orden de lectura.
- Extraccion de tablas.
- Reconocimiento de formulas matematicas y salida en LaTeX (desactivable con `--no-math`).
- Ejecucion en CPU con ONNX Runtime, sin PyTorch ni GPU.
- Variante `tiny` para texto impreso en alfabeto latino, orientacion, layout, orden de lectura y tablas.
- No se menciona soporte de tool calling, function calling ni modo de razonamiento explicito.

## Casos de uso

- Digitalizacion masiva de archivos escaneados: el pipeline procesa PDFs pagina a pagina en CPU, lo que permite desplegar la extraccion en servidores sin GPU y reducir costes en volumenes grandes de documentos.
- Extraccion de datos de formularios y facturas: la salida JSON con cajas delimitadoras y confidencias facilita mapear campos a un esquema estructurado y auditar la calidad de cada deteccion.
- Conversion de articulos cientificos a Markdown: el lector de matematicas genera LaTeX y el modulo de layout preserva la estructura de secciones, lo que permite alimentar repositorios de documentacion o bases de conocimiento.
- Procesamiento de libros y publicaciones multilingues: el soporte de mas de 80 idiomas y de alfabetos no latinos (cirilico, griego, hindi, bengali, chino) cubre corpus internacionales sin cambiar de modelo.
- Extraccion de tablas de informes financieros: el lector de tablas dedicado convierte tablas complejas en estructuras utilizables para analisis posterior.
- Digitalizacion de manuscritos y notas: el reconocimiento de escritura manual permite transcribir documentos historicos o notas de campo.
- Pipeline de ingesta documental en entornos sin GPU: la variante `tiny` (menos de 1 MB, Apache 2.0) sirve para texto impreso latino en dispositivos con recursos muy limitados o para prototipado rapido.
- Normalizacion de documentos rotados: el clasificador de orientacion corrige paginas giradas antes del reconocimiento, util en escaneos de archivo fisico.

## Benchmarks y rendimiento

Resultados publicados en OmniParseBench (omni-parse-bench 1.7.0, 2.937 paginas, 16.288 tests), variante `default`, configuracion por defecto salvo que se conservan cabeceras y pies de pagina. El headline es la media de las familias de texto, tablas y layout.

| Configuracion | Headline | Text | Tables | Layout |
|---|---:|---:|---:|---:|
| 1.2.0, math activado (por defecto) | 78.9 | 68.0 | 75.9 | 92.7 |
| 1.2.0, `--no-math` | 71.6 | 45.7 | 76.0 | 93.0 |

La model card indica que los resultados de evaluacion que acompanan a la tarjeta (headline 78.2) provienen de OmniParseBench v1.0 evaluado con omni-parse-bench 1.10.6, un scorer mas nuevo, con veredictos por test en el dataset. La variante `tiny` obtiene 66.9 en OmniParseBench completo con la version 1.0.0rc1 (math desactivado), cifra no comparable con la tabla anterior. No se publican resultados de MMLU, HumanEval ni GSM8K por no tratarse de un modelo de lenguaje general.

## Requisitos de hardware

- VRAM: no requiere GPU; el pipeline esta disenado para ejecutarse en CPU con ONNX Runtime.
- GPU recomendadas: no aplica; no se documenta uso de GPU.
- Cabe en cualquier CPU moderna: la variante por defecto descarga aproximadamente 114 MB de pesos y la variante `tiny` menos de 1 MB.
- Opciones de despliegue: paquete `indra-ocr` (CLI y API Python), con ONNX Runtime como runtime. Versiones probadas: Python 3.10 a 3.13, Linux (x86_64, aarch64) y macOS (Apple silicon). ONNX Runtime 1.32 en `indra-ocr` 1.3.0; la variante `tiny` requiere ONNX Runtime 1.19 o superior.
- Latencia y throughput: no se proporcionan cifras concretas en la informacion disponible; la model card remite a la documentacion de benchmarks del repositorio GitHub.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con otros motores de OCR o document parsing. La model card menciona que la documentacion de benchmarks del repositorio incluye comparaciones con otros motores, pero no se detallan los modelos ni los resultados.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Indra OCR (default) | 1.250.566 (metadatos Hub) | No disponible | OpenRAIL-M modificada | Hugging Face y paquete `indra-ocr` |
| Indra Tiny | 975 KB en 6 modelos ONNX | No disponible | Apache 2.0 | Hugging Face (`datalab-to/indra-tiny`) y `indra-ocr` |
| Alternativas | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No esta disenado para fotos ni escenas naturales; su ambito son documentos escaneados y digitales.
- La escritura manual, las tablas complejas y los escaneos degradados siguen siendo casos dificiles.
- Para los documentos mas complejos o grandes volumenes, la model card recomienda la API alojada de Datalab.
- La licencia OpenRAIL-M modificada limita el uso comercial gratuito a startups con menos de 5 millones de dolares en financiacion o ingresos y prohibe usos que compitan con la API de Datalab; para licencias comerciales amplias hay que consultar la pagina de precios.
- La variante `tiny` no cubre matematicas, escritura manual ni OCR de alfabetos no latinos (aunque las capas de texto de PDF digitales funcionan en cualquier escritura).
- Los pesos del modelo por defecto solo funcionan dentro del paquete `indra-ocr`, que aplica su propio preprocesado y postprocesado; no son modelos autonomos.
- La variante `tiny` requiere ONNX Runtime 1.19 o superior por el uso de pesos INT4 opset-21.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible.
- Las cifras de benchmark de la variante `tiny` no son comparables con las de la variante `default` por diferencias de version del benchmark.

## Enlaces

- Hugging Face: https://huggingface.co/datalab-to/indra-ocr
- Variante Tiny: https://huggingface.co/datalab-to/indra-tiny
- Repositorio GitHub: https://github.com/datalab-to/indra
- Paquete PyPI: https://pypi.org/project/indra-ocr/
- Documentacion de benchmarks: https://github.com/datalab-to/indra/blob/main/docs/benchmarks.md
- Dataset OmniParseBench: https://huggingface.co/datasets/datalab-to/omni_parse_bench
- Pagina de precios y licencias: https://www.datalab.to/pricing
- Comunidad Slack: https://www.datalab.to/community
- Changelog de la plataforma: https://docs.datalab.to/platform/changelog
- Issues: https://github.com/datalab-to/indra/issues
