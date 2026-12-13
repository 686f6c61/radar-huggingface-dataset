# mutuol/Qwen4-35B-A3B-EXL3

## Resumen

Qwen4-35B-A3B-EXL3 es una cuantización de precisión mixta en formato EXL3 del modelo Qwen4-35B-A3B, desarrollada por el usuario mutuol y publicada en Hugging Face. El modelo base es un transformer de tipo mixture-of-experts (MoE) con capacidades multimodales (texto e imagen) y soporte de decodificación especulativa mediante MTP (multi-token prediction), distribuido bajo licencia Apache 2.0.

El objetivo de esta build es hacer viable el despliegue del modelo en GPUs de consumo: la revisión `main` cuantiza los expertos enrutados a 5 bits y requiere unos 23,4 GiB de VRAM pico con 16k de contexto, lo que la hace apta para tarjetas de 24 GB. Existe además una revisión `6bit` con mayor fidelidad (27,1 GiB pico) para quienes dispongan de más memoria.

La relevancia actual radica en que permite ejecutar un MoE multimodal de gran tamaño en hardware asequible con la librería ExLlamaV3, manteniendo una degradación de calidad muy contenida (‑1,0 pp en evaluación de texto frente al modelo sin cuantizar en la variante de 5 bits, y +0,2 pp en la de 6 bits).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) multimodal, familia Qwen4 |
| Parámetros totales | 12.543.334.656 (según safetensors); el nombre comercial indica 35B-A3B (35B totales, 3B activos) |
| Parámetros activos | ~3B (según nomenclatura A3B); no confirmado en la información disponible |
| Longitud de contexto | Hasta 32k tokens en las pruebas de VRAM publicadas (16k y 32k); máximo nativo no disponible |
| Tipos de cuantización | EXL3 de precisión mixta: expertos enrutados a 5 bits (revisión `main`) y a 6 bits (revisión `6bit`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, librería exllamav3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con capacidades multimodales de entrada imagen-texto, e incorpora un mecanismo de multi-token prediction (MTP) que puede usarse como decodificación especulativa para acelerar la generación. Esta build EXL3 conserva la estructura del modelo original y aplica cuantización de precisión mixta: los expertos enrutados se comprimen a 5 o 6 bits según la revisión, mientras que otras componentes mantienen mayor precisión. El repositorio incluye una tabla de n-gramas (`ngram_embedding.safetensors`, 38,1 GiB) que debe residir en SSD o cargarse en RAM del sistema mediante el flag `-ngr`.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) del modelo base. La model card se limita a describir el proceso de cuantización y las instrucciones de uso con ExLlamaV3.

## Capacidades

- Generación de texto conversacional y razonamiento, con modo de razonamiento activable mediante el flag `-think` (etiquetas think).
- Comprensión de imágenes (pipeline image-text-to-text): descripción de imágenes, respuesta a preguntas visuales y extracción de información a partir de fotografías.
- Razonamiento multi-paso con modo thinking y formato de prompt ChatML (`<|im_start|>` / `<|im_end|>`).
- Decodificación especulativa mediante MTP (`-mtp`), que acelera la generación aunque puede alterar ligeramente las salidas.
- Soporte de contexto largo (probado hasta 32k tokens).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en estación de trabajo con GPU de 24 GB: la revisión `main` cabe en una RTX 4090 con 16k de contexto (23,4 GiB pico), permitiendo conversaciones multi-turno con contexto amplio sin depender de la nube.
- Análisis de documentos e imágenes en local: el pipeline image-text-to-text permite describir capturas, extraer texto de fotos o responder preguntas sobre diagramas dentro de un flujo privado y sin conexión.
- Razonamiento asistido con modo thinking: para tareas de análisis técnico o depuración conceptual donde interesa una cadena de razonamiento explícita antes de la respuesta final.
- Generación aumentada por recuperación (RAG): con 32k de contexto y la tabla de n-gramas cargada en RAM, se pueden inyectar grandes bloques de documentación y mantener coherencia en respuestas largas.
- Prototipado de agentes con decodificación especulativa: el flag `-mtp` reduce la latencia en bucles de generación iterativa, útil para pipelines de agentes que encadenan varias llamadas al modelo.
- Evaluación e investigación de cuantización: sirve como referencia práctica para medir el impacto de EXL3 a 5 y 6 bits frente al modelo sin cuantizar (‑1,0 pp y +0,2 pp respectivamente en evaluación de texto).
- Servicio de inferencia de bajo coste con ExLlamaV3: al reducir los requisitos de VRAM, permite desplegar el modelo en una única GPU consumer para demos o entornos de desarrollo.

## Benchmarks y rendimiento

La model card solo reporta la variación relativa en evaluación de texto frente al modelo sin cuantizar, no resultados absolutos de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

| Métrica | `main` (5 bits) | `6bit` |
|---|---|---|
| Evaluación de texto vs. modelo sin cuantizar | ‑1,0 pp | +0,2 pp |
| VRAM pico, contexto 16k | 23,4 GiB | 27,1 GiB |
| VRAM pico, contexto 32k | 23,8 GiB | 27,5 GiB |
| Tamaño de descarga | 61,5 GiB | 65,3 GiB |

No se han publicado resultados de benchmarks absolutos en la información disponible.

## Requisitos de hardware

- VRAM estimada: 23,4 GiB (16k) y 23,8 GiB (32k) para la revisión `main`; 27,1 GiB (16k) y 27,5 GiB (32k) para `6bit`.
- GPU recomendadas: la revisión `main` está pensada para tarjetas de 24 GB (por ejemplo, RTX 4090); la revisión `6bit` requiere más de 27 GiB, por lo que encaja en RTX 5090, A6000, A100 o H100.
- Cabe en GPU de consumo: sí, la variante de 5 bits en una RTX 4090 de 24 GB; la de 6 bits no en tarjetas de 24 GB.
- Almacenamiento: el repositorio ocupa 95,3 GB; la tabla de n-gramas (38,1 GiB) debe estar en SSD o cargarse en RAM con `-ngr`.
- Opciones de despliegue: ExLlamaV3 (librería nativa, con ejemplo `examples/chat.py` y API Python para texto e imagen). Otros motores (vLLM, llama.cpp, Ollama, TGI) no están soportados por el formato EXL3 según la información disponible.
- Latencia y throughput: no disponibles; el flag `-mtp` activa decodificación especulativa que puede reducir la latencia, a costa de posibles diferencias en la salida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3 (`main`) | 35B totales / ~3B activos | hasta 32k probado | EXL3 5 bits | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-EXL3 (`6bit`) | 35B totales / ~3B activos | hasta 32k probado | EXL3 6 bits | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | sin cuantizar (safetensors) | Apache 2.0 | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización introduce degradación: ‑1,0 pp en evaluación de texto para la revisión de 5 bits; la de 6 bits no degrada según la model card, pero consume más VRAM.
- El uso de MTP (`-mtp`) puede producir salidas distintas a las de la generación estándar; conviene validar en producción.
- La tabla de n-gramas ocupa 38,1 GiB y debe residir en SSD o en RAM; un disco lento puede degradar la latencia de carga.
- El formato EXL3 está atado a ExLlamaV3; no es portable a otros motores de inferencia sin reconversión.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero aplicables al modelo base.
- Idiomas soportados y rendimiento multilingüe: no disponibles.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B.
- El nombre comercial (35B-A3B) no coincide con el recuento de safetensors (12,54B), lo que puede generar confusión al dimensionar el hardware.

## Enlaces

- Hugging Face: https://huggingface.co/mutuol/Qwen4-35B-A3B-EXL3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revisión concreta del modelo base citada en la model card: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Librería ExLlamaV3: no disponible en la información proporcionada.
