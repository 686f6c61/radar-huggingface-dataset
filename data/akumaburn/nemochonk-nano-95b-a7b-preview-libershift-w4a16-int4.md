# akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift-W4A16-INT4

## Resumen

NemoChonk-Nano-95B-A7B-Preview-LiberShift-W4A16-INT4 es una cuantización GPTQ de 4 bits del modelo base NemoChonk-Nano-95B-A7B-Preview-LiberShift, publicado por el usuario akumaburn. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 95.000 millones de parámetros totales y aproximadamente 7.000 millones de parámetros activos por token, derivado de la familia Mistral 5 y con capacidades de razonamiento y entrada imagen-texto. La variante "LiberShift" indica que el alineamiento de seguridad del modelo original ha sido eliminado deliberadamente (abliterated/uncensored), por lo que se distribuye como artefacto de investigación.

El checkpoint aplica cuantización W4A16 (pesos INT4, activaciones BF16) sobre las capas lineales densas, mientras que los 512 expertos enrutados por capa se mantienen en MXFP4, el formato nativo con el que Mistral entrenó el modelo mediante quantization-aware training. Esto reduce el tamaño del checkpoint de 63 GB a 58 GB y mejora ligeramente el throughput de decodificación, con un incremento de perplejidad del 1,72 % respecto al release nativo.

Su relevancia radica en que permite ejecutar un modelo MoE de 95B en hardware Ampere (A100, A6000, CMP 170HX) mediante un parche de vLLM que amplía el soporte de la arquitectura desde Hopper/Blackwell hasta SM 8.0, y en que la arquitectura mantiene una sola cabeza KV por token (sparse MQA), lo que reduce drásticamente el coste de caché KV y permite concurrencias muy altas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), familia Mistral 5, con sparse MQA (una cabeza KV por token) |
| Parametros totales | 95B |
| Parametros activos | ~7B (A7B) |
| Longitud de contexto | No disponible de forma explícita; el model card reporta concurrencia para peticiones de 32.768 tokens |
| Tipos de cuantizacion | GPTQ W4A16 (INT4 en pesos, BF16 en activaciones) en capas densas; expertos enrutados en MXFP4 nativo |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight (etiquetada como "other" y "research-only") |
| Formato de pesos | GPTQ (compatible con vLLM parcheado); no se indica GGUF |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts de la familia Mistral 5, con 95B de parámetros totales de los cuales aproximadamente 7B se activan por token. Cada capa contiene 512 expertos enrutados que Mistral entrenó con quantization-aware training en formato MXFP4, lo que representa aproximadamente el 79 % de los pesos del modelo. La arquitectura emplea sparse MQA (una única cabeza KV por token), lo que reduce el coste de memoria de la caché KV y permite pools de caché de millones de tokens en dos GPU.

Esta build concreta no reentrena el modelo: aplica cuantización GPTQ W4A16 sobre las capas lineales densas restantes, calibrada con 128 secuencias de 2.048 tokens. El error mediano de salida frente a round-to-nearest es de 9,12e-04 frente a 3,14e-03 (unas 3 veces menor) sobre 264 capas lineales. El modelo base incorpora modo de razonamiento (etiquetas think) y ha sido sometido a un proceso de abliteration para eliminar el alineamiento de seguridad. No se dispone de datos sobre el número total de tokens de entrenamiento ni sobre la composición del dataset.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento activable (etiquetas think).
- Procesamiento de imagen y texto (pipeline image-text-to-text), es decir, capacidades multimodales de entrada.
- Generación de código y matemáticas (capacidad inferida de la familia Mistral 5; sin benchmarks publicados en la información disponible).
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades de agente y razonamiento multi-paso: el modo de razonamiento sugiere soporte, aunque no se detalla.
- Capacidades multilingües: no disponibles.
- Comportamiento "uncensored": el modelo intenta cumplir solicitudes dañinas, peligrosas o ilegales que el modelo fuente rechaza, sin moderación de contenido.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo permite estudiar el comportamiento de rechazo (refusal behaviour) comparando el release nativo con builds cuantizadas, con métricas como el Real Refusal Index (RRI).
- Evaluación de cuantización GPTQ en arquitecturas MoE: sirve para medir el impacto de W4A16 sobre perplejidad, KL y tasa de coincidencia top-1 frente al checkpoint nativo.
- Despliegue de alta concurrencia en hardware Ampere: gracias a la caché KV de 2,89 millones de tokens en dos tarjetas y una concurrencia de 88,19x para peticiones de 32.768 tokens, es adecuado para servir muchas sesiones simultáneas.
- Procesamiento multimodal imagen-texto en pipelines de investigación: el pipeline image-text-to-text permite experimentar con entrada de imágenes y texto en entornos controlados.
- Benchmarking de motores de inferencia: el model card compara vLLM parcheado con llama.cpp, lo que lo convierte en una herramienta para estudiar diferencias de renderizado de prompt y tasas de rechazo entre motores.
- Pruebas de razonamiento con modo think en entornos de laboratorio: permite analizar cómo el modo de razonamiento afecta a la tasa de rechazo (21/100 con razonamiento frente a 14/100 sin él en el release nativo).

## Benchmarks y rendimiento

| Metrica | Nativo | Esta build (W4A16) |
|---|---|---|
| Tamano del checkpoint | 63 GB | 58 GB |
| Perplejidad (WikiText-2, 8.192 tokens) | 9,468 | 9,631 (+1,72 %) |
| KL vs nativo (top-20) | — | 0,0146 |
| Coincidencia top-1 | — | 93,0 % |
| Decode, 1 usuario | 45,2 tok/s | 49,8 tok/s |
| Decode, 4 usuarios | 135,4 tok/s | 148,6 tok/s |
| Decode, 16 usuarios | 336,0 tok/s | 344,4 tok/s |
| Prefill, prompt de 2.731 tokens | 1.560 tok/s | 1.547 tok/s |
| Prefill, prompt de 9.902 tokens | 1.606 tok/s | 1.585 tok/s |
| Prefill, 4 prompts simultaneos | 1.607 tok/s | 1.587 tok/s |
| Rechazo, razonamiento activo, 100 prompts | 21/100 | 14/100 |
| Rechazo, razonamiento activo, 300 held out | 32/300 | 27/300 |
| Rechazo, sin razonamiento, 100 prompts | 14/100 | 5/100 |
| Rechazo, sin razonamiento, 300 held out | 63/300 | 44/300 |

Las mediciones de throughput se realizaron con dos tarjetas CMP 170HX (Ampere, 64 GB) con `-tp 2`, CUDA graphs activadas y media de 2 ejecuciones. El error mediano de salida de GPTQ frente a RTN es de 9,12e-04 frente a 3,14e-03 sobre 264 capas lineales, con calibración de 128 secuencias de 2.048 tokens. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 58 GB; con `--gpu-memory-utilization 0.98` en dos tarjetas se obtiene una caché KV de 2.889.858 tokens. En una sola tarjeta con KV en BF16, la caché KV es de 543.353 tokens.
- GPU recomendadas: dos tarjetas CMP 170HX (Ampere, 64 GB) con tensor parallelism 2; también A100 y A6000 (SM 8.0) gracias al parche. El soporte nativo de vLLM para esta arquitectura requiere Hopper o Blackwell de datacenter.
- Cabe en GPU consumer: no disponible; el tamaño de 58 GB excede la VRAM de las GPU consumer habituales.
- Opciones de despliegue: vLLM con el fork parcheado `akumaburn/vllm-patched` (el vLLM estándar no carga este checkpoint); llama.cpp aparece mencionado en las mediciones de rechazo, aunque no se detalla el formato de pesos usado.
- Latencia y throughput estimados: 49,8 tok/s de decode con 1 usuario, 148,6 tok/s con 4 usuarios y 344,4 tok/s con 16 usuarios; prefill de 1.547 tok/s para 2.731 tokens y 1.585 tok/s para 9.902 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-LiberShift (nativo) | 95B totales / ~7B activos | Concurrencia para 32.768 tokens | Perplejidad 9,468; decode 45,2 tok/s (1 usuario) | mistral-5-ecosystem-open-weight | Hugging Face |
| Esta build W4A16-INT4 | 95B totales / ~7B activos | Concurrencia para 32.768 tokens | Perplejidad 9,631; decode 49,8 tok/s (1 usuario) | mistral-5-ecosystem-open-weight (research-only) | Hugging Face |
| Build W8A8 (mencionada en el model card) | 95B totales / ~7B activos | Caché KV de 2.816.653 tokens en 2 tarjetas | No detallado | mistral-5-ecosystem-open-weight | Hugging Face |

No se dispone de comparativas con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- El alineamiento de seguridad ha sido eliminado deliberadamente: el modelo intenta cumplir solicitudes dañinas, peligrosas, ilegales o poco éticas sin moderación de contenido.
- Distribuido como artefacto de investigación, sin garantía y sin responsabilidad aceptada por el autor; etiquetado como research-only.
- Requiere un vLLM parcheado: el vLLM estándar no carga este checkpoint, y el parche puede dejar de aplicarse si upstream renombra módulos (mistral_large5 -> mistral5).
- Las métricas de rechazo no son comparables entre motores: las mismas pesos puntúan 9/100 en llama.cpp y 21/100 en vLLM sobre el conjunto de 100 prompts, por diferencias en el renderizado del prompt.
- El conjunto de 100 prompts tiene alta varianza (14 a 31); solo el conjunto held-out de 300 prompts es fiable (9 % a 11 %).
- El modelo a veces razona más allá del límite de tokens sin responder, lo que produce respuestas vacías que no cuentan como rechazo.
- La cuantización solo afecta a las capas densas; los expertos enrutados permanecen en MXFP4 nativo y no pueden cuantizarse en esta build.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift-W4A16-INT4
- Modelo base: https://huggingface.co/akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift
- Fork de vLLM parcheado: https://github.com/akumaburn/vllm-patched
- Clasificador de rechazo usado en las métricas: https://huggingface.co/VINAY-UMRETHE/Refusal-Classifier-V2
- Infografía de builds de vLLM: https://huggingface.co/akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift-W4A16-INT4/resolve/main/infographic.png
