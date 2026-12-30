# ggufvault/Uni-Merge-Qwen3.5-9B-General-10in1-GGUF

## Resumen

Uni-Merge-Qwen3.5-9B-General-10in1-GGUF es la version cuantizada en formato GGUF del modelo multimodal Uni-Merge-Qwen3.5-9B-General-10in1, publicado por el repositorio ggufvault a partir del modelo base de inclusionAI, que a su vez deriva de Qwen/Qwen3.5-9B. Se trata de un modelo de fusion (model merging) de tipo "10 en 1" orientado a tareas generales, con capacidad de vision y entrada de texto e imagen (pipeline image-text-to-text) mediante un proyector multimodal `mmproj`.

El modelo cuenta con aproximadamente 9,65 mil millones de parametros (9.197.093.888 segun metadatos del Hub) y arquitectura `Qwen3_5ForConditionalGeneration`, con plantilla de chat ChatML de Qwen compatible con modo de razonamiento (etiquetas think). Esta distribuido en cuantizaciones estaticas K-Quants (Q6_K, Q5_K_M, Q4_K_M) generadas con llama.cpp, lo que permite su despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

Su relevancia actual reside en que combina un modelo fusionado que mejora de forma consistente a su base en benchmarks generales, multimodales y de razonamiento con una distribucion GGUF lista para ejecutar en hardware de consumo, algo poco frecuente en modelos multimodales de casi 10B. El repositorio ocupa 22,6 GB y la licencia es Apache 2.0, lo que facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con proyector de vision mmproj) |
| Parametros totales | 9,65B (9.197.093.888 segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card menciona configuracion de razonamiento en 16K, sin confirmar la ventana maxima) |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); variantes IQ4_NL, IQ4_XS, IQ3_M en repositorio separado `i1-GGUF` |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) + mmproj para vision |

## Arquitectura y entrenamiento

Se trata de un modelo fusionado obtenido mediante tecnicas de model merging ("Uni-Merge", "general-10in1"), partiendo de Qwen3.5-9B y combinando diez modelos especializados en un unico modelo generalista. La arquitectura subyacente es `Qwen3_5ForConditionalGeneration`, un transformer condicional multimodal que procesa texto e imagen mediante un proyector de vision (`mmproj`) que se conserva en las versiones cuantizadas GGUF. La plantilla de chat es ChatML de Qwen, con soporte de modo de razonamiento (etiquetas think) y tokens de parada `<|im_end|>` y `<|im_start|>`.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; la fusion se documenta a partir de los benchmarks comparativos base frente a UniMerge. La cuantizacion se realizo con llama.cpp usando un corpus de calibracion `vlm_multimodal` (mezcla de probes de OCR, GUI y graficos VLM, junto con Bartowski v5 y teknium/OpenHermes-2.5), orientado a prompts de OCR, analisis de graficos, grounding de coordenadas y dialogo multimodal. Existe ademas un repositorio separado con cuantizaciones iMatrix iQuant (IQ4_NL, IQ4_XS, IQ3_M).

## Capacidades

- Generacion de texto en ingles y chino con plantilla ChatML.
- Comprension de imagen (image-text-to-text): descripcion de imagenes, VQA y dialogo multimodal mediante mmproj.
- OCR y analisis de documentos, incluido benchmark olmOCR-Bench.
- Analisis de graficos y datos visuales (zoom, grounding de coordenadas, ScreenSpot-Pro para interfaces GUI).
- Razonamiento en modo thinking con etiquetas think y presupuesto de razonamiento de 16K segun los benchmarks.
- Capacidad de tool calling / function calling mediante bloques `<tool_call>` en la plantilla de chat.
- Razonamiento multi-paso y agentes: mejoras en BBH y tareas de decisiones complejas (Jev-Decisions).
- Matematicas y resolucion de problemas (MATH-500, GSM8K).
- Generacion de codigo (LiveCodeBench).
- Soporte conversacional multi-turno (etiqueta conversational, `endpoints_compatible`).

## Casos de uso

- **Automatizacion de atencion al cliente con imagenes**: el modelo acepta entradas de imagen y texto, por lo que puede gestionar conversaciones donde el cliente envia capturas de pantalla de errores o facturas; su plantilla ChatML y el modo thinking permiten respuestas razonadas.
- **Digitalizacion de documentos y OCR**: con 52,40 en olmOCR-Bench, es adecuado para extraer texto, tablas y estructura de facturas, recibos y formularios en un pipeline local con llama.cpp u Ollama, sin enviar datos a la nube.
- **Analisis de graficos e informes financieros**: los benchmarks de diagramas (ZoomBench 52,49) indican capacidad para responder preguntas sobre graficos; se usaria en herramientas internas para revisar dashboards y reportes.
- **Agentes de automatizacion de interfaz grafica**: con ScreenSpot-Pro de 45,67, puede servir como nucleo de agentes que localizan elementos de interfaz a partir de capturas, integrándose en flujos RPA asistentes.
- **Asistente de programacion local**: con LiveCodeBench de 48,57 y soporte de tool calling, puede integrarse en editores o agentes de codigo que ejecutan funciones via representacion de herramientas.
- **Tutor o asistente educativo en matematicas**: MATH-500 de 87,40 y GSM8K de 96,06 lo habilitan como asistente de resolucion de problemas paso a paso en modo thinking, desplegado en un servidor pequeño o estacion de trabajo.
- **Chatbot multilingue ingles/chino**: para productos destinados a mercados chino y angloparlante, con despliegue unificado en un solo modelo.
- **Prototipado rapido en estaciones de trabajo**: al estar en GGUF Q4_K_M, se puede probar en un portatil con GPU de consumo mediante LM Studio u Ollama antes de escalar a produccion.

## Benchmarks y rendimiento

Los datos siguientes corresponden a las cifras del modelo base sin cuantizar, copiadas por el autor de la model card desde inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1. No se proporcionan resultados de las versiones GGUF.

| Benchmark (generales) | Base | UniMerge | Delta |
|---|---:|---:|---:|
| MMStar | 67,53 | 70,80 | +3,27 |
| IFEval | 82,62 | 84,47 | +1,85 |
| MMMU | 57,78 | 59,56 | +1,78 |
| MMBench-EN | 89,90 | 90,70 | +0,80 |
| BBH | 52,44 | 53,19 | +0,75 |
| C-Eval | 77,27 | 78,01 | +0,74 |
| ARC-Challenge | 94,20 | 94,28 | +0,08 |
| Media Common-8 (7 benchmarks) | 74,53 | 75,86 | +1,32 |

| Categoria especialista | Benchmark | Base | UniMerge | Delta |
|---|---|---:|---:|---:|
| LLM general | GSM8K | 69,75 | 96,06 | +26,31 |
| LLM general | MMLU | 67,23 | 86,53 | +19,30 |
| MLLM general | HR-Bench-4K | 72,62 | 79,50 | +6,88 |
| MLLM general | Jev-Decisions | 55,40 | 61,00 | +5,60 |
| MLLM general | ScreenSpot-Pro | 41,75 | 45,67 | +3,92 |
| MLLM general | ZoomBench | 48,70 | 52,49 | +3,79 |
| MLLM general | olmOCR-Bench | 49,62 | 52,40 | +2,78 |
| MLLM general | vstar | 81,68 | 83,77 | +2,09 |
| Thinking 16K | MATH-500 | 51,20 | 87,40 | +36,20 |
| Thinking 16K | LiveCodeBench | 26,86 | 48,57 | +21,71 |
| Thinking 16K | GPQA-Diamond | 60,10 | 73,23 | +13,13 |
| Media especialistas (11 benchmarks) | - | 56,81 | 69,69 | +12,88 |

No se han publicado resultados de benchmarks para las versiones cuantizadas GGUF en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia (pesos)**: en Q4_K_M aproximadamente 5-6 GB de pesos; en Q5_K_M aproximadamente 6,5-7,5 GB; en Q6_K aproximadamente 8-9 GB. A ello hay que sumar el proyector `mmproj` (varios cientos de MB) y la cache KV, que crece con la longitud de contexto.
- **GPU de datacenter**: apto para A100 40/80 GB, H100, L40S; funcionaria holgadamente incluso con contextos largos y lotes grandes.
- **GPU de consumo**: cabe en RTX 4090 (24 GB) en cualquier cuantizacion y en RTX 3090 (24 GB); tambien en tarjetas de 12-16 GB (RTX 4070, 4060 Ti 16 GB) con Q4_K_M o Q5_K_M si se limita el contexto; en 8 GB solo Q4_K_M con contexto reducido.
- **CPU / Apple Silicon**: viable en modo hibrido o solo CPU con llama.cpp, especialmente en Mac con 16-32 GB de memoria unificada.
- **Opciones de despliegue**: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (segun la propia model card); tambien existen variantes iQuant en repositorio separado.
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-9B-General-10in1-GGUF | 9,65B | no disponible | Si (texto + imagen, mmproj) | Apache 2.0 | GGUF en llama.cpp/Ollama/LM Studio |
| Qwen/Qwen3.5-9B (linea base) | ~9B | no disponible | Depende de la variante; el antecesor directo de este merge | no disponible | Hugging Face |
| inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1 | 9,65B | no disponible | Si | Apache 2.0 | Pesos originales en safetensors |

Las cifras de la model card muestran una mejora sobre la linea base Qwen3.5-9B en la mayoria de benchmarks (por ejemplo GSM8K +26,31 puntos y MMLU +19,30), aunque no se dispone de comparativas frente a modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al ser un merge de diez modelos, los sesgos pueden combinar y variar segun la tarea.
- Riesgo de alucinacion: presente, como en cualquier LLM de este tamano; el modo thinking puede mitigarlo pero no eliminarlo, y la cuantizacion Q4_K_M puede degradar respuestas especialmente en tareas numericas o de codigo.
- Idiomas: solo ingles y chino segun la model card; el rendimiento en castellano no esta evaluado.
- Contexto: la longitud maxima no figura en la documentacion; los benchmarks de thinking se miden a 16K, por lo que asumir contextos mayores sin pruebas es arriesgado.
- Licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen3.5-9B y de los modelos fusionados originales antes de un despliegue en produccion.
- Cuantizacion: las cifras de benchmarks corresponden al modelo sin cuantizar; las versiones GGUF no tienen evaluacion publicada.
- Formato: las cuantizaciones K-Quants estaticas pueden tener perdidas notables en Q4_K_M en tareas de OCR o grounding fino; para GUI/OCR se recomienda Q5_K_M o Q6_K, o las variantes iQuant del repositorio `i1-GGUF`.
- La etiqueta `endpoints_compatible` indica compatibilidad con endpoints gestionados, pero la model card no da detalles de infraestructura oficial de servicio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Uni-Merge-Qwen3.5-9B-General-10in1-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1
- Linea upstream: https://huggingface.co/Qwen/Qwen3.5-9B
- Variantes iQuant: https://huggingface.co/ggufvault/Uni-Merge-Qwen3.5-9B-General-10in1-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
