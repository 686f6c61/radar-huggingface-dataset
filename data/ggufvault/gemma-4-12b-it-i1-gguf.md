# ggufvault/gemma-4-12B-it-i1-GGUF

## Resumen

El repositorio `ggufvault/gemma-4-12B-it-i1-GGUF` ofrece cuantizaciones GGUF en formato `IQ4_NL` e `IQ4_XS` del modelo `google/gemma-4-12B-it`, generadas con llama.cpp mediante cuantización ponderada por matriz de importancia (imatrix). Está pensado para su despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI sin necesidad de GPUs de centro de datos.

El modelo base es Gemma 4 12B Unified, un modelo multimodal (multimodal entrada-salida), con arquitectura `Gemma4UnifiedForConditionalGeneration` (`gemma4_unified`) y 11.907.350.576 parámetros (aproximadamente 11,96B), lo que lo sitúa como una opción de tamaño medio con capacidades de texto, visión y audio.

La cuantización i1 produce archivos que reducen sustancialmente el espacio en disco y la VRAM necesarios frente a los pesos de precisión completa, manteniendo la plantilla de chat `Gemma 4 Turn Format` de Google y la configuración de muestreo del modelo original (temperatura 1,0, top_p 0,95, top_k 64). La relevancia inmediata está en la combinación de tamaño manejable, multimodalidad y compatibilidad con tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 Unified (`Gemma4UnifiedForConditionalGeneration`, transformer multimodal) |
| Parametros totales | 11.907.350.576 (≈11,96B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la evaluación MRCR v2 del base es con 128k) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (iMatrix / imatrix) |
| Idiomas soportados | No disponible (MMMLU del base con múltiples idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (compatible con transformers, llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

La arquitectura `gemma4_unified` es un transformer multimodal unificado que procesa texto, imagen y audio bajo la etiqueta `image-text-to-text` / `any-to-any`. El modelo soporta además un modo de pensamiento (etiquetas think) que se refleja en la plantilla de chat que gestiona el ordende contenido de razonamiento y los bucles de tool calling.

La cuantización se realizó con llama.cpp usando una matriz de importancia (`imatrix.dat`, incluida en el repositorio) con el corpus de calibración `bartowski_v6` (GGUFVault v6 Hybrid: chat + tool + código + CoT). Ese corpus combina `calibration_datav5.txt` de Bartowski, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, lo que orienta la cuantización a conservar calidad en diálogo multi-turno, function calling, matemáticas con razonamiento y código. Los detalles completos de entrenamiento del base (tokens, composición de dataset, RLHF/DPO) no se detallan en la información disponible.

## Capacidades

- Generación de texto y razonamiento de varios pasos, con modo de pensamiento (etiquetas think).
- Comprensión de imágenes y documentos (`image-text-to-text`), evaluado en MMMU Pro, OmniDocBench 1.5 y MATH-Vision.
- Capacidades de audio (CoVoST, FLEURS en el base).
- Soporte de tool calling / function calling, con plantilla de chat que estructura parámetros de herramientas.
- Razonamiento matemático y resolución de problemas (AIME 2026, GPQA Diamond, GSM8K en calibración).
- Generación de código (LiveCodeBench v6, Codeforces ELO).
- Capacidades multilingües (MMMLU).
- Contexto largo evaluado en MRCR v2 con 128k en el base.
- Soporte de agentes mediante bucle de herramientas gestionado por la plantilla de chat Jinja.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con tool calling para consultar sistemas de CRM y herramientas externas, gracias a la plantilla de chat que estructura el ciclo de llamadas a herramientas.
- Agentes autónomos locales: memoria de contexto largo (evaluación MRCR a 128k en el base) permite cadenas de razonamiento extensas en máquinas de escritorio o de desarrollo, usando el formato GGUF en llama.cpp u Ollama.
- Generación y revisión de código en local: con calidad en LiveCodeBench/Codeforces del base y calibración orientada a código, se usa como asistente de codificación en entornos con datos sensibles sin salir del equipo.
- Análisis de documentos con imágenes: la capacidad de imagen-texto (`MMMU Pro`, `OmniDocBench`) permite extraer información de facturas, capturas y documentos en un pipeline local.
- Asistente para matemáticas y ciencias: el modo de pensamiento eleva la precisión en AIME 2026/GQA, útil en herramientas educativas y de resolución de problemas.
- Procesamiento de audio (según el base): transcripción y traducción lingüística cuando la app exige una ventana de contexto extensa y privacidad, con despliegue sin conexión.
- Razonamiento y evaluación de agentes en multi-step: el Tau2 del base indica capacidad media en tareas de agentes; adecuado para prototipos de herramientas de automatización.

## Benchmarks y rendimiento

Los siguientes datos son del modelo base `google/gemma-4-12B-it` (pre-cuantización), copiados de la model card; no son resultados directos de la cuantización i1-GGUF.

| Benchmark | Gemma 4 31B | Gemma 4 26B A4B | Gemma 4 12B Unified | Gemma 4 E4B | Gemma 4 E2B | Gemma 3 27B (no think) |
|---|---|---|---|---|---|---|
| MMLU Pro | 85,2 % | 82,6 % | 77,2 % | 69,4 % | 60,0 % | 67,6 % |
| AIME 2026 no tools | 89,2 % | 88,3 % | 77,5 % | 42,5 % | 37,5 % | 20,8 % |
| LiveCodeBench v6 | 80,0 % | 77,1 % | 72,0 % | 52,0 % | 44,0 % | 29,1 % |
| Codeforces ELO | 2150 | 1718 | 1659 | 940 | 633 | 110 |
| GPQA Diamond | 84,3 % | 82,3 % | 78,8 % | 58,6 % | 43,4 % | 42,4 % |
| Tau2 (media de 3) | 76,9 % | 68,2 % | 69,0 % | 42,2 % | 24,5 % | 16,2 % |
| HLE no tools | 19,5 % | 8,7 % | 5,2 % | - | - | - |
| HLE with search | 26,5 % | 17,2 % | - | - | - | - |
| BigBench Extra Hard | 74,4 % | 64,8 % | 53,0 % | 33,1 % | 21,9 % | 19,3 % |
| MMMLU | 88,4 % | 86,3 % | 83,4 % | 76,6 % | 67,4 % | 70,7 % |
| MMMU Pro (visión) | 76,9 % | 73,8 % | 69,1 % | 52,6 % | 44,2 % | 49,7 % |
| OmniDocBench 1.5 (menor es mejor) | 0,131 | 0,149 | 0,164 | 0,181 | 0,290 | 0,365 |
| MATH-Vision | 85,6 % | 82,4 % | 79,7 % | 59,5 % | 52,4 % | 46,0 % |
| MedXPertQA MM | 61,3 % | 58,1 % | 48,7 % | 28,7 % | 23,5 % | - |
| CoVoST (audio) | - | - | 38,5* | 35,54 | 33,47 | - |
| FLEURS (menor es mejor) | - | - | 0,069* | 0,08 | 0,09 | - |
| MRCR v2 8 needle 128k | 66,4 % | 44,1 % | 43,4 % | 25,4 % | 19,1 % | 13,5 % |

No se han publicado resultados de benchmarks específicos de los archivos cuantizados IQ4_NL/IQ4_XS en la información disponible.

## Requisitos de hardware

- VRAM estimada: para ~11,96B parámetros en IQ4_NL/IQ4_XS, se espera un rango aproximado de 7-9 GB para los pesos cuantizados, más overhead de contexto KV; no se ha publicado una cifra oficial en la informacion disponible.
- GPU recomendadas: RTX 4070 Ti / 4080 / 4090 (16-24 GB) para contexto amplio, y GPUs de 12-16 GB para contexto medio; también se puede usar CPU (llama.cpp).
- Cabe en GPU de consumo: sí, en tarjetas de 8-12 GB según el contexto configurado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio también indica compatibilidad con transformers y endpoints.
- Latencia y throughput: no se han publicado medidas en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmark clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 12B Unified (i1-GGUF) | ≈11,96B | No disponible (base evaluado a 128k) | MMLU Pro 77,2 % | apache-2.0 | GGUF en Hugging Face |
| Gemma 4 26B A4B | 26B | No disponible | MMLU Pro 82,6 % | No disponible | No disponible |
| Gemma 4 E4B | ~4B | No disponible | MMLU Pro 69,4 % | No disponible | No disponible |
| Gemma 4 31B | 31B | No disponible | MMLU Pro 85,2 % | No disponible | No disponible |

Las comparativas directas con modelos de otros proveedores no se han incluido en la model card; datos no disponibles.

## Limitaciones y advertencias

- Sesgos: no se detalla información específica sobre sesgos en la model card; los modelos base de Gemma pueden heredar sesgos de sus datos de entrenamiento.
- Riesgo de alucinación: HLE no tools = 5,2 % en el base, lo que indica un rendimiento bajo en preguntas de razonamiento avanzado sin herramientas.
- Contexto e idioma: no hay datos oficiales de la cuantización sobre degradación con contextos largos; la evaluación MRCR del base (43,4 %) muestra una caída respecto a modelos mayores.
- Restricciones de licencia: apache-2.0, permisiva para uso comercial; verificar las condiciones de la licencia del modelo base `google/gemma-4-12B-it` antes de producción.
- La cuantización i1-IQ4 reduce calidad frente a los pesos originales; no hay benchmarks publicados de la versión cuantizada.
- La plantilla de chat y la configuración de muestreo deben utilizarse tal como se indican (temperatura 1,0, top_p 0,95, top_k 64) para reproducir el comportamiento esperado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/gemma-4-12B-it-i1-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Lineage base: https://huggingface.co/google/gemma-4-12B
- Versión con K-Quants estáticos: https://huggingface.co/ggufvault/gemma-4-12B-it-GGUF
- Matriz de importancia (imatrix): https://huggingface.co/ggufvault/gemma-4-12B-it-i1-GGUF/resolve/main/imatrix.dat
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
