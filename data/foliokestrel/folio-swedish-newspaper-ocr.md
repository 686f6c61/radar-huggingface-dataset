# foliokestrel/folio-swedish-newspaper-ocr

## Resumen

Folio Swedish Newspaper OCR es un modelo especializado en reconocimiento óptico de caracteres (OCR) para prensa sueca del siglo XIX impresa en tipografía fraktur. Lo desarrolla el autor independiente foliokestrel y deriva del modelo base foliokestrel/folio-finnish-newspaper-ocr mediante ajuste fino sobre corpus de archivo suecos. Su propósito es transcribir líneas de periódicos históricos preservando la ortografía diplomática original, incluyendo la s larga (ſ), acentos y puntuación, algo que los motores OCR genéricos suelen normalizar o perder.

El modelo es extraordinariamente compacto: 1.312.303 parámetros totales y un repositorio de 0,1 GB, con pesos en ONNX y safetensors. Está diseñado para inferencia en CPU e incluso en WebAssembly, lo que lo hace viable en entornos sin GPU, como estaciones de digitalización de archivos o aplicaciones de lectura en navegador. Trabaja sobre recortes de línea (image-to-text) y se acompaña de un lector opcional de recortes de página completa que mejora la detección y el alineado.

Su relevancia actual reside en la digitalización masiva de patrimonio documental: ofrece una alternativa ligera y de licencia abierta (CC BY-SA 4.0) frente a motores comerciales o modelos neuronales pesados, con métricas de error publicadas sobre conjuntos de validación reales de la Kungliga biblioteket (Biblioteca Nacional de Suecia).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para image-to-text sobre recortes de línea (detalles de capas no disponibles); pesos exportados a ONNX |
| Parametros totales | 1.312.303 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen a texto por línea, no de contexto textual) |
| Tipos de cuantizacion | FP32 (grafo de 5,26 MB) y un modelo compacto de 1,33 MB para CPU y WebAssembly; no se detallan otros formatos de cuantización |
| Idiomas soportados | Sueco (sv) |
| Licencia | CC BY-SA 4.0 (con avisos separados LICENSE-CODE y LICENSE-DATA en el repositorio) |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que es un modelo de imagen a texto orientado a líneas de texto y exportado a ONNX para inferencia en CPU. El tamaño (1,31 millones de parámetros) sugiere una red convolucional o un transformer muy reducido especializado en reconocimiento de glifos fraktur, no un modelo generativo de propósito general. El repositorio incluye un grafo FP32 de 5,26 MB y un modelo compacto de 1,33 MB para CPU y WebAssembly, además de un lector opcional de recortes de página con pesos propios.

El entrenamiento se apoya en los conjuntos Riksarkivet/swedish_fraktur y foliokestrel/swedish-fraktur-line-provenance, y deriva del modelo foliokestrel/folio-finnish-newspaper-ocr mediante ajuste fino. La model card menciona evaluación sobre 2.888 recortes de línea procedentes de siete cabeceras de periódico no vistas durante el entrenamiento, así como un conjunto posterior de 624 líneas. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO (no aplicable en un modelo OCR). Como innovación destacable, el lector opcional de recortes de página reduce el error de carácter del 5,54 % al 4,91 % en rectángulos verificados, y la opción de enderezado de líneas inclinadas (`--straighten`) baja el CER del 4,91 % al 3,01 % en recortes registrados de periódicos tempranos.

## Capacidades

- Transcripción de líneas de texto impreso en fraktur sueco del siglo XIX, preservando s larga (ſ), acentos y puntuación diplomática.
- Lectura de recortes de línea en PNG o JPEG, con soporte de múltiples rutas en una sola invocación.
- Enderezado opcional de líneas inclinadas para mejorar la precisión en escaneos torcidos.
- Lector opcional de recortes de página completa que localiza líneas y las transcribe.
- Generación de PDF buscable a partir de escaneos de periódicos (extra PDF del paquete Python).
- Producción de ediciones de lectura en EPUB con transcripciones enlazadas al impreso original.
- Inferencia en CPU y WebAssembly, sin necesidad de GPU.
- Procesamiento por lotes de imágenes multipágina TIFF y salida en JSON.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo thinking; es un modelo OCR especializado y de dominio estrecho.

## Casos de uso

- Digitalización de archivos de prensa histórica: procesar lotes de escaneos de la Kungliga biblioteket y generar transcripciones que preserven la ortografía original, adecuado por su bajo coste computacional y su entrenamiento específico en fraktur sueco.
- Creación de PDF buscable: usar `folio-swedish-ocr pdf` para convertir escaneos de números completos en PDF con capa de texto, útil para bibliotecas y hemerotecas que necesitan indexar colecciones sin GPU.
- Ediciones de lectura en EPUB: generar ediciones navegables de anuncios y avisos de época (por ejemplo, el número de *Dagligt Allehanda* del 20 de febrero de 1823) con enlaces entre transcripción e imagen original para investigadores y público general.
- Investigación lingüística y filológica: estudiar la evolución ortográfica del sueco decimonónico conservando la s larga y los acentos, gracias a la fidelidad diplomática del modelo.
- Integración en aplicaciones web sin servidor GPU: desplegar el modelo compacto de 1,33 MB en WebAssembly para que usuarios consulten recortes de periódicos directamente en el navegador.
- Pipeline de enriquecimiento de catálogos: combinar el lector de página con el de línea para extraer texto estructurado de anuncios y noticias, alimentando motores de búsqueda internos de archivos.
- Comparación y control de calidad frente a Tesseract: usar las métricas publicadas (CER del 4,33 % frente al 8,88 % de Swedish Fraktur Kraken) para decidir el motor OCR en proyectos de digitalización.

## Benchmarks y rendimiento

| Conjunto de evaluación | Métrica | Folio Swedish OCR | Referencia comparada |
|---|---|---|---|
| 2.888 recortes de línea, siete cabeceras no vistas | CER | 4,33 % (7.185 ediciones en 165.877 caracteres) | Swedish Fraktur Kraken: 8,88 % (14.729 ediciones) |
| Rango por cabecera (siete títulos) | CER | 1,63 % – 15,53 % | No disponible |
| 624 líneas de periódicos posteriores | CER | 9,63 % (modelo compacto) / 9,68 % (modelo de 5,26 MB) | No disponible |
| Siete títulos originales, modelo compacto | CER | 4,35 % (compacto) / 4,33 % (5,26 MB) | No disponible |
| Recortes verificados, lector de página | CER | 4,91 % (frente a 5,54 % del lector de línea) | No disponible |
| 22 páginas con detecciones Tesseract | CER de línea conocida | 7,18 % (frente a 7,95 %), contando líneas perdidas como deleciones | No disponible |
| Recortes registrados tempranos con enderezado | CER | 3,01 % (frente a 4,91 % sin enderezar) | No disponible |
| Muestra posterior con enderezado | CER | 8,97 % (frente a 8,85 % sin enderezar) | No disponible |
| 192 líneas recortadas, CPU monohilo | Tiempo | 24,6 % y 24,5 % menos tiempo que FP32 en dos ejecuciones | No disponible |

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está pensado para inferencia en CPU (grafo ONNX FP32 de 5,26 MB y variante compacta de 1,33 MB).
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente. No se documentan requisitos de GPU.
- Cabe en cualquier hardware consumer, incluidos navegadores mediante WebAssembly con el modelo compacto.
- Opciones de despliegue: paquete Python `folio_swedish_newspaper_ocr` (wheel 0.3.0), ONNX Runtime, WebAssembly; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: el modelo compacto usó un 24,6 % y un 24,5 % menos de tiempo que FP32 en dos ejecuciones monohilo sobre 192 líneas; en la comparación de seis escaneos completos, el ahorro de tiempo total fue del 4,6 %.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER (2.888 líneas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Folio Swedish Newspaper OCR | 1,31 M | No aplica (línea a texto) | 4,33 % | CC BY-SA 4.0 | Hugging Face, ONNX y safetensors |
| Swedish Fraktur Kraken | No disponible | No aplica | 8,88 % | No disponible en la información | Motor Kraken, referencia comparada en la model card |
| Tesseract (línea base) | No disponible | No aplica | 7,95 % (CER de línea conocida en 22 páginas, con deleciones) | Apache 2.0 (dato general, no confirmado en la información) | Ampliamente disponible |
| foliokestrel/folio-finnish-newspaper-ocr (modelo base) | No disponible | No aplica | No disponible | No disponible en la información | Hugging Face |

## Limitaciones y advertencias

- Dominio estrecho: solo transcribe sueco impreso en fraktur del siglo XIX; no es un modelo generativo ni sirve para otras lenguas o tipografías sin reentrenamiento.
- Riesgo de error variable según cabecera: el CER oscila entre el 1,63 % y el 15,53 % en los siete títulos evaluados, por lo que la calidad no es homogénea entre publicaciones.
- El enderezado de líneas no siempre mejora: en la muestra posterior el CER empeoró ligeramente (del 8,85 % al 8,97 %), así que conviene validar por lote.
- El lector de recortes de página tiene pesos propios y debe descargarse por separado; no es el mismo modelo que el lector de línea.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a compartir las obras derivadas bajo la misma licencia y a atribuir; revisar los avisos LICENSE-CODE y LICENSE-DATA del repositorio, que pueden imponer condiciones distintas para código y datos.
- No se documentan sesgos sociales ni de alucinación en el sentido generativo, pero sí existe riesgo de transcripciones incorrectas en glifos ambiguos, manchas o deterioro del papel.
- Sin datos publicados sobre sesgos demográficos, robustez frente a ruido extremo o comportamiento en otras variantes del sueco.
- El modelo tiene 0 likes y 258 descargas, lo que indica adopción temprana y poca validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foliokestrel/folio-swedish-newspaper-ocr
- Visor de ejemplo (Nya Dagligt Allehanda, 17 de abril de 1894): https://foliokestrel-swedish-newspaper-word-finder.static.hf.space/index.html#q=Flyglar&reader=folio&page=bib19227462_18940417_147640_87_0004&line=848&source=folio&word=25
- Versión en sueco del ejemplo: https://foliokestrel-swedish-newspaper-word-finder.static.hf.space/sv.html#q=Flyglar&reader=folio&page=bib19227462_18940417_147640_87_0004&line=848&source=folio&word=25
- Dataset de páginas OCR buscables: https://huggingface.co/datasets/foliokestrel/swedish-newspaper-page-ocr
- Wheel del paquete Python: https://huggingface.co/foliokestrel/folio-swedish-newspaper-ocr/resolve/main/python/folio_swedish_newspaper_ocr-0.3.0-py3-none-any.whl
- Evaluación del enderezado de líneas: page-crops/evaluation/line-straightening/README.md (dentro del repositorio)
- Resultados por título y página: evaluation/results.json (dentro del repositorio)
- Modelo compacto: compact/README.md (dentro del repositorio)
- Lector de recortes de página: page-crops/README.md (dentro del repositorio)
- Comparación de CPU: page-crops/evaluation/cpu-reader/README.md (dentro del repositorio)
- Documentación del paquete Python: python/README.md (dentro del repositorio)
- EPUB de ejemplo (Dagligt Allehanda, 1823): https://huggingface.co/foliokestrel/folio-swedish-newspaper-ocr/resolve/main/page-crops/pdf/reviewed/issue/notices/dagligt-1823-notices.epub?download=true
- Guía para crear una edición de lectura: page-crops/pdf/reviewed/issue/notices/README.md (dentro del repositorio)
- Modelo base: https://huggingface.co/foliokestrel/folio-finnish-newspaper-ocr
