# ggufvault/Uni-Merge-Qwen3.5-2B-DomainMix-16in1-i1-GGUF

## Resumen

Uni-Merge-Qwen3.5-2B-DomainMix-16in1-i1-GGUF es la version cuantizada en formato GGUF del modelo multimodal inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1, publicado por el usuario ggufvault. El modelo base es un merge de 16 dominios derivado de la familia Qwen3.5-2B de Qwen, con arquitectura Qwen3_5ForConditionalGeneration y aproximadamente 1.940 millones de parametros segun los metadatos del Hub (la model card declara 2,27 mil millones). El repositorio incluye pesos GGUF compatibles con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, ademas del proyector multimodal (mmproj) necesario para tareas de imagen y texto.

El modelo resuelve el problema de desplegar un modelo multimodal de vision e instrucciones en hardware de consumo: las cuantizaciones IQ4_NL e IQ4_XS, calibradas con iMatrix sobre un corpus especifico de vision, OCR y GUI (vlm_multimodal), permiten ejecutar el modelo en GPUs modestas o en CPU. Es relevante ahora porque la cuantizacion con iMatrix preserva mejor las capas sensibles del proyector de vision, un punto critico en modelos VLM pequenos donde las cuantizaciones tradicionales degradan el reconocimiento de texto en imagenes y la deteccion de elementos de interfaz.

El modelo soporta contexto conversacional multilingue (ingles, chino y otros idiomas) con plantilla ChatML preparada para modo thinking y tool calling. La licencia Apache 2.0 facilita su uso comercial, y el repositorio ocupa 2,8 GB en total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con proyector de vision, mmproj) |
| Parametros totales | 1.942.653.248 (metadatos Hub); 2,27B segun la model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (perfil iMatrix; los K-quants estaticos Q8_0, Q6_K, Q5_K_M y Q4_K_M estan en un repositorio separado) |
| Idiomas soportados | ingles (en), chino (zh), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con fichero mmproj para vision |

## Arquitectura y entrenamiento

El modelo base es un merge de dominios de 16 componentes sobre Qwen3.5-2B, con arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal que procesa texto e imagenes mediante un proyector de vision. La cuantizacion se realizo con llama.cpp aplicando la metodologia iMatrix, que emplea una matriz de importancia ponderada para proteger las capas mas sensibles del modelo durante la reduccion de precision. El perfil de cuantizacion se denomina vlm_mmproj_sota, con el corpus de referencia vlm_multimodal.

El corpus de calibracion combina pruebas especificas de OCR, GUI y graficos (VLM OCR/GUI/Chart Probes), junto con Bartowski v5 y el dataset teknium/OpenHermes-2.5, orientado a preservar capacidades de lectura de diseno, analisis de graficos, grounding de coordenadas y dialogo multimodal. La model card no detalla el numero de tokens de entrenamiento del modelo base, la composicion completa del dataset ni si se aplico RLHF o DPO; solo indica que la plantilla de chat ChatML de 7.755 caracteres incluye soporte para modo thinking.

## Capacidades

- Generacion de texto e instrucciones conversacionales multi-turno.
- Comprension de imagenes y texto (image-text-to-text): OCR, analisis de graficos y localizacion de coordenadas en pantalla.
- Razonamiento con modo thinking (etiquetas think en la plantilla ChatML).
- Tool calling y function calling mediante plantilla de herramientas en formato JSON.
- Capacidades multilingues: ingles, chino y otros idiomas.
- Razonamiento matematico y de codigo, segun los benchmarks del modelo base (MATH-500, LiveCodeBench).
- Soporte de agentes y razonamiento multi-paso mediante ChatML extendido.
- Ejecucion local en entornos GGUF con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Extraccion de texto de documentos e imagenes (OCR) en local: el modelo incluye capacidades de OCR calibradas con el corpus vlm_multimodal, adecuado para digitalizar facturas o formularios sin depender de servicios en la nube.
- Automatizacion de interfaces graficas: el modelo soporta grounding de coordenadas y analisis de pantalla, lo que permite integrarlo en agentes de automatizacion de GUI y pruebas de software.
- Analisis de graficos y dashboards: las cuantizaciones calibradas con chart probes permiten extraer tendencias y datos de imagenes de graficos en entornos de bajo recurso.
- Asistente multimodal offline: al ejecutarse en Ollama o llama.cpp con 2,8 GB de repositorio, es viable como asistente de escritorio que comprende imagenes y mantiene conversacion.
- Generacion y revision de codigo asistida: los benchmarks del merge muestran mejoras en LiveCodeBench y MATH-500; con tool calling puede integrarse en pipelines para consultar herramientas o ejecutar funciones.
- Atencion al cliente multilingue: soporta ingles, chino y otros idiomas con plantilla ChatML y tool calling para consultar sistemas externos.
- Analisis de imagenes medicas y de biologia (VQA-RAD, PathVQA): el modelo tiene mejoras medidas en estas tareas, util para prototipado de investigacion asistida por imagen.
- Evaluacion y prototipado de modelos VLM en hardware de consumo: al ser un GGUF de 2B con cuantizacion IQ4, permite hacer pruebas de concepto rapido sin infraestructura de servidor.

## Benchmarks y rendimiento

Los datos disponibles corresponden al modelo base antes de la cuantizacion, copiados de inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1. No hay benchmarks medidos directamente sobre los ficheros GGUF.

| Benchmark | Base | UniMerge | Delta vs base |
|---|---:|---:|---:|
| MMMU | 36,00 | 43,44 | +7,44 |
| BBH | 37,78 | 42,67 | +4,89 |
| C-Eval | 54,09 | 57,73 | +3,64 |
| MMBench-EN | 82,30 | 84,90 | +2,60 |
| MMStar | 59,73 | 62,27 | +2,54 |
| ARC-Challenge | 80,46 | 81,14 | +0,68 |
| HallusionBench | 68,03 | 68,66 | +0,63 |
| Common-8 Improved Avg (7 benchmarks) | 59,77 | 62,97 | +3,20 |
| GSM8K | 20,70 | 80,97 | +60,27 |
| MMLU | 33,47 | 65,33 | +31,86 |
| MedMCQA | 47,80 | 51,50 | +3,70 |
| ThaiOCRBench | 28,33 | 42,46 | +14,13 |
| olmOCR-Bench | 46,96 | 49,56 | +2,60 |
| TurkishOCR-Bench | 79,37 | 81,20 | +1,83 |
| ScreenSpot-Pro | 24,48 | 24,60 | +0,12 |
| VQA-RAD | 49,67 | 56,32 | +6,65 |
| PathVQA | 32,50 | 39,00 | +6,50 |
| Chinese-EcomQA | 69,36 | 73,41 | +4,05 |
| EmbSpatial | 64,70 | 68,50 | +3,80 |
| MATH-500 | 12,00 | 57,80 | +45,80 |
| GPQA-Diamond | 4,55 | 21,21 | +16,66 |
| LiveCodeBench | 1,71 | 13,71 | +12,00 |
| Specialist Improved Avg (14 benchmarks) | 36,83 | 51,83 | +15,00 |

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 2,8 GB; en IQ4_XS o IQ4_NL el peso de los tensores ronda los 1,2-1,5 GB, con margen para el contexto.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM puede ejecutar el modelo; en GPUs integradas o CPU la inferencia es viable pero mas lenta.
- Cabe en consumer GPU: si, en modelos como RTX 3060, RTX 4060, RTX 4070 y superiores, asi como en Apple Silicon (M1 o posterior).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; la model card indica compatibilidad con endpoints.
- Latencia y throughput: no disponible (no se han publicado medidas concretas).
- Para modalidad multimodal hay que cargar tambien el fichero mmproj, lo que suma unos cientos de MB adicionales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-2B-DomainMix-16in1-i1-GGUF | 1,94B-2,27B | no disponible | MMMU 43,44; GSM8K 80,97; MMLU 65,33 | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-2B | 2B aprox. | no disponible | Base del merge; MMMU 36,00; GSM8K 20,70; MMLU 33,47 | Apache 2.0 (no verificado en la informacion) | Hugging Face |
| inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1 | 1,94B-2,27B | no disponible | Mismo rendimiento pre-cuantizacion | Apache 2.0 | Hugging Face |
| ggufvault/Uni-Merge-Qwen3.5-2B-DomainMix-16in1-GGUF (K-quants) | 1,94B-2,27B | no disponible | Cuantizacion Q4_K_M, Q5_K_M, Q6_K, Q8_0 | Apache 2.0 | GGUF en Hugging Face |

La comparativa con otros modelos de 2B multimodales fuera de la familia Qwen no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion inherente a modelos de 2B; en tareas de OCR y lectura de imagenes puede inventar texto o coordenadas.
- La cuantizacion IQ4_XS es agresiva: la model card no publica perdida de rendimiento tras cuantizar, por lo que conviene validar el caso de uso antes de produccion.
- El reparto de benchmarks es del modelo base; no hay mediciones directas de los ficheros GGUF.
- No se especifica la longitud de contexto soportada; el despliegue debe acotar el contexto a la configuracion de llama.cpp.
- Limitaciones multilingues: el modelo indica ingles y chino como idiomas principales; el rendimiento en castellano no esta medido.
- La modalidad de vision requiere cargar el mmproj; si el runtime no lo soporta, el modelo solo funcionara como LLM de texto.
- Licencia Apache 2.0 permite uso comercial, pero no se proporcionan garantias sobre datos de entrenamiento del modelo base.
- La model card del autor de la cuantizacion no detalla el proceso de calibracion completo ni los datasets concretos, lo que limita la reproducibilidad.

## Enlaces

- Repositorio GGUF (i1): https://huggingface.co/ggufvault/Uni-Merge-Qwen3.5-2B-DomainMix-16in1-i1-GGUF
- Repositorio GGUF (K-quants): https://huggingface.co/ggufvault/Uni-Merge-Qwen3.5-2B-DomainMix-16in1-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1
- Linaje upstream: https://huggingface.co/Qwen/Qwen3.5-2B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Assets de marca de ggufvault: https://huggingface.co/datasets/ggufvault/brand-assets
