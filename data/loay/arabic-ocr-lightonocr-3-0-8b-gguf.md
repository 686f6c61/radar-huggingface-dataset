# loay/Arabic-OCR-LightOnOCR-3-0.8B-GGUF

## Resumen

Arabic-OCR-LightOnOCR-3-0.8B-GGUF es la version cuantizada en formato GGUF del modelo de vision-lenguaje `loay/Arabic-OCR-LightOnOCR-3-0.8B`, desarrollado por loay como parte de su coleccion de modelos abiertos de vision, layout y OCR. El modelo resuelve la tarea de OCR sobre documentos arabigos: convierte imagenes de paginas, tablas y material de archivo a texto Markdown estructurado. Es relevante porque el reconocimiento de arabe impreso presenta dificultades especificas (diacriticos, puntos de las letras, ligaduras) que los modelos OCR genericos abordan con menor precision, y este modelo se presenta como una alternativa especializada de menos de 1B de parametros con licencia Apache-2.0.

La arquitectura subyacente es `Qwen3_5ForConditionalGeneration` (un VLM multimodal de tipo transformer con proyector de vision) con 853M de parametros. Esta version GGUF se ha generado con `llama.cpp` y solo incluye cuantizaciones de mayor precision (BF16, F16, Q8_0 y Q6_K) porque el autor considera que las cuantizaciones agresivas dañan la fidelidad sobre diacriticos y puntos, ademas de ofrecer proyectores multimodales (`mmproj`) sin perdida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (VLM multimodal, transformer) |
| Parametros totales | 853M |
| Parametros activos | No procede (no es MoE) |
| Longitud de contexto | 8192 tokens (configuracion usada en la verificacion) |
| Tipos de cuantizacion | BF16, F16, Q8_0, Q6_K (proyectores mmproj en BF16 y F16) |
| Idiomas soportados | Arabe (ar) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`llama.cpp`) |

## Arquitectura y entrenamiento

El modelo es un VLM de 853M de parametros basado en la familia Qwen3.5, concretamente la clase `Qwen3_5ForConditionalGeneration`, que combina un codificador de vision con un modelo de lenguaje autoregresivo y un proyector multimodal. En la version GGUF, la inferencia se realiza mediante `llama.cpp` (`llama-mtmd-cli` o `llama-server`) cargando dos ficheros: el de pesos del modelo y el proyector multimodal (`mmproj`), sin el cual la entrada de imagen no funciona.

No se dispone en la informacion proporcionada de detalles sobre el volumen de datos de entrenamiento, su composicion, ni si se aplico RLHF/DPO. La model card destaca que el modelo dedicado a OCR sobre documentos arabigos se evalua con un script `nuqta_score.py` y se compara frente a datos de `Misraj/Misraj-DocOCR` y `Misraj/KITAB_pdf_to_markdown_reviewed`. La conversion GGUF se hizo con `convert_hf_to_gguf.py` y se verifico mediante `llama-mtmd-cli` con decodificacion voraz (`--temp 0 --top-p 1.0`) y imagenes acotadas a 1024/2048 px.

## Capacidades

- Generacion de texto y extraccion de contenido a partir de imagenes de documentos (OCR).
- Conversion de paginas escaneadas a Markdown estructurado, incluido soporte de tablas (etiquetas `table-ocr`).
- Entrada multimodal de imagen y texto (`image-text-to-text`), con proyector de vision obligatorio.
- Soporte de OCR en arabe y en ingles.
- Funcionamiento en modo conversacional/multiturno (etiqueta `conversational`).
- Inferencia local en CPU o GPU mediante `llama.cpp` (CLI y servidor HTTP).
- Modo determinista recomendado con decodificacion voraz para maximizar fidelidad en OCR.

## Casos de uso

- Digitalizacion de archivos historicos arabigos: el modelo convierte escaneos de paginas a Markdown, preservando diacriticos y puntos que las cuantizaciones agresivas degradarian. Es adecuado por su especializacion en OCR arabe y su licencia Apache-2.0, que permite uso en proyectos de archivistica.
- Extraccion de tablas de documentos: etiquetas `table-ocr` y el metrica TEDS indican que el modelo aborda la recuperacion de estructura de tablas, util para convertir informes o facturas arabigos a datos tabulares.
- Integracion en pipelines de digitalizacion en servidor: `llama-server` expone el modelo via HTTP con contexto de 8192 tokens, lo que permite encadenar llamadas desde servicios de procesamiento documental.
- Aplicaciones offline o privadas en CPU: las cuantizaciones Q8_0 (774 MB) y Q6_K (600 MB) con `mmproj` F16 (195 MB) permiten ejecutar OCR local en entornos sin GPU, manteniendo los documentos dentro de la organizacion.
- Prototipado de asistentes de lectura documental en arabe: el modelo puede procesar una imagen de pagina y devolver texto/Markdown que un sistema posterior analiza (busqueda, indexacion, extraccion de entidades).
- Evaluacion y benchmarking de pipelines OCR: el repo incluye metricas CER, chrF, TEDS y F1 de multiconjunto de tokens que sirven como referencia para comparar soluciones propias.
- Educacion y acceso a documentos digitalizados: conversion de material arabe a Markdown legible para herramientas de lectura, busqueda o sintesis.

## Benchmarks y rendimiento

Los benchmarks publicados son de la version GGUF frente a su propio BF16 (paridad), y los benchmarks del modelo padre se corresponden con la fuente en BF16.

Paridad de cuantizaciones (muestra de 2 paginas de `Misraj/Misraj-DocOCR`, CPU de 8 nucleos, imagen acotada a 1024 px):

| Cuantizacion | mmproj | CER medio vs. BF16 | CER muestra 0 | CER muestra 1 | Caracteres arabes | Tiempo medio (CPU 8 nucleos) |
|---|---|---:|---:|---:|---:|---:|
| BF16 | BF16 | 0.00% | 0.00% | 0.00% | 597 + 573 | 152.8 s |
| F16 | F16 | 0.14% | 0.28% | 0.00% | 597 + 573 | 155.5 s |
| Q8_0 | F16 | 1.07% | 0.94% | 1.20% | 597 + 570 | 81.9 s |
| Q6_K | F16 | 28.63% | 0.38% | 56.88% | 597 + 701 | 127.3 s |

Benchmarks del modelo padre (fuente `bfloat16`, evaluados con `nuqta_score.py`):

| Conjunto de datos | Baseer CER | Plain Exact-Letter CER | chrF | TEDS | MARS | Token-Multiset F1 |
|---|---:|---:|---:|---:|---:|---:|
| `Misraj/Misraj-DocOCR` (n=400) | 11.77% | 9.34% | 90.93 | 57.04 | 73.98 | 91.10% |
| `Misraj/KITAB_pdf_to_markdown_reviewed` (n=62) | 13.17% | 10.27% | 90.12 | 62.50 | 76.31 | 91.28% |

## Requisitos de hardware

- VRAM estimada (pesos + proyector): BF16/F16 ~1.41 GB + ~0.20 GB = ~1.61 GB; Q8_0 ~774 MB + ~195 MB = ~0.97 GB; Q6_K ~601 MB + ~195 MB = ~0.80 GB. El uso real de memoria es superior por activaciones y contexto.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria libre deberia bastar para Q8_0 y Q6_K; RTX 3060/4060, RTX 4090 o A100/H100 son opciones sobradas. El modelo cabe en GPU de consumo.
- CPU: el autor reporta tiempos en CPU de 8 nucleos: ~82 s por muestra con Q8_0 y ~153-156 s con BF16/F16 (imagenes de 1024 px, contexto 8192).
- Despliegue: `llama.cpp` mediante `llama-mtmd-cli` (CLI) y `llama-server` (servidor HTTP). No se documentan otras opciones en la informacion disponible.
- Latencia y throughput: no disponibles de forma sistematica; solo los tiempos puntuales de la tabla de paridad anteriores.

## Comparativa con modelos similares

No se dispone de datos de parametros y benchmarks de modelos comparables en la informacion proporcionada. La model card remite a la ficha del modelo padre para tablas comparativas ampliadas.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---:|---|---|---|
| loay/Arabic-OCR-LightOnOCR-3-0.8B-GGUF | 853M | 8192 | Apache-2.0 | GGUF (llama.cpp) | Cuantizaciones BF16/F16/Q8_0/Q6_K + mmproj |
| loay/Arabic-OCR-LightOnOCR-3-0.8B | 853M | no disponible | Apache-2.0 | no disponible (fuente HF) | Modelo padre BF16 |

## Limitaciones y advertencias

- La cuantizacion Q6_K muestra una degradacion severa en una de las muestras (CER 56.88% frente a 0.00% de BF16), por lo que no se recomienda para produccion; el autor recomienda Q8_0 como valor por defecto y omite Q5_K_M por paridad > 2.0%.
- Requiere cargar siempre el proyector `mmproj` (F16 recomendado); sin el, la entrada de imagen no funciona.
- Alcance de idiomas limitado a arabe e ingles; no se documentan otros idiomas.
- No se han publicado detalles de sesgos, riesgos de alucinacion ni datos de entrenamiento; los modelos OCR generativos pueden producir texto plausible que no esta en la imagen, por lo que conviene validar en tareas criticas.
- El OCR de documentos de alta resolucion requiere imagenes acotadas a 2048 px para mejor calidad, segun la model card.
- No se proporcionan metricas de rendimiento en GPU; los tiempos publicados son en CPU y de una muestra muy reducida (2 paginas), lo que limita su generalizacion.
- Licencia Apache-2.0 permisiva para uso comercial, pero el usuario debe verificar el cumplimiento de las condiciones de la licencia y de los datasets implicados.

## Enlaces

- Repository GGUF: https://huggingface.co/loay/Arabic-OCR-LightOnOCR-3-0.8B-GGUF
- Modelo base: https://huggingface.co/loay/Arabic-OCR-LightOnOCR-3-0.8B
- Coleccion de modelos OCR de loay: https://huggingface.co/collections/loay/open-vision-layout-and-ocr-models-by-loay
- `llama.cpp`: https://github.com/ggml-org/llama.cpp
- Datasets referenciados: `Misraj/Misraj-DocOCR` y `Misraj/KITAB_pdf_to_markdown_reviewed` (en Hugging Face)
