# loay/Arabic-OCR-LightOnOCR-3-0.8B

## Resumen

Arabic-OCR-LightOnOCR-3-0.8B es un modelo de vision-lenguaje (VLM) de 853 millones de parametros especializado en OCR de documentos arabes, desarrollado por el usuario loay como fine-tune de lightonai/LightOnOCR-3-0.8B. Transcribe paginas impresas y de archivo en arabe —incluyendo escaneos densos a varias columnas, paginas degradadas y tablas complejas— a Markdown en orden de lectura con tablas en HTML. El modelo se publica en bfloat16 con licencia Apache 2.0 y soporta arabe e ingles.

Su relevancia radica en que cierra una brecha importante del modelo base, que sin ajuste especifico ofrece tasas de error de caracter muy elevadas en arabe: el fine-tune reduce el CER Baseer de 28,32 % a 11,77 % y el CER exacto sin celdas de 25,18 % a 9,34 % en Misraj-DocOCR, y eleva el Token-Multiset F1 de 79,81 % a 91,10 %. Con 853 M de parametros y unos 2,2 GB de VRAM en bfloat16, cabe en GPU de consumo y compite con modelos de OCR arabe mas grandes y con servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM transformer (etiquetas del repo: qwen3_5, pipeline image-text-to-text); detalles de capas no disponibles |
| Parametros totales | 852.985.920 (853 M segun metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible como artefactos publicados; el repo se distribuye en bfloat16 (safetensors) |
| Idiomas soportados | Arabe (ar) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16); tamano del repo 1,7 GB |

## Arquitectura y entrenamiento

El modelo parte de lightonai/LightOnOCR-3-0.8B, un VLM de 0,8B de parametros del linaje LightOnOCR-3, y se ha ajustado (fine-tune) por loay para transcripcion de documentos arabes a Markdown con tablas HTML. La model card lo etiqueta con qwen3_5, lo que apunta a una arquitectura de la familia Qwen 3.5, aunque no se detallan numero de capas, dimension oculta ni configuracion del codificador visual.

No se publica informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO. La evaluacion se realiza sobre Misraj/Misraj-DocOCR (n=400) y Misraj/KITAB_pdf_to_markdown_reviewed (n=62), con el script upstream nuqta_score.py (Baseer, arXiv:2509.18174, seccion 7.1) sin recorte ni limpieza de bucles, y con la suite propia de Waraqa para CER exacto por letras y token-multiset F1. La inferencia recomendada usa prompt de usuario vacio, redimensionado acotado upscale_2048 (min_edge=2048, max_edge=2048), use_cache=True y la proteccion incluida contra bucles de repeticion en infer.py. Frente al modelo base, el fine-tune mejora de forma clara la transcripcion de texto arabe, aunque pierde estructura de tablas: TEDS baja de 69,88 a 57,04 en Misraj-DocOCR y de 66,04 a 62,50 en KITAB-PDF Reviewed.

## Capacidades

- Transcripcion de documentos arabes impresos y de archivo a Markdown en orden de lectura, incluidos escaneos densos a varias columnas y paginas degradadas.
- Conversion de tablas a marcado HTML `<table>` dentro del Markdown de salida.
- Flujo conversacional de tipo image-text-to-text (entrada de imagen mas texto, salida de texto), con soporte para cache de decodificacion (use_cache=True).
- Procesamiento de documentos de varias paginas mediante el pipeline habitual de OCR (KITAB-PDF Reviewed evalua conversion de PDF a Markdown).
- Capacidad multilingue limitada a arabe e ingles segun los metadatos; no se declaran otros idiomas.
- Uso como base para pipelines de digitalizacion masiva de archivos y fondos documentales.
- No se documentan capacidades de tool calling, agentes, vision general fuera de OCR ni modo de razonamiento extendido.

## Casos de uso

- Digitalizacion de archivos historicos: el modelo convierte escaneos arabes degradados en Markdown limpio para catalogos y buscadores; su reduccion del CER (de 9,34 % a 25,18 % frente al base) es especialmente util en paginas de archivo con ruido.
- Extraccion de PDF a Markdown: con KITAB-PDF Reviewed evaluando exactamente esta tarea, sirve como motor para pipelines de conversion de PDF archival a texto estructurado.
- Extraccion de tablas de documentos arabes: aunque el TEDS es la metrica mas debil, el marcado HTML permite postprocesar tablas financieras o administrativas con reglas o parsers de HTML.
- Automatizacion de atencion al publico con documentacion: integrado en un chat multi-turno (pipeline image-text-to-text) para que un asistente lea un documento enviado por el usuario y responda sobre su contenido.
- Digitalizacion editorial y OCR de publicaciones: generar texto Markdown fiel para repositorios documentales con requisitos de orden de lectura y puntuacion arabe correcta.
- Despliegue en entornos con recursos limitados: con 853 M de parametros y contenedores pequeños de inferencia (y el stack ONNX CPU companion pg-ocr-shared-v1 del mismo autor), resulta apto para servidores sin GPU o GPUs domesticas.
- Pipelines de moderacion y busqueda sobre fondos arabes: los tokens de salida Markdown facilitan indexacion y extraccion de metadatos por campo.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados). La tabla recoge los datos de las dos evaluaciones oficiales del model-index; en Misraj-DocOCR se añaden tambien los valores del modelo base para contexto.

| Dataset | Baseer CER ↓ | Plain Exact-Letter CER ↓ | chrF ↑ | TEDS ↑ | MARS ↑ | Token-Multiset F1 ↑ |
|---|---:|---:|---:|---:|---:|---:|
| Misraj-DocOCR (n=400) | 11,8 % (model card: 11,77 %) | 9,3 % (model card: 9,34 %) | 90,93 | 57,04 | 73,98 | 91,10 % |
| KITAB-PDF Reviewed (n=62) | 13,2 % (model card: 13,17 %) | 10,3 % (model card: 10,27 %) | 90,12 | 62,50 | 76,31 | 91,28 % |

Comparativa frente al modelo base lightonai/LightOnOCR-3-0.8B, segun la model card:

| Dataset | Metrica | Base | Fine-tune | Delta |
|---|---|---:|---:|---:|
| Misraj-DocOCR | Baseer CER | 28,32 % | 11,77 % | −16,55 pp |
| Misraj-DocOCR | Plain Exact-Letter CER | 25,18 % | 9,34 % | −15,84 pp |
| Misraj-DocOCR | Plain Median CER | 10,52 % | 3,27 % | −7,25 pp |
| Misraj-DocOCR | chrF | 81,43 | 90,93 | +9,50 |
| Misraj-DocOCR | TEDS | 69,88 | 57,04 | −12,84 |
| Misraj-DocOCR | MARS | 75,65 | 73,98 | −1,67 |
| Misraj-DocOCR | Token-Multiset F1 | 79,81 % | 91,10 % | +11,29 pp |
| KITAB-PDF Reviewed | Baseer CER | 22,64 % | 13,17 % | −9,47 pp |
| KITAB-PDF Reviewed | Plain Exact-Letter CER | 17,54 % | 10,27 % | −7,27 pp |
| KITAB-PDF Reviewed | TEDS | 66,04 | 62,50 | −3,54 |
| KITAB-PDF Reviewed | MARS | 75,68 | 76,31 | +0,63 |
| KITAB-PDF Reviewed | Token-Multiset F1 | 84,43 % | 91,28 % | +6,85 pp |

## Requisitos de hardware

- VRAM estimada: unos 2,2 GB en bfloat16 segun la model card (modelo de 853 M de parametros); en cuantizacion de 8 o 4 bits, los requisitos serian menores, aunque no se publican artefactos cuantizados.
- GPU recomendadas: cualquier GPU con al menos 3-4 GB de VRAM; cabe con holgura en RTX 3060, RTX 4060/4090 y equivale a necesidades muy por debajo de A100 o H100, que la sobredimensionan.
- Encaje en GPU de consumo: si; en bfloat16 y con el redimensionado acotado a 2048 px, es ejecutable en GPUs domesticas de gama media.
- Opciones de despliegue: transformers (libreria declarada); no se listan integraciones con vLLM, TGI, llama.cpp u Ollama; el autor publica un stack alternativo ONNX para CPU (loay/pg-ocr-shared-v1) y un hermano mas pequeno de 631 M (loay/Arabic-OCR-Nemotron-3.5-Parse).
- Latencia y throughput: no disponibles; depende del tamano de imagen (hasta 2048 px de lado) y del guard de bucles de infer.py.

## Comparativa con modelos similares

Escenario: OCR de documentos arabes. Datos de la comparativa publicada por el autor en Misraj-DocOCR (n=400).

| Modelo | Parametros | Baseer CER ↓ | TEDS ↑ | Token-Multiset F1 ↑ | Licencia / disponibilidad |
|---|---:|---:|---:|---:|---|
| loay/Arabic-OCR-LightOnOCR-3-0.8B | 853 M | 11,77 % | 57,04 | 91,10 % | Apache 2.0 / abierto |
| loay/Arabic-OCR-Nemotron-3.5-Parse | 631 M | 12,80 % | 49,96 | 90,15 % | no disponible en la informacion |
| Nuqta-0.8B (SalahALHaismawi) | 0,8B | 13,53 % | 67,31 | 86,45 % | no disponible en la informacion |
| Nuqta-4B (SalahALHaismawi) | 4B | 14,99 % | 74,40 | 85,76 % | no disponible en la informacion |
| PG-OCR v2.0.0 multi (CPU, loay) | no disponible | 15,74 % | 43,21 | 87,97 % | no disponible en la informacion |
| lightonai/LightOnOCR-3-0.8B (base) | 853 M | 28,32 % | 69,88 | 79,81 % | no disponible en la informacion |

Conclusiones de la tabla: el modelo evaluado lidera en transcripcion de texto (CER y F1) frente a alternativas abiertas de 0,6-4B; las variantes Nuqta y el propio base obtienen mejor TEDS, es decir, mejor reconstruccion estructural de tablas. No hay datos comparativos con servicios propietarios en la informacion proporcionada.

## Limitaciones y advertencias

- Debil en estructura de tablas: el TEDS empeora respecto al modelo base (−12,84 en Misraj-DocOCR y −3,54 en KITAB-PDF Reviewed) y queda por debajo de Nuqta y del base; no es la mejor opcion si la tarea es reconstruir tablas complejas.
- Riesgo de bucles de repeticion: el propio autor incluye un guard de bucles en infer.py y reporta 1 runaway en Misraj-DocOCR; sin ese guard, la salida puede degradarse.
- Benchmarks declarados por el autor y no verificados (verified: false en el model-index); los datasets de evaluacion no son publicos en la informacion proporcionada.
- Cobertura linguistica limitada a arabe e ingles; no se garantiza rendimiento en otros idiomas.
- El modelo esta especializado exclusivamente en OCR de documentos; no se documentan capacidades generales de vision, tool calling ni agentes.
- Licencia Apache 2.0: permite uso comercial sin restricciones relevantes, pero conviene revisar los terminos de los datasets de evaluacion y del modelo base usados en el desarrollo.
- Requisito de inferencia especifico: prompt de usuario vacio y redimensionado acotado a 2048 px; usarlo fuera de esa configuracion puede alterar la calidad.
- No se publica longitud de contexto ni configuracion de cuantizacion; la utilizacion en produccion deberia validar estos extremos.
- Se trata de un fine-tune comunitario (autor individual, 86 descargas y 1 like en el momento de la ficha); no hay soporte corporativo ni garantias de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loay/Arabic-OCR-LightOnOCR-3-0.8B
- Modelo base: https://huggingface.co/lightonai/LightOnOCR-3-0.8B
- Companion (631M): https://huggingface.co/loay/Arabic-OCR-Nemotron-3.5-Parse
- Companion CPU ONNX: https://huggingface.co/loay/pg-ocr-shared-v1
- Dataset Misraj-DocOCR: https://huggingface.co/datasets/Misraj/Misraj-DocOCR
- Dataset KITAB PDF to Markdown reviewed: https://huggingface.co/datasets/Misraj/KITAB_pdf_to_markdown_reviewed
- Script de evaluacion Baseer (nuqta_score.py): https://github.com/SalahAlHaismawi/nuqta-ocr/blob/main/benchmarks/score.py
- Paper Baseer: arXiv:2509.18174
- Nuqta 0.8B: https://huggingface.co/SalahALHaismawi/Nuqta-Arabic-OCR-0.8B
- Nuqta 4B: https://huggingface.co/SalahALHaismawi/Nuqta-Arabic-OCR-4B
- PG-OCR multilingual: https://huggingface.co/loay/pg-ocr-multilingual-v1
- Absir arabic OCR mini: https://huggingface.co/g3ida/absir-arabic-ocr-mini-v1.1
- Waraqa v1: https://huggingface.co/ieasybooks-org/waraqa
