# loay/Arabic-OCR-OvisOCR3

## Resumen
Arabic-OCR-OvisOCR3 es un modelo de visión-lenguaje (VLM) de 853 millones de parámetros especializado en OCR de documentos árabes, desarrollado por el usuario loay como ajuste fino del modelo base ATH-MaaS/OvisOCR3. El modelo transcribe páginas impresas, archivísticas y manuscritas históricas en árabe —incluidas digitalizaciones multiccolumna densas, páginas degradadas, tablas complejas y manuscritos magrebíes— a Markdown en orden de lectura con tablas en HTML.

Su relevancia radica en que cubre un nicho concreto: el OCR árabe de alta fidelidad sobre material histórico y archivístico, un terreno donde los modelos generalistas tienen tasas de error elevadas. El ajuste fino reduce el CER del modelo base a menos de la mitad en algunos escenarios (por ejemplo, en escaneos archivísticos pasa del 7,11 % al 1,09 %), lo que lo convierte en una opción a considerar para proyectos de digitalización documental en árabe.

El modelo se distribuye en precisión bfloat16, con un tamaño de repositorio de 1,7 GB y compatibilidad declarada con transformers y vLLM. Los pesos están en formato safetensors y la licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLM (image-text-to-text) basado en Qwen 3.5 y OvisOCR3 |
| Parámetros totales | 853 millones (852.985.920 según metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | bfloat16 (según la model card); no se detallan otros formatos |
| Idiomas soportados | Árabe (ar), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo es un ajuste fino de visión-lenguaje construido sobre ATH-MaaS/OvisOCR3, una arquitectura de la familia Qwen 3.5 orientada a tareas de imagen-a-texto. Con 853 millones de parámetros, el modelo opera en precisión bfloat16 y se distribuye en safetensors, con una huella en disco de 1,7 GB.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card sí describe el procedimiento de inferencia recomendado: un prompt específico para conversión de documentos a Markdown (`prompts/document_markdown.txt`), con `enable_thinking=False`, redimensionado acotado `upscale_2048` (min_edge=2048, max_edge=2048), `use_cache=True` y un mecanismo de guarda contra bucles de repetición (con `repetition_penalty=1.03` en reintento). Los benchmarks indican que el ajuste fino se orienta específicamente a dominios de OCR árabe (documentos impresos, archivísticos y manuscritos), con mejoras medibles frente al modelo base.

## Capacidades
- Transcripción de texto árabe impreso, archivístico e histórico a Markdown en orden de lectura.
- Reconocimiento de manuscritos históricos y magrebíes.
- Extracción y reconstrucción de tablas complejas con marcado HTML `<table>`.
- Procesamiento de digitalizaciones multiccolumna densas y páginas degradadas.
- Conversión de PDF/documentos a Markdown con modelos hermanos de la misma familia.
- Soporte multilingüe limitado a árabe e inglés.
- Inferencia conversacional y compatibilidad con `endpoints_compatible`.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Modo de pensamiento (thinking): la model card recomienda explícitamente desactivarlo (`enable_thinking=False`) en inferencia.

## Casos de uso
- Digitalización de archivos históricos: el modelo transcribe escaneos de páginas envejecidas o degradadas con un CER del 1,09 % en el benchmark de escaneos archivísticos de 5 páginas, lo que lo hace adecuado para proyectos de preservación documental que necesitan texto fiable sin corrección manual exhaustiva.
- Conversión de corpus PDF a Markdown: con el prompt de documentos incluido y el pipeline de resizing, permite construir corpus estructurados en Markdown a partir de colecciones PDF árabes, con la ventaja de que el modelo hermano `KITAB_pdf_to_markdown_reviewed` cubre la parte de tablas.
- Extracción de tablas de documentos administrativos: el modelo alcanza un TEDS de 70,5 en el benchmark KITAB-PDF Reviewed, por lo que puede emplearse para extraer tablas de facturas, informes y formularios árabes a HTML.
- Transcripción de manuscritos académicos: el modelo reduce el CER a 15,29 % en folios manuscritos clásicos y mantiene un CER mediano de 15,56 % en un conjunto de 510 páginas históricas, lo que lo posiciona para proyectos de investigación en humanidades que trabajan con manuscritos árabes.
- Enriquecimiento de buscadores y bases de conocimiento: al producir Markdown con orden de lectura, la salida puede indexarse directamente; los `91,39 %` de Token-Multiset F1 en Misraj-DocOCR indican una fidelidad suficiente para búsqueda documental.
- Procesamiento en entornos con GPU limitada: con 853M de parámetros y ~2,2 GB en bfloat16, el modelo cabe en GPUs de consumo, lo que permite ejecutar pipelines de OCR en estaciones de trabajo locales sin infraestructura en la nube.
- Normalización de documentos mixtos árabe-inglés: al soportar ambos idiomas, puede procesar facturas o informes con secciones en inglés y árabe sin cambiar de modelo.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados). El conjunto `Misraj-DocOCR` usa n=400 y `KITAB-PDF Reviewed` n=62.

| Dataset | Baseer CER ↓ | Plain Exact-Letter CER ↓ | Plain Median CER ↓ | chrF ↑ | TEDS ↑ | MARS ↑ | Token-Multiset F1 ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|
| Misraj-DocOCR (n=400) | 10,4 % | 8,37 % | 2,87 % | 91,55 | 58,5 | 75,00 | 91,39 % |
| KITAB-PDF Reviewed (n=62) | 15,2 % | 10,24 % | 3,52 % | 88,54 | 70,5 | 79,51 | 91,34 % |

Comparación con el modelo base en los mismos conjuntos:

| Dataset | Baseer CER ↓ | Plain Exact-Letter CER ↓ | chrF ↑ | TEDS ↑ | MARS ↑ | Token-Multiset F1 ↑ |
|---|---:|---:|---:|---:|---:|---:|
| Misraj-DocOCR | 19,5 % → 10,4 % | 16,90 % → 8,37 % | 88,42 → 91,55 | 61,1 → 58,5 | 74,76 → 75,00 | 88,46 % → 91,39 % |
| KITAB-PDF Reviewed | 13,7 % → 15,2 % | 13,28 % → 10,24 % | 88,92 → 88,54 | 59,2 → 70,5 | 74,06 → 79,51 | 91,64 % → 91,34 % |

Resultados adicionales reportados en la model card:

| Escenario | Árabe OCR-OvisOCR3 | LightOnOCR-3 0.8B | ATHR-OCR-v1 | Nemotron-3.5-Parse | OvisOCR3 base |
|---|---:|---:|---:|---:|---:|
| Escaneo archivístico (5 páginas), CER ↓ | 1,09 % | 1,33 % | 2,91 % | 3,15 % | 7,11 % |
| Manuscrito clásico (5 folios), CER ↓ | 15,29 % | 30,44 % | 62,00 % | 32,48 % | No disponible |
| Suite histórica y magrebí (510 páginas), CER mediano ↓ | 15,56 % | No disponible | 32,20 % | No disponible | No disponible |
| Magrebí (mediana / media), CER ↓ | 16,55 % / 19,88 % | No disponible | No disponible | No disponible | No disponible |

## Requisitos de hardware
- VRAM estimada: aproximadamente 2,2 GB en bfloat16 según la model card, más el consumo de procesamiento de imagen (resize acotado a 2048 px de lado).
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: sí, por la huella de ~2,2 GB en bfloat16 es compatible con GPUs de consumo como las RTX 4090, aunque la model card no lo confirma explícitamente.
- Opciones de despliegue: transformers y vLLM están declaradas como compatibles por el autor. Ollama, llama.cpp y TGI no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | CER Misraj-DocOCR ↓ | CER archivístico (5 páginas) ↓ | CER manuscrito (5 folios) ↓ | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Arabic-OCR-OvisOCR3 | 853M | 10,4 % | 1,09 % | 15,29 % | Apache 2.0 | Hugging Face |
| loay/Arabic-OCR-LightOnOCR-3-0.8B | 853M | 11,77 % (según delta −1,37 pp) | 1,33 % | 30,44 % | No disponible | Hugging Face |
| saai-sa/ATHR-OCR-v1 | No disponible | 11,9 % (según delta −1,5 pp) | 2,91 % | 62,00 % | No disponible | No disponible |
| loay/Arabic-OCR-Nemotron-3.5-Parse | 631M | 12,8 % (según delta −2,4 pp) | 3,15 % | 32,48 % | No disponible | Hugging Face |

Los CER de los modelos comparables se derivan de las diferencias declaradas en la model card; no se dispone de cifras independientes para todos los campos.

## Limitaciones y advertencias
- Los benchmarks son declarados por el autor y no están verificados (`verified: false` en el model-index), por lo que conviene tratarlos como referencia orientativa.
- La ventana de contexto no está publicada; el comportamiento con documentos extremadamente largos no se puede anticipar.
- El modelo está orientado a árabe e inglés; no se documenta soporte para otros idiomas o alfabetos.
- No se dispone de información sobre sesgos del modelo; el OCR puede verse afectado por sesgos de representación en manifiestos de entrenamiento.
- Riesgo de alucinación en transcripción de manchas o glifos ilegibles no cuantificado; la model card menciona un mecanismo de guarda frente a bucles de repetición, pero no un mecanismo de abstención.
- Limitaciones por orientación: el rendimiento degradado del modelo base en KITAB-PDF Reviewed muestra que las métricas pueden variar según el tipo de documento; los CER de ~15 % en manuscritos indican que el uso en producción probablemente requiera revisión humana.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, pero no se han documentado términos específicos de atribución en la información disponible.
- El tamaño reducido de los conjuntos de evaluación (n=62, 5 páginas/folios en varios escenarios) limita la significatividad estadística de los resultados reportados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/loay/Arabic-OCR-OvisOCR3
- Modelo base: https://huggingface.co/ATH-MaaS/OvisOCR3
- Dataset Misraj-DocOCR: https://huggingface.co/datasets/Misraj/Misraj-DocOCR
- Dataset KITAB-PDF Reviewed: https://huggingface.co/datasets/Misraj/KITAB_pdf_to_markdown_reviewed
- Modelo hermano LightOnOCR-3-0.8B: https://huggingface.co/loay/Arabic-OCR-LightOnOCR-3-0.8B
- Modelo hermano Nemotron-3.5-Parse: https://huggingface.co/loay/Arabic-OCR-Nemotron-3.5-Parse
- Stack ONNX para CPU: https://huggingface.co/loay/pg-ocr-shared-v1
- Repositorio del script de evaluación nuqta-ocr: https://github.com/SalahAlHaismawi/nuqta-ocr/blob/main/benchmarks/score.py
- Paper Baseer (arXiv:2509.18174): https://arxiv.org/abs/2509.18174
