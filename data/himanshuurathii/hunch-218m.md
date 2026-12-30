# himanshuurathii/hunch-218m

## Resumen

hunch-218m es un modelo de lenguaje de 218 millones de parámetros desarrollado por himanshuurathii como proyecto educativo y de aprendizaje: el autor ha escrito a mano el tokenizador, la arquitectura, el bucle de entrenamiento, la evaluación, el fine-tuning conversacional, la cuantización y el port a llama.cpp. Es un transformer decoder-only puro, entrenado desde cero con 4,36 mil millones de tokens de FineWeb-Edu, y posteriormente ajustado con SFT sobre smol-smoltalk y una LoRA de identidad.

El modelo resuelve un problema pedagógico y de referencia: mostrar el ciclo completo de construcción de un LLM con un presupuesto de cómputo reducido (unas 8 horas en una única RTX PRO 6000 de 96 GB). No está pensado para producción: el propio autor lo describe explícitamente como "un juguete" que escribe inglés fluido pero falla a menudo en hechos simples.

Su relevancia actual radica en la disponibilidad de pesos en fp32, una variante base pre-SFT y exportaciones GGUF (F16, Q8_0, Q4_K_M) junto con un parche de 190 líneas para compilarlo en llama.cpp, lo que lo convierte en un caso de estudio reproducible de arquitectura, entrenamiento y despliegue de un modelo pequeño con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (pre-norm RMSNorm, RoPE base 10.000, QK-norm, MLP ReLU² de 4x sin gate) |
| Parametros totales | 218.139.648 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M (GGUF); pesos int8 e int4 evaluados en HellaSwag |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (fp32) y GGUF (F16, Q8_0, Q4_K_M) |

Otras especificaciones: 16 capas, anchura 1024, 16 cabezas de atencion (tamano de cabeza 64), vocabulario de 16.384 tokens (BPE a nivel de byte, 4,34 bytes/token), embeddings de entrada y salida ligados, sin sesgos, logits escalados por width^-0.5 y soft-capped en 15·tanh(x/15). Tamano del repositorio: 2,6 GB.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 16 capas con anchura 1024 y 16 cabezas de atencion (tamano de cabeza 64), normalizacion pre-norm con RMSNorm, RoPE con base 10.000, QK-norm, MLP ReLU² de factor 4 sin compuerta, sin sesgos y con embeddings de entrada y salida ligados. Los logits se escalan por width^-0.5 y se limitan con soft-cap 15·tanh(x/15).

El entrenamiento se hizo en cuatro fases. Primero, un tokenizador BPE a nivel de byte de 16.384 tokens entrenado con una muestra de FineWeb-Edu, con 4,34 bytes por token. Segundo, preentrenamiento sobre FineWeb-Edu con 4,36 mil millones de tokens (16.632 pasos de 262.144 tokens), aproximadamente 8 horas en una RTX PRO 6000 de 96 GB, alcanzando una loss de validacion de 2,744. Tercero, SFT sobre smol-smoltalk (453.720 conversaciones, 1 epoca, unos 65 minutos en la misma GPU), que llevo la loss de validacion de 2,04 a 1,35. Cuarto, una LoRA de identidad de 300 pares pregunta-respuesta sobre si mismo y 240 repeticiones de sus propias respuestas cotidianas, 2 epocas en Mac, para que se identifique como hunch sin degradar el resto.

Se probo tambien una fase de DPO sobre UltraFeedback (52.120 pares, unos 20 minutos) que elevo la precision de preferencias del 50% al 67,5%, pero producia respuestas largas y repetitivas, por lo que no se incluye en el modelo publicado. El optimizador combina Muon para matrices y AdamW para el resto, con schedule warmup-stable-decay en bf16.

## Capacidades

- Generacion de texto en ingles con formato conversacional de chat.
- Razonamiento basico y completado de texto: obtiene 34,7% de accuracy normalizada por longitud en HellaSwag zero-shot, por encima de GPT-2 124M (~29,5%).
- Identidad de chat: reconoce ser hunch gracias a la LoRA de identidad fusionada en el modelo de chat.
- Variante base disponible (`variant="base"`) para completado puro sin ajuste conversacional.
- Formato de chat con tokens especiales: `<|bos|>`, `<|user_start|>`, `<|user_end|>`, `<|assistant_start|>`, `<|assistant_end|>`; `<|system_start|>` y `<|system_end|>` estan reservados pero no se entrenaron.
- Sin soporte de tool calling ni function calling.
- Sin capacidades de vision, audio, agentes ni razonamiento multi-paso.
- Sin modo de razonamiento explicito.

## Casos de uso

- Estudio de la arquitectura de un transformer decoder-only: el codigo completo (tokenizador, modelo, bucle de entrenamiento, evaluacion, cuantizacion y port a llama.cpp) esta publicado en GitHub y permite reproducir cada fase sobre un modelo de 218M parametros.
- Docencia y formacion en LLMs: sirve para explicar en un aula o taller el flujo completo de preentrenamiento con 4,36B tokens, SFT con 453.720 conversaciones, LoRA de identidad y DPO, con metricas concretas por fase.
- Evaluacion de cuantizacion: las variantes GGUF F16, Q8_0 y Q4_K_M permiten medir la perdida de calidad (HellaSwag 34,7% en base, 34,7% en int8 y 34,1% en int4) y el aumento de throughput (380, 538 y 684 tokens/s en un M5 Pro).
- Desarrollo de portes de arquitecturas nuevas a llama.cpp: el parche de 190 lineas y el script `llama.cpp/build.sh` sirven como plantilla para integrar arquitecturas experimentales en el runtime.
- Pruebas de juguete de pipelines de inferencia: permite validar integraciones de chat template, parametros de muestreo (temperatura 0,7, top_p 0,9, repetition_penalty 1,15) y KV cache en entornos minimalistas.
- Ejercicio de evaluacion de benchmarks: replicar la medicion zero-shot con accuracy normalizada por longitud sobre los 10.042 ejemplos de validacion de HellaSwag.
- Prototipado rapido de chat en local: con 218M parametros y cuantizacion Q4_K_M funciona en portatiles con Apple Silicon (684 tokens/s en un M5 Pro), aunque solo para pruebas internas.

## Benchmarks y rendimiento

| Modelo | HellaSwag acc_norm |
|---|---|
| Random | 25,0% |
| GPT-2 124M | ~29,5% |
| hunch-218m base | 34,7% |
| hunch-218m, pesos int8 | 34,7% |
| hunch-218m, pesos int4 | 34,1% |

Evaluacion con los 10.042 ejemplos de validacion de HellaSwag, zero-shot, accuracy normalizada por longitud. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

Rendimiento de generacion medido en un M5 Pro MacBook con llama.cpp y Metal, generando 128 tokens: F16 380 tokens/s, Q8_0 538 tokens/s, Q4_K_M 684 tokens/s. En PyTorch con KV cache: 212 tokens/s.

## Requisitos de hardware

- VRAM estimada: los pesos en fp32 ocupan aproximadamente 0,87 GB (218M parametros x 4 bytes); en F16/bf16, unos 0,44 GB; en Q8_0, unos 0,22 GB; en Q4_K_M, unos 0,12 GB. A esto hay que sumar memoria para el KV cache de 1024 tokens de contexto y el estado del tokenizador.
- GPU entrenamiento referenciada: 1x RTX PRO 6000 (96 GB) para preentrenamiento y SFT; la LoRA de identidad y el tokenizador se ejecutaron en Mac.
- GPU compatibles en inferencia: cabe ampliamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en portatiles con Apple Silicon; no requiere ampliacion de memoria.
- Cabe en consumer GPU: si, con gran margen y en todas las cuantizaciones publicadas.
- Opciones de despliegue: llama.cpp (requiere el parche de 190 lineas, `bash llama.cpp/build.sh`), libreria Python `hunch` (`pip install git+https://github.com/Heyy-Himanshuu/hunchGPT`), PyTorch con KV cache; no hay soporte anunciado para vLLM, TGI ni Ollama.
- Latencia y throughput: 380 tokens/s (F16), 538 tokens/s (Q8_0) y 684 tokens/s (Q4_K_M) en M5 Pro con llama.cpp y Metal; 212 tokens/s en PyTorch con KV cache.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hunch-218m base | 218M | 1024 | HellaSwag acc_norm 34,7% | Apache-2.0 | safetensors + GGUF (F16, Q8_0, Q4_K_M) |
| GPT-2 124M | 124M | 1024 | HellaSwag acc_norm ~29,5% | MIT | pesos estandar |
| GPT-2 355M | 355M | 1024 | no disponible en la informacion | MIT | pesos estandar |

hunch-218m se sitúa en tamaño y calidad entre GPT-2 124M y GPT-2 355M. Frente al primero, gana 5,2 puntos en HellaSwag acc_norm con 94M más de parámetros y un contexto idéntico de 1024; el modelo de GPT-2 355M no se ha evaluado con los mismos datos en esta ficha, por lo que no hay comparativa directa disponible. La diferencia principal de hunch-218m es la existencia de exportaciones GGUF propias, parche de llama.cpp y licencia Apache-2.0.

## Limitaciones y advertencias

- El autor lo declara explicitamente "un juguete": falla hechos simples con seguridad, por ejemplo ubicar Paris como parte del departamento de Lille.
- Riesgo de alucinacion alto: no es apto para responder preguntas factuales ni para exponer a usuarios finales.
- Sin entrenamiento de seguridad más allá de lo que enseñan los datos de SFT.
- Solo inglés y contexto muy limitado de 1024 tokens; no admite tool calling ni function calling.
- Las respuestas largas derivan y se repiten; se recomienda usar repetition_penalty de 1,15.
- La fase DPO no se incluye en el modelo publicado: las respuestas resultantes eran largas y repetitivas.
- El bloque de sistema reservado (`<|system_start|>` ... `<|system_end|>` ) no se ha entrenado, por lo que no se debe usar.
- llama.cpp estándar no conoce esta arquitectura; hay que compilarlo con el parche de 190 líneas del repositorio en GitHub.
- La licencia Apache-2.0 cubre pesos y código; los datos de entrenamiento tienen sus propias licencias: FineWeb-Edu (ODC-By), smol-smoltalk (Apache-2.0) y UltraFeedback (MIT).

## Enlaces

- Modelo en Hugging Face: [https://huggingface.co/himanshuurathii/hunch-218m](https://huggingface.co/himanshuurathii/hunch-218m)
- Repositorio de código (HunchGPT): [https://github.com/Heyy-Himanshuu/hunchGPT](https://github.com/Heyy-Himanshuu/hunchGPT)
- Dataset de preentrenamiento: [https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu](https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu)
- Dataset de SFT: [https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk](https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk)
- Dataset de DPO (no incluido en el modelo publicado): [https://huggingface.co/datasets/openbmb/UltraFeedback](https://huggingface.co/datasets/openbmb/UltraFeedback)
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
