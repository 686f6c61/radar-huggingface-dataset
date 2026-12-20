# 1bit-MONSTER/Qwen2.5-VL-3B-Instruct-GGUF

## Resumen

Qwen2.5-VL-3B-Instruct-GGUF es una conversión a formato GGUF del modelo multimodal Qwen2.5-VL-3B-Instruct, desarrollado originalmente por Alibaba Cloud (Qwen Team). El modelo base combina un transformer de lenguaje de 3.085 millones de parámetros con una torre de visión, lo que le permite procesar imágenes y texto de forma conjunta. Esta conversión concreta la publica el usuario 1bit-MONSTER en Hugging Face el 17 de diciembre de 2026.

El problema que resuelve esta versión es la portabilidad: al estar en GGUF, el modelo puede ejecutarse con llama.cpp y servidores compatibles en hardware de consumo, sin necesidad de infraestructura GPU de datacenter. La conversión incluye el modelo de lenguaje en BF16 y Q8_0, más la torre de visión en F16 como archivo `mmproj`.

Es relevante porque ofrece una alternativa ejecutable localmente para tareas de visión-lenguaje (VQA, OCR, descripción de imágenes) con un modelo de 3B parámetros, aunque con una licencia restrictiva (Qwen Research License) que limita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (lenguaje + torre de visión) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, BF16 (lenguaje); F16 (torre de visión) |
| Idiomas soportados | No disponible |
| Licencia | Qwen Research License (uso no comercial) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-VL-3B-Instruct es un transformer multimodal que integra un modelo de lenguaje de 3.085 millones de parámetros con una torre de visión. La conversión a GGUF se realizó con `convert_hf_to_gguf.py` desde un fork de llama.cpp (commit `345dbad3c`), generando el modelo de lenguaje en BF16 y la torre de visión en F16 (`mmproj`). Posteriormente, el BF16 se cuantizó a Q8_0 con `llama-quantize`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original. La model card de esta conversión no incluye detalles de entrenamiento del modelo base.

## Capacidades

- Generación de texto y razonamiento multimodal (imagen + texto).
- Procesamiento de imágenes: descripción, respuesta a preguntas visuales (VQA), OCR.
- Conversación multi-turno (etiqueta `conversational`).
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- Capacidades de código y matemáticas: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Modo de pensamiento (thinking): no disponible.

## Casos de uso

- Descripción automática de imágenes en aplicaciones de accesibilidad: el modelo puede generar descripciones textuales de imágenes para usuarios con discapacidad visual, ejecutándose localmente en hardware de consumo gracias a su tamaño de 3B parámetros y formato GGUF.
- OCR y extracción de texto de documentos: el modelo puede procesar imágenes de documentos y extraer texto estructurado, útil en pipelines de digitalización que requieren privacidad y ejecución local.
- Respuesta a preguntas visuales (VQA) en entornos educativos: investigadores pueden desplegar el modelo en laboratorios con GPU de consumo para experimentos de interacción imagen-texto sin depender de APIs externas.
- Prototipado de asistentes multimodales: desarrolladores pueden integrar el modelo en aplicaciones de chat que acepten imágenes, usando llama.cpp o servidores compatibles con GGUF.
- Evaluación de modelos de visión-lenguaje: el archivo BF16 de referencia y las mediciones de KLD permiten a investigadores comparar cuantizaciones y validar calidad en tareas de texto.
- Clasificación y anotación de imágenes en investigación: el modelo puede asistir en tareas de etiquetado semiautomático de datasets visuales, siempre dentro del marco de uso no comercial de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card incluye mediciones de calidad de cuantización en texto (perplejidad y KLD frente a BF16):

| Archivo | Tamano | KLD medio vs BF16 | Same top-1 token |
|---|---|---|---|
| BF16 (referencia) | 6.18 GB | 0.0000 | 100.00 % |
| Q8_0 | 3.29 GB | 0.0053 | 97.21 ± 0.26 % |
| Q6_K (no publicado) | 2.54 GB | 0.0454 | 92.11 ± 0.42 % |
| Q5_K_M (no publicado) | 2.22 GB | 0.0515 | 91.47 ± 0.44 % |
| Q4_K_M (no publicado) | 1.93 GB | 0.0817 | 86.79 ± 0.53 % |

Mediciones de velocidad con llama-server (ROCm, gfx1151, Radeon 8060S, todas las capas en GPU, Q8_0 + mmproj F16):

| Metrica | Q8_0 |
|---|---|
| Decode | 56.5 tok/s |
| Prefill (1120 tokens) | 2714 tok/s |
| Prefill (2169 tokens) | 2652 tok/s |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3.3 GB para Q8_0 + 1.34 GB para mmproj F16 (total ~4.6 GB); 6.18 GB + 1.34 GB (~7.5 GB) para BF16.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para Q8_0; el modelo cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4090 (24 GB).
- Cabe en consumer GPU: sí, en GPUs con 6 GB o más para Q8_0; BF16 requiere al menos 8 GB.
- Opciones de despliegue: llama.cpp (llama-server), Ollama, y cualquier runtime compatible con GGUF y archivos mmproj.
- Latencia y throughput estimados: 56.5 tok/s de decode y ~2700 tok/s de prefill en Radeon 8060S (Strix Halo) con Q8_0; no hay datos para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-VL-3B-Instruct-GGUF (esta ficha) | 3.085 M | No disponible | Qwen Research (no comercial) | GGUF | Hugging Face |
| Qwen2.5-VL-3B-Instruct (original) | 3.085 M | No disponible | Qwen Research (no comercial) | safetensors | Hugging Face |
| Otros modelos de visión-lenguaje de ~3B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables adicionales en la documentación proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: Qwen Research License permite únicamente uso no comercial (investigación y evaluación). El uso comercial requiere licencia de Alibaba Cloud.
- Archivos modificados: esta conversión no es una publicación oficial de Alibaba Cloud; fue realizada por 1bit-MONSTER.
- La torre de visión no está cubierta por las mediciones de calidad de cuantización (solo se midió texto).
- Riesgo de alucinación: no se dispone de datos específicos, pero es inherente a modelos de lenguaje de 3B parámetros.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de contexto e idioma: no disponibles.
- Longitud de contexto: no disponible; puede afectar a tareas que requieran ventanas largas.
- Para producción comercial, es necesario obtener una licencia adecuada del modelo base.

## Enlaces

- Hugging Face (esta conversión): https://huggingface.co/1bit-MONSTER/Qwen2.5-VL-3B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Repositorio llama.cpp (fork referenciado en la model card): no disponible como URL directa
- Licencia Qwen Research: incluida como archivo `LICENSE` en el repositorio
