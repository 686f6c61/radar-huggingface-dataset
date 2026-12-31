# loay/Arabic-OCR-Nemotron-3.5-Parse

## Resumen
Arabic-OCR-Nemotron-3.5-Parse es un modelo de vision-lenguaje (VLM) de 630,8 millones de parametros especializado en OCR de documentos arabes impresos y de archivo. Lo publica el usuario loay en Hugging Face como fine-tuning de nvidia/Nemotron-3.5-Parse y convierte imagenes de paginas (escaneos densos en varias columnas, documentos degradados y tablas complejas) en Markdown en orden de lectura, con tablas representadas mediante marcado HTML `<table>`.

El modelo resuelve el cuello de botella del OCR arabe libre: la mayoria de VLM genericos degradan la fidelidad de caracteres arabes, los diacriticos y el orden de lectura en documentos historicos, mientras que los sistemas propietarios introducen coste por pagina y dependencia de la nube. Con 631M de parametros y unos 1,5 GB de VRAM en bfloat16, el modelo puede desplegarse en una sola GPU consumer o de gama profesional. Segun el autor, alcanza una latencia mediana de unos 3,1 s por pagina en una L40S.

Es relevante ahora por su combinacion de tamano reducido, licencia OpenMDW-1.1 y mejoras sustanciales frente al modelo base en los dos benchmarks declarados: reduce el CER de Baseer de 37,37% a 12,80% en Misraj-DocOCR y de 43,52% a 15,53% en KITAB-PDF Reviewed. Solo soporta arabe e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM de tipo `nemotron_parse` (modelo base `nvidia/Nemotron-3.5-Parse`), con requisito de `custom_code` en transformers |
| Parametros totales | 630.800.504 (631M) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos publicados en bfloat16; no se documentan variantes cuantizadas |
| Idiomas soportados | Arabe (`ar`) e ingles (`en`) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors |
| Precision | bfloat16 |
| Tamano del repositorio | 1,3 GB |
| Pipeline | image-text-to-text |
| Libreria | transformers (requiere `trust_remote_code`, segun el tag `custom_code`) |
| Tokenizador | Normalizador NFC para preservar la fidelidad de caracteres arabes |
| Descargas y likes | 87 descargas, 1 like en el momento de la consulta |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura del VLM `nvidia/Nemotron-3.5-Parse`, identificado en el Hub con el tipo de modelo `nemotron_parse`, y se specializa en la transcripcion de paginas a Markdown con tablas HTML. No hay informacion publicada sobre el numero de capas, dimensiones ocultas, encoder visual ni longitud de contexto. El proceso de inferencia recomendado por el autor usa un tokenizador con normalizacion NFC y una decodificacion con cache de KV y codificacion del ViT una sola vez (`infer.py`), mas rapida que una llamada estandar a `generate()`.

El fine-tuning lo ha realizado el autor del repositorio (loay) sobre `nvidia/Nemotron-3.5-Parse`. No hay informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF, DPO o rejection sampling. El autor si indica que las mejoras se evaluan frente al modelo base sin modificar, y que para comparar tablas convirtio las tablas LaTeX del modelo base con el convertidor oficial `latex2html.py` de NVIDIA. La innovacion practica del modelo es el objetivo de salida (Markdown con tablas HTML) junto con la normalizacion NFC y la inferencia con cache, orientadas a reducir errores de caracteres arabes y latencia por pagina.

## Capacidades
- OCR de documentos arabes impresos y de archivo: escaneos densos en varias columnas, paginas degradadas y documentos con tipografias antiguas.
- Generacion de Markdown en orden de lectura, con parrafos, encabezados y estructura de documento.
- Extraccion de tablas complejas como marcado HTML `<table>` dentro de la salida Markdown.
- Salida conversacional y compatible con endpoints inferencia del Hub (`endpoints_compatible`), ademas de soporte multi-turno.
- Transcripcion de texto en arabe y en ingles.
- No se documenta soporte de tool calling ni de function calling en la informacion disponible.
- No se documenta modo de razonamiento explicito ni etiquetas think en la informacion disponible.
- No se documenta vision general mas alla del OCR de documentos, ni audio.

## Casos de uso
- Digitalizacion de fondos de archivo: el modelo convierte paginas escaneadas de libros, periodicos y actas de archivo a Markdown en orden de lectura, lo que permite indexar el texto en buscadores o repositorios digitales sin transcripcion manual. Es adecuado por su especializacion en documentos degradados y por su coste de inferencia reducido.
- Conversion de PDF a Markdown para RAG: un pipeline de OCR extrae texto y tablas de PDFs arabes para ingesta en sistemas de recuperacion aumentada; la salida Markdown y las tablas HTML reducen el trabajo de postprocesado antes de chunking y embedding.
- Extraccion de tablas financieras y administrativas: documentos que contienen tablas densas se transcriben con marcado HTML, facilitando su conversion a CSV o DataFrame mediante parsers HTML. El modelo logra TEDS de 49,96 en Misraj-DocOCR y 55,12 en KITAB-PDF Reviewed.
- Atencion al ciudadano con documentos arabes: un formulario o justificante en arabe se transcribe a texto estructurado para que un agente o un sistema backend lo valide, manteniendo la dependencia del OCR local y evitando enviar documentos personales a servicios en la nube.
- Digitalizacion de legislacion y boletines oficiales: el modelo permite seguir el flujo de actualizaciones de boletines oficiales en arabe y preparar una base de texto estructurado para consulta semantica; sus valores de chrF (89,78 y 87,93) indican una transcripcion fiel de caracteres a nivel de secuencia.
- Pipelines de control de calidad documental: dentro de un flujo de captura de documentos empresariales, el OCR genera una transcripcion Markdown que se compara con el documento original o con un sistema secundario para detectar paginas mal digitalizadas; la latencia de unos 3,1 s por pagina en L40S permite procesar lotes sin colas prolongadas.
- Procesos de revision con humanos: la salida en Markdown con tablas HTML puede mostrarse en un editor para revision y correccion, con un coste de despliegue de 1,5 GB de VRAM en bfloat16.

## Benchmarks y rendimiento
Los resultados que siguen son los declarados por el autor en la model card (no verificados por Hugging Face). Se comparan el modelo base y el fine-tuning sobre dos conjuntos de evaluacion, con las metricas calculadas por `nuqta_score.py` (Baseer, arXiv:2509.18174 apartado 7.1, sin recortes ni eliminacion de bucles) y por las metricas de Waraqa (`eval/score_suite.py`).

Mejora frente a `nvidia/Nemotron-3.5-Parse` sin modificar (las tablas del base convertidas con `latex2html.py` de NVIDIA):

| Dataset | Baseer CER | Plain Exact-Letter CER | chrF | TEDS | MARS | Token-Multiset F1 |
|---|---:|---:|---:|---:|---:|---:|
| Misraj-DocOCR (n=400) | 37,37% → 12,80% | 33,07% → 10,56% | 77,56 → 89,78 | 29,93 → 49,96 | 53,74 → 69,87 | 77,95% → 90,15% |
| KITAB-PDF Reviewed (n=62) | 43,52% → 15,53% | 31,82% → 11,18% | 73,37 → 87,93 | 19,36 → 55,12 | 46,37 → 71,53 | 71,29% → 89,05% |

Comparativa en Misraj-DocOCR (n=400) declarada por el autor:

| Modelo | Baseer CER | chrF | TEDS | MARS | Plain Exact-Letter CER | Token-Multiset F1 |
|---|---:|---:|---:|---:|---:|---:|
| loay/Arabic-OCR-LightOnOCR-3-0.8B | 11,77% | 90,93 | 57,04 | 73,98 | 9,34% | 91,10% |
| loay/Arabic-OCR-Nemotron-3.5-Parse | 12,80% | 89,78 | 49,96 | 69,87 | 10,56% | 90,15% |
| Nuqta-0.8B (GPU) | 13,53% | no disponible | 67,31 | 77,11 | 10,34% | 86,45% |
| Gemini 3.8 Flash (nube) | 14,72% | no disponible | 67,59 | 78,53 | 10,94% | 92,40% |
| Nuqta-4B (GPU) | 14,99% | no disponible | 74,40 | 81,78 | 12,18% | 85,76% |
| PG-OCR v2.0.0 multilingue (CPU) | 15,74% | 86,93 | 43,21 | 65,07 | 13,38% | 87,97% |
| g3ida/absir-arabic-ocr-mini-v1.1 | 17,10% | 86,00 | 41,80 | 63,90 | no disponible | no disponible |
| Waraqa v1 (CPU) | 23,55% | no disponible | 38,29 | 59,16 | 19,68% | 77,97% |

Otros datos declarados: en Misraj-DocOCR el modelo logra un Plain Median CER de 3,76% y en KITAB-PDF Reviewed de 4,23%. El autor senala 2 ejecuciones "runaway" y 0 errores en Misraj-DocOCR, sin errores en KITAB-PDF Reviewed. No se publican resultados de MMLU, HumanEval ni GSM8K, que no aplican a una tarea de OCR.

## Requisitos de hardware
- VRAM estimada: unos 1,5 GB en bfloat16, segun el autor. El repositorio ocupa 1,3 GB en disco.
- GPU recomendadas para referencia del autor: L40S, con una latencia mediana de aproximadamente 3,1 s por pagina usando el script `infer.py`.
- GPU consumer: con 1,5 GB de VRAM en bfloat16 cabe en practicamente cualquier GPU consumer moderna con soporte de bfloat16 (RTX 4060/4070/4080/4090, entre otras). No hay datos publicados de rendimiento en estas tarjetas.
- Opciones de despliegue: transformers con `trust_remote_code` y el script `infer.py` del repositorio (cache de KV y ViT una sola vez). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible; el repositorio no publica pesos GGUF.
- Latencia y throughput: mediana de 3,1 s por pagina en L40S; no se publican cifras de throughput por lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Baseer CER (Misraj-DocOCR) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loay/Arabic-OCR-Nemotron-3.5-Parse | 631M | no disponible | 12,80% | OpenMDW-1.1 | Hugging Face, pesos safetensors |
| loay/Arabic-OCR-LightOnOCR-3-0.8B | 853M | no disponible | 11,77% | no disponible | Hugging Face |
| SalahALHaismawi/Nuqta-Arabic-OCR-0.8B | ~0,8B | no disponible | 13,53% | no disponible | Hugging Face |
| SalahALHaismawi/Nuqta-Arabic-OCR-4B | ~4B | no disponible | 14,99% | no disponible | Hugging Face |
| lightonai/LightOnOCR-3-0.8B (base) | ~0,8B | no disponible | 28,32% | no disponible | Hugging Face |

La ficha no dispone de datos de contexto para ninguno de los modelos comparados. En el conjunto comparativo declarado por el autor, el modelo aqui descrito obtiene el segundo mejor CER y chrF, queda por detras de Nuqta en TEDS (49,96 frente a 67,31-74,40) y en MARS (69,87 frente a 77,11-81,78), y por delante de Gemini 3.8 Flash en Baseer CER.

## Limitaciones y advertencias
- El entrenamiento y la evaluacion proceden de dos conjuntos concretos (Misraj-DocOCR y KITAB-PDF Reviewed); no se ha documentado el comportamiento en otros dominios, tipografias o calidades de escaneo.
- Los resultados de benchmarks son declarados por el autor y figuran como no verificados en el model-index.
- El TEDS del modelo (49,96) es el mas bajo del grupo de modelos arabes de gama similar, pese a la mejora frente al base; conviene validar la extraccion de tablas en documentos propios antes de produccion.
- Algunas metricas de la model card incluyen textos de referencia o comparacion de terceros; considerese que las cifras de Gemini y otros modelos provienen del autor y no de una evaluacion independiente.
- Riesgo de alucinacion y de "runaway": el autor documenta 2 ejecuciones runaway en 400 paginas en Misraj-DocOCR, por lo que conviene implementar limite de tokens y deteccion de bucles en produccion.
- La normalizacion NFC es necesaria para no alterar caracteres arabes; usarla de forma distinta puede modificar las metricas de CER.
- Solo cubre arabe e ingles; no se documenta comportamiento multilingue fuera de esos idiomas.
- Requiere codigo personalizado (`trust_remote_code`) y el script de inferencia del repositorio; la latencia sin la cache de KV puede ser sensiblemente mayor.
- La licencia es OpenMDW-1.1: no se detallan aqui las condiciones totales de uso comercial, por lo que debe revisarse el texto completo antes de adoptarla en produccion.
- El contexto maximo de entrada no esta documentado, lo que dificulta dimensionar lotes de paginas o documentos muy extensos.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/loay/Arabic-OCR-Nemotron-3.5-Parse
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Parse
- Modelo hermano: https://huggingface.co/loay/Arabic-OCR-LightOnOCR-3-0.8B
- Modelo ONNX para CPU: https://huggingface.co/loay/pg-ocr-shared-v1
- Dataset Misraj-DocOCR: https://huggingface.co/datasets/Misraj/Misraj-DocOCR
- Dataset KITAB-PDF Reviewed: https://huggingface.co/datasets/Misraj/KITAB_pdf_to_markdown_reviewed
- Repositorio de evaluacion nuqta-ocr: https://github.com/SalahAlHaismawi/nuqta-ocr/blob/main/benchmarks/score.py
- Paper Baseer: https://arxiv.org/abs/2509.18174
- Modelo comparable Nuqta-0.8B: https://huggingface.co/SalahALHaismawi/Nuqta-Arabic-OCR-0.8B
- Modelo comparable Nuqta-4B: https://huggingface.co/SalahALHaismawi/Nuqta-Arabic-OCR-4B
- Modelo comparable LightOnOCR-3-0.8B: https://huggingface.co/lightonai/LightOnOCR-3-0.8B
- Modelo comparable PG-OCR v2.0.0 multilingue: https://huggingface.co/loay/pg-ocr-multilingual-v1
- Modelo comparable absir-arabic-ocr-mini-v1.1: https://huggingface.co/g3ida/absir-arabic-ocr-mini-v1.1
- Modelo comparable Waraqa v1: https://huggingface.co/ieasybooks-org/waraqa
