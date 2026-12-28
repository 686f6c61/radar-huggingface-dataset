# loay/Arabic-OCR-Nemotron-3.5-Parse

## Resumen

Arabic-OCR-Nemotron-3.5-Parse es un modelo de vision-lenguaje (VLM) especializado en OCR de documentos arabigos impresos y de archivo, afinado por el usuario loay a partir del modelo base nvidia/Nemotron-3.5-Parse. Su tarea principal es transcribir paginas escaneadas (incluyendo documentos densos a multiples columnas, paginas degradadas y tablas complejas) a Markdown respetando el orden de lectura y con tablas en HTML, con una latencia mediana de aproximadamente 3,1 s por pagina en L40S.

El modelo tiene 630.800.504 parametros (unos 631 millones) en precision bfloat16, lo que lo situa en la categoria de VLM ligeros desplegables en una sola GPU. Soporta arabe e ingles (codigos ar y en) y se distribuye bajo licencia openmdw-1.1 en formato safetensors con codigo personalizado, lo que exige confiar en la implementacion remota del repositorio.

Es relevante ahora porque cubre un nicho poco atendido: el OCR de calidad sobre documentos arabigos con estructura compleja (tablas y orden de lectura) a un coste de inferencia muy bajo. Segun los datos del autor, su CER en Baseer es competitivo con modelos de mas del doble de tamano como Nuqta-0.8B y Nuqta-4B, y supera a Gemini 3.8 Flash en el set KITAB-PDF Reviewed, aunque con menor TEDS en tablas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language Model (VLM) de tipo image-text-to-text, arquitectura `nemotron_parse` con codigo personalizado (detalle interno no disponible) |
| Parametros totales | 630.800.504 (aproximadamente 631 M) segun metadatos del Hub |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (distribucion en bfloat16; no se documentan cuantizaciones) |
| Idiomas soportados | Arabe (ar) e ingles (en) |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors |

Otros datos: repositorio de 1.3 GB, precision bfloat16, VRAM aproximada de 1.5 GB en bfloat16 segun el autor, pipeline image-text-to-text, libreria transformers con trust_remote_code.

## Arquitectura y entrenamiento

El modelo es un VLM afinado sobre nvidia/Nemotron-3.5-Parse, con arquitectura identificada en los metadatos como `nemotron_parse`. No se proporciona en la documentacion disponible el detalle interno de la torre de vision ni del decoder (tipo de atencion, numero de capas, dimensiones). El autor destaca dos detalles tecnicos de inferencia: un normalizador de tokenizer NFC que preserva la fidelidad de los caracteres arabigos, y una decodificacion con KV cache y "ViT-once" (procesar la imagen una sola vez) implementada en el script `infer.py` incluido, que es notablemente mas rapida que la generacion sin cache.

La afinacion se dirige a transcripcion de documentos arabigos a Markdown con tablas HTML. La model card menciona pruebas sobre los conjuntos Misraj/Misraj-DocOCR (n=400) y Misraj/KITAB_pdf_to_markdown_reviewed (n=62), evaluados con la herramienta upstream `nuqta_score.py` sin recorte ni eliminacion de bucles, y con la suite simetrica de Waraqa para CER exact-letter y token-multiset F1. No se informa en la informacion disponible del numero de tokens de entrenamiento, composicion del dataset, ni de un proceso especifico de RLHF o DPO.

## Capacidades

- OCR de documentos arabigos impresos y de archivo, incluyendo escaneos degradados y paginas densas a multiples columnas.
- Salida en Markdown con orden de lectura correcto y tablas complejas en HTML.
- Transcripcion de tablas con evaluacion especifica de estructura (TEDS y MARS).
- Soporte de ingles junto con arabe.
- Prompts estructurados mediante etiquetas de control incluidas en el prompt de ejemplo (`</s>`, `<no_bbox>`, `<no_classes>`, `<output_markdown>`, `<predict_no_text_in_pic>`), que controlan el formato de salida.
- Inferencia conversacional y multimodo image-text-to-text.
- Decodificacion con KV cache y procesado de ViT una sola vez a traves de `infer.py`, con un guard contra bucles repetitivos.
- No se documentan tool calling, function calling, uso de agentes ni capacidades de audio en la informacion disponible.

## Casos de uso

- Digitalizacion de archivos historicos arabigos: el modelo transcribe paginas antiguas y degradadas a Markdown, permitiendo indexar fondos documentales sin OCR propietario basado en la nube.
- Procesamiento de libros y memorias a multiples columnas: el orden de lectura preservado permite reconstruir el flujo de texto de paginas densas en un unico Markdown utilizable.
- Extraccion de tablas de documentos administrativos: la salida HTML de tablas (con TEDS de referencia de 49,96 en DocOCR) sirve como entrada a pipelines ETL que cargan datos tabulares en bases de datos.
- Pipeline de PDF a Markdown en lotes: combinado con KITAB-PDF el modelo rinde con CER Baseer de 15,53% y chrF de 87,93, adecuado para convertir corpus PDF a Markdown de forma reproducible.
- Aplicaciones en produccion con requisitos de baja latencia: con 1,5 GB de VRAM y unos 3,1 s por pagina en L40S, puede ejecutarse en una sola GPU y atender cargas documentales medianas sin infraestructura dedicada.
- Despliegue en entornos con restricciones de privacidad: al ser un modelo abierto ejecutable en local, es valido para documentos sensibles que no deben salir a servicios cloud.
- Integracion como componente en un stack OCR hibrido: puede combinarse con el modelo hermano `loay/pg-ocr-shared-v1` (ONNX puro en CPU) para escenarios sin GPU y con `loay/Arabic-OCR-LightOnOCR-3-0.8B` cuando se requiere mayor calidad en tablas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados en el model-index, `verified: false`) sobre Misraj/Misraj-DocOCR (n=400) y Misraj/KITAB_pdf_to_markdown_reviewed (n=62). El propio autor advierte de que un atributo HTML defectuoso emitido por el modelo provoco un `ValueError` en TableTree upstream y se puntuo 0,0 en una pagina en cada split (marcado con asterisco).

### Misraj-DocOCR (n=400)

| Modelo | Baseer CER | chrF | TEDS | MARS | Plain Exact-Letter CER | Plain Median CER | Token-Multiset F1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Arabic-OCR-LightOnOCR-3-0.8B | 11,77% | 90,93 | 57,04 | 73,98 | 9,34% | 3,27% | 91,10% |
| **Arabic-OCR-Nemotron-3.5-Parse** | 12,80% | 89,78 | 49,96* | 69,87 | 10,56% | 3,76% | 90,15% |
| Nuqta-0.8B (GPU) | 13,53% | no disponible | 67,31 | 77,11 | 10,34% | 3,77% | 86,45% |
| Gemini 3.8 Flash (cloud) | 14,72% | no disponible | 67,59 | 78,53 | 10,94% | 2,31% | 92,40% |
| Nuqta-4B (GPU) | 14,99% | no disponible | 74,40 | 81,78 | 12,18% | 3,11% | 85,76% |
| PG-OCR v2.0.0 multi (CPU) | 15,74% | 86,93 | 43,21 | 65,07 | 13,38% | 5,10% | 87,97% |
| Waraqa v1 (CPU) | 23,55% | no disponible | 38,29 | 59,16 | 19,68% | 11,68% | 77,97% |

### KITAB-PDF Reviewed (n=62)

| Modelo | Baseer CER | chrF | TEDS | MARS | Plain Exact-Letter CER | Plain Median CER | Token-Multiset F1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Arabic-OCR-LightOnOCR-3-0.8B | 13,17% | 90,12 | 62,50 | 76,31 | 10,27% | 3,15% | 91,28% |
| Nuqta-0.8B (GPU) | 14,09% | no disponible | 61,02 | 74,18 | 13,49% | 3,78% | 86,66% |
| Nuqta-4B (GPU) | 14,38% | no disponible | 63,07 | 76,26 | 11,19% | 4,55% | 88,60% |
| **Arabic-OCR-Nemotron-3.5-Parse** | 15,53% | 87,93 | 55,12* | 71,53 | 11,18% | 4,23% | 89,05% |
| Gemini 3.8 Flash (cloud) | 15,66% | no disponible | 66,29 | 78,25 | 12,50% | 4,48% | 90,73% |
| Waraqa v1 (CPU) | 23,80% | no disponible | 54,85 | 69,32 | 19,21% | 9,75% | 84,37% |

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,5 GB en bfloat16, segun el autor.
- GPU recomendadas: el autor reporta una latencia mediana de unos 3,1 s/pagina en una NVIDIA L40S; por su tamano (631 M) el modelo es adecuado para RTX 3090, RTX 4090, A10 y A100/H100, aunque no se publican mediciones especificas en estas tarjetas.
- Cabe en GPU de consumo: si, dado que 1,5 GB de VRAM en bfloat16 es inferior a la memoria de cualquier GPU consumer moderna (e.g., RTX 3060 12 GB hacia arriba). No se documentan pesos GGUF para llama.cpp.
- Opciones de despliegue: transformers con `trust_remote_code=True` (codigo personalizado obligatorio), script `infer.py` recomendado del propio repositorio. No se documentan recetas para vLLM, TGI, Ollama ni llama.cpp.
- Latencia y throughput: mediana aproximada de 3,1 s/pagina en L40S con `infer.py`; el autor indica que la decodificacion con KV cache y ViT-once es "mucho mas rapida" que `generate()` sin cache, pero no da cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER Baseer (DocOCR / KITAB) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arabic-OCR-Nemotron-3.5-Parse | 631 M | no disponible | 12,80% / 15,53% | openmdw-1.1 | Hugging Face, safetensors |
| loay/Arabic-OCR-LightOnOCR-3-0.8B | 853 M | no disponible | 11,77% / 13,17% | no disponible | Hugging Face, safetensors |
| loay/pg-ocr-shared-v1 | no disponible | no disponible | 15,74% (DocOCR) / no disponible | no disponible | Hugging Face, ONNX CPU |
| Nuqta-0.8B | no disponible | no disponible | 13,53% / 14,09% | no disponible | evaluado en GPU |
| Nuqta-4B | no disponible | no disponible | 14,99% / 14,38% | no disponible | evaluado en GPU |
| Waraqa v1 | no disponible | no disponible | 23,55% / 23,80% | no disponible | evaluado en CPU |
| Gemini 3.8 Flash | no disponible (cloud) | no disponible | 14,72% / 15,66% | propietaria | servicio cloud |

La licencia openmdw-1.1 y la disponibilidad publica en Hugging Face otorgan a este modelo una ventaja frente a alternativas cerradas como Gemini 3.8 Flash, mientras que, segun los propios numeros del autor, el modelo hermano Arabic-OCR-LightOnOCR-3-0.8B ofrece mejores CER, chrF, TEDS y token-multiset F1 a cambio de una huella algo mayor (853 M frente a 631 M).

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos, pero un modelo de OCR entrenado en corpus arabigos concretos puede degradarse en otras variedades dialectales o tipograficas. No disponible informacion al respecto.
- Alucinacion y bucles: el modelo puede entrar en bucles repetitivos (el autor reporta 2 runaways en DocOCR y recomienda usar el guard de `infer.py`), y puede emitir Markdown/HTML malformado (una tabla con atributo HTML invalido puntuada como 0).
- Fidelidad de caracteres: el autor advierte de la necesidad de usar el normalizador NFC del tokenizer para preservar la fidelidad de los caracteres arabigos; usarlo sin el puede degradar la transcripcion.
- Codigo personalizado: requiere `trust_remote_code=True` en transformers, lo que obliga a auditar el codigo del repositorio antes de ejecutarlo en produccion.
- Contexto: la longitud de contexto no esta documentada, lo que limita las garantias sobre documentos muy extensos en una sola pasada.
- Idiomas: solo se declara soporte de arabe e ingles; no se garantiza rendimiento en otros idiomas.
- Licencia: openmdw-1.1; no se detallan en la informacion disponible restricciones concretas de uso comercial, por lo que conviene revisar el texto completo de la licencia antes de utilizarlo en produccion.
- Verificacion de benchmarks: todos los resultados del model-index llevan `verified: false`, es decir, son declaraciones del autor no verificadas por terceros.
- Despliegue: la inclusion de codigo personalizado y la ausencia de soporte documentado para vLLM/TGI/llama.cpp dificultan su integracion directa en stacks de servido ya consolidados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loay/Arabic-OCR-Nemotron-3.5-Parse
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Parse
- Modelo hermano (LightOnOCR): https://huggingface.co/loay/Arabic-OCR-LightOnOCR-3-0.8B
- Modelo hermano (ONNX CPU): https://huggingface.co/loay/pg-ocr-shared-v1
- Dataset DocOCR: https://huggingface.co/datasets/Misraj/Misraj-DocOCR
- Dataset KITAB-PDF Reviewed: https://huggingface.co/datasets/Misraj/KITAB_pdf_to_markdown_reviewed
- Paper Baseer (arXiv 2509.18174): https://arxiv.org/abs/2509.18174
- Repro nuqta-ocr y script de evaluacion: https://github.com/SalahAlHaismawi/nuqta-ocr/blob/main/benchmarks/score.py
