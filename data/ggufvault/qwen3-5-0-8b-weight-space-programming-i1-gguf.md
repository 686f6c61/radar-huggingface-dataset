# ggufvault/Qwen3.5-0.8B-weight-space-programming-i1-GGUF

## Resumen

`ggufvault/Qwen3.5-0.8B-weight-space-programming-i1-GGUF` es un repositorio de cuantizaciones GGUF en formato iMatrix (`IQ4_NL`, `IQ4_XS`, `IQ3_M`) del modelo `RikiyaT/Qwen3.5-0.8B-weight-space-programming`, un derivado de la familia Qwen3.5 de 0,8B de parámetros. El autor de la cuantización es ggufvault, que aplica su perfil `i1-GGUF` con protección de tensores de salida y embeddings en `Q8_0` y calibración sobre un corpus híbrido (`bartowski_v6`) que combina chat multi-turno, tool calling, código y razonamiento matemático.

El modelo base pertenece a la arquitectura `Qwen3_5ForConditionalGeneration` y está orientado a generación de texto y conversación, con soporte declarado de entrada imagen-texto en los tags del repositorio. Su interés práctico reside en que permite ejecutar un modelo de menos de 1.000 millones de parámetros en hardware muy modesto (CPU, portátiles sin GPU dedicada, Raspberry Pi, contenedores ligeros) usando llama.cpp, Ollama o LM Studio, manteniendo plantilla ChatML compatible con modo de razonamiento y tool calling.

Al tratarse de una cuantización derivada y no de un modelo entrenado desde cero, sus capacidades y limitaciones heredan las del modelo base `RikiyaT/Qwen3.5-0.8B-weight-space-programming`, del que no se dispone de ficha técnica completa en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (transformer decoder-only, familia Qwen3.5) |
| Parámetros totales | 772.845.888 (metadatos del Hub); la model card indica 873M |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | `IQ4_NL`, `IQ4_XS`, `IQ3_M` (iMatrix); los K-quants estándar `Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M` se publican en un repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp, Ollama, LM Studio, Jan, Open WebUI) |
| Modelo base | `RikiyaT/Qwen3.5-0.8B-weight-space-programming` |
| Linaje upstream | `Qwen/Qwen3.5-0.8B` |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), 7.755 caracteres, compatible con `--jinja` |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Tamaño del repositorio | 1,8 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura declarada es `Qwen3_5ForConditionalGeneration`, propia de la familia Qwen3.5, con plantilla de chat ChatML que incluye soporte de bloques de visión (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`) y de vídeo (`<|video_pad|>`) en la plantilla Jinja embebida. Esto sugiere una arquitectura multimodal de tipo imagen-texto, coherente con el tag `image-text-to-text` del repositorio, aunque la información disponible no detalla el codificador visual ni el mecanismo de fusión.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o instrucción supervisada en el modelo base. La única información de entrenamiento disponible corresponde al proceso de cuantización: calibración con el corpus `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con el objetivo de estratificar chat multi-turno, function/tool calling, razonamiento matemático y fragmentos de código. La cuantización emplea cuantizadores no lineales `IQ*` con protección `sota_protect` sobre tensores de salida y embeddings en `Q8_0`.

## Capacidades

- Generación de texto conversacional con plantilla ChatML y modo de razonamiento ("Thinking-Ready" según la model card).
- Soporte de tool calling / function calling mediante el bloque `<tool_call>` con argumentos en JSON, según la plantilla documentada.
- Capacidad multimodal declarada en los tags (`image-text-to-text`) y en la plantilla Jinja, que contempla imágenes y vídeos en el contenido de los mensajes.
- Razonamiento matemático y de cadena de pensamiento, reforzado en el corpus de calibración con `gsm8k`.
- Generación de código, reforzada en la calibración con `python_code_instructions_18k_alpaca`.
- Ejecución local en CPU y GPU de gama baja mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Capacidades multilingües: no disponible (los idiomas no están declarados en el repositorio).

## Casos de uso

- Asistente conversacional local en portátiles sin GPU: con cuantizaciones `IQ3_M` o `IQ4_XS` el modelo cabe en unos cientos de megabytes de RAM y puede servirse con Ollama o llama.cpp para chat multi-turno en entornos sin conexión.
- Automatización de agentes ligeros con tool calling: la plantilla ChatML con bloque `<tool_call>` permite integrar el modelo en flujos de function calling para consultar APIs, bases de datos o herramientas internas en entornos con recursos limitados.
- Generación y autocompletado de código en editores locales: el modelo puede usarse como backend de extensiones tipo Continue o similares vía endpoint compatible con OpenAI, aprovechando el ajuste de calibración sobre instrucciones de código Python.
- Clasificación y extracción de información estructurada en pipelines de datos: al ser un modelo pequeño y rápido, es adecuado para tareas de etiquetado, resumen o extracción de campos en lotes grandes donde un modelo de 70B sería inviable por coste.
- Prototipado de aplicaciones multimodales en local: la plantilla contempla imágenes y vídeos, por lo que puede emplearse para experimentar con descripción de imágenes o preguntas visuales en entornos de desarrollo sin infraestructura cloud.
- Educación y demostraciones de IA en el aula: su tamaño reducido permite ejecutarlo en Raspberry Pi o equipos de laboratorio, facilitando prácticas sobre cuantización, plantillas de chat y tool calling sin depender de servicios externos.
- Servicio de chat de bajo coste en edge computing: despliegue en contenedores o dispositivos IoT con presupuesto de memoria inferior a 1 GB, usando `IQ3_M` para maximizar el ahorro de espacio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre aproximadamente 0,4 GB y 0,6 GB para `IQ3_M` y `IQ4_XS`/`IQ4_NL` respectivamente, sumando overhead de contexto y runtime; el repositorio completo ocupa 1,8 GB porque incluye todas las variantes.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM (GTX 1050 Ti, GTX 1650, RTX 3050 en adelante); también funciona íntegramente en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna, e incluso en iGPU y CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; los K-quants estándar (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) están en el repositorio hermano `ggufvault/Qwen3.5-0.8B-weight-space-programming-GGUF`.
- Latencia y throughput estimados: no disponible (no se publican cifras en la información proporcionada).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `ggufvault/Qwen3.5-0.8B-weight-space-programming-i1-GGUF` | 772,8M (873M según model card) | no disponible | Apache 2.0 | GGUF (IQ3_M, IQ4_XS, IQ4_NL) | Cuantización iMatrix con protección Q8_0 en salida/embeddings |
| `ggufvault/Qwen3.5-0.8B-weight-space-programming-GGUF` | 772,8M | no disponible | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | K-quants estándar del mismo modelo base |
| `RikiyaT/Qwen3.5-0.8B-weight-space-programming` | 772,8M | no disponible | Apache 2.0 | safetensors (transformers) | Modelo base sin cuantizar |
| `Qwen/Qwen3.5-0.8B` | ~0,8B | no disponible | Apache 2.0 (según linaje) | safetensors | Modelo upstream original de la familia Qwen3.5 |

## Limitaciones y advertencias

- Al tratarse de una cuantización de 3-4 bits (`IQ3_M`, `IQ4_XS`, `IQ4_NL`), se espera degradación de calidad frente al modelo base en tareas sensibles a precisión numérica, como matemáticas o código complejo; no se han publicado métricas que cuantifiquen esta pérdida.
- Riesgo de alucinación elevado por el tamaño reducido (menos de 1.000 millones de parámetros): no es adecuado para tareas que requieran conocimiento factual fiable sin verificación externa.
- La longitud de contexto no está documentada en la información disponible; conviene consultar la ficha del modelo base antes de usarlo en escenarios de contexto largo.
- Los idiomas soportados no están declarados; el rendimiento en castellano no está garantizado ni documentado.
- El modelo es un derivado comunitario (`RikiyaT/...weight-space-programming`) del upstream `Qwen/Qwen3.5-0.8B`; el proceso de "weight-space programming" no está descrito en la información disponible, por lo que su efecto sobre el comportamiento del modelo es desconocido.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), conviene verificar que el modelo base y el upstream mantienen la misma licencia y que no existen restricciones adicionales en la model card del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad; se recomienda evaluar su calidad antes de usarlo en producción.
- La cuantización iMatrix está calibrada sobre un corpus mayoritariamente en inglés (`OpenHermes`, `gsm8k`, instrucciones Python), lo que puede sesgar la calidad en otros idiomas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-0.8B-weight-space-programming-i1-GGUF
- Modelo base: https://huggingface.co/RikiyaT/Qwen3.5-0.8B-weight-space-programming
- Modelo upstream: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio de K-quants estándar: https://huggingface.co/ggufvault/Qwen3.5-0.8B-weight-space-programming-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
