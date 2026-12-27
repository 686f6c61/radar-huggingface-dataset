# ggufvault/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-i1-GGUF

## Resumen

Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-i1-GGUF es una cuantizacion en formato GGUF del modelo multimodal inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1, publicada por el usuario ggufvault. El modelo original es a su vez una fusion de 16 dominios ("DomainMix-16in1") construida sobre la linea de Qwen/Qwen3.5-0.8B, con arquitectura Qwen3_5ForConditionalGeneration y unos 873 millones de parametros (según la model card; los metadatos del Hub cifran 772.845.888 especificos de pesos).

El repositorio aporta unicamente ficheros GGUF cuantizados con la tecnica IQ4_XS e iMatrix (perfil tensor-protected "kaggle_27b_q8"), acompanados del proyector mmproj necesario para el modo multimodal. Es relevante porque permite ejecutar un modelo imagen-texto de menos de mil millones de parametros en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con licencia Apache 2.0 y soporte multilingue (ingles, chino, frances y tailandes ademas de etiqueta "multilingual").

El objetivo declarado de la cuantizacion es conservar el rendimiento en tareas de vision, OCR, analisis de graficos y "grounding" de coordenadas, usando un corpus de calibracion especifico (VLM Vision / OCR / GUI Calibration Mix) en lugar de calibracion generica de solo texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (multimodal, vision-lenguaje); pesos cuantizados como GGUF |
| Parametros totales | 873M segun la model card (metadatos del Hub: 772.845.888) |
| Parametros activos | No disponible (no se declara que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_XS (metodo iMatrix/i1-GGUF); la model card remite a otro repositorio para Q8_0, Q6_K, Q5_K_M y Q4_K_M |
| Idiomas soportados | en, zh, fr, th, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (incluye mmproj para vision); el modelo base en el Hub usa transformers |
| Tamano del repositorio | 0.6 GB |
| Pipeline | image-text-to-text |
| Biblioteca declarada | transformers |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), 7.755 caracteres, compatible con `--jinja` |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |

## Arquitectura y entrenamiento

La arquitectura del modelo base es Qwen3_5ForConditionalGeneration, un modelo condicional multimodal de la familia Qwen 3.5 en su variante de 0,8B parametros, orientado a tareas imagen-texto. Sobre esa base, inclusionAI aplica una estrategia de fusion de modelos denominada Uni-Merge, que combina los pesos de 16 especializaciones de dominio en un unico conjunto de parametros ("DomainMix-16in1"). No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon etapas de RLHF o DPO.

La cuantizacion realizada por ggufvault utiliza llama.cpp con un metodo iMatrix ("i1-GGUF"), que asigna una importancia ponderada a cada tensor antes de cuantizar a IQ4_XS. El perfil empleado es "tensor-protected (kaggle_27b_q8)" y el corpus de calibracion se denomina "vlm_multimodal", descrito como una mezcla de probes de OCR/GUI/graficos para VLM, Bartowski v5 y teknium/OpenHermes-2.5. La plantilla Jinja2 embedded incluye macros para contar imagenes y videos y rechazar imagenes en mensajes de sistema, lo que confirma el soporte multimodal con entradas de tipo `image` o `image_url`. Los datos proporcionados no detallan innovaciones de atencion ni decodificacion especulativa.

## Capacidades

- Generacion de texto y conversacion multilingue con plantilla ChatML compatible con modo "thinking".
- Comprension de imagenes (pipeline image-text-to-text), con soporte de proyector mmproj en GGUF.
- OCR, analisis de graficos y "grounding" de coordenadas, segun el corpus de calibracion y los benchmarks MLLM declarados.
- Razonamiento y conocimiento general (ARC-Challenge, MMLU, BBH, C-Eval, GSM8K, MATH-500) con mejoras sustanciales respecto al modelo base.
- Soporte de tool calling / function calling mediante bloques `<tool_call>` dentro de la plantilla de chat.
- Capacidades de vision orientadas a interfaces graficas (ScreenSpot-Pro) y espaciales (EmbSpatial).
- Capacidades de dominio especializado: medicina (MedQA, MedMCQA), comercio electronico chino (Chinese-EcomQA), multilenguaje africano (AfriMMLU) y OCR en tailandes (ThaiOCRBench).
- No se indica soporte de audio ni de otros modalidades fuera de imagen y texto.

## Casos de uso

- **OCR local de documentos**: el modelo procesa imagenes con prompts de layout y extrae texto; la calibracion especifica en OCR lo hace adecuado para pipelines con privacidad de datos en maquina local.
- **Asistente de escritorio con vision**: clasificacion y descripcion de capturas, con soporte de proyector mmproj y ejecucion en Ollama o LM Studio sobre portatil con cuantizacion IQ4_XS.
- **Analisis de graficos y tablas**: interpretacion de charts e imagenes de informes financieros combinando prompts de vision y el rendimiento MMMU/MMStar mejorado respecto al base.
- **Automatizacion de GUI mediante "grounding"**: localizacion de coordenadas y elementos en pantallas, util para agentes que interactuan con interfaces; el benchmark ScreenSpot-Pro sugiere capacidad aunque limitada.
- **Traduccion y respuesta multilingue**: atencion en ingles, chino, frances y tailandes, util para soporte en comercio electronico internacional y documentos tailandeses.
- **Tareas medicas asistidas**: clasificacion de preguntas medicas con MedQA y MedMCQA, apropiado para limpieza y triaje de consultas en entornos con escasa VRAM.
- **Generacion de codigo y matemáticas basicas**: GSM8K y LiveCodeBench mostrados como referencias para tareas de resolucion aritmetica y codigo simple; no apto para produccion compleja.

## Benchmarks y rendimiento

Datos heredados de la model card del modelo base (antes de cuantizacion):

| Benchmark | Base | UniMerge | Delta |
|---|---:|---:|---:|
| ARC-Challenge | 43.43 | 66.30 | +22.87 |
| MMBench-EN | 62.70 | 80.20 | +17.50 |
| MMMU | 22.33 | 37.78 | +15.45 |
| BBH | 31.26 | 38.37 | +7.11 |
| IFEval | 52.50 | 57.30 | +4.80 |
| C-Eval | 42.35 | 46.73 | +4.38 |
| MMStar | 50.20 | 51.93 | +1.73 |
| Common-8 (media mejorada, 7 benchmarks) | 43.54 | 54.09 | +10.55 |
| GSM8K | 0.00 | 48.98 | +48.98 |
| MMLU | 3.86 | 52.84 | +48.98 |
| AfriMMLU | 24.40 | 29.60 | +5.20 |
| MedQA | 38.65 | 41.95 | +3.30 |
| MedMCQA | 38.30 | 40.20 | +1.90 |
| Jev-Decisions | 35.00 | 37.20 | +2.20 |
| ScreenSpot-Pro | 17.58 | 18.72 | +1.14 |
| EmbSpatial | 57.90 | 65.50 | +7.60 |
| ThaiOCRBench | 24.03 | 28.90 | +4.87 |
| Chinese-EcomQA | 67.05 | 69.36 | +2.31 |
| MATH-500 (16K Thinking) | 0.00 | 30.60 | +30.60 |
| LiveCodeBench | 0.00 | 6.29 | +6.29 |
| GPQA-Diamond | 0.00 | 4.04 | +4.04 |
| Media especialista (13 benchmarks) | 23.60 | 36.48 | +12.88 |

No se publican en el repositorio benchmarks propios de la version cuantizada IQ4_XS respecto al modelo base en float.

## Requisitos de hardware

- VRAM estimada: entre 0,5 y 0,7 GB para IQ4_XS (coherente con el tamanio del repositorio de 0,6 GB); con proyector mmproj el consumo de memoria adicional para imagen es bajo (no se especifica exactamente).
- GPU recomendadas: puede ejecutarse en GPU consumer (RTX 3060, RTX 4060, RTX 4090, incluso GPUs integradas modernas); tambien en CPU sin GPU dedicada.
- Despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la model card; la biblioteca declarada es transformers.
- Contexto: no se especifica; para contextos largos elongados debe validarse el impacto en memoria.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1 (base) | 873M | No disponible | MMLU 52.84, MMBench-EN 80.20 | apache-2.0 | Hugging Face (transformers) |
| Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-i1-GGUF | 873M | No disponible | Aproximado al base; verificado solo la cuantizacion | apache-2.0 | Hugging Face (GGUF) |
| Qwen/Qwen3.5-0.8B (upstream) | ~0,8B | No disponible | Valores "Base" de la tabla anterior (ARC 43.43, MMLU 3.86) | No disponible en el repositorio | Hugging Face |
| Otro cuantizado del mismo base (repositorio Q-GGUF estatico) | 873M | No disponible | No disponible | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Modelo de aproximadamente 0,8B parametros: las puntuaciones absolutas en tareas complejas siguen siendo bajas (LiveCodeBench 6.29, GPQA-Diamond 4.04, MATH-500 30.60). No es apto para razonamiento avanzado o generacion de codigo en produccion.
- El benchmark MMLU del base sin fusion era 3.86, muy cercano a aleatorio; gran parte de la mejora depende de la fusion Uni-Merge, lo que sugiere sensibilidad al dominio de uso.
- No hay evidencia en el repositorio sobre sesgos especificos, pero al ser un modelo pequeno entrenado sobre mezcla multimodal y multilingue es previsible alucinacion en tareas abiertas y conocimiento especializado.
- La cuantizacion IQ4_XS reduce la precision respecto a float; no se ha publicado evaluacion de la degradacion en la version cuantizada.
- El soporte multilingue incluye etiquetas para en, zh, fr, th y "multilingual", pero no se aportan benchmarks especificos de calidad fuera del chino (C-Eval, Chinese-EcomQA), tailandes (ThaiOCRBench) y afriMMLU; el espanol no figura entre los idiomas declarados.
- Licencia Apache 2.0 permite uso comercial, pero obliga a respetar los terminos del modelo base inclusionAI y, en cascada, de Qwen.
- El repositorio esta recien creado (2026-12-27), sin descargas ni "likes"; su calidad y mantenimiento no estan avalados profesionalmente.
- No se indica longitud de contexto soportada; el uso en aplicaciones multi-turno largas debe validarse previamente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-i1-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1
- Modelo upstream: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio de cuantizaciones K-Quants estaticas: https://huggingface.co/ggufvault/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
