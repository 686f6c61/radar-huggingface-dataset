# foliokestrel/folio-swedish-newspaper-ocr

## Resumen

Folio Swedish Newspaper OCR es un modelo especializado en reconocimiento óptico de caracteres (OCR) para prensa histórica sueca del siglo XIX. Lo desarrolla el autor independiente foliokestrel y deriva del modelo base foliokestrel/folio-finnish-newspaper-ocr, adaptado ahora al sueco y a la tipografía fraktur. Su propósito es transcribir líneas de periódicos antiguos preservando la ortografía diplomática, incluyendo la s larga (ſ), acentos y puntuación original, tarea en la que los motores OCR genéricos suelen fallar.

El modelo es extremadamente compacto: 1.312.303 parámetros en formato safetensors, con un repositorio de 0,3 GB. Está diseñado para inferencia en CPU e incluso en WebAssembly, lo que lo hace viable en entornos sin GPU. Se distribuye también una versión compacta de 1,33 MB y un kit offline de 17,24 MB para lectura de páginas completas con coordenadas ALTO.

Su relevancia actual radica en la digitalización de archivos históricos: bibliotecas como la Kungliga biblioteket necesitan transcribir millones de líneas de periódicos con precisión y bajo coste computacional. El modelo reporta un 4,33 % de CER en 2.888 recortes de línea de siete cabeceras no vistas, frente al 8,88 % de Swedish Fraktur Kraken en el mismo conjunto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo image-to-text de 1,31 M de parámetros; arquitectura concreta no detallada en la información) |
| Parametros totales | 1.312.303 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 y una variante compacta de 1,33 MB para CPU/WebAssembly; no se detallan otros formatos |
| Idiomas soportados | sueco (sv) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna (transformer, CNN u otra), más allá de que se trata de un modelo image-to-text de 1,31 millones de parámetros y que se distribuye en safetensors y ONNX. El modelo deriva de foliokestrel/folio-finnish-newspaper-ocr mediante un proceso de adaptación al sueco, y se ha entrenado con los conjuntos de datos Riksarkivet/swedish_fraktur y foliokestrel/swedish-fraktur-line-provenance.

El entrenamiento está orientado a la transcripción de líneas de periódicos del siglo XIX con ortografía diplomática, preservando la s larga, acentos y puntuación. Se menciona una variante opcional `page-crops` con pesos propios que reduce el error de carácter del 5,54 % al 4,91 % en 2.888 rectángulos verificados, y una técnica de enderezado de línea (`--straighten`) que en rectángulos tempranos registrados bajó el error del 4,91 % al 3,01 %. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Transcripción de líneas de texto de prensa histórica sueca del siglo XIX en tipografía fraktur.
- Preservación de ortografía diplomática: s larga (ſ), acentos y puntuación original.
- Lectura de páginas completas mediante el kit offline con detección de líneas y coordenadas ALTO.
- Procesamiento por lotes de recortes de línea, varios archivos o fotogramas TIFF de forma concurrente.
- Enderezado opcional de líneas inclinadas para mejorar la precisión.
- Comparación de lecturas OCR contra el recorte original para tareas de corrección.
- Exportación de texto, coordenadas y fuente OCR para edición en PAGE y PDF buscable.
- Inferencia en CPU y WebAssembly, sin necesidad de GPU.
- Integración con flujos OCR-D mediante PAGE line polygons.
- No se documentan capacidades de tool calling, agentes, visión general, audio ni modo de razonamiento.

## Casos de uso

- Digitalización de archivos de prensa histórica: el modelo transcribe líneas de periódicos del siglo XIX con un CER del 4,33 % en cabeceras no vistas, adecuado para proyectos de bibliotecas nacionales que necesitan texto buscable a gran escala sin GPU.
- Creación de lectores offline a partir de escaneos propios: el kit de 17,24 MB permite convertir JPEG, PNG, TIFF multipágina o páginas PDF seleccionadas en un lector con coordenadas ALTO, útil para investigadores que trabajan sin conexión.
- Corrección y prueba de lectura (proofreading): al exportar cada línea con su texto, coordenadas y fuente OCR, se pueden comparar lecturas y corregir en un editor PAGE antes de generar un PDF buscable.
- Procesamiento por lotes en servidores sin GPU: la inferencia en CPU y el procesamiento concurrente de recortes permiten ejecutar la transcripción de miles de líneas en hardware convencional.
- Investigación lingüística histórica: la preservación de la s larga y la ortografía diplomática facilita estudios sobre evolución del sueco escrito y tipografía de la época.
- Evaluación y selección de motores OCR: el comando de comparación sobre líneas transcritas manualmente permite decidir qué configuración funciona mejor para una cabecera concreta antes de procesar el corpus completo.
- Integración en flujos OCR-D: la lectura local de PAGE line polygons existentes permite incorporar el modelo a pipelines de digitalización ya establecidos.

## Benchmarks y rendimiento

| Conjunto de evaluación | Métrica | Folio Swedish | Swedish Fraktur Kraken |
|---|---|---|---|
| 2.888 recortes de línea, 7 cabeceras no vistas | CER | 4,33 % (7.185 ediciones en 165.877 caracteres) | 8,88 % (14.729 ediciones) |
| 624 líneas de prensa posterior (modelo compacto 1,33 MB) | CER | 9,63 % | no disponible |
| 7 cabeceras originales (modelo compacto 1,33 MB) | CER | 4,35 % | no disponible |
| 7 cabeceras originales (modelo 5,26 MB) | CER | 4,33 % | no disponible |
| Recortes directos de escaneo, reader `page-crops` | CER | 4,91 % (frente a 5,54 % sin él) | no disponible |
| 22 páginas con detecciones Tesseract, líneas conocidas | CER | 7,18 % (frente a 7,95 %) | no disponible |
| Rectángulos tempranos registrados, con `--straighten` | CER | 3,01 % (frente a 4,91 %) | no disponible |

El CER del lector sueco oscila entre el 1,63 % y el 15,53 % según la cabecera. El modelo compacto de 1,33 MB usa entre un 24,5 % y un 24,6 % menos de tiempo que FP32 en CPU.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo está pensado para inferencia en CPU.
- GPU recomendadas: no aplica; el modelo funciona en CPU y WebAssembly.
- Cabe en cualquier equipo consumer: el modelo completo ocupa 0,3 GB de repositorio y la variante compacta 1,33 MB; el kit offline de página completa pesa 17,24 MB.
- Opciones de despliegue: paquete Python `folio-swedish-ocr` (instalable vía pip), ONNX Runtime, WebAssembly en navegador, flujos OCR-D.
- Latencia y throughput: no se publican cifras absolutas; se indica que la variante CPU usa aproximadamente un 24,5 % menos de tiempo que FP32.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER (mismo conjunto) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Folio Swedish Newspaper OCR | 1,31 M | no disponible | 4,33 % | CC BY-SA 4.0 | Hugging Face, ONNX, WebAssembly |
| Swedish Fraktur Kraken | no disponible | no disponible | 8,88 % | no disponible | no disponible |
| Tesseract (referencia en la model card) | no disponible | no disponible | usado como comparación cualitativa, sin cifra agregada | no disponible | no disponible |

La información proporcionada solo ofrece comparación cuantitativa frente a Swedish Fraktur Kraken en el conjunto de 2.888 recortes; para el resto de alternativas no hay datos suficientes.

## Limitaciones y advertencias

- Especializado exclusivamente en sueco y en prensa histórica del siglo XIX; no es un OCR genérico ni multilingüe.
- El CER varía notablemente por cabecera (del 1,63 % al 15,53 %), por lo que el rendimiento puede degradarse en publicaciones con tipografía o calidad de escaneo distintas.
- En líneas de prensa posterior el error sube al 9,63 % con el modelo compacto, lo que sugiere menor robustez fuera del dominio temporal de entrenamiento.
- Riesgo de errores en palabras con ampersand y ligaduras: la model card documenta un caso en que el modelo agrupó el ampersand y una palabra en un solo token OCR.
- No se documentan sesgos demográficos ni de contenido; al ser un modelo OCR, el riesgo principal es la alucinación de caracteres en zonas degradadas del escaneo.
- La licencia CC BY-SA 4.0 permite uso comercial pero exige atribución y compartir las obras derivadas bajo la misma licencia, lo que puede condicionar su integración en productos propietarios.
- Requiere corrección humana (proofreading) para producción de texto buscable de alta calidad, especialmente en cabeceras con CER alto.
- No se detallan la arquitectura interna, la longitud de contexto ni el volumen de datos de entrenamiento, lo que limita la evaluación técnica profunda.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foliokestrel/folio-swedish-newspaper-ocr
- Modelo base: https://huggingface.co/foliokestrel/folio-finnish-newspaper-ocr
- Dataset de páginas OCR: https://huggingface.co/datasets/foliokestrel/swedish-newspaper-page-ocr
- Dataset de orientación de líneas: https://huggingface.co/datasets/foliokestrel/swedish-newspaper-line-orientation
- Ejemplo interactivo (anuncio de piano, 1894): https://foliokestrel-swedish-newspaper-word-finder.static.hf.space/index.html#q=Flyglar&reader=folio&page=bib19227462_18940417_147640_87_0004&line=848&source=folio&word=25
- Versión en sueco del ejemplo: https://foliokestrel-swedish-newspaper-word-finder.static.hf.space/sv.html#q=Flyglar&reader=folio&page=bib19227462_18940417_147640_87_0004&line=848&source=folio&word=25
- Lector del programa de conciertos de 1823: https://foliokestrel-swedish-newspaper-lines.static.hf.space/dagligt-1823/index.html?q=Wellingtons
- Guía para crear un lector a partir de escaneos: https://huggingface.co/foliokestrel/folio-swedish-newspaper-ocr/blob/main/python/scan-reader/README.md
- Documentación del paquete Python: https://huggingface.co/foliokestrel/folio-swedish-newspaper-ocr/blob/main/python/README.md
- Ejemplo de lotes y tiempos en CPU: https://huggingface.co/foliokestrel/folio-swedish-newspaper-ocr/blob/main/python/line-workers/README.md
- Reader de recortes de página: https://huggingface.co/foliokestrel/folio-swedish-newspaper-ocr/blob/main/page-crops/README.md
- Evaluación de enderezado de línea: https://huggingface.co/foliokestrel/folio-swedish-newspaper-ocr/blob/main/page-crops/evaluation/line-straightening/README.md
- Modelo compacto: https://huggingface.co/foliokestrel/folio-swedish-newspaper-ocr/blob/main/compact/README.md
- Integración OCR-D: https://huggingface.co/foliokestrel/folio-swedish-newspaper-ocr/blob/main/ocrd/README.md
- Resultados de evaluación: https://huggingface.co/foliokestrel/folio-swedish-newspaper-ocr/blob/main/evaluation/results.json
