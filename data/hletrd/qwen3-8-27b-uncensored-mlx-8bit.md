# hletrd/Qwen3.8-27B-Uncensored-MLX-8bit

## Resumen

Qwen3.8-27B-Uncensored-MLX-8bit es una cuantizacion en 8 bits para el framework MLX de Apple del modelo Qwen3.8-27B, un modelo denso nativo de vision-lenguaje de la familia Qwen. La cuantizacion y la eliminacion de rechazos han sido realizadas por el usuario hletrd, mientras que el modelo base procede de Qwen (Alibaba). El resultado pesa 29,50 GB repartidos en 7 archivos y esta pensado para su uso con la libreria `mlx-vlm` en equipos Apple Silicon.

El modelo base Qwen3.8-27B es un transformer causal denso de 27.000 millones de parametros con 64 capas y una longitud de contexto nativa de 262.144 tokens extensible hasta 1.000.000. Incorpora un codificador de vision para comprension nativa de imagenes y videos, control flexible del modo de razonamiento (etiquetas think, con parametros `reasoning_effort` y `preserve_thinking`) y entrenamiento con Multi-Token Prediction (MTP).

La relevancia de esta variante concreta radica en dos factores: la cuantizacion 8-bit de MLX permite ejecutar un modelo de 27B en Macs con al menos 48 GB de memoria unificada manteniendo una divergencia KL media de 0,0012 frente al modelo BF16 sin censura, y la eliminacion de rechazos (mediante una proyeccion sin entrenamiento) permite casos de uso donde el modelo base rechaza peticiones legitimas. La licencia Apache-2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de vision; capas Gated DeltaNet (atencion lineal) y Gated Attention intercaladas |
| Parametros totales | 27B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.000.000 |
| Tipos de cuantizacion | 8-bit MLX (existe tambien variante 4-bit de 17,74 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (MLX), 7 archivos, 29,50 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura hibrida con 64 capas organizadas en 16 bloques de la forma `3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)`. Las capas Gated DeltaNet usan atencion lineal con 48 cabezas para V y 16 para QK (dimension 128), mientras que las capas Gated Attention usan 24 cabezas para Q y 4 para KV (dimension 256, RoPE de 64 dimensiones). La dimension oculta es 5120, la del FFN intermedio es 17.408 y el vocabulario esta paddeado a 248.320 tokens. Se entrena con Multi-Token Prediction (MTP) en varios pasos. El modelo es nativo de vision-lenguaje, con codificador de vision para imagenes y videos.

El proceso de entrenamiento del modelo base incluye pre-entrenamiento y post-entrenamiento, con mejoras declaradas en codigo, trabajo profesional, investigacion y tareas agenticas de largo horizonte. No se especifica el numero de tokens de entrenamiento ni la composicion del dataset en la informacion disponible. Sobre esta base, hletrd aplica una cuantizacion 8-bit MLX y una eliminacion de rechazos mediante una proyeccion sin entrenamiento (training-free projection) sobre el modelo de lenguaje; el codificador de vision no se modifica y permanece en BF16. La version actual (2026-12-22) se reconstruyo con una pasada de eliminacion de rechazos mas cercana al modelo original e incluye el codificador de vision.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento configurable: activado por defecto, desactivable por peticion, con profundidad ajustable mediante `reasoning_effort` y retencion de contexto de razonamiento historico con `preserve_thinking`.
- Comprension nativa de imagenes y videos, incluyendo diagramas STEM, documentos y videos de hasta una hora.
- Generacion de codigo y tareas de trabajo profesional e investigacion.
- Ejecucion agentica de largo horizonte: planificacion autonoma y manejo de retroalimentacion del entorno para completar tareas de extremo a extremo.
- Compatibilidad con harnesses y herramientas de desarrollo populares (no se detallan cuales).
- Soporte de tool calling / function calling: no se menciona explicitamente en la informacion disponible.
- Capacidades multilingues: no se detallan los idiomas soportados.
- Eliminacion de rechazos: el modelo de lenguaje no aplica negativas ante peticiones que el modelo base rechazaria.

## Casos de uso

- Analisis de documentos tecnicos con imagenes: el modelo puede procesar diagramas STEM, planos o capturas de documentos junto con texto gracias a su codificador de vision nativo, extrayendo informacion estructurada en un unico paso.
- Revision de videos largos: con soporte para videos de hasta una hora, es adecuado para resumenes y extraccion de eventos en grabaciones de reuniones, clases o vigilancia.
- Agentes autonomos de largo horizonte: su planificacion autonoma y manejo de retroalimentacion del entorno lo hacen apto para tareas multi-paso como investigacion web iterativa o automatizacion de flujos de trabajo.
- Asistencia de programacion en local: la ventana de 262.144 tokens permite cargar repositorios completos o fragmentos extensos de codigo en un Mac con 48 GB o mas de memoria unificada, sin depender de la nube.
- Investigacion con contenido sensible o sin filtros: la eliminacion de rechazos permite trabajar con temas que el modelo base declinaria (analisis de seguridad, literatura, contenidos para adultos), manteniendo una divergencia KL de 0,0012 respecto al modelo sin censura en BF16.
- Generacion de codigo con razonamiento controlado: el parametro `reasoning_effort` permite ajustar la profundidad de razonamiento por peticion, reduciendo latencia en tareas simples y aumentandola en tareas complejas.
- Procesamiento de contexto masivo: la extension hasta 1.000.000 tokens permite analizar libros completos o registros extensos en una sola pasada.

## Benchmarks y rendimiento

Resultados de fidelidad de la cuantizacion frente al modelo BF16 sin censura, medidos en PyTorch sobre NVIDIA H200 con ventanas de 512 tokens (80 de WikiText-2, 39 de chat y 40 held-out). "Answers" cuenta respuestas correctas a siete prompts cortos.

| Build | Tamano | Wiki KL | Chat KL | Held-out KL | Mean KL | Mean top-1 | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 29,50 GB | 0,0010 | 0,0017 | 0,0010 | 0,0012 | 98,73% | 7/7 |
| MLX 4-bit | 17,74 GB | 0,0202 | 0,0218 | 0,0350 | 0,0256 | 93,35% | 7/7 |

No se han publicado en la informacion disponible resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) del modelo base Qwen3.8-27B; la model card original incluye una seccion de benchmarks de texto que no esta completa en los datos proporcionados.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos ocupan 29,50 GB, por lo que se recomienda un Mac Apple Silicon con al menos 48 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 en configuraciones Pro, Max o Ultra con 48 GB o mas). No es ejecutable en GPUs NVIDIA con MLX; para esas plataformas habria que usar el modelo base en formato Transformers.
- Cabe en GPU de consumo: si, en Macs Apple Silicon de gama alta con 48 GB o mas de memoria unificada.
- Opciones de despliegue: `mlx-vlm>=0.8.6` (comando `python -m mlx_vlm.generate`). El modelo base Qwen3.8-27B es compatible con Hugging Face Transformers, vLLM, SGLang y TokenSpeed, pero esta cuantizacion concreta esta en formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-MLX-8bit | 27B | 262.144 (ext. 1M) | 8-bit MLX (29,50 GB) | Apache-2.0 | MLX (Apple Silicon) |
| Qwen3.8-27B-Uncensored-MLX-4bit | 27B | 262.144 (ext. 1M) | 4-bit MLX (17,74 GB) | Apache-2.0 | MLX (Apple Silicon) |
| Qwen/Qwen3.8-27B (base) | 27B | 262.144 (ext. 1M) | BF16 | Apache-2.0 | Transformers, vLLM, SGLang, TokenSpeed |

La variante 4-bit reduce el tamano un 40% (17,74 GB frente a 29,50 GB) a costa de un aumento de la divergencia KL media de 0,0012 a 0,0256 y una caida de la concordancia top-1 del 98,73% al 93,35%. El modelo base ofrece la maxima fidelidad pero no incluye la eliminacion de rechazos y no esta cuantizado para MLX.

## Limitaciones y advertencias

- La eliminacion de rechazos es una modificacion no oficial del modelo base; puede degradar la calidad en tareas que dependen de los filtros de seguridad originales y no esta respaldada por Qwen.
- La divergencia KL media de 0,0012 respecto al modelo BF16 sin censura indica una perdida muy baja, pero no nula; en tareas sensibles a la precision puede haber diferencias.
- El codificador de vision permanece en BF16 y no ha sido modificado; la eliminacion de rechazos solo afecta al modelo de lenguaje.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion en la informacion disponible.
- Idiomas soportados: no disponibles; no se puede asumir cobertura multilingue sin verificar.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base es de Qwen y la modificacion no oficial puede tener implicaciones de responsabilidad.
- Solo es ejecutable en Apple Silicon con MLX; no hay pesos GGUF ni safetensors estandar para vLLM o llama.cpp en este repositorio.
- Requiere al menos 48 GB de memoria unificada; no cabe en Macs de gama base.
- El repositorio tiene 558 descargas y 0 likes, lo que indica una validacion comunitaria limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante 4-bit: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-4bit
- BENCHMARKS.md: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-8bit/blob/main/accuracy-by-size.csv
- MANIFEST: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-8bit/blob/main/MANIFEST
- LICENSE: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-8bit/blob/main/LICENSE
- NOTICE: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-8bit/blob/main/NOTICE
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com/models/qwen3.8-27b
