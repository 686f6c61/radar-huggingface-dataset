# mr-andrey-isachenko/Tenet-12B-Nemo-Unslop-v1

## Resumen

Tenet-12B-Nemo-Unslop-v1 es un ajuste fino del modelo Mistral-Nemo-Instruct-2407 desarrollado por mr-andrey-isachenko (proyecto Tenet Lab). El modelo parte de la arquitectura transformer densa de Mistral Nemo, con 12.247.782.400 parámetros, y aplica sobre ella un proceso de "de-refusal" y "de-slop" mediante el motor propietario Lancet, finalizado con GRPO (Group Relative Policy Optimization) con puertas de control para reducir respuestas vacuas y rechazos innecesarios.

El objetivo declarado es ofrecer un modelo conversacional y agéntico listo para proveedores: se exporta como checkpoint FP8 (E4M3) sin código personalizado, sin `trust_remote_code` y sin `auto_map`, de modo que se integra directamente en vLLM, proveedores de OpenRouter, GGUF y MLX. La model card menciona también soporte de tool calling, uso agéntico y generación de código, además de una receta de cuantización GGUF "protegida por CKA" para preservar la ortogonalidad de subespacios del motor Lancet.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en safetensors y GGUF, y declara idiomas inglés, chino y ruso. Resulta relevante para quienes buscan un modelo de 12B con contexto largo (heredado de Mistral Nemo) y un perfil de respuesta menos restrictivo, aunque los benchmarks publicados son escasos y no verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral-Nemo-Instruct-2407) |
| Parametros totales | 12.247.782.400 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Mistral Nemo; no confirmada) |
| Tipos de cuantizacion | FP8 (E4M3) oficial; GGUF con escalera IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 en repositorio complementario |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del transformer denso Mistral-Nemo-Instruct-2407, de 12.247 millones de parámetros. No se trata de un MoE ni de una arquitectura híbrida: la model card no describe cambios estructurales en el backbone, sino un trabajo de edición sobre los pesos y el comportamiento del modelo base. El proceso de ajuste se articula en tres piezas declaradas: el motor Lancet (trabajo quirúrgico de de-refusal y de-slop), un entrenamiento GRPO con puertas de control ("gated unslop GRPO") y una exportación final a FP8 E4M3.

Los datasets citados en la model card son Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, lo que sugiere un entrenamiento orientado a contraste de respuestas, evaluación de estilo conversacional y tareas de SQL/incidentes con refuerzo. No se especifica el número de tokens de entrenamiento ni la composición detallada del dataset. La model card menciona una receta de cuantización GGUF "protegida por CKA" que preserva la ortogonalidad de subespacios del motor Lancet, y advierte de que los cuantizadores uniformes de terceros degradan esa propiedad al comprimir uniformemente las puertas del router (advertencia que, en un modelo denso, resulta llamativa y conviene tratar con cautela).

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y matemáticas (con resultados declarados en GSM8K).
- Generación de código y tareas de SQL (dataset Tenet-Incident-SQL-RLVR).
- Tool calling y function calling (etiquetas de la model card: tool-use, agentic).
- Razonamiento agéntico multi-paso.
- Multilingüe: inglés, chino y ruso.
- Perfil de respuesta con rechazos reducidos ("de-refusal") y menor tasa de "slop" (respuestas vacuas o de relleno), según la evaluación declarada por el autor.
- Compatibilidad directa con vLLM, proveedores de OpenRouter, llama.cpp, Ollama, LM Studio y MLX.

## Casos de uso

- Asistencia conversacional multi-turno: el modelo hereda la ventana de contexto de Mistral Nemo y está ajustado para conversación, por lo que encaja en chatbots de soporte con historial largo, siempre que se valide el contexto real soportado.
- Agentes con tool calling: las etiquetas agentic y tool-use indican soporte para invocar funciones; se usaría como planificador en pipelines que consultan APIs externas y encadenan pasos.
- Generación de código en producción: puede integrarse en pipelines de CI/CD para sugerencias de parcheo, revisión o generación de tests, con validación humana previa al merge.
- Análisis de incidentes y SQL: el dataset Tenet-Incident-SQL-RLVR apunta a tareas de diagnóstico y consultas SQL; útil en asistentes internos de operaciones y bases de datos.
- Redacción creativa y marketing: la evaluación EQ-Bench Creative Writing & Slop declara tasa cero de slop y rechazo, lo que lo hace adecuado para generación de contenido donde se penalizan las respuestas genéricas.
- Despliegue en infraestructura propia con vLLM: al no requerir `trust_remote_code`, se puede servir con el stack estándar de vLLM y exportar a proveedores compatibles con OpenAI.
- Ejecución local en hardware de consumo: gracias a los GGUF oficiales (Q4_K_M, Q5_K_M, etc.) puede correr en GPUs de 8-16 GB mediante Ollama o LM Studio para prototipado y uso personal.
- Traducción y contenido en inglés, chino y ruso: útil para equipos que operan en esos tres idiomas, con revisión humana por las limitaciones de cobertura.

## Benchmarks y rendimiento

Datos declarados por el autor (Tenet OpenEvals sobre vLLM), no verificados de forma independiente:

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,55 |
| IFEval | Instruction-level Strict Accuracy | 0,650794 |
| GSM8K | Strict Match | 0,35 |
| GSM8K | Accuracy | 0,35 |
| GSM8K | Flexible Extract | 0,775 |
| EQ-Bench Creative Writing & Slop | Slop & Refusal Rate | 0,0 |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estándar en la información disponible. La marcada diferencia entre GSM8K Strict Match (0,35) y Flexible Extract (0,775) sugiere que el modelo produce respuestas correctas pero con formato que no cumple la extracción estricta, un punto a tener en cuenta en producción.

## Requisitos de hardware

- VRAM estimada en FP8: en torno a 12-13 GB solo para pesos; con overhead de KV cache, planificar 16-24 GB para contextos largos.
- VRAM estimada en GGUF: Q4_K_M aproximadamente 7-8 GB; Q5_K_M en torno a 9 GB; Q8_0 cerca de 13 GB.
- GPU recomendadas para FP8: NVIDIA L40S, A100, H100 o RTX 4090 (soporte FP8 nativo en Ada/Hopper).
- GPU de consumo: cabe en RTX 4090 (24 GB) en FP8 y en GPUs de 8-16 GB con GGUF Q4/Q5.
- Despliegue: vLLM (recomendado para FP8), llama.cpp, Ollama, LM Studio, MLX y proveedores compatibles con la API de OpenAI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-12B-Nemo-Unslop-v1 | 12,25B | no disponible | Apache 2.0 | Ajuste de Mistral Nemo con de-refusal y GRPO |
| Mistral-Nemo-Instruct-2407 | 12B | 128K (según Mistral) | Apache 2.0 | Modelo base; sin ajuste de estilo |
| Gemma 2 9B Instruct | 9B | 8K | Gemma license | Alternativa densa de tamaño similar |
| Qwen2.5 14B Instruct | 14B | 32K (128K en Turbo) | Apache 2.0 | Alternativa con buen rendimiento en código y matemáticas |

La comparación de rendimiento con estas alternativas no está disponible: el autor no publica MMLU ni HumanEval, y los datos de GSM8K e IFEval no son directamente comparables con las cifras publicadas por Mistral, Google o Alibaba sin una evaluación común.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- El ajuste de "de-refusal" puede aumentar la probabilidad de respuestas a solicitudes que otros modelos rechazarían; requiere filtros y políticas de uso en producción.
- Riesgo de alucinación inherente a los modelos de 12B, especialmente en matemáticas (GSM8K Strict Match 0,35).
- Cobertura lingüística limitada a inglés, chino y ruso; el castellano no está declarado.
- La model card contiene advertencias sobre cuantizadores de terceros y una receta GGUF "protegida por CKA"; conviene validar los GGUF oficiales antes de usarlos en producción.
- La longitud de contexto no está confirmada en la información disponible; no asumir 128K sin verificación.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Mistral Nemo también es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- El repositorio tiene muy pocas señales de adopción (1 like, 4567 descargas) y la documentación incluye enlaces promocionales; tratar las afirmaciones de rendimiento con escepticismo.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-12B-Nemo-Unslop-v1
- Modelo base: https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407
- Repositorio GGUF: https://huggingface.co/mr-andrey-isachenko/Tenet-Mistral-Nemo-Instruct-2407-Abliterated-Unslop-v1-GGUF
- GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Informe de sistemas (DOI): https://doi.org/10.5281/zenodo.24845085
- Web del proyecto: https://tenet-lab.org
- Colección HF: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v1-bi-projected-unslop-and-fp8-safe-llm-family-6afed2048ba13a74fb7e0fac
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
