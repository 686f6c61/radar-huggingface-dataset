# MindDex/Qwen3-0.6B

## Resumen

MindDex/Qwen3-0.6B es una réplica en Hugging Face de los artefactos LiteRT-LM de Qwen3-0.6B, el modelo de lenguaje compacto de la familia Qwen3 desarrollado por Alibaba (Qwen). El modelo base tiene 0,6 mil millones de parámetros y está orientado a generación de texto en inglés, con licencia Apache 2.0. Su relevancia radica en que permite ejecutar un LLM moderno directamente en dispositivos Android y escritorio mediante el runtime LiteRT-LM de Google, sin necesidad de GPU dedicada ni de infraestructura en la nube.

Los artefactos publicados están cuantizados (INT4 dinámico con bloques de 32 pesos y activaciones FP32, INT8 dinámico y una variante a16w8 para NPU MediaTek) y mantienen una ventana de contexto de 4.096 tokens. El archivo recomendado ocupa 328 MiB, lo que lo hace viable en teléfonos de gama media y alta. La ficha describe tanto el modelo base como las particularidades de esta distribución LiteRT-LM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 0,6 mil millones (600M) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (contexto por defecto en metadatos; exportado con caché de 32.768) |
| Tipos de cuantizacion | INT4 dinámico (bloque-32, activaciones FP32), INT8 dinámico, a16w8 (NPU MediaTek) |
| Idiomas soportados | Inglés (según tags y model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM, pesos externos TFLiteWeights en el archivo recomendado) |

## Arquitectura y entrenamiento

El modelo base Qwen3-0.6B es un transformer decoder-only denso de 600 millones de parámetros, perteneciente a la generación Qwen3 de Alibaba. La model card de esta réplica no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esa información corresponde al modelo original Qwen/Qwen3-0.6B y no está disponible en la información proporcionada.

La innovación destacable de esta distribución es el proceso de conversión a LiteRT-LM mediante LiteRT Torch (`export_hf`) y el cuantizador AI Edge Quantizer. El export recomendado (2026-10-31) aplica composites de GPU para RMSNorm, QK-norm y RoPE, atención, SwiGLU y actualización de la caché KV, además de fusionar las proyecciones QKV y Gate/Up. Los pesos se almacenan como pesos externos en una sección TFLiteWeights al final del archivo. El runtime LiteRT-LM gestiona el modo de razonamiento (etiquetas think activas salvo que `enable_thinking` sea falso) y el parseo de tool calls.

## Capacidades

- Generación de texto en inglés con razonamiento paso a paso (modo thinking mediante etiquetas think, desactivable con `enable_thinking`).
- Soporte de tool calling y function calling parseado por el runtime LiteRT-LM.
- Razonamiento multi-paso y uso en flujos de agentes ligeros en dispositivo.
- Ejecución en dispositivo (Android y escritorio) mediante LiteRT-LM, con backend GPU OpenCL o CPU.
- Capacidad de prefill y decodificación en streaming con caché KV configurable.
- No se documentan capacidades de visión, audio ni multilingüismo más allá del inglés.

## Casos de uso

- Asistente de texto en aplicaciones Android sin conexión: el modelo puede ejecutarse íntegramente en el dispositivo con LiteRT-LM, ofreciendo generación de texto y razonamiento básico sin enviar datos a la nube, lo que resulta adecuado para privacidad y latencia baja.
- Autocompletado y resumen de notas en móvil: con 4.096 tokens de contexto y 328 MiB de peso, cabe en teléfonos de gama media y permite resumir correos, notas o mensajes largos localmente.
- Chatbot de atención al cliente embebido en apps: el soporte de tool calling y el parseo de llamadas por el runtime permiten integrar consultas a APIs locales o bases de datos del dispositivo.
- Clasificación y extracción de información estructurada: el modelo puede procesar formularios o textos cortos y devolver JSON mediante instrucciones, útil en pipelines de procesamiento de documentos en el borde.
- Generación de código asistida en editores móviles o ligeros: aunque su tamaño limita la calidad frente a modelos mayores, puede sugerir fragmentos cortos y explicar código en entornos con recursos restringidos.
- Prototipado de agentes locales: con tool calling y modo thinking, sirve para validar flujos de agentes multi-paso en dispositivos antes de migrar a modelos mayores en servidor.
- Educación y tutoría offline: permite responder preguntas y explicar conceptos en inglés sin conexión, aprovechando el modo de razonamiento para respuestas estructuradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye mediciones de rendimiento en dispositivo con LiteRT-LM:

| Dispositivo | Backend | Prefill (tok/s) | Decode (tok/s) | TTFT (s) | Peak footprint |
|---|---|---:|---:|---:|---:|
| Samsung SM-S937U1 (INT8) | GPU OpenCL | 646,33 | 25,31 | 0,440 | 2.940 MB |
| TECNO LJ9 (INT8) | GPU OpenCL | 254,24 | 12,10 | 1,090 | 4.283 MB |
| vivo V2502A (INT8) | GPU OpenCL | 580 | 21 | no disponible | no disponible |
| Galaxy S26 (INT4 recomendado) | GPU OpenCL | 3.442 | 81,4 | no disponible | no disponible |
| Galaxy S26 (archivo anterior) | GPU OpenCL | 2.384 | 71,4 | no disponible | no disponible |

Mediciones de memoria (RSS pico, VmHWM) con prompt de 1.355 tokens, 256 tokens de decodificación y caché KV de 2.048 tokens: 1.924–1.929 MiB con el archivo INT4 nuevo en Pixel 8a y 1.495–1.580 MiB con el anterior; en Galaxy S26, 2.034–2.123 MiB con el nuevo y 1.658–1.765 MiB con el anterior.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el artefacto INT4 recomendado ocupa 328 MiB en disco; el INT8 ocupa 586 MB; la variante NPU MediaTek ocupa 992 MB. El consumo en ejecución medido (RSS pico) ronda 1,9–2,1 GiB con caché KV de 2.048 tokens en el archivo INT4 nuevo.
- GPU recomendadas: no requiere GPU dedicada; funciona en GPU integrada OpenCL de móviles (Samsung Galaxy S26, Pixel 8a, TECNO LJ9, vivo V2502A) y en CPU. No se documentan requisitos para A100, H100 ni RTX 4090 porque el objetivo es despliegue en dispositivo.
- Cabe en GPU de consumo: sí, en el sentido de que cabe en cualquier GPU moderna por tamaño, aunque el formato `.litertlm` está pensado para LiteRT-LM y no para backends de servidor.
- Opciones de despliegue: LiteRT-LM (runtime oficial, versiones 0.18.0+ para CPU y 0.19.0+ para la ruta GPU del export INT4 nuevo). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI para estos artefactos `.litertlm`.
- Latencia y throughput: en Galaxy S26 con GPU OpenCL y el export INT4 nuevo, 3.442 tok/s de prefill y 81,4 tok/s de decodificación; TTFT de 0,440 s en Samsung SM-S937U1 con INT8. En CPU el rendimiento es menor (212 tok/s de prefill en Samsung SM-S937U1 con INT8).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/despliegue | Notas |
|---|---:|---:|---|---|---|
| MindDex/Qwen3-0.6B (esta ficha) | 0,6B | 4.096 | Apache 2.0 | `.litertlm` (LiteRT-LM) | Cuantizado INT4/INT8, orientado a Android y escritorio |
| Qwen/Qwen3-0.6B (original) | 0,6B | 32.768 (según Qwen3) | Apache 2.0 | safetensors | Modelo base sin cuantizar; requiere runtime estándar |
| litert-community/Qwen3-0.6B | 0,6B | 4.096 | Apache 2.0 | `.litertlm` | Repositorio original de los artefactos LiteRT-LM replicados aquí |
| Modelos comparables de ~0,5–1B (p. ej. Llama 3.2 1B, Gemma 3 1B) | 1B aprox. | variable | licencias propias | safetensors, GGUF | No disponibles en la información proporcionada para comparación detallada |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al ser un modelo base de 0,6B, es esperable una capacidad limitada de razonamiento complejo y conocimiento factual.
- Riesgo de alucinación: alto en proporción a su tamaño; no debe usarse como fuente de verdad sin verificación.
- Limitaciones de contexto e idioma: contexto efectivo de 4.096 tokens por defecto y soporte únicamente en inglés según los tags; no se garantiza calidad multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; el archivo de licencia enlazado es el de Qwen/Qwen3-0.6B.
- Caveats de producción: el export INT4 nuevo requiere LiteRT-LM 0.19.0+ para la ruta GPU y 0.18.0+ para CPU; las versiones 0.18.0 y 0.18.1 de Android fallan con archivos de pesos externos; en LiteRT-LM 0.18.1 la ruta GPU del export nuevo falla en Galaxy S26, Pixel 8a y Mac por kernels composite que no compilan. El archivo anterior está disponible en la revisión `e6bb3e4a`. El artefacto legacy TorchAO fue retirado por un problema de plantilla de chat en LiteRT-LM 0.18.0+.
- El repositorio MindDex/Qwen3-0.6B tiene 0 descargas y 0 likes en el momento de la consulta; conviene verificar su procedencia frente al repositorio original litert-community/Qwen3-0.6B.

## Enlaces

- Hugging Face (esta réplica): https://huggingface.co/MindDex/Qwen3-0.6B
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Licencia: https://huggingface.co/Qwen/Qwen3-0.6B/blob/main/LICENSE
- Repositorio original de artefactos LiteRT-LM: https://huggingface.co/litert-community/Qwen3-0.6B
- Paper Qwen3 (arXiv): https://arxiv.org/abs/2505.09388
