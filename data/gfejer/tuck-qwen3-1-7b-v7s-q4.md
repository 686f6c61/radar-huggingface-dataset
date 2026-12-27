# gfejer/tuck-qwen3-1.7b-v7s-q4

## Resumen

Tuck Qwen3 1.7B v7s q4 es un modelo de generación de texto especializado en clasificación documental y generación de nombres de fichero, desarrollado por el usuario gfejer como componente del proyecto Tuck, una aplicación de barra de menús para macOS que renombra y archiva documentos descargados según su contenido sin salir del equipo del usuario. El modelo deriva de Qwen/Qwen3-1.7B mediante ajuste fino QLoRA con la librería mlx-lm, después fusionado y cuantizado a 4 bits en formato MLX (0,97 GB).

Su función concreta es recibir los metadatos de un documento (nombre de fichero, URL de origen, tipo, metadatos y hasta 2.000 caracteres de texto) y devolver un objeto JSON con tres campos: `docType`, `title` e `issuer`. La aplicación construye después el nombre de fichero y la carpeta con código convencional, sin dejar esa decisión al modelo. Es relevante para desarrolladores que necesitan un modelo pequeño, ejecutable en Macs de 8 GB de memoria, con inferencia local y privacidad por diseño.

Este modelo es la variante rápida de la familia Tuck; la variante por defecto, más precisa, es tuck-qwen3-4b-v6-q6g32. Sustituye a tuck-qwen3-1.7b-v2-q4 con precisión equivalente y títulos más cortos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajustado con QLoRA y cuantizado a 4 bits |
| Parametros totales | 1,7B (modelo base Qwen3-1.7B); recuento del repositorio sin verificar |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la entrada se trunca a 2.000 caracteres de texto) |
| Tipos de cuantizacion | 4 bits (MLX) |
| Idiomas soportados | Inglés (mejor rendimiento); etiquetas del repositorio indican húngaro (hu) e inglés (en), pero la model card solo confirma inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (adaptador fusionado y cuantizado, 0,97 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only, y se ajusta con QLoRA usando mlx-lm sobre la base ya cuantizada a 4 bits. El ajuste emplea rango 16, cubre las 28 capas y todas las proyecciones de atención y MLP, durante aproximadamente 2 épocas sobre 7.506 ejemplos, con tasa de aprendizaje 1e-4, decaimiento coseno, 80 pasos de warm-up, batch 8 y 1.880 pasos, calculando la pérdida únicamente sobre la respuesta. Tras el ajuste, el adaptador se fusiona y el modelo se cuantiza a 4 bits (0,97 GB).

Los datos de entrenamiento son unos 7.500 documentos: PDFs reales del corpus CC-MAIN-2021-31 (Digital Corpora), ficheros de Office de Common Crawl (muchos de sitios escolares y universitarios), documentos sintéticos generados por el modelo profesor (facturas, recibos, extractos, tiques, reservas, cartas, contratos, formularios y material de curso, algunos simulados como escaneos y fotos), capturas de páginas web públicas y algunas fotos de Wikimedia Commons. Alrededor de un tercio son en inglés. Parte de los datos pasó por OCR de Apple Vision para introducir ruido de OCR real. Las etiquetas se destilaron de DeepSeek V4.1-Flash (con votación mayoritaria de tres ejecuciones en parte de los documentos). Se excluyeron las etiquetas con títulos de más de 60 caracteres, salvo artículos, libros y papers. No se usaron datos personales del autor en el entrenamiento.

## Capacidades

- Clasificación documental en 26 claves de `docType`: invoice, statement, contract, ticket, booking, certificate, form, letter, guide, lecture, notes, exercise, exam, homework, essay, presentation, book, article, whitepaper, datasheet, manual, spec, spreadsheet, screenshot, photo, image, other.
- Extracción de título y emisor (`title`, `issuer`) en formato JSON.
- Generación de nombres de fichero cortos y descriptivos a partir de los campos anteriores.
- Manejo de ruido de OCR procedente de escaneos y fotos.
- Salida estructurada en JSON, con decodificación voraz y restringida al esquema en la aplicación (título máximo de 80 caracteres, emisor máximo de 60).
- Soporte conversacional básico según la etiqueta del pipeline, aunque el modelo solo funciona con el prompt para el que fue entrenado.
- Títulos en el idioma del documento.
- No dispone de tool calling, modo de razonamiento general ni capacidades multimodales (el bloque think vacío ya forma parte de la plantilla del prompt).

## Casos de uso

- Renombrado y archivado local de descargas en macOS: la aplicación Tuck pasa al modelo nombre, URL, tipo, metadatos y hasta 2.000 caracteres de texto, y construye el nombre de fichero y la carpeta a partir del JSON devuelto, todo en el equipo del usuario.
- Organización de facturas y recibos personales: el modelo identifica el tipo (invoice), el título y el emisor (por ejemplo, "Example Energy"), lo que permite agruparlos por proveedor en carpetas.
- Clasificación de material académico descargado: detecta lecture, notes, exercise, exam, homework, essay o presentation en ficheros de universidades y escuelas, útil para estudiantes que acumulan PDFs de cursos.
- Procesamiento de documentos escaneados con OCR: al haber sido entrenado con ruido de OCR de Apple Vision, tolera texto imperfecto en facturas, formularios y tiques escaneados.
- Automatización de archivo en un flujo de trabajo de escritorio: al devolver JSON estricto y ejecutarse con decodificación voraz y restricción al esquema, la salida es directamente parseable sin postprocesado complejo.
- Gestión de documentación contractual y administrativa: la clasificación contract, statement, certificate o form permite separar documentos legales y bancarios en un archivo personal o de pequeña empresa.
- Procesamiento por lotes en un Mac de 8 GB: con unos 0,3 s por documento (mediana en M5 Pro) y 1,8 GB de pico, permite clasificar cientos de ficheros en pocos minutos sin GPU dedicada.

## Benchmarks y rendimiento

Los únicos datos de evaluación publicados en la model card son de precisión sobre conjuntos de documentos reales con etiquetas revisadas (290 documentos en total; conjunto retenido de 137 documentos públicos nunca usados para ajuste). Se considera correcto un documento cuando coinciden tipo, título (de forma laxa) y emisor.

| Metrica | Este modelo (1.7B q4) | Tuck 4B v6 q6g32 | Profesor (DeepSeek V4.1-Flash) |
|---|---|---|---|
| Precisión exacta (tipo + título + emisor) en conjunto retenido | 47% | 58% | 64% |
| Precisión en ficheros personales y públicos | 50% | No disponible | No disponible |
| Títulos de más de 50 caracteres en ficheros personales | 8% | No disponible (modelo anterior 1.7B v2: 15%; etiquetas revisadas: 6%) | No disponible |
| Latencia mediana por documento | ~0,3 s (M5 Pro) | No disponible | No disponible |
| Memoria pico | 1,8 GB | No disponible | No disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 1,8 GB de pico en inferencia según la model card; el objetivo declarado son Macs con 8 GB de memoria.
- GPU recomendadas: Apple Silicon (la evaluación se realizó en un M5 Pro); la librería es MLX, por lo que el despliegue está orientado a Macs con chips Apple.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon y al menos 8 GB de memoria unificada.
- Opciones de despliegue: MLX (mlx-lm, requerido; el modelo no es compatible con llama.cpp, vLLM, Ollama ni TGI por estar en formato MLX).
- Latencia y throughput: aproximadamente 0,3 s por documento (mediana en M5 Pro) con decodificación voraz y salida corta en JSON.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión (tarea Tuck) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gfejer/tuck-qwen3-1.7b-v7s-q4 | 1,7B, 4 bits | No disponible (entrada truncada a 2.000 caracteres) | 47% en conjunto retenido | Apache 2.0 | Hugging Face (MLX) |
| gfejer/tuck-qwen3-4b-v6-q6g32 | 4B, 6 bits (Q6) | No disponible | 58% en conjunto retenido | No disponible | Hugging Face |
| gfejer/tuck-qwen3-1.7b-v2-q4 | 1,7B, 4 bits | No disponible | 50% en ficheros personales y públicos; títulos más largos (15% > 50 caracteres) | No disponible | Hugging Face |
| DeepSeek V4.1-Flash (profesor) | No disponible | No disponible | 64% en conjunto retenido | Términos que permiten destilación | No disponible en la información proporcionada |

## Limitaciones y advertencias

- Construido específicamente para el prompt y el formato de entrada de Tuck; no es un modelo de chat general y solo funciona con el prompt de entrenamiento (el fichero tuck-model.json describe los marcadores y la versión del prompt).
- El mejor rendimiento se da en documentos en inglés; la mayoría de los demás idiomas apenas se han probado y se esperan más errores.
- Menos preciso que el modelo 4B, sobre todo en el campo `issuer`: el emisor puede confundirse con el sitio de origen del fichero en lugar de la organización emisora, y la aplicación descarta emisores que no aparecen en el documento.
- Los títulos pueden ser demasiado genéricos o demasiado detallados; existen riesgos de alucinación en campos no presentes en el texto de entrada.
- Restricción de formato: la salida debe consumirse como JSON según el esquema (title ≤ 80 caracteres, issuer ≤ 60); el código de la aplicación es quien construye el nombre del fichero y la fecha (nunca la fecha que devuelva el modelo).
- Licencia Apache 2.0, por lo que el uso comercial está permitido; el autor no impone restricciones adicionales en la model card.
- Dependencia del runtime MLX: la disponibilidad en Linux, Windows o GPUs NVIDIA no está soportada por el formato de pesos publicado.
- El recuento de parámetros del repositorio no está verificado; el tamaño del repo es de 1,0 GB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gfejer/tuck-qwen3-1.7b-v7s-q4
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo por defecto (4B): https://huggingface.co/gfejer/tuck-qwen3-4b-v6-q6g32
- Versión anterior (1.7B v2): https://huggingface.co/gfejer/tuck-qwen3-1.7b-v2-q4
- Repositorio de la aplicación Tuck: https://github.com/gfejer/tuck
- Librería MLX-LM: https://github.com/ml-explore/mlx-lm
- Digital Corpora (CC-MAIN-2021-31): https://digitalcorpora.org
- Common Crawl: https://commoncrawl.org
- Wikimedia Commons: https://commons.wikimedia.org
