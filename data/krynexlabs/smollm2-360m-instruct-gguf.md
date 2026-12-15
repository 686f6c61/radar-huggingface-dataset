# KrynexLabs/SmolLM2-360M-Instruct-GGUF

## Resumen

Repositorio de cuantizaciones GGUF del modelo SmolLM2-360M-Instruct, preparadas y publicadas por KrynexLabs (KrynexAI) a partir del modelo original de Hugging Face (HuggingFaceTB). No se trata de un modelo nuevo ni de un reentrenamiento: la arquitectura, los datos de entrenamiento y las evaluaciones pertenecen a los autores originales de SmolLM2. El valor anadido de este repositorio es la disponibilidad de 20 variantes cuantizadas (desde IQ3_XS hasta F16) generadas con un fichero de calibracion imatrix, orientadas a ejecucion local con llama.cpp, LM Studio, Ollama y transformers.js.

SmolLM2 es una familia de modelos de lenguaje compactos de 135M, 360M y 1.7B parametros disenada para ejecucion en dispositivo. La variante de 360M (361.821.120 parametros segun los metadatos del Hub) fue entrenada sobre 4 billones de tokens con una mezcla de FineWeb-Edu, DCLM, The Stack y conjuntos filtrados propios, y posteriormente ajustada con SFT y DPO. Su relevancia actual radica en que permite inferencia conversacional en CPU, movil o navegador con un consumo de memoria muy reducido.

El modelo esta publicado bajo licencia Apache 2.0 y soporta unicamente ingles segun los metadatos. El repositorio ocupa 5,7 GB en total, aunque cada fichero GGUF individual es mucho menor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia SmolLM2) |
| Parametros totales | 361.821.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | IQ3_M, IQ3_XS, IQ4_XS, Q2_K, Q2_K_L, Q3_K_L, Q3_K_M, Q3_K_S, Q3_K_XL, Q4_0, Q4_0_4_4, Q4_K_L, Q4_K_M, Q4_K_S, Q5_K_L, Q5_K_S, Q6_K, Q6_K_L, Q8_0, F16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base original esta en safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base SmolLM2-360M-Instruct de HuggingFaceTB, un transformer decoder-only de 361,8 millones de parametros. Segun la model card, el modelo fue preentrenado con 4 billones de tokens procedentes de FineWeb-Edu, DCLM, The Stack y conjuntos de datos filtrados adicionales. La version instruct se obtuvo mediante ajuste supervisado (SFT) con datasets publicos y propios (smol-smoltalk), seguido de optimizacion de preferencias directa (DPO) usando UltraFeedback.

Este repositorio concreto no introduce cambios arquitectonicos: KrynexLabs convirtio el modelo original a GGUF y genero las cuantizaciones con un fichero de calibracion `SmolLM2-360M-Instruct.imatrix`. La model card menciona que la variante instruct soporta reescritura de texto, resumen y, en el caso del modelo de 1.7B, function calling gracias a datasets de Argilla como Synth-APIGen-v0.1. No se detalla si la capacidad de function calling esta presente en la variante de 360M.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat basada en etiquetas `im_start` e `im_end`.
- Razonamiento basico y respuesta a preguntas factuales sencillas, segun la model card ("instruction following, knowledge, reasoning").
- Reescritura de texto y resumen (mencionado explicitamente para la version instruct).
- Soporte de function calling documentado para el modelo de 1.7B; para el de 360M no se confirma.
- Ejecucion en entornos ligeros: llama.cpp, LM Studio, Ollama, TRL CLI y transformers.js (navegador via WebGPU/WASM).
- Capacidades multilingues: no disponibles; solo ingles.
- No se documentan capacidades de vision, audio, modo de razonamiento explicito ni agentes multi-paso.

## Casos de uso

- Asistente conversacional embebido en aplicaciones de escritorio o moviles: el modelo cabe en unos pocos cientos de MB cuantizado y puede ejecutarse en CPU, lo que permite integrar un chatbot basico sin depender de la nube.
- Generacion de texto en el navegador con transformers.js: al estar disponible en GGUF y ser compatible con transformers.js, puede cargarse en una web para tareas de autocompletado o respuesta a preguntas simples sin enviar datos a un servidor.
- Clasificacion y etiquetado ligero de texto en pipelines de datos: su bajo coste de inferencia permite procesar grandes volumenes de documentos en ingles para tareas de resumen o reescritura.
- Prototipado rapido de aplicaciones LLM: sirve como modelo de desarrollo para validar prompts, plantillas de chat y flujos de integracion antes de migrar a modelos mayores.
- Filtrado y preprocesado en entornos con recursos limitados: puede ejecutarse en Raspberry Pi, portatiles antiguos o contenedores sin GPU para tareas de generacion corta.
- Educacion y experimentacion: permite estudiar el comportamiento de un transformer pequeno, tecnicas de cuantizacion GGUF y el efecto de distintas precisiones (Q2_K frente a Q8_0) sobre la calidad de salida.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 20 variantes del mismo modelo, lo que facilita medir el compromiso entre tamano, velocidad y calidad en un hardware concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card se interrumpe en la seccion "Evaluation" y no incluye tablas de MMLU, HumanEval, GSM8K ni metricas equivalentes para este repositorio. Los datos de evaluacion del modelo original pueden consultarse en el paper de SmolLM2 (arXiv:2502.02737) y en el repositorio github.com/huggingface/smollm.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,2-0,4 GB en cuantizaciones Q2_K/Q3, 0,4-0,5 GB en Q4_K_M, 0,6-0,7 GB en Q8_0 y en torno a 0,7-0,8 GB en F16 (estimacion a partir de los 361,8M de parametros; no confirmada en la model card).
- GPU recomendadas: cualquier GPU consumer con 1 GB o mas de VRAM es suficiente; no requiere A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (GTX 1050, RTX 3050, RTX 4090, integradas con memoria compartida) y tambien en CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`), LM Studio, Ollama, TRL CLI (`trl chat`), transformers.js y, para el modelo base en safetensors, Transformers con PyTorch.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| SmolLM2-360M-Instruct (este repo, GGUF) | 361,8M | no disponible | en | Apache 2.0 | GGUF |
| SmolLM2-135M-Instruct | 135M | no disponible | en | Apache 2.0 | safetensors / GGUF |
| SmolLM2-1.7B-Instruct | 1,7B | no disponible | en | Apache 2.0 | safetensors / GGUF |
| Qwen2.5-0.5B-Instruct | 0,5B | no disponible | multilingue | Apache 2.0 | safetensors / GGUF |

Los datos de contexto y rendimiento de los modelos comparados no se detallan en la informacion proporcionada. La comparativa se limita a parametros, licencia y disponibilidad de formatos.

## Limitaciones y advertencias

- Modelo de 360M parametros: la calidad de razonamiento, conocimiento factual y coherencia en conversaciones largas es limitada en comparacion con modelos de mayor tamano; es esperable un riesgo elevado de alucinacion en preguntas factuales.
- Solo soporta ingles; no hay garantia de comportamiento correcto en castellano u otros idiomas.
- La cuantizacion a precisiones muy bajas (Q2_K, IQ3_XS) degrada la calidad de forma notable; se recomienda Q4_K_M o superior para uso conversacional.
- La model card no documenta sesgos especificos, pero al entrenarse con datos web en ingles es probable que herede sesgos de dichas fuentes.
- La capacidad de function calling solo se menciona para el modelo de 1.7B; no debe asumirse en la variante de 360M.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el repositorio es una redistribucion de terceros (KrynexLabs); conviene verificar la procedencia de los ficheros antes de usarlos en produccion.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no existe validacion comunitaria extensa de las cuantizaciones publicadas.
- La model card esta incompleta (la seccion de evaluacion aparece truncada), lo que impide confirmar metricas de calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KrynexLabs/SmolLM2-360M-Instruct-GGUF
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Paper SmolLM2: https://arxiv.org/abs/2502.02737
- Repositorio GitHub SmolLM: https://github.com/huggingface/smollm
- Dataset smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset UltraFeedback: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Dataset Synth-APIGen-v0.1: https://huggingface.co/datasets/argilla/Synth-APIGen-v0.1
- Alignment handbook (recetas SmolLM2): https://github.com/huggingface/alignment-handbook/tree/main/recipes/smollm2
