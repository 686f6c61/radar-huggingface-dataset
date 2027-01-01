# ggufvault/clef-flash-i1-GGUF

## Resumen

clef-flash-i1-GGUF es la edición cuantizada con iMatrix (perfil `IQ4_XS` con protección `Q8_0` en embeddings y capa de salida) del modelo Cloudflare/clef-flash, distribuida por el usuario ggufvault en formato GGUF para su ejecución local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El modelo base pertenece a la familia Qwen3.5 (linaje Qwen/Qwen3.5-9B) y se presenta como un "decision model" orientado a salidas estructuradas y tipadas a partir de entradas texto-imagen, con etiquetas de clasificación y post-entrenamiento específico para flujos de decisión en producción.

Con 9.075.566.084 parámetros según los metadatos del Hub (9,41 B según la model card) y arquitectura `Qwen3_5ForConditionalGeneration`, el modelo combina capacidades multimodales (imagen y vídeo en el chat template) con tool calling y razonamiento en varios pasos. El repositorio ocupa 6,1 GB y acumula 688 descargas desde su publicación el 29 de diciembre de 2026.

Su relevancia radica en que permite desplegar localmente un modelo de decisión de casi 9 B parámetros con licencia Apache 2.0, sin depender de API externas, manteniendo un perfil de cuantización calibrado con un corpus mixto de chat, tool calling, código y cadena de pensamiento (bartowski_v6).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, linaje Qwen3.5) |
| Parametros totales | 9.075.566.084 (metadatos Hub) / 9,41 B (model card) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_XS (edición i1-GGUF con iMatrix); Q8_0, Q6_K, Q5_K_M y Q4_K_M disponibles en el repo hermano ggufvault/clef-flash-GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base Cloudflare/clef-flash) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `Qwen3_5ForConditionalGeneration`, una arquitectura transformer multimodal de la familia Qwen3.5 que acepta contenido de texto, imagen y vídeo en los mensajes (según el chat template Jinja2 embebido, con marcadores `<|vision_start|>`, `<|image_pad|>` y `<|video_pad|>`). El modelo base Cloudflare/clef-flash deriva de Qwen/Qwen3.5-9B y ha recibido un post-entrenamiento específico orientado a la toma de decisiones estructuradas ("decision-model", "image-text-to-typed-output"), según las etiquetas del repositorio.

Esta edición i1-GGUF no ha sido reentrenada: se trata de una cuantización de Cloudflare/clef-flash realizada con llama.cpp mediante cuantización no lineal compacta del tipo IQ*, con protección Q8_0 en los tensores de embedding y de salida. La calibración utilizó el corpus bartowski_v6 (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, lo que aporta una mezcla estratificada de chat multi-turno, function/tool calling, razonamiento matemático y código. El chat template ChatML con soporte de etiquetas think se conserva tal cual del modelo base (7.756 caracteres, compatible con `--jinja`).

## Capacidades

- Generación de texto conversacional multi-turno con formato ChatML y modo de razonamiento con etiquetas think.
- Salidas estructuradas y tipadas: el modelo está etiquetado como "structured-output" y "classification", orientado a producir decisiones o acciones tipadas más que texto libre.
- Tool calling / function calling con bloques `<tool_call>` y herramientas inyectadas en el prompt de sistema.
- Capacidades multimodales: procesamiento de imágenes y vídeo en los mensajes del usuario (entradas texto-imagen a salida tipada).
- Razonamiento en varios pasos (multi-step reasoning) y soporte para agentes, según las etiquetas del repositorio.
- Generación de código y matemáticas, reforzadas por la composición del corpus de calibración (gsm8k y python_code_instructions).
- Idiomas: no disponible.

## Casos de uso

- Tramitación de facturas: extracción de campos y selección de acciones contables a partir de la imagen o texto de la factura, aprovechando su capacidad multimodal y su orientación a salidas tipadas. La model card reporta 57,1 de "exact actions" y 73,3 de "primary action" en el benchmark de procesamiento de facturas del modelo base.
- Atención al cliente automatizada: gestión de conversaciones multi-turno y enrutado de la acción correcta (77,0 de "exact actions" en la categoría de customer service del modelo base).
- Triaje de incidentes de seguridad: clasificación de alertas y decisión de la acción primaria a partir de descripciones estructuradas (61,7 de "exact actions" en el benchmark de seguridad).
- Observabilidad de trazas de agentes: análisis de ejecuciones de agentes para determinar la acción primaria correcta (69,8 de "primary action" en el modelo base, frente a 71,6 de Jev).
- Clasificación de documentos e imágenes con salida JSON tipada en pipelines internos, usando el modo de structured output y tool calling con llama.cpp u Ollama.
- Asistente de código local con tool calling: integración en editores o scripts mediante el formato ChatML con herramientas, sin depender de API externas gracias a la licencia Apache 2.0.
- Despliegue en estaciones de trabajo sin GPU de gama alta: el formato IQ4_XS permite ejecutar un modelo de ~9 B en equipos con 6-8 GB de VRAM o incluso en CPU.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen de la model card y corresponden al modelo base sin cuantizar (Cloudflare/clef-flash), copiados como referencia previa a la cuantización. No se han publicado resultados de benchmarks en la cuantización IQ4_XS i1-GGUF.

| Flujo de trabajo | Métrica | Clef | Clef-flash | Jev |
|---|---|---:|---:|---:|
| Procesamiento de facturas | Acciones exactas | 64,7 | 57,1 | 61,8 |
| Procesamiento de facturas | Acción primaria | 86,2 | 73,3 | 83,1 |
| Atención al cliente | Acciones exactas | 76,3 | 77,0 | 76,0 |
| Incidentes de seguridad | Acciones exactas | 62,9 | 61,7 | 61,7 |
| Observabilidad de trazas de agentes | Acción primaria | 68,5 | 69,8 | 71,6 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-7 GB efectivos con el archivo IQ4_XS (~5,5-6 GB de pesos) más la caché KV; el repositorio completo ocupa 6,1 GB.
- GPU recomendadas: NVIDIA A100, H100 o L40S para servidores; RTX 4090 y RTX 3090 para estaciones de trabajo.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (RTX 3060 Ti, RTX 3070, RTX 4060 Ti 16 GB, RTX 4080) y también en modo mixto CPU+GPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, según la model card; el chat template embebido es compatible con `--jinja`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en decisión (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clef-flash-i1-GGUF (IQ4_XS) | 9,08 B (metadatos) | No disponible | Referencia base: 57,1 exact actions en facturas; 77,0 en customer service | Apache 2.0 | GGUF local vía llama.cpp/Ollama |
| Cloudflare/clef-flash (base, sin cuantizar) | 9,41 B | No disponible | 57,1 / 77,0 / 61,7 / 69,8 según el benchmark propio | Apache 2.0 | Safetensors en Hub |
| Jev | No disponible | No disponible | 61,8 / 76,0 / 61,7 / 71,6 según el benchmark de la model card | No disponible | No disponible |
| clef-flash-GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | 9,41 B aprox. | No disponible | No disponible | Apache 2.0 | GGUF estándar en ggufvault |

## Limitaciones y advertencias

- Sesgos: no disponibles; no hay documentación sobre sesgos en la información proporcionada.
- Riesgo de alucinación: el modelo está orientado a decisiones y salidas estructuradas, pero no se documentan controles frente a alucinaciones; en tareas críticas conviene validar las salidas tipadas.
- Limitaciones de contexto e idioma: la longitud de contexto y la lista de idiomas no están disponibles en la información proporcionada.
- Cuantización: los resultados de los benchmarks corresponden al modelo base sin cuantizar; la cuantización IQ4_XS puede degradar la precisión respecto a los pesos originales, especialmente en tareas sensibles a errores de exactitud.
- Licencia: Apache 2.0 permite uso comercial, pero el prompt de sistema con imágenes o vídeo debe respetar el chat template del modelo base; las imágenes no se admiten en mensajes de sistema según el template Jinja2.
- Multiopcionalidad de archivos: esta edición solo contiene IQ4_XS; para mayor fidelidad numérica hay que acudir al repo ggufvault/clef-flash-GGUF con cuantizaciones estándar K-Quants.
- Producción: no hay datos de latencia, throughput ni pruebas de robustez publicadas; se recomienda evaluar localmente antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/clef-flash-i1-GGUF
- Modelo base Cloudflare/clef-flash: https://huggingface.co/Cloudflare/clef-flash
- Linaje Qwen/Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Repo hermano con K-Quants: https://huggingface.co/ggufvault/clef-flash-GGUF
- Perfil del cuantizador ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
