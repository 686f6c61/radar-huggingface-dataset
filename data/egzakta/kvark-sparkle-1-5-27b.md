# Egzakta/Kvark-Sparkle-1.5-27B

## Resumen
Kvark-Sparkle-1.5-27B es un ajuste fino de tipo instruct/razonamiento desarrollado por Egzakta AI Lab sobre el modelo base Qwen/Qwen3.8-27B. Está orientado a tres ejes concretos: razonamiento eficiente (reducción del número de tokens de pensamiento), capacidades multilingües en lenguas balcánicas (serbio, croata, bosnio, búlgaro, esloveno y macedonio, además del inglés) y uso agéntico (RAG documental y agentes de código). Mantiene intacto el codificador de visión del modelo base y la cabeza de decodificación especulativa MTP (multi-token prediction), y se distribuye como pesos estándar sin reglas de parada de prompt personalizadas.

El modelo tiene 27.781.427.952 parámetros (aproximadamente 27,8 mil millones) y se publica bajo licencia Apache 2.0, lo que facilita su uso comercial. El repositorio principal en BF16 ocupa 55,6 GB, pero el autor ofrece variantes FP8 (30,9 GB) y GGUF cuantizadas (de 15,5 a 29,1 GB), lo que amplía el abanico de despliegues posibles, desde una sola GPU de 48 GB hasta equipos de consumo con llama.cpp u Ollama.

Su relevancia actual radica en que combina una ventana de contexto muy amplia (hasta 131.072 tokens en el ejemplo de servicio con vLLM) con una reducción declarada del 31 % en tokens de razonamiento en suites públicas y del 44,9 % en ítems balcánicos, manteniendo una precisión agrupada equivalente a la del modelo base (83,5 % frente a 83,4 %). Además, mejora de forma notable el RAG documental en lenguas balcánicas (+18,9 puntos porcentuales) y la resolución de tareas de agentes de código (+9,4 puntos).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en Qwen3.8, con cabeza MTP de decodificación especulativa |
| Parametros totales | 27.781.427.952 (≈27,8 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 131.072 tokens (configuración de servicio con vLLM; valor máximo no confirmado en la información disponible) |
| Tipos de cuantizacion | BF16 (repo principal), FP8 (variante oficial), GGUF de Q8_0 a IQ4_XS (variante oficial) |
| Idiomas soportados | en, sr, hr, bs, bg, sl, mk |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16), FP8, GGUF |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.8-27B, un transformer multimodal con pipeline image-text-to-text, y se distribuye como un ajuste fino (finetune) sobre él. Conserva el codificador de visión del modelo base y la cabeza de predicción multi-token (MTP), que permite decodificación especulativa con hasta 3 tokens especulativos (MTP=3) en vLLM y llama.cpp. El ajuste se orienta a razonamiento eficiente, dominio de lenguas balcánicas y comportamiento agéntico.

La información disponible no detalla el volumen de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. El autor sí documenta que el modelo se entrega como pesos estándar sin regla de parada de prompt personalizada (a diferencia de la versión 1.1), lo que simplifica la integración con servidores compatibles con OpenAI. Las evaluaciones publicadas se realizaron en FP8 con vLLM v0.32.0, caché KV en FP8, MTP=3, modo pensamiento activado y muestreo con temperatura 1.0, top_p 0.95 y top_k 20.

## Capacidades
- Generación de texto y razonamiento multi-paso con modo pensamiento activable o desactivable mediante etiquetas think y el parámetro `enable_thinking`.
- Razonamiento matemático y resolución de problemas (AIME 2026, GPQA Diamond).
- Generación y resolución de código, incluyendo tareas de agentes de programación multi-turno.
- Comprensión de imágenes (pipeline image-text-to-text, codificador de visión heredado del modelo base).
- Soporte de tool calling / function calling (parsers `qwen3_coder` y `qwen3` en vLLM).
- Capacidades agénticas y RAG documental, con abstención del 100 % en consultas no respondibles según el autor.
- Multilingüismo centrado en lenguas balcánicas: serbio, croata, bosnio, búlgaro, esloveno y macedonio, además de inglés.
- Decodificación especulativa MTP para acelerar la inferencia.
- Cumplimiento estricto de instrucciones (IFEval).

## Casos de uso
- Atención al cliente en lenguas balcánicas: el modelo puede gestionar conversaciones multi-turno en serbio, croata, bosnio, búlgaro, esloveno y macedonio con contexto amplio, lo que lo hace adecuado para mercados regionales donde los modelos generalistas rinden peor.
- RAG documental sobre corpus legales o administrativos de los Balcanes: la mejora declarada de +18,9 puntos porcentuales y la abstención del 100 % en consultas sin respuesta lo hacen útil para asistentes documentales que deben evitar alucinaciones.
- Agentes de código en producción: con soporte de tool calling y mejoras de +9,4 puntos en resolución de tareas multi-turno, puede integrarse en pipelines de CI/CD para revisión, corrección y generación de parches.
- Asistentes de razonamiento eficiente: la reducción del 31 % en tokens de pensamiento abarata el coste por consulta en despliegues con facturación por token o con límites de latencia estrictos.
- Procesamiento de documentos con imágenes: al conservar el codificador de visión, puede extraer y razonar sobre capturas, formularios escaneados o diagramas combinados con texto.
- Análisis de matemáticas y ciencia: con resultados declarados de 93,3 % en AIME 2026 y 89,1 % en GPQA Diamond, sirve para tutoría técnica o verificación de cálculos.
- Despliegue en hardware de consumo: la variante GGUF (desde IQ4_XS, 15,5 GB) permite ejecución local con llama.cpp, Ollama o LM Studio en equipos con GPU de gama alta.

## Benchmarks y rendimiento
Resultados declarados por el autor (FP8, MTP=3, modo pensamiento, temperatura 1.0, top_p 0.95, top_k 20, límite de 65.536 tokens de finalización). No verificados de forma independiente.

| Benchmark | Métrica | Resultado |
|---|---|---|
| GPQA Diamond | Accuracy (4 semillas) | 89,1 |
| LiveCodeBench (v6, newest 150) | pass@1 | 86,7 |
| IFEval | Strict prompt accuracy | 90,8 |
| MMLU-Pro (subconjunto de 980 ítems) | Accuracy | 83,4 |
| AIME 2026 | Accuracy (4 semillas) | 93,3 |
| FRAMES (821 ítems compartidos) | Dual-LLM judge accuracy | 69,8 |

Comparaciones declaradas frente a Qwen3.8-27B con servicio FP8 idéntico y MTP=3:

| Métrica | Kvark-Sparkle-1.5-27B | Qwen3.8-27B |
|---|---|---|
| RAG documental balcánico (132 casos) | 86,4 % | 67,4 % |
| Abstención en consultas no respondibles | 100 % | no disponible |
| Resolución en agentes de código multi-turno (64 ejecuciones) | 43,8 % | 34,4 % |
| Precisión agrupada en suites públicas (3.656 ítems) | 83,5 % | 83,4 % |
| Reducción de tokens de razonamiento (suites públicas) | −31,0 % | referencia |
| Reducción de tokens de razonamiento (8.250 ítems balcánicos) | −44,9 % | referencia |
| Truncamientos a 64k tokens | 41 | 87 (−53 %) |

## Requisitos de hardware
- BF16 (repo principal, 55,6 GB): requiere al menos 2 GPU de 40-48 GB o una GPU de 80 GB (A100/H100) para inferencia cómoda con contexto largo.
- FP8 (30,9 GB): recomendado por el autor; cabe en una sola GPU de 48 GB o superior (A6000, L40S, A100 80 GB, H100).
- GGUF (15,5-29,1 GB): la variante IQ4_XS (15,5 GB) puede ejecutarse en GPU de consumo como RTX 4090 (24 GB) o RTX 3090; Q8_0 (29,1 GB) requiere más de 24 GB o descarga parcial a CPU.
- Opciones de despliegue: vLLM y SGLang (FP8, con `--speculative-config` para MTP), llama.cpp, Ollama y LM Studio (GGUF), y Transformers con `AutoModelForImageTextToText` (BF16).
- Decodificación especulativa MTP=3 compatible con vLLM (`--speculative-config '{"method":"mtp","num_speculative_tokens":3}'`) y llama.cpp (`--spec-type draft-mtp --spec-draft-n-max 3`).
- Latencia y throughput: no disponibles de forma explícita; el autor solo reporta la reducción de tokens de razonamiento (−31 % en suites públicas, −44,9 % en balcánico), que se traduce directamente en menor coste de generación.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Kvark-Sparkle-1.5-27B | ≈27,8 B | hasta 131.072 (config. vLLM) | Apache 2.0 | HF (BF16, FP8, GGUF) | Ajuste balcánico y agéntico sobre Qwen3.8-27B |
| Qwen/Qwen3.8-27B (base) | ≈27,8 B (según repo base) | no disponible | no disponible en la información | HF | Referencia de comparación del autor; sin las mejoras balcánicas ni de eficiencia |
| Kvark-Sparkle-1.1-27B | ≈27,8 B (misma familia) | no disponible | Apache 2.0 (según repo) | HF | Versión anterior con regla de parada de prompt personalizada |

No se dispone de datos de benchmarks independientes de terceros ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false` en el model-index).
- El ajuste está fuertemente orientado a lenguas balcánicas; el rendimiento en otras lenguas distintas del inglés no está documentado.
- Riesgo de alucinación inherente a los modelos generativos; el autor reporta abstención del 100 % en consultas no respondibles en su evaluación de RAG, pero no hay validación externa.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.8-27B, cuya licencia no se detalla en la información disponible.
- El modo pensamiento está activado por defecto; en despliegues con latencia estricta debe desactivarse explícitamente (`enable_thinking: False` o `--reasoning off`).
- El contexto máximo real no está confirmado más allá del ejemplo de configuración con 131.072 tokens en vLLM; el autor documenta truncamientos a 64k en sus evaluaciones.
- No se detallan sesgos conocidos, composición del dataset de entrenamiento ni procesos de alineación (RLHF/DPO), lo que dificulta evaluar riesgos específicos.
- El número de descargas (46) y likes (1) es muy bajo, lo que sugiere poca validación comunitaria hasta la fecha.

## Enlaces
- Modelo en Hugging Face (BF16): https://huggingface.co/Egzakta/Kvark-Sparkle-1.5-27B
- Variante FP8: https://huggingface.co/Egzakta/Kvark-Sparkle-1.5-27B-FP8
- Variante GGUF: https://huggingface.co/Egzakta/Kvark-Sparkle-1.5-27B-GGUF
- Versión anterior: https://huggingface.co/Egzakta/Kvark-Sparkle-1.1-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Sitio del autor: https://egzakta.com
