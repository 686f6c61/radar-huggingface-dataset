# ggufvault/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-i1-GGUF

## Resumen

Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-i1-GGUF es la cuantizacion en formato GGUF (perfil IQ4_XS con iMatrix) del modelo multimodal inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1, publicada por ggufvault el 27 de diciembre de 2026. El modelo base es un merge de tipo Uni-Merge construido sobre Qwen/Qwen3.5-0.8B que combina 16 dominios especializados, con arquitectura `Qwen3_5ForConditionalGeneration` y 772.845.888 parametros en los metadatos del Hub (873M segun la model card).

Resuelve el problema de disponer de un modelo multimodal pequeno (sub-1000M) ejecutable en local con llama.cpp, Ollama, LM Studio o Jan, capaz de tareas de vision, OCR, analisis de graficos y terreno GUI, ademas de razonamiento textual. Su relevancia radica en que el merge mejora de forma sustancial al modelo base en benchmarks generales y de especialista (media de +10,55 en el bloque Common-8 y +12,88 en 13 benchmarks de especialista) manteniendo un tamano inferior a 1B de parametros y una ventana de contexto de 16K en modo thinking.

El repositorio ocupa 0,6 GB e incluye proyector multimodal (`mmproj`) para el pipeline image-text-to-text, con licencia Apache 2.0 y soporte declarado de en, zh, fr, th y multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con vision) |
| Parametros totales | 772.845.888 (metadatos del Hub); 873M (model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16K en modo thinking (referencia en benchmarks); contexto maximo no disponible |
| Tipos de cuantizacion | IQ4_XS con iMatrix (perfil tensor-protected `kaggle_27b_q8`); Q8_0, Q6_K, Q5_K_M y Q4_K_M en repositorio separado |
| Idiomas soportados | en, zh, fr, th, multilingue |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) + mmproj |

## Arquitectura y entrenamiento

El modelo es una cuantizacion GGUF del merge Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1, que a su vez deriva de Qwen/Qwen3.5-0.8B. La arquitectura es `Qwen3_5ForConditionalGeneration`, un transformer multimodal con torre de vision y proyector (`mmproj`) orientado a tareas image-text-to-text. El procedimiento de merge es de tipo Uni-Merge (modulefit), agregando 16 dominios especializados sobre el modelo base.

La cuantizacion emplea `llama.cpp` con pesos iMatrix, calibrada sobre el corpus `vlm_multimodal`, compuesto por sondas VLM de OCR/GUI/graficos, Bartowski v5 y teknium/OpenHermes-2.5. El perfil de cuantizacion es tensor-protected (`kaggle_27b_q8`), pensado para preservar capas sensibles en tareas de layout OCR, analisis de graficos y grounding de coordenadas. La plantilla de chat es ChatML estilo Qwen compatible con modo thinking (etiquetas think) y lista para `--jinja`. El modelo admite tool calling segun la plantilla documentada.

## Capacidades

- Generacion de texto conversacional multilingue (en, zh, fr, th).
- Comprension de imagenes: pipeline image-text-to-text con torre de vision y `mmproj`.
- OCR y analisis de layout de documentos.
- Analisis de graficos y grounding de coordenadas.
- Tareas GUI (ScreenSpot-Pro reportado en benchmarks del modelo base).
- Razonamiento matematico (GSM8K, MATH-500) y de codigo (LiveCodeBench, con resultados bajos).
- Razonamiento general y conocimiento (MMLU, ARC-Challenge, C-Eval).
- Modo thinking con ventana de 16K (etiquetas think).
- Tool calling / function calling segun la plantilla ChatML con bloque `<tools>` y `<tool_call>`.
- Capacidades de dominio especialista en el merge: medico (MedQA, MedMCQA), comercio electronico chino (Chinese-EcomQA), OCR tailandes (ThaiOCRBench), razonamiento espacial encarnado (EmbSpatial) y multilingue africano (AfriMMLU).

## Casos de uso

- OCR de documentos escaneados en local: el modelo procesa imagenes con `mmproj` y genera transcripciones con layout, adecuado para pipelines embebidos donde no se puede enviar informacion sensible a la nube.
- Extraccion de datos de graficos y tablas: util en informes financieros o paneles analiticos donde hay que convertir ejes y series en datos estructurados.
- Automatizacion de GUI: con grounding de coordenadas puede asistir en agentes que localizan botones y campos en pantallas, integrable con herramientas que interpretan las coordenadas devueltas.
- Asistente multimodal en escritorio: despliegue con Ollama o LM Studio para tareas de vision y chat sin GPU dedicada, dado el tamano de pesos de cuantizacion IQ4_XS.
- Atencion al cliente con tickets con imagen: clasificacion de tickets que incluyen capturas de pantalla o fotos y generacion de respuestas multilingues en en, zh, fr y th.
- Analisis de formularios medicos o administrativos: uso del conocimiento especialista del merge (MedQA, MedMCQA) para tareas de extraccion y clasificacion de documentos de dominio.
- Prototipado de agentes con tool calling: la plantilla ChatML con bloque `<tools>` permite conectar el modelo a funciones externas en pipelines de razonamiento multi-paso.

## Benchmarks y rendimiento

Datos del modelo base inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1 (pre-cuantizacion, segun la model card):

| Benchmark | Base | UniMerge | Delta vs Base |
|---|---:|---:|---:|
| ARC-Challenge | 43,43 | 66,30 | +22,87 |
| MMBench-EN | 62,70 | 80,20 | +17,50 |
| MMMU | 22,33 | 37,78 | +15,45 |
| BBH | 31,26 | 38,37 | +7,11 |
| IFEval | 52,50 | 57,30 | +4,80 |
| C-Eval | 42,35 | 46,73 | +4,38 |
| MMStar | 50,20 | 51,93 | +1,73 |
| Media Common-8 (7 benchmarks) | 43,54 | 54,09 | +10,55 |

| Categoria | Benchmark | Base | UniMerge | Delta |
|---|---|---:|---:|---:|
| LLM general | GSM8K | 0,00 | 48,98 | +48,98 |
| LLM general | MMLU | 3,86 | 52,84 | +48,98 |
| LLM vertical | AfriMMLU | 24,40 | 29,60 | +5,20 |
| LLM vertical | MedQA | 38,65 | 41,95 | +3,30 |
| LLM vertical | MedMCQA | 38,30 | 40,20 | +1,90 |
| MLLM general | Jev-Decisions | 35,00 | 37,20 | +2,20 |
| MLLM general | ScreenSpot-Pro | 17,58 | 18,72 | +1,14 |
| MLLM vertical | EmbSpatial | 57,90 | 65,50 | +7,60 |
| MLLM vertical | ThaiOCRBench | 24,03 | 28,90 | +4,87 |
| MLLM vertical | Chinese-EcomQA | 67,05 | 69,36 | +2,31 |
| 16K thinking | MATH-500 | 0,00 | 30,60 | +30,60 |
| 16K thinking | LiveCodeBench | 0,00 | 6,29 | +6,29 |
| 16K thinking | GPQA-Diamond | 0,00 | 4,04 | +4,04 |
| Media especialista (13 benchmarks) | - | 23,60 | 36,48 | +12,88 |

No se han publicado benchmarks especificos para la version cuantizada IQ4_XS en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy inferior a 1 GB con cuantizacion IQ4_XS; aproximadamente 0,5-0,7 GB de pesos mas overhead de contexto KV, mmproj y buffers, quedando por debajo de 2 GB en uso tipico con contexto moderado.
- GPU recomendadas: no requiere GPU dedicada. Ejecuta en CPU en cualquier portatil moderno; en GPU cabe en RTX 3060, RTX 4060, RTX 4090, A100 o H100 con consumo marginal, siendo suficiente cualquier tarjeta con 2-4 GB de VRAM.
- Cabe en GPU de consumo: si, en practicamente todas las GPU de consumo actuales, y tambien en ejecucion solo-CPU y en Apple Silicon.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y cualquier runtime compatible con GGUF. Para el pipeline multimodal hay que cargar tambien el `mmproj`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-i1-GGUF | 772.845.888 (Hub) / 873M (card) | 16K thinking | Si (vision + mmproj) | apache-2.0 | GGUF IQ4_XS |
| inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1 | ~873M | 16K thinking | Si | no disponible en la informacion | Hugging Face (modelo base) |
| ggufvault/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-GGUF | ~873M | mismo que el base | Si | apache-2.0 | GGUF con Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Qwen/Qwen3.5-0.8B | ~800M | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Riesgo de alucinacion alto en dominios donde los benchmarks son bajos: LiveCodeBench 6,29 y GPQA-Diamond 4,04 indican un rendimiento muy limitado en codigo competitivo y razonamiento cientifico avanzado.
- MATH-500 con 30,60 y GSM8K con 48,98 implican fiabilidad moderada en matematicas; no conviene usarlo en calculo critico sin verificacion.
- Contexto limitado a 16K en modo thinking; tareas que requieran ventanas mayores pueden truncar informacion.
- Cobertura multilingue declarada (en, zh, fr, th, multilingue) pero con resultados desiguales: ThaiOCRBench 28,90 y AfriMMLU 29,60 muestran rendimiento bajo en esos idiomas.
- La cuantizacion IQ4_XS introduce perdida adicional frente al modelo base; los benchmarks publicados corresponden al modelo sin cuantizar.
- El merge agrega 16 dominios: el comportamiento puede degradarse fuera de esos dominios.
- Licencia Apache 2.0 permitida para uso comercial, pero conviene verificar la cadena de licencias de los modelos base originales (Qwen3.5-0.8B) antes de produccion.
- Discrepancia entre los parametros reportados por el Hub (772.845.888) y la model card (873M): verificar antes de dimensionar despliegues.
- Modelo muy pequeno: precisa prompts claros, plantilla ChatML correcta y un proyector `mmproj` cargado para vision.

## Enlaces

- Repositorio principal (GGUF IQ4_XS): https://huggingface.co/ggufvault/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-i1-GGUF
- Repositorio de cuantizaciones K-Quants (Q8_0, Q6_K, Q5_K_M, Q4_K_M): https://huggingface.co/ggufvault/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1
- Lineage upstream: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Activos de marca de ggufvault (logo): https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
