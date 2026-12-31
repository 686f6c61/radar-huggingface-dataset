# ggufvault/Sage-Decision-1.5-4B-i1-GGUF

## Resumen

Sage-Decision-1.5-4B es un modelo de lenguaje de 4.205.751.296 parámetros (los metadatos de pesos del Hub; la model card indica 4,54B) desarrollado por InternLM y orientado a la toma de decisiones, la generación de texto y la predicción estructurada, con soporte multimodal de imagen-texto. La arquitectura declarada es `Qwen3_5ForConditionalGeneration`, derivada de la línea upstream Qwen/Qwen3.5-4B, y se distribuye bajo licencia Apache 2.0.

La ficha corresponde a la cuantización GGUF realizada por ggufvault, denomindada i1-GGUF, basada en cuantizaciones no lineales `IQ*` (en concreto `IQ4_XS`) con protección de tensores de salida/embeddings en `Q8_0`, generada con llama.cpp y el algoritmo de imatrix. El objetivo de esta variante es permitir el despliegue local del modelo base en runtimes como Ollama, llama.cpp, LM Studio, Jan y Open WebUI, reduciendo el peso del repositorio a 2,7 GB.

Es relevante ahora porque combina un modelo base especializado en decisiones y herramientas con una distribución cuantizada lista para ejecutar en hardware de consumo, y porque la model card publica resultados del índice de decisión (público y de visión) del modelo base frente a alternativas de mayor y menor tamaño. No se dispone de datos sobre composición de entrenamiento, longitud de contexto ni idiomas soportados en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal imagen-texto) |
| Parametros totales | 4.205.751.296 (metadatos del Hub); 4,54B segun la model card |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (i1-GGUF / imatrix), con tensores de salida y embeddings protegidos en Q8_0; Q8_0, Q6_K, Q5_K_M y Q4_K_M disponibles en un repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (ibreria transformers, ejecutable con llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `Qwen3_5ForConditionalGeneration`, de la familia Qwen 3.5, con capacidad de procesamiento de imagen y texto (pipeline `image-text-to-text` en las etiquetas, aunque el Hub lo clasifica como `text-generation`). La plantilla de chat es ChatML compatible con Qwen y preparada para razonamiento, con tokens de parada `<|im_end|>` y `<|im_start|>`, e incluye macros de plantilla para conteo y renderizado de imágenes y vídeos. La plantilla Jinja2 embebida en el GGUF ocupa 7.756 caracteres y es compatible con `--jinja`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset del modelo base, ni sobre el uso de RLHF, DPO u otras técnicas de alineación. Lo que sí detalla la model card es el proceso de cuantización: se aplicó el algoritmo imatrix de llama.cpp con el corpus de calibración `bartowski_v6` de GGUFVault (mezcla híbrida de chat, herramientas, código y chain-of-thought), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El perfil de cuantización se identifica como `kaggle_27b_q8`, con protección de tensores de salida y embeddings.

## Capacidades

- Generación de texto conversacional con plantilla ChatML y modo de razonamiento (etiquetas think) preparado a nivel de plantilla.
- Toma de decisiones y predicción estructurada, según las etiquetas del repositorio (`decision-making`, `structured-prediction`).
- Soporte de tool calling y function calling mediante el formato `<tool_call>` con argumentos en JSON, documentado en la plantilla de chat.
- Procesamiento multimodal de imagen y texto: la plantilla incluye marcadores de visión (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`) y gestión de vídeo, con rechazo de imágenes o vídeos en mensajes de sistema.
- Razonamiento matemático y generación de código, reflejados en la composición del corpus de calibración (gsm8k y código Python) y en el perfil de cuantización orientado a chain-of-thought.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Uso como agente en conversaciones multi-turno con soporte de herramientas, siempre que el runtime aplique correctamente la plantilla.

## Casos de uso

- Atención al cliente automatizada: el modelo puede mantener conversaciones multi-turno con historial y llamar a herramientas (consultas a bases de datos, creación de tickets) gracias a la plantilla ChatML con bloque de herramientas documentado. La longitud de contexto no está disponible, por lo que el dimensionado del historial debe validarse en pruebas.
- Sistemas de soporte a la decisión: clasificación y resolución de casos con salida estructurada, aprovechando las etiquetas `decision-making` y `structured-prediction` y los resultados del índice de decisión del modelo base.
- Automatización de agentes con function calling: integración en orquestadores que envían esquemas JSON de herramientas y parsean bloques `<tool_call>`, adecuada para flujos de varios pasos en local.
- Asistente de código en estación de trabajo: generación y revisión de código Python con un modelo de 4B cuantizado en IQ4_XS que ocupa 2,7 GB en disco, ejecutable con Ollama o LM Studio sin GPU de gama alta.
- Análisis de documentos con imágenes: extracción de información de capturas, formularios o diagramas mediante las capacidades imagen-texto de la arquitectura Qwen3.5 y los marcadores de visión de la plantilla.
- Despliegue en entornos sin conexión o con requisitos de privacidad: al ser un GGUF autoalojado con licencia Apache 2.0, puede ejecutarse íntegramente en local con llama.cpp, Jan u Open WebUI, sin envío de datos a terceros.
- Prototipado de rúbricas de evaluación y razonamiento matemático: el corpus de calibración incluye gsm8k y el modo de razonamiento está soportado por la plantilla, lo que facilita tareas de chain-of-thought en entornos de investigación.

## Benchmarks y rendimiento

La model card copia las cifras del modelo base `internlm/Sage-Decision-1.5-4B` (referencia previa a la cuantización). No se publican mediciones específicas de la versión IQ4_XS.

| Modelo | Public Decision Index 0.3 ↑ | Public Vision Decision Index 0.3 ↑ | Knowledge | Language | Retrieval | Tools | Arts |
|---|---:|---:|---:|---:|---:|---:|---:|
| GPT-6 Luna (Decisions) | 47.34 | 59.89 | 31.34 | 51.06 | 49.37 | 68.05 | 37.13 |
| Microsoft Decision 1.1 | 60.78 | 68.71 | 50.32 | 63.51 | 65.28 | 75.90 | 44.07 |
| Gemini Decision 1 | 60.82 | 73.34 | 51.06 | 63.50 | 65.93 | 75.87 | 41.37 |
| Jev 1.14 | 60.70 | 74.08 | 57.12 | 61.18 | 63.53 | 73.78 | 39.16 |
| Intern-Decision-0.8B | 8.45 | 38.82 | 6.87 | 9.92 | 1.56 | 16.67 | 7.48 |
| Intern-Decision-2B | 14.99 | 53.40 | 11.50 | 18.98 | 10.81 | 19.33 | 14.17 |
| Intern-Decision-4B | 25.48 | 61.83 | 22.94 | 36.29 | 11.43 | 28.15 | 27.35 |
| Sage-Decision-1.5-0.8B | 50.82 | 58.71 | 26.50 | 53.51 | 66.14 | 71.82 | 37.64 |
| Sage-Decision-1.5-2B | 59.18 | 68.62 | 35.42 | 61.96 | 69.75 | 82.26 | 50.05 |
| **Sage-Decision-1.5-4B** | **68.63** | **75.61** | **51.59** | **71.58** | **74.28** | **88.20** | **58.00** |
| Sage-Decision-1.5-9B | 70.60 | 76.24 | 55.79 | 73.39 | 75.26 | 88.29 | 60.04 |
| Sage-Decision-1.5-27B | 73.76 | 79.35 | 62.99 | 76.03 | 76.14 | 89.01 | 63.11 |

## Requisitos de hardware

- VRAM estimada: la versión IQ4_XS pesa 2,7 GB en disco; en inferencia conviene reservar aproximadamente 3-4 GB de VRAM incluyendo KV cache para contexto moderado, aunque la longitud de contexto no está disponible para calcular la caché exacta.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM efectiva; modelos como RTX 3060, RTX 4060, RTX 4070 y superiores son suficientes. Para lotes grandes o contextos extensos se recomiendan A100, H100 u otras GPU de 24 GB o más.
- Consumer GPU: sí, cabe en GPUs de gama media (8-12 GB) y, en el límite, en GPUs con 4-6 GB mediante descarga parcial a CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; el repositorio también es compatible con endpoints y la librería transformers.
- Latencia y throughput estimados: no disponibles; no se proporcionan mediciones en la información de origen.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Índice de decisión público ↑ | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sage-Decision-1.5-4B (i1-GGUF IQ4_XS) | 4,54B (4.205.751.296 en metadatos) | no disponible | 68,63 (base) | apache-2.0 | Hugging Face, formato GGUF |
| Sage-Decision-1.5-2B | no disponible | no disponible | 59,18 | no disponible en la información | Hugging Face (modelo base) |
| Sage-Decision-1.5-9B | no disponible | no disponible | 70,60 | no disponible en la información | Hugging Face (modelo base) |
| Intern-Decision-4B | no disponible | no disponible | 25,48 | no disponible en la información | Hugging Face (modelo base) |

## Limitaciones y advertencias

- No se publican datos sobre sesgos, composición del dataset de entrenamiento ni procesos de alineación del modelo base.
- Riesgo de alucinación: no cuantificado en la información disponible; como modelo de 4B orientado a decisiones y predicción estructurada, conviene validar las salidas en dominios críticos.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no aparecen en la información proporcionada, por lo que no se puede garantizar un comportamiento multilingüe ni ventanas largas.
- La cuantización IQ4_XS introduce pérdida de precisión respecto al modelo base; los benchmarks publicados corresponden al modelo sin cuantizar y no deben atribuirse a esta variante.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia; no se indican restricciones adicionales en la model card.
- Caveats de producción: el formato de tool calling requiere aplicar correctamente la plantilla Jinja2 embebida (`--jinja` en llama.cpp) para evitar errores de parseo; no se han publicado pruebas de robustez ante entradas malformadas.
- Los metadatos del Hub indican 4.205.751.296 parámetros mientras la model card declara 4,54B; la discrepancia debe tenerse en cuenta si se realizan cálculos de memoria o comparativas de tamaño.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Sage-Decision-1.5-4B-i1-GGUF
- Modelo base: https://huggingface.co/internlm/Sage-Decision-1.5-4B
- Variante con K-quants estándar: https://huggingface.co/ggufvault/Sage-Decision-1.5-4B-GGUF
- Línea upstream: https://huggingface.co/Qwen/Qwen3.5-4B
- Perfil del autor de la cuantización: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
