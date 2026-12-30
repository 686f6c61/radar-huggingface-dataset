# avinist/OvisOCR3-Ko

## Resumen

OvisOCR3-Ko es un modelo de OCR y parseo de documentos en coreano de 0,86 B de parámetros (1.107.265.600 parámetros totales según los metadatos del Hub), desarrollado por el usuario `avinist` mediante ajuste fino (*fine-tuning*) de `ATH-MaaS/OvisOCR3`, que a su vez se basa en la arquitectura `Qwen3.5-0.8B` con licencia Apache 2.0. Realiza el reconocimiento y la conversión a Markdown en una sola pasada (*single-pass*), sin detector de layout externo, lo que simplifica notablemente el pipeline de digitalización documental.

El problema que resuelve es específico: el parseo fiable de documentos coreanos impresos, tablas, formularios médicos, patentes, etiquetas de medicamentos y escritura manual, con una pureza de script elevada que evita la fuga de caracteres CJK espurios. Según la model card, obtiene 0,883 en el conjunto público de 877 páginas de `KoOCR-Bench v2` con el scorer oficial `koocr_total_v3.py` (Tables 50 % + Text 20 % + Handwriting 20 % + Reading Order 10 %), lo que lo sitúa como el mejor modelo open-weight de esa evaluación, por delante de `PaddleOCR-VL-1.8` (0,864) y `Qwen3.8-27B-FP8` (0,852).

Su relevancia actual radica en que compite con sistemas de 27 B parámetros y APIs comerciales (Upstage Document Parse, NAVER CLOVA OCR) usando un modelo de 0,86 B desplegable en una única GPU de consumo, compatible con vLLM y `transformers` sin adaptadores personalizados. El modelo se publicó el 30 de diciembre de 2026 y, en el momento de redactar esta ficha, no registra descargas ni "likes" en el Hub.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (transformer multimodal image-text-to-text, base `Qwen3.5-0.8B`) |
| Parámetros totales | 1.107.265.600 (≈0,86 B según la model card) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 16 384 tokens (valor usado en el ejemplo de despliegue con `--max-model-len 16384`); no se especifica el máximo nativo |
| Tipos de cuantización | No disponible (pesos publicados en BF16; tamaño del repo 2,2 GB) |
| Idiomas soportados | Coreano (ko) y inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `ATH-MaaS/OvisOCR3`, un modelo de visión-lenguaje de la familia `Qwen3_5ForConditionalGeneration` con backbone `Qwen3.5-0.8B`, afinado para tareas de OCR y parseo documental. OvisOCR3-Ko se obtiene mediante ajuste fino sobre ese modelo base y posterior fusión de pesos con WiSE-FT, combinando un 0,45 del modelo ajustado y un 0,55 del modelo base. Esta técnica de interpolación de pesos es habitual para preservar capacidades generales del base mientras se especializa el modelo en el dominio objetivo, y explica en parte que el ajuste gane en escritura manual y pureza de script sin degradar las métricas de tablas y texto impreso.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Sí se explicita que el modelo funciona en una única pasada sobre la página, sin detectores de layout externos, y que genera Markdown estándar con tablas y fórmulas en HTML/LaTeX e imágenes referenciadas mediante etiquetas `<img>` con coordenadas normalizadas a [0, 1000). El prompting oficial usa el modo sin razonamiento (`enable_thinking: False`), aunque la arquitectura soporta etiquetas think internas del backbone Qwen3.5.

## Capacidades

- Reconocimiento óptico de caracteres en coreano impreso y manuscrito, en una sola pasada sin detector de layout externo.
- Parseo de documentos a Markdown: texto, encabezados, listas, tablas en HTML y fórmulas en LaTeX.
- Extracción de tablas con métricas TEDS elevadas (0,9990 en `accounting_table`, 0,8719 en `kostat_wide`, 0,7648 en el slice `tables`).
- Preservación del orden de lectura natural del documento (0,968 en la métrica de orden).
- Pureza de script coreana: 0,19 caracteres CJK espurios por página impresa y un 95,2 % de páginas impresas sin fuga CJK, con una recuperación del 84,6 % de hanja reales.
- Soporte de entrada multimodal imagen + texto con pipeline `image-text-to-text`.
- Compatibilidad con la API de Chat Completions de vLLM y con `transformers`.
- Capacidad conversacional declarada en los tags del Hub, orientada a instrucciones de extracción documental.
- Gestión de imágenes y gráficos mediante etiquetas `<img>` con coordenadas de *bounding box* normalizadas.

## Casos de uso

- Digitalización masiva de formularios médicos: con 0,9950 de 1 − CER en `medical_form_synth`, el modelo transcribe de forma fiable formularios y registros clínicos en una sola pasada, lo que reduce el pipeline a una llamada por página y elimina la necesidad de un detector de layout.
- Procesamiento de patentes y documentación técnica: el slice `patent_exp` alcanza 0,9807 de 1 − CER, de modo que el modelo sirve para convertir PDF escaneados de patentes coreanas a Markdown con tablas y fórmulas preservadas.
- Extracción de tablas contables y financieras: con 0,9990 de TEDS en `accounting_table` y 0,8719 en `kostat_wide`, es adecuado para migrar estados contables y tablas estadísticas a estructuras HTML consumibles por pipelines de datos.
- Reconocimiento de etiquetas de medicamentos y envases: el slice `drug_label` obtiene 0,9149 de 1 − CER, lo que permite extraer principios activos, dosis y advertencias en flujos de farmacia o logística sanitaria.
- Transcripción de manuscritos coreanos: con 0,8423 en `handwritten_rw11` y 0,8003 en `handwritten_owner20` (CER del 15,77 % y 19,97 %), resulta útil para digitalizar cuadernos, actas y formularios manuscritos con revisión humana posterior.
- Clasificación y enrutado de documentos para back-office: el rendimiento en orden de lectura (0,968) y la salida Markdown estructurada permiten alimentar buscadores o sistemas RAG sobre archivos escaneados en coreano.
- Despliegue en entornos con GPU de consumo: al tratarse de un modelo de 0,86 B en BF16 de unos 2,2 GB, puede servir en una sola RTX 4090 para volúmenes medios de digitalización sin depender de APIs externas.

## Benchmarks y rendimiento

Resultados publicados por el autor en `KoOCR-Bench v2` (scorer oficial `koocr_total_v3.py`):

| Modelo | Parámetros | Modo | Conjunto | Total | Tablas (50 %) | Texto (20 %) | Manuscrito (20 %) | Orden (10 %) |
|---|---:|---|---|---:|---:|---:|---:|---:|
| **OvisOCR3-Ko** | **0,86 B** | **1 pasada** | **877 p. públicas** | **0,883** | **0,879** | **0,914** | **0,821** | **0,968** |
| OvisOCR3 Base | 0,86 B | 1 pasada | 877 p. públicas | 0,880 | 0,877 | 0,917 | 0,806 | 0,969 |
| Upstage Document Parse | API | API | 1 070 p. | 0,868 | 0,856 | 0,838 | 0,901 | 0,918 |
| PaddleOCR-VL-1.8 | 0,9 B+ | 2 etapas | 1 070 p. | 0,864 | 0,881 | 0,817 | 0,811 | 0,978 |
| chandra-ocr-2 | ~4 B | 1 pasada | 1 070 p. | 0,860 | 0,886 | 0,804 | 0,816 | 0,933 |
| NAVER CLOVA OCR | API | API | 1 070 p. | 0,853 | 0,874 | 0,736 | 0,943 | 0,800 |
| Qwen3.8-27B-FP8 | 27 B | 1 pasada | 1 070 p. | 0,852 | 0,883 | 0,862 | 0,724 | 0,931 |
| PaddleOCR-VL-1.6 | 0,9 B+ | 2 etapas | 1 070 p. | 0,851 | 0,879 | 0,814 | 0,755 | 0,976 |
| OvisOCR2-Ko | 0,86 B | 1 pasada | 877 p. públicas | 0,849 | 0,882 | 0,830 | 0,748 | 0,925 |
| OCRia-1 | 4 B | 1 pasada | 1 070 p. | 0,841 | 0,889 | 0,801 | 0,718 | 0,929 |
| OvisOCR2 Base | 0,86 B | 1 pasada | 877 p. públicas | 0,792 | 0,845 | 0,787 | 0,594 | 0,933 |
| LightOnOCR-3-0.8B | 0,8 B | 1 pasada | 1 070 p. | 0,776 | 0,848 | 0,861 | 0,435 | 0,928 |

Desglose por slice sobre las 877 páginas públicas:

| Slice | Páginas | Métrica | OvisOCR3 Base | OvisOCR3-Ko |
|---|---:|---|---:|---:|
| `accounting_table` | 87 | TEDS | 0,9965 | 0,9990 |
| `medical_form_synth` | 47 | 1 − CER | 0,9902 | 0,9950 |
| `patent_exp` | 85 | 1 − CER | 0,9798 | 0,9807 |
| `kdi_headings` | 78 | 1 − CER | 0,9749 | 0,9762 |
| `gwanbo_table` | 81 | 1 − CER | 0,9697 | 0,9678 |
| `drug_label` | 80 | 1 − CER | 0,9100 | 0,9149 |
| `kostat_wide` | 80 | TEDS | 0,8754 | 0,8719 |
| `handwritten_rw11` | 90 | 1 − CER | 0,8246 | 0,8423 |
| `suneung2026` | 87 | 1 − CER | 0,8267 | 0,8003 |
| `handwritten_owner20` | 18 | 1 − CER | 0,7882 | 0,8003 |
| `user_real` | 58 | 1 − CER | 0,7676 | 0,7654 |
| `tables` | 86 | TEDS | 0,7579 | 0,7648 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16 los pesos ocupan aproximadamente 2,2 GB; sumando caché KV para 16 384 tokens de contexto y las imágenes procesadas, el total práctico ronda los 4-6 GB en una sola GPU.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16 con contexto reducido; GPU de centro de datos como A100, H100, L40S o L4 sobredimensionan el requisito, pero permiten mayor concurrencia y lotes grandes.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 4080, RTX 3090 y, con cuantización a 8 bits o inferior, también en tarjetas de 6-8 GB. No hay GGUF publicado en el repo, por lo que el despliegue en llama.cpp requiere conversión propia.
- Opciones de despliegue: vLLM (recomendado por el autor, con `vllm serve avinist/OvisOCR3-Ko --dtype bfloat16 --max-model-len 16384`), `transformers` con `Qwen3_5ForConditionalGeneration`. No se documenta compatibilidad con Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La model card no publica números de latencia por página ni de páginas por segundo; al ser un modelo de 0,86 B en una sola pasada sobre la página, se espera un coste por página bajo frente a modelos de 4 B o 27 B, pero sin medición oficial publicada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | KoOCR-Bench v2 | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| OvisOCR3-Ko | 0,86 B | 16 384 (configurado) | 0,883 | Apache 2.0 | Pesos abiertos en Hugging Face |
| OvisOCR3 Base | 0,86 B | No disponible | 0,880 | Apache 2.0 | Pesos abiertos en Hugging Face |
| PaddleOCR-VL-1.8 | 0,9 B+ | No disponible | 0,864 | No disponible | Pesos abiertos y pipeline de 2 etapas |
| Qwen3.8-27B-FP8 | 27 B | No disponible | 0,852 | No disponible | Pesos abiertos, requiere VRAM muy superior |
| chandra-ocr-2 | ~4 B | No disponible | 0,860 | No disponible | Pesos abiertos |
| Upstage Document Parse | No disponible | No disponible | 0,868 | Propietaria (API) | Solo API comercial |
| NAVER CLOVA OCR | No disponible | No disponible | 0,853 | Propietaria (API) | Solo API comercial |

La comparación directa con otros modelos de 0,8-0,9 B orientados a OCR (PaddleOCR-VL-1.8, LightOnOCR-3-0.8B) sitúa a OvisOCR3-Ko por delante en el total de `KoOCR-Bench v2`, especialmente en escritura manual y en texto coreano, aunque PaddleOCR-VL-1.8 le supera ligeramente en tablas (0,881 frente a 0,879) y en orden de lectura (0,978 frente a 0,968). Los datos de contexto de los modelos comparables no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgos en la model card; al ser un modelo especializado en documentos coreanos, el comportamiento fuera de ese dominio no está caracterizado.
- Riesgo de alucinación: en OCR la principal fuente de error es la transcripción incorrecta de caracteres, no la invención de contenido, pero el modelo puede generar texto plausible en zonas ilegibles o muy degradadas. Se recomienda `temperature=0.0` para minimizar la variabilidad.
- Limitaciones de idioma: solo se declaran coreano e inglés; no hay evaluación publicada en castellano ni en otros idiomas, y el modelo puede degradarse notablemente ante documentos en alfabetos no coreanos mezclados.
- Limitaciones de contexto: el ejemplo oficial configura 16 384 tokens; páginas con tablas muy extensas pueden superar ese presupuesto de salida y quedar truncadas si no se amplía `max_tokens` o se divide la página.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; debe mantenerse el aviso de licencia y el texto de atribución.
- Caveats para producción: el ajuste WiSE-FT con un 55 % de pesos del base implica que algunas capacidades generales del modelo base se conservan, lo que puede lastrar la especialización en dominios extremos; además, el modelo no dispone de detector de layout externo, por lo que documentos con maquetación muy compleja (columnas múltiples, notas al margen) pueden verse afectados en la métrica de orden de lectura.
- Comunidad e inventario: el repositorio tiene 0 descargas y 0 "likes" en el momento de la consulta, y el autor no ofrece todavía modelos cuantizados ni un GGUF oficial, lo que exige conversión manual para despliegues en llama.cpp u Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/avinist/OvisOCR3-Ko
- Modelo base: https://huggingface.co/ATH-MaaS/OvisOCR3
- Dataset de evaluación: https://huggingface.co/datasets/schift-io/koocr-bench-v2
- Leaderboard oficial de KoOCR-Bench: https://huggingface.co/spaces/schift-io/KoOCRBench_Latest
