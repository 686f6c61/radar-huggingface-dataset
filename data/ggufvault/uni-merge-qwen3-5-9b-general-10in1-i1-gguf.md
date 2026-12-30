# ggufvault/Uni-Merge-Qwen3.5-9B-General-10in1-i1-GGUF

## Resumen

Uni-Merge-Qwen3.5-9B-General-10in1-i1-GGUF es la version cuantizada en formato GGUF (perfil IQ4_XS con iMatrix) del modelo multimodal Uni-Merge-Qwen3.5-9B-General-10in1, un merge de modelos derivado de la familia Qwen3.5-9B y publicado por inclusionAI. La cuantizacion la realiza el usuario ggufvault mediante llama.cpp, con el objetivo de hacer viable la inferencia local del modelo en hardware de consumo manteniendo las capacidades de vision, OCR y dialogo multimodal.

El modelo base integra diez especializaciones distintas mediante tecnicas de model merging (etiquetadas como uni-merge y cads-flow), lo que produce un modelo generalista que combina razonamiento, matematicas, codigo, comprension visual y grounding de coordenadas en un unico checkpoint de 9,65B parametros. El repositorio ofrece pesos cuantizados IQ4_XS y un proyector multimodal (mmproj) calibrado especificamente sobre un corpus de vision, OCR y GUI.

Su relevancia actual radica en que permite desplegar un VLM de casi 10B parametros en equipos con 8-12 GB de VRAM usando Ollama, llama.cpp o LM Studio, con soporte de plantilla ChatML lista para modo thinking y function calling, y con una licencia Apache 2.0 permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, vision-language) |
| Parametros totales | 9,65B (9.197.093.888 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS con iMatrix (version i1-GGUF); Q8_0, Q6_K, Q5_K_M y Q4_K_M disponibles en repositorio separado |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) + mmproj para la torre de vision |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal con torre de vision acoplada a un LLM de 9,65B parametros. El checkpoint base es un merge de diez modelos especializados (General-10in1) construido sobre Qwen/Qwen3.5-9B mediante tecnicas de model merging identificadas como uni-merge y cads-flow. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre si hubo fases de RLHF o DPO en el modelo base.

La cuantizacion IQ4_XS se ha realizado con llama.cpp usando calibracion iMatrix sobre el corpus `vlm_multimodal`, una mezcla de sondas de OCR, GUI y graficos combinada con Bartowski v5 y teknium/OpenHermes-2.5. El perfil de cuantizacion esta etiquetado como `vlm_mmproj_sota`, lo que indica que el proyector multimodal se ha protegido de forma diferenciada para preservar tareas de grounding visual y lectura de documentos. La plantilla de chat ChatML se copia del modelo base e incluye soporte de etiquetas think y de llamadas a herramientas.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento multimodal: comprension de imagenes, graficos y capturas de pantalla.
- OCR y lectura de documentos con preservacion de layout.
- Grounding de coordenadas y localizacion de elementos en interfaces (ScreenSpot-Pro, ScreenSpot).
- Analisis de graficos y charts (ChartQA, ZoomBench).
- Razonamiento matematico y resolucion de problemas (GSM8K, MATH-500).
- Generacion y comprension de codigo (LiveCodeBench).
- Razonamiento cientifico de nivel avanzado (GPQA-Diamond).
- Modo thinking con ventana de 16K tokens segun los benchmarks reportados.
- Soporte de tool calling / function calling mediante formato `<tool_call>` en la plantilla ChatML.
- Capacidades agenticas y de razonamiento multi-paso.
- Multilingue limitado a ingles y chino.

## Casos de uso

- Digitalizacion de documentos y facturas: el modelo puede extraer texto estructurado de imagenes de documentos gracias a su calibracion especifica en OCR y layout, reduciendo la necesidad de pipelines OCR dedicados.
- Automatizacion de interfaces GUI: con capacidad de grounding de coordenadas, puede localizar botones y campos en capturas de pantalla para agentes de automatizacion de escritorio o navegador.
- Atencion al cliente multimodal: permite a un chatbot recibir capturas de pantalla o fotos de productos y responder en conversaciones multi-turno con contexto de imagen y texto.
- Analisis de graficos y dashboards: interpreta graficos de barras, lineas y tablas en imagenes para generar resumenes o responder preguntas sobre tendencias.
- Asistente de codigo con vision: puede leer capturas de errores o diagramas de arquitectura y generar codigo o explicaciones, integrable en entornos de desarrollo con tool calling.
- Razonamiento matematico asistido: util para tutoria o resolucion de problemas paso a paso en modo thinking, con buen rendimiento reportado en GSM8K y MATH-500.
- Despliegue local en portatiles y estaciones de trabajo: al estar en GGUF IQ4_XS, es viable ejecutarlo en Ollama o LM Studio sin GPU dedicada de gama alta.

## Benchmarks y rendimiento

Los datos corresponden al modelo base sin cuantizar (inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1) y se presentan como referencia; la cuantizacion IQ4_XS puede introducir degradacion adicional no medida en esta ficha.

| Benchmark | Base | UniMerge | Delta |
|---|---:|---:|---:|
| MMStar | 67,53 | 70,80 | +3,27 |
| IFEval | 82,62 | 84,47 | +1,85 |
| MMMU | 57,78 | 59,56 | +1,78 |
| MMBench-EN | 89,90 | 90,70 | +0,80 |
| BBH | 52,44 | 53,19 | +0,75 |
| C-Eval | 77,27 | 78,01 | +0,74 |
| ARC-Challenge | 94,20 | 94,28 | +0,08 |
| GSM8K | 69,75 | 96,06 | +26,31 |
| MMLU | 67,23 | 86,53 | +19,30 |
| HR-Bench-4K | 72,62 | 79,50 | +6,88 |
| Jev-Decisions | 55,40 | 61,00 | +5,60 |
| ScreenSpot-Pro | 41,75 | 45,67 | +3,92 |
| ZoomBench | 48,70 | 52,49 | +3,79 |
| olmOCR-Bench | 49,62 | 52,40 | +2,78 |
| vstar | 81,68 | 83,77 | +2,09 |
| MATH-500 | 51,20 | 87,40 | +36,20 |
| LiveCodeBench | 26,86 | 48,57 | +21,71 |
| GPQA-Diamond | 60,10 | 73,23 | +13,13 |

Medias agregadas: Common-8 mejorado 74,53 a 75,86 (+1,32); media de 11 benchmarks especialistas 56,81 a 69,69 (+12,88).

## Requisitos de hardware

- VRAM estimada para IQ4_XS: aproximadamente 5,5-6,5 GB para los pesos del LLM, mas 0,5-1 GB para el mmproj y el contexto KV (depende de la longitud de contexto configurada).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A10, A100 o H100 para mayor throughput y contextos largos.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080) usando IQ4_XS; en 6 GB puede requerir offloading parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI. Compatible con endpoints estandar de Hugging Face (tag endpoints_compatible).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Uni-Merge-Qwen3.5-9B-General-10in1 (este, IQ4_XS) | 9,65B | no disponible | Apache 2.0 | Merge 10in1 multimodal, OCR/GUI calibrado |
| Qwen/Qwen3.5-9B | ~9B | no disponible | Apache 2.0 | Modelo base original, sin merge |
| inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1 | 9,65B | no disponible | Apache 2.0 | Version sin cuantizar (safetensors) |
| ggufvault/Uni-Merge-Qwen3.5-9B-General-10in1-GGUF | 9,65B | no disponible | Apache 2.0 | Mismo modelo con cuantizaciones K-quants estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |

## Limitaciones y advertencias

- Solo soporta ingles y chino; no hay evaluacion publicada en castellano.
- La cuantizacion IQ4_XS introduce perdida de precision frente al base; los benchmarks mostrados son del modelo sin cuantizar, no del GGUF.
- Riesgo de alucinacion en tareas de OCR o grounding visual cuando la imagen tiene baja resolucion o texto denso.
- No se ha publicado informacion sobre sesgos demograficos ni sobre el dataset de entrenamiento original.
- La longitud de contexto no esta documentada en la informacion disponible; los benchmarks de thinking mencionan 16K, pero no se garantiza en la cuantizacion.
- El chat template tiene 7.756 caracteres y requiere `--jinja` en llama.cpp; sin esa bandera el comportamiento puede degradarse.
- El modelo es un merge de diez especialistas; el rendimiento puede ser irregular en dominios fuera de los evaluados.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los modelos fuente del merge.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Uni-Merge-Qwen3.5-9B-General-10in1-i1-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1
- Linea upstream Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio con cuantizaciones K-quants estandar: https://huggingface.co/ggufvault/Uni-Merge-Qwen3.5-9B-General-10in1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
