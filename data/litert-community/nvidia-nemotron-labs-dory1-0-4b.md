# litert-community/NVIDIA-Nemotron-Labs-Dory1.0-4B

## Resumen

Dory1.0-4B es un modelo de lenguaje de NVIDIA construido sobre una arquitectura nGPT (normalized GPT) con un bloque central de capas recurrente, es decir, "looped" o latente-recurrente. En lugar de apilar capas distintas, un subconjunto de bloques se ejecuta varias veces por token para aumentar el cómputo por token sin aumentar el número de parámetros. El modelo tiene 3.975.229.440 parámetros y un vocabulario de 131.072 tokens con embeddings no atados.

La ficha que nos ocupa no es el checkpoint original, sino la conversión de `nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16` al formato `.litertlm` de Google LiteRT-LM, orientado a inferencia en dispositivo (GPU y CPU de móviles y equipos de sobremesa). El repositorio `litert-community/NVIDIA-Nemotron-Labs-Dory1.0-4B` publica tres ficheros: int4 para GPU, int8 para CPU y una variante int4 de un solo bucle ("one-loop") más rápida en GPU pero con menor precisión en GSM8K.

Su relevancia actual está en que permite ejecutar un modelo de 4B con modo de razonamiento en un teléfono (por ejemplo, Galaxy S26 o Pixel 8a) a velocidades de decodificación de dos cifras en tokens por segundo, algo que hasta hace poco requería hardware de servidor o cuantizaciones mucho más agresivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nGPT (normalized GPT) con bloque recurrente ("looped", latente-recurrente); 72 bloques (8 pares de entrada, 20 pares recurrentes, 8 pares de salida); atención intercalada de ventana deslizante (1.024 tokens, 27 capas) y atención completa (9 capas); sin RMSNorm (normalización L2 de vectores ocultos, queries y keys); hidden size 2.560; 16 cabezas de query y 4 de KV de 256; MLP de 7.168 |
| Parametros totales | 3.975.229.440 |
| Parametros activos | no disponible (no es un MoE; el bloque recurrente se ejecuta 2 veces por token por defecto) |
| Longitud de contexto | 131.072 tokens de vocabulario; presupuesto de caché KV de 2.048 tokens en estos ficheros (56 cachés con dos bucles, 36 con un bucle) |
| Tipos de cuantizacion | int4 blockwise-32 con códigos GPTQ y escalas de bloque con suelo en 2^-14 (ficheros `_int4` y `_int4_1loop`); int8 dinámico canal a canal con activaciones float (fichero `_int8`); embeddings int8 en sección propia |
| Idiomas soportados | inglés (en) |
| Licencia | openmdw-1.1 (etiquetada como `other` en Hugging Face); NVIDIA indica que el modelo es apto para uso comercial y no comercial |
| Formato de pesos | `.litertlm` (LiteRT-LM); tres ficheros: int4 (2,40 GB), int8 (4,05 GB) e int4 de un bucle (2,40 GB) |

## Arquitectura y entrenamiento

Dory1.0-4B es un transformer de tipo nGPT en el que cada vector oculto, cada query y cada key se normalizan con norma L2 en lugar de usar RMSNorm, y cada bloque mezcla su salida en el residual con un paso aprendido. El checkpoint tiene 72 bloques, cada uno de ellos de atención o de MLP: 8 pares de entrada, 20 pares recurrentes y 8 pares de salida. Los 20 pares recurrentes se ejecutan dos veces por token en la configuración por defecto (dos bucles), lo que multiplica el cómputo por token sin añadir parámetros; NVIDIA recomienda dos bucles como valor por defecto y publica resultados comparativos con 1, 2 y 4 bucles. La atención alterna 27 capas de ventana deslizante de 1.024 tokens con 9 capas de atención completa.

Los ficheros LiteRT-LM conservan una caché KV por capa de atención y por bucle ("per-loop" de NVIDIA): 56 cachés en los ficheros de dos bucles y 36 en el de un bucle, con un presupuesto de 2.048 tokens. La conversión se realizó con `hf-to-litertlm` sobre litert-torch 0.9.4 y se probó con litert-lm 0.18.0. El fichero int4 aplica cuantización blockwise-32 en las capas lineales con códigos elegidos mediante GPTQ, escalas de bloque con suelo en 2^-14 y una sección de embeddings int8 propia; las escrituras a la caché KV y las matmul de atención se ejecutan como composites GPU del runtime. El fichero int8 usa cuantización dinámica canal a canal con activaciones float. No se han proporcionado datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto en inglés con modo de razonamiento activable (canal "thought" declarado en los metadatos del `.litertlm`).
- Razonamiento matemático de problemas de varios pasos: el fichero int8 alcanza 93 de precisión en GSM8K (thinking off, Mac CPU) y el int4 alcanza 90 (Mac GPU).
- Ejecución en dispositivo con presupuesto de contexto de 2.048 tokens y caché KV por bucle.
- Variante "one-loop" que reduce el coste de cómputo a cambio de precisión (86 en GSM8K frente a 90 del int4 de dos bucles).
- Inferencia en GPU (OpenCL en Android) y en CPU (int8) dentro del runtime LiteRT-LM.
- Soporte de plantilla de chat, tokens de parada y canal de pensamiento declarados en la sección LlmMetadata.
- Multilingüe: no disponible; la model card lista únicamente inglés.

## Casos de uso

- Asistentes en dispositivo en teléfonos Android: el fichero int8 de 4,05 GB se ejecuta en CPU y el int4 de 2,40 GB en GPU vía OpenCL, permitiendo razonamiento local sin enviar datos a la nube; en un Galaxy S26 el int4 decodifica a 12,09 tok/s en GPU.
- Razonamiento matemático offline: el fichero int8 alcanza 93 puntos en GSM8K en Mac CPU, adecuado para aplicaciones educativas que resuelven problemas aritméticos en local con el modo de pensamiento activado.
- Aplicaciones de chat con contexto limitado: los 2.048 tokens de presupuesto de caché KV en estos ficheros encajan con conversaciones breves y consultas puntuales, donde la latencia es más crítica que el contexto largo.
- Prototipado de modelos looped: permite experimentar con el número de bucles (dos frente a uno) comparando precisión y velocidad sin necesidad de reentrenar, útil para investigación sobre arquitecturas recurrentes en latente.
- Integración embebida en dispositivos sin GPU dedicada: el fichero int8 con activaciones float y contexto de 2.048 tokens se ejecuta en CPU de Pixel 8a y Galaxy S26, apto para wearables o electrónica de consumo con presupuesto térmico limitado.
- Evaluación comparativa de runtime: los tres ficheros publicados (int4 GPU, int8 CPU, int4 one-loop GPU) permiten medir el impacto de la cuantización y del número de bucles en latencia real sobre hardware móvil (por ejemplo, 17,11 s para 1.024 tokens de prefill más 256 de decodificación en un Galaxy S26 con la variante one-loop).

## Benchmarks y rendimiento

| Benchmark | Modelo / fichero | Hardware | Resultado |
|---|---|---|---|
| GSM8K (Acc, thinking off) | `_int4.litertlm` (2 bucles) | Mac GPU | 90 |
| GSM8K (Acc, thinking off) | `_int4_1loop.litertlm` (1 bucle) | Mac GPU | 86 |
| GSM8K (Acc, thinking off) | `_int8.litertlm` (2 bucles) | Mac CPU | 93 |
| GSM8K (Acc, thinking off) | BF16 original en llama.cpp (2 bucles) | no disponible | 95 |
| GSM8K (Acc, thinking off) | BF16 original en llama.cpp (1 bucle) | no disponible | 86 |

Prueba de calidad de 8 preguntas (thinking on, greedy, hasta 2.048 tokens): 8/8 para int4 en Mac GPU (activaciones fp16 y fp32, con y sin composites GPU) y en Galaxy S26 GPU (delegado OpenCL); 8/8 para int8 en Mac CPU, Galaxy S26 CPU y Pixel 8a CPU.

Tiempos para 1.024 tokens de prefill más 256 tokens de decodificación con contexto de 2.048 segundos:

| Configuración | Mac M4 Max | Galaxy S26 | Pixel 8a |
|---|---|---|---|
| int4 GPU | 5,43 | 24,78 | no ejecutado |
| int8 CPU | 19,70 | 62,93 | ejecutado (sin cifra en la info disponible) |
| int4 one-loop GPU | 3,54 | 17,11 | no ejecutado |

Tasa de decodificación de referencia en Galaxy S26: 12,09 tok/s con int4 en GPU (22-10-2026); en ejecuciones alternas del 23-10-2026, 17,32 tok/s para one-loop frente a 11,08 tok/s para el int4 de dos bucles. Prefill previo en Galaxy S26 CPU con un build int4 anterior: 29,0 tok/s frente a 92,1 tok/s con int8.

## Requisitos de hardware

- VRAM/almacenamiento: el fichero int4 ocupa 2,40 GB (2.403.893.248 bytes), el int8 4,05 GB (4.046.733.312 bytes) y el int4 one-loop 2,40 GB (2.400.616.448 bytes); hay que sumar el espacio de la caché KV (56 o 36 cachés según el fichero) y las activaciones en el runtime.
- GPU de servidor: no disponibles datos específicos; el formato está orientado a LiteRT-LM en dispositivo, no a vLLM ni TGI.
- GPU de consumidor: los ficheros int4 están preparados para kernels GPU de LiteRT-LM y se han probado en Mac M4 Max (GPU) y Galaxy S26 (OpenCL), pero no se especifican requisitos sobre RTX 4090 u otras GPU de escritorio.
- CPU: el fichero int8 funciona en CPU de Mac M4 Max, Galaxy S26 y Pixel 8a; el int4 no se recomienda en CPU (prefill a un tercio de la velocidad del int8 en Galaxy S26 CPU y respuestas greedy que cambian entre CPUs).
- Opciones de despliegue: LiteRT-LM (librería `litert-lm`, versión 0.18.0 probada; también `litert_lm_advanced_main` en móviles); no se indican soportes para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: ver la tabla de benchmarks; en Galaxy S26 GPU se obtienen 12,09 tok/s con int4 y 17,32 tok/s con one-loop.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Benchmarks relevantes |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-Labs-Dory1.0-4B (este, LiteRT-LM) | 3,98 B | 2.048 tokens de caché KV en estos ficheros | openmdw-1.1 | Hugging Face (`litert-community`) | GSM8K 90 (int4 Mac GPU), 93 (int8 Mac CPU), 86 (one-loop) |
| NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16 (original) | 3,98 B | no disponible en la info | openmdw-1.1 | Hugging Face (`nvidia`) | GSM8K 95 (llama.cpp, 2 bucles), 86 (1 bucle) |
| Alternativas de ~4B en dispositivo | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo inglés: la model card declara únicamente `en`; no hay soporte multilingüe documentado.
- La variante one-loop baja de 95 (BF16, dos bucles) a 86 en GSM8K, perdiendo precisión a cambio de velocidad.
- El fichero int4 no es adecuado para CPU: el prefill baja a un tercio del ritmo del int8 y las respuestas greedy pueden variar entre CPUs.
- Contexto efectivo limitado en estos ficheros a un presupuesto de 2.048 tokens de caché KV, muy por debajo de lo habitual en modelos de 4B usados en escritorio.
- Riesgo de alucinación no cuantificado en la información disponible; existe un modo de razonamiento que conviene activar para tareas matemáticas y lógicas.
- Las cuantizaciones int4 e int8 pueden degradar la calidad respecto al BF16 original; los datos de GSM8K muestran diferencias de hasta 5 puntos.
- Licencia openmdw-1.1: NVIDIA indica uso comercial y no comercial permitido, pero conviene revisar los términos completos en https://openmdw.ai/license/1-1/.
- Dependencia del runtime LiteRT-LM 0.18.0 y litert-torch 0.9.4 para reproducir los resultados; otras versiones no están validadas en la información disponible.
- Los datos de latencia en Galaxy S26 dependen del estado térmico: la model card señala que la GPU estaba bajo el límite térmico en más muestras en unas ejecuciones que en otras.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/NVIDIA-Nemotron-Labs-Dory1.0-4B
- Checkpoint base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Herramienta de conversión hf-to-litertlm: https://github.com/john-rocky/hf-to-litertlm
- Script de verificación de calidad de 8 preguntas: https://github.com/john-rocky/hf-to-litertlm/blob/main/scripts/verify_quality.py
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
