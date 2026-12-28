# loay/Arabic-OCR-LightOnOCR-3-0.8B

## Resumen

Arabic-OCR-LightOnOCR-3-0.8B es un modelo de vision-lenguaje (VLM) especializado en OCR de documentos arabes, desarrollado por el usuario loay como ajuste fino de lightonai/LightOnOCR-3-0.8B. Su tarea es transcribir paginas impresas y de archivo en arabe, incluidas digitalizaciones densas a varias columnas, paginas degradadas y tablas complejas, a Markdown con orden de lectura correcto y tablas en HTML. Con 853 millones de parametros y precision bfloat16, ocupa unos 2,2 GB de VRAM.

El modelo es relevante ahora porque el OCR en arabe presenta dificultades especificas (escritura cursiva, variantes de puntos, tablas RTL) que los OCR genericos resuelven mal. Este ajuste se evalua sobre los conjuntos Misraj-DocOCR y KITAB-PDF con un CER Baseer del 11,77 % y 13,17 % respectivamente, superando a alternativas mas grandes como Nuqta-4B y a modelos en nube como Gemini 3.8 Flash en esas metricas.

Su licencia Apache 2.0, el tamano reducido y el soporte de `transformers` lo hacen adecuado para pipelines de digitalizacion en produccion, incluso con despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (VLM basada en qwen3_5, segun tags del Hub) |
| Parametros totales | 852.985.920 (~853M) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | arabe (ar), ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna ni el proceso de entrenamiento. Los metadatos del Hub indican que se trata de un modelo `qwen3_5` de pipeline `image-text-to-text`, ajustado a partir de `lightonai/LightOnOCR-3.0.8B`, que a su vez deriva de una familia VLM de LightOn orientada a OCR de documentos. El modelo se distribuye en bfloat16 y se carga mediante `AutoModelForImageTextToText` de `transformers` con `trust_remote_code=True`.

La model card especifica recomendaciones de inferencia concretas: usar un prompt de usuario vacio, redimensionado con `upscale_2048` (min_edge=2048, max_edge=2048), `use_cache=True` y el guardia de bucles de repeticion incluido en `infer.py`. Tambien menciona modelos hermanos del mismo autor: `loay/Arabic-OCR-Nemotron-3.5-Parse` (VLM de 631M) y `loay/pg-ocr-shared-v1` (pila ONNX solo CPU). No se proporcionan datos sobre tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Transcripcion de documentos arabes impresos y de archivo a Markdown con orden de lectura.
- Conversion de tablas a marcado HTML `<table>` conservando la estructura.
- Manejo de paginas densas a varias columnas, escaneos degradados y tablas complejas.
- Salida bilingue arabe-ingles segun los idiomas declarados.
- Soporte de inferencia conversacional (tag `conversational`), con prompt de usuario vacio por defecto.
- Capacidad de vision imagen-texto integrada en el mismo modelo.
- No se documentan soporte de tool calling, modo de razonamiento extendido ni otras modalidades (audio, video).

## Casos de uso

- Digitalizacion de archivos historicos en arabe: el modelo transcribe escaneos degradados de archivo a Markdown, un caso directamente cubierto por el tag `archival` y las pruebas sobre Misraj-DocOCR.
- Extraccion de tablas de documentos administrativos: la salida HTML `<table>` con TEDS de 57,04 en Misraj-DocOCR y 62,50 en KITAB-PDF permite reconstruir tablas sin postprocesado manual complejo.
- Conversion de PDFs academicos o libros a Markdown: el conjunto KITAB_pdf_to_markdown_reviewed evalua exactamente esta tarea, con un CER Baseer del 13,17 %.
- Digitalizacion en produccion con presupuesto de GPU limitado: con ~2,2 GB de VRAM en bfloat16 cabe en GPU de consumo y puede ejecutarse en nodos modestos.
- Pipeline de OCR para atencion al cliente y formularios: la salida Markdown estructurada alimenta directamente bases de datos o indices de busqueda sin etapa intermedia de limpieza.
- Alternativa on-premise a APIs en nube: supera a Gemini 3.8 Flash en CER Baseer en ambos conjuntos, lo que permite evitar el envio de documentos sensibles a servicios externos.
- Procesamiento por lotes en CPU/edge mediante los modelos hermanos (ONNX solo CPU) cuando no hay GPU disponible, combinando este VLM para paginas criticas.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados). Metrica Baseer CER segun arXiv:2509.18174 §7.1, sin recorte ni eliminacion de bucles.

Misraj-DocOCR (n=400):

| Modelo | Baseer CER | chRF | TEDS | MARS | CER exacto plano | F1 multiconjunto | Desbordes | Errores |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Arabic-OCR-LightOnOCR-3-0.8B | 11,77 % | 90,93 | 57,04 | 73,98 | 9,34 % | 91,10 % | 1 | 0 |
| Arabic-OCR-Nemotron-3.5-Parse | 12,80 % | 89,78 | 49,96 | 69,87 | 10,56 % | 90,15 % | 2 | 0 |
| Nuqta-0.8B (GPU) | 13,53 % | — | 67,31 | 77,11 | 10,34 % | 86,45 % | 1 | 0 |
| Gemini 3.8 Flash (nube) | 14,72 % | — | 67,59 | 78,53 | 10,94 % | 92,40 % | 3 | 5 |
| Nuqta-4B (GPU) | 14,99 % | — | 74,40 | 81,78 | 12,18 % | 85,76 % | 3 | 0 |
| PG-OCR v2.0.0 multi (CPU) | 15,74 % | 86,93 | 43,21 | 65,07 | 13,38 % | 87,97 % | 1 | 0 |
| Waraqa v1 (CPU) | 23,55 % | — | 38,29 | 59,16 | 19,68 % | 77,97 % | 2 | 0 |

KITAB-PDF Reviewed (n=62):

| Modelo | Baseer CER | chRF | TEDS | MARS | CER exacto plano | F1 multiconjunto | Desbordes | Errores |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Arabic-OCR-LightOnOCR-3-0.8B | 13,17 % | 90,12 | 62,50 | 76,31 | 10,27 % | 91,28 % | 0 | 0 |
| Nuqta-0.8B (GPU) | 14,09 % | — | 61,02 | 74,18 | 13,49 % | 86,66 % | 0 | 0 |
| Nuqta-4B (GPU) | 14,38 % | — | 63,07 | 76,26 | 11,19 % | 88,60 % | 0 | 0 |
| Arabic-OCR-Nemotron-3.5-Parse | 15,53 % | 87,93 | 55,12 | 71,53 | 11,18 % | 89,05 % | 0 | 0 |
| Gemini 3.8 Flash (nube) | 15,66 % | — | 66,29 | 78,25 | 12,50 % | 90,73 % | 0 | 0 |
| Waraqa v1 (CPU) | 23,80 % | — | 54,85 | 69,32 | 19,21 % | 84,37 % | 0 | 0 |

Nota del autor: Nemotron emitio un atributo HTML mal formado en una tabla por split, que provoco `ValueError` en `TableTree` y puntuo 0,0 en esa pagina.

## Requisitos de hardware

- VRAM estimada: ~2,2 GB en bfloat16 segun la model card.
- Precisión recomendada: bfloat16 (pesos publicados en ese formato).
- GPU validas: cualquier GPU moderna con al menos 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090, A100, H100); cabe sobradamente en GPU de consumo.
- Opciones de despliegue: `transformers` (AutoModelForImageTextToText con trust_remote_code), infer.py incluido en el repositorio; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- El redimensionado recomendado (min_edge=2048, max_edge=2048) aumenta la resolucion de entrada y por tanto la memoria de activaciones en atencion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | CER Baseer (Misraj) | CER Baseer (KITAB) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Arabic-OCR-LightOnOCR-3-0.8B | 853M | 11,77 % | 13,17 % | apache-2.0 | Hugging Face |
| Arabic-OCR-Nemotron-3.5-Parse | 631M | 12,80 % | 15,53 % | no disponible | Hugging Face |
| Nuqta-0.8B | 0,8B | 13,53 % | 14,09 % | no disponible | GitHub / Hugging Face |
| Nuqta-4B | 4B | 14,99 % | 14,38 % | no disponible | GitHub / Hugging Face |
| Gemini 3.8 Flash | no disponible (API) | 14,72 % | 15,66 % | propietaria | API en nube |
| PG-OCR v2.0.0 multi | no disponible | 15,74 % | — | no disponible | CPU / ONNX |

La ventaja principal del modelo es el CER mas bajo en ambos conjuntos con un tamano de 853M, aunque queda por detras en TEDS y MARS frente a Gemini y Nuqta-0.8B, lo que sugiere una reconstruccion de tablas menos precisa pese a una mejor transcripcion del texto.

## Limitaciones y advertencias

- Los resultados de benchmark son declarados por el autor y figuran como no verificados; no proceden de una evaluacion independiente.
- La evaluacion se realizada sobre splits de tipo train de los conjuntos de Misraj; no se reporta un split de test independiente.
- TEDS inferior a Nuqta-0.8B y Nuqta-4B en Misraj-DocOCR (57,04 frente a 67,31 y 74,40): la calidad estructural de tablas es el punto debil relativo.
- La card documenta la necesidad de un guarda de bucles de repeticion (infer.py); sin el, el modelo puede entrar en desbordes en algunas paginas (1 desborde en Misraj-DocOCR).
- Fuera de su tarea (OCR de documentos arabes) el comportamiento no esta evaluado; el alcance declarado son documentos impresos y de archivo.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; conviene auditar o fijar una revision concreta.
- Contexto maximo no disponible; no hay datos sobre truncamientos en paginas largas.
- Licencia Apache 2.0: uso comercial permitido con atribucion y aviso de cambios, sin restricciones adicionales conocidas.
- No se proporciona informacion sobre sesgos; el rendimiento en variedades dialectales o caligrafia manuscrita no esta evaluado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loay/Arabic-OCR-LightOnOCR-3-0.8B
- Modelo base: https://huggingface.co/lightonai/LightOnOCR-3-0.8B
- Modelo hermano (631M): https://huggingface.co/loay/Arabic-OCR-Nemotron-3.5-Parse
- Pila ONNX solo CPU: https://huggingface.co/loay/pg-ocr-shared-v1
- Dataset Misraj-DocOCR: https://huggingface.co/datasets/Misraj/Misraj-DocOCR
- Dataset KITAB-PDF Reviewed: https://huggingface.co/datasets/Misraj/KITAB_pdf_to_markdown_reviewed
- Script de scoring nuqta-ocr: https://github.com/SalahAlHaismawi/nuqta-ocr/blob/main/benchmarks/score.py
- Paper Baseer: https://arxiv.org/abs/2509.18174
- Perfil del autor: https://huggingface.co/loay
