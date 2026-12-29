# ggufvault/OCRia-1-i1-GGUF

## Resumen

OCRia-1-i1-GGUF es la cuantizacion en formato GGUF del modelo multimodal OCRia-1, desarrollado por LlamaIndex y publicado en este repositorio por el usuario ggufvault. El modelo base es un VLM (vision-language model) especializado en parseo de documentos: OCR de alta precision, extraccion de tablas y graficos, y conversion de PDF e imagenes a Markdown estructurado. Su linaje arquitectonico parte de Qwen/Qwen3.5-4B, sobre el que LlamaIndex aplica ajuste para la tarea de document parsing.

El repositorio ofrece concretamente la variante IQ4_XS generada con llama.cpp mediante calibracion iMatrix (perfil tensor-protected), lo que reduce el peso a un formato manejable en GPU de consumo manteniendo la fidelidad en las capas mas sensibles para tareas de vision y OCR. El modelo tiene 5,17 mil millones de parametros totales (segun la model card; los metadatos del Hub reportan 4.841.450.496), y el repo ocupa 3,4 GB.

Es relevante porque compite en la primera division del parsing documental open-weight: en ParseBench 2 ocupa el puesto 1 entre 23 modelos open-weight (85,24) y en ParseBench 1 el puesto 1 entre 53 (84,65), ademas de liderar olmOCR-bench (90,5), PulseBench-Tab (84) y fr-bench-pdf2md (72,1) frente a modelos notablemente mas grandes como Infinity-Parser2-Pro (35B) o olmOCR-2 (7B). La disponibilidad en GGUF con runtime llama.cpp, Ollama, LM Studio, Jan y Open WebUI facilita su despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con vision encoder; nomenclatura interna) |
| Parametros totales | 5,17B segun model card (4.841.450.496 en metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (iMatrix, tensor-protected, perfil kaggle_27b_q8); K-quants estaticos Q8_0, Q6_K, Q5_K_M y Q4_K_M en repositorio separado |
| Idiomas soportados | en |
| Licencia | other |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio, Jan, Open WebUI); incluye mmproj para vision |

## Arquitectura y entrenamiento

La arquitectura subyacente es `Qwen3_5ForConditionalGeneration`, una familia multimodal derivada de Qwen3.5-4B, con tower de vision acoplado a un modelo de lenguaje. El pipeline declarado es `image-text-to-text` y la plantilla de chat es ChatML de Qwen, marcada como "thinking-ready", con tokens de parada `<|im_start|>` e `<|im_end|>`. El modelo admite entrada de imagenes (y potencialmente video, segun la plantilla Jinja embebida) mediante tokens `<|vision_start|>`, `<|image_pad|>` y `<|vision_end|>`.

Esta publicacion concreta es una cuantizacion IQ4_XS realizada por ggufvault con llama.cpp y calibracion iMatrix. El corpus de calibracion se denomina `vlm_multimodal` ("VLM Vision / OCR / GUI Calibration Mix") y combina sondas VLM de OCR, GUI y graficos con Bartowski v5 y teknium/OpenHermes-2.5; su proposito declarado es preservar calidad en prompts de layout OCR, analisis de graficos, coordinate grounding y dialogo multimodal. No se detalla el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO); esa informacion corresponde al repositorio `llamaindex/OCRia-1` y no se ha reproducido en la model card disponible.

## Capacidades

- Reconocimiento optico de caracteres (OCR) de alta precision sobre documentos en imagen y PDF.
- Conversion de documentos a Markdown estructurado preservando jerarquia de secciones, listas y layout.
- Extraccion y reconstruccion de tablas complejas (incluidos merges y estructuras irregulares).
- Comprension y descripcion de graficos (lineas, barras, etc.), con extraccion de valores y ejes.
- Coordinate grounding: localizacion de elementos graficos en la pagina con coordenadas.
- Dialogo multimodal en formato image-text-to-text con plantilla ChatML.
- Soporte de tool calling / function calling en la plantilla de chat (bloque `# Tools` con `<tool_call>`).
- Modo de razonamiento ("thinking-ready") segun la plantilla de Qwen.
- Multilingue solo en ingles segun metadatos; la evaluacion `fr-bench-pdf2md` sugiere cierta competencia en frances, aunque no se declara soporte oficial.

## Casos de uso

- Digitalizacion de archivos administrativos: procesar PDFs escaneados y convertirlos a Markdown estructurado con tablas y encabezados preservados. El modelo rinde en ParseBench (85,24 en PB2) y olmOCR-bench (90,5), por lo que es adecuado para pipelines de ingesta documental donde la fidelidad de tablas y la jerarquia importan.
- Extraccion de tablas financieras o tecnicas: recuperar valores numericos de tablas y graficos de balances o informes para alimentar bases de datos o hojas de calculo. El resultado en PulseBench-Tab (84) indica manejo solido de tablas densas.
- Conversion de PDF a Markdown para RAG: como primer paso de un pipeline de LlamaIndex (el autor upstream), generar texto estructurado con secciones y tablas que luego se fragmenta e indexa para busqueda semantica.
- Analisis de graficos en informes: describir tendencias y extraer series de datos de graficos de lineas y barras en documentacion tecnica o cientifica; la calibracion incluye sondas especificas de chart analysis.
- Coordinate grounding y automatizacion de GUI: localizar botones, campos e iconos en capturas de pantalla mediante bounding boxes para agentes RPA o vision agents, aprovechando las sondas GUI del corpus de calibracion.
- Despliegue local con privacidad: ejecutar el modelo con Ollama, llama.cpp o LM Studio en equipos de consumo, evitando enviar documentos sensibles a APIs externas; el quant IQ4_XS lo hace viable en GPUs de 8-12 GB.
- Extraccion de informacion en pipelines multi-turno: encadenar lecturas de paginas, tool calls y verificacion de datos dentro de un flujo agentic usando ChatML con soporte de herramientas.

## Benchmarks y rendimiento

Datos copiados de la model card de OCRia-1 (cifras pre-cuantizacion; la cuantizacion IQ4_XS puede introducir degradaciones no cuantificadas en la model card):

| Benchmark | Dimensiones | Paginas | OCRia-1 | Rank | Open-weight rank |
|---|---:|---:|---:|---:|---:|
| ParseBench 2 | 6 | 4.317 | 85,24 | 7 de 61 | 1 de 23 |
| ParseBench 1 | 5 | 2.078 | 84,65 | 2 de 158 | 1 de 53 |

| Modelo | olmOCR-bench¹ | PulseBench-Tab | fr-bench-pdf2md |
|---|---:|---:|---:|
| Infinity-Parser2-Pro (35B) | 90,2 | 82 | 54,9 |
| LightOnOCR-3-4B | 90,1 | 82 | 71,4 |
| olmOCR-2 (7B) | 83,1 | 80 | 56,9 |
| Chandra-OCR-2 (4B) | 89,4 | 80 | 65,5 |
| dots.mocr (3B) | 87,4 | 82 | 56,8 |
| Surya OCR 2 (0,7B) | 85,4 | 71 | 50,9 |
| LightOnOCR-2-1B | 88,1 | 81 | 53,5 |
| Mistral OCR 4.1 | 80,3 | 75 | 54,1 |
| OCRia-1 (4B) | 90,5 | 84 | 72,1 |

No se han publicado medidas de throughput ni latencia en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 3 y 4 GB en IQ4_XS para los pesos; sumando KV cache y buffer de activaciones y el mmproj de vision, sensiblemente mas, aunque la model card no cuantifica esos extras.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090, y GPUs de datacenter como A100 o H100 (oversized para 5B, pero utiles en procesado por lotes).
- Cabe en GPU de consumo: si, en GPUs con 8-12 GB o superior en IQ4_XS; el repo total ocupa 3,4 GB.
- Opciones de despliegue: llama.cpp (con mmproj para la torre de vision), Ollama, LM Studio, Jan, Open WebUI, servidor compatible con la API OpenAI (segun tag `endpoints_compatible`).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (olmOCR-bench) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OCRia-1-i1-GGUF (este) | 5,17B (4,84B en metadatos) | no disponible | 90,5 (cifra del base en IQ4_XS no medida) | other | GGUF en HF |
| LightOnOCR-3-4B | ~4B | no disponible | 90,1 | no disponible en la informacion | no disponible |
| Chandra-OCR-2 | 4B | no disponible | 89,4 | no disponible en la informacion | no disponible |
| olmOCR-2 | 7B | no disponible | 83,1 | no disponible en la informacion | no disponible |
| dots.mocr | 3B | no disponible | 87,4 | no disponible en la informacion | no disponible |
| Infinity-Parser2-Pro | 35B | no disponible | 90,2 | no disponible en la informacion | no disponible |

Las cifras comparativas provienen de la model card upstream de OCRia-1; no se han verificado independientemente.

## Limitaciones y advertencias

- La cuantizacion IQ4_XS es una compresion de 4 bits; aunque la calibracion iMatrix reduce el impacto en tareas seleccionadas, puede degradar OCR de caracteres pequenos, tablas densas y grounding en comparacion con el modelo base en FP16 o BF16.
- El modelo declara solo el ingles como idioma; su rendimiento en otros idiomas (pese al resultado en `fr-bench-pdf2md`) no esta garantizado ni documentado.
- Riesgo de alucinacion en OCR: en documentos de baja resolucion, manuscritos o tipografias inusuales, el modelo puede inventar texto o completar tablas con valores plausibles pero incorrectos.
- Licencia `other`: no es una licencia estandar tipo Apache 2.0 o MIT; antes de uso comercial es obligatorio revisar los terminos del modelo base `llamaindex/OCRia-1` y de su linaje Qwen, que no se detallan en esta model card.
- No se han publicado mediciones de la degradacion especifica en IQ4_XS frente al modelo base; las cifras de benchmarks corresponden a OCRia-1 pre-cuantizacion.
- Contexto y memoria de la plantilla: no se especifica la longitud maxima de contexto; prompts con muchas paginas o imagenes pueden exceder los limites del runtime.
- El modelo esta orientado a parsing documental; fuera de ese dominio (razonamiento general, codigo, chat) su calidad no esta evaluada.
- No se garantiza el soporte completo de video en la cuantizacion, aunque la plantilla Jinja menciona un branch de video; debe verificarse en el runtime.
- La informacion de hardware disponible es limitada; no se han publicado metricas de latencia ni throughput para la variante IQ4_XS.

## Enlaces

- Repositorio HF de la cuantizacion: https://huggingface.co/ggufvault/OCRia-1-i1-GGUF
- Modelo base: https://huggingface.co/llamaindex/OCRia-1
- Linaje Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de K-quants estaticos: https://huggingface.co/ggufvault/OCRia-1-GGUF
- Perfil del autor ggufvault: https://huggingface.co/ggufvault
- Dataset ParseBench 2: https://huggingface.co/datasets/llamaindex/ParseBench-2
- Dataset ParseBench 1: https://huggingface.co/datasets/llamaindex/ParseBench
- llama.cpp: https://github.com/ggml-org/llama.cpp
