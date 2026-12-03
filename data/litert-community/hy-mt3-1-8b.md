# litert-community/Hy-MT3-1.8B

## Resumen
Hy-MT3-1.8B es el modelo de traducción multilingüe más pequeño de la familia Hy-MT3 desarrollada por Tencent, publicado originalmente bajo el identificador `tencent/Hy-MT3-1.8B`. Este repositorio concreto, mantenido por la comunidad `litert-community`, redistribuye el modelo en formato LiteRT-LM (`.litertlm`) cuantizado a int8, con el objetivo de ejecutarlo en dispositivos de borde (móviles Android, Macs) mediante el runtime LiteRT-LM de Google.

El modelo es un transformer denso de arquitectura `hunyuan_v1_dense` con 1.79B parámetros, 32 capas, tamaño oculto de 2048, 16 cabezas de consulta y 4 de clave/valor (GQA) con QK-norm, dimensión de cabeza 128, vocabulario de 120.818 tokens y embeddings atados. Cubre 102 idiomas según el recuento del editor y está pensado exclusivamente para traducción, sin capacidades de visión, audio ni modo de razonamiento declarado.

Su relevancia radica en que permite traducción multilingüe de calidad cercana al modelo original (41,13–41,22 chrF++ frente a 41,27 del modelo en float32 sobre 400 segmentos de WMT24++) en hardware de consumo, con velocidades de 26,27–26,82 tokens/s en GPU de un Galaxy S26. La licencia Apache 2.0 facilita su integración comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso `hunyuan_v1_dense` (32 capas, hidden 2048, GQA 16Q/4KV, QK-norm, head_dim 128, embeddings atados) |
| Parametros totales | 1,79B (1.800 millones aprox.) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (prompt + traducción combinados) |
| Tipos de cuantizacion | int8 (capas fully connected y tabla de embeddings); el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | 102 idiomas (según el editor), incluyendo zh, en, es, de, fr, ja, ko, ru, ar, hi, pt, it, entre otros |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM, un único archivo de 1,83 GB / 1.827.115.008 bytes) |

## Arquitectura y entrenamiento
El modelo es un transformer denso decoder-only de la familia Hunyuan, con 32 capas, dimensión oculta de 2048 y atención con grouped-query attention (16 cabezas de consulta, 4 de clave/valor) reforzada con QK-norm. Emplea un vocabulario de 120.818 tokens y embeddings atados entre entrada y salida, lo que reduce el recuento de parámetros hasta los 1,79B. Está especializado en traducción multilingüe y no incorpora mecanismos de mezcla de expertos ni atención lineal.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La versión redistribuida por `litert-community` aplica cuantización int8 a las capas fully connected y a la tabla de embeddings, e incluye firmas de prefill de 128 y 1.024 tokens más una firma de decodificación, junto con el tokenizador y la plantilla de chat. El archivo incorpora metadatos de sesión con valores por defecto de `top_k=20`, `top_p=0.6` y `temperature=0.7`, aunque las pruebas de calidad se realizaron con decodificación greedy (`top_k=1`).

## Capacidades
- Traducción multilingüe entre 102 idiomas, incluyendo pares poco representados como km, my, bo, ug, yue, ceb, war, haw y otros.
- Generación de texto orientada exclusivamente a traducción (no es un modelo de propósito general).
- Ejecución en dispositivo (on-device) mediante LiteRT-LM, con backends CPU y GPU.
- Soporte de plantilla de chat y tokenizador integrados en el archivo `.litertlm`.
- Sin capacidades de visión (`vision: false`).
- Sin capacidades de audio (`audio: false`).
- Sin modo de razonamiento declarado (`thinking: declared: false`, `control: never`).
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.

## Casos de uso
- Traducción en dispositivos Android de gama alta: el archivo int8 se ejecuta en la GPU de un Galaxy S26 (Adreno) y un Pixel 11 Pro (PowerVR) con LiteRT-LM 0.20.0, permitiendo traducción local sin conexión ni envío de datos a la nube.
- Traducción offline en aplicaciones móviles: al ocupar 1,83 GB y funcionar en CPU con 4 hilos, es viable en apps que necesitan traducir texto sin red, con velocidades de 4,99–14,12 tokens/s según dispositivo y backend.
- Traducción de contenidos cortos en producción: con contexto de 4.096 tokens, es adecuado para párrafos, titulares, mensajes y descripciones de producto, no para documentos largos sin troceado.
- Localización de interfaces y textos de aplicaciones: la cobertura de 102 idiomas y la licencia Apache 2.0 permiten integrarlo en pipelines de localización comercial sin restricciones de uso.
- Traducción en el navegador o en aplicaciones de escritorio (Mac): el modelo se ha verificado en CPU de Mac (arm64, macOS 27.0), lo que habilita integraciones en herramientas de escritorio.
- Traducción de mensajería y chats en tiempo real: la plantilla de chat integrada y la baja latencia en GPU (26 tokens/s en Galaxy S26) permiten traducir mensajes individuales por conversación, recomendándose una conversación nueva por cada texto.
- Evaluación de calidad de traducción en idiomas de bajos recursos: útil para investigadores que necesiten un traductor local para lenguas como km, my, bo, ug o ceb sin depender de APIs externas.

## Benchmarks y rendimiento
Calidad de traducción medida con chrF++ (sacrebleu 2.6.0, word order 2) sobre 400 segmentos de WMT24++ (texto inglés de hasta 600 caracteres, 40 por dirección en 10 direcciones, mezcla de noticias, social, literario y habla). El modelo original se ejecutó en Transformers 5.14.1 (float32, 4 hilos); el archivo int8 con LiteRT-LM 0.20.0 (CPU, 4 hilos, motor nuevo por segmento), decodificación greedy hasta 512 tokens.

| Direccion | Modelo original | Ejecucion 1 | Ejecucion 2 | Ejecucion 3 |
|---|---:|---:|---:|---:|
| en → zh_CN | 29,75 | 29,63 | 29,71 | 29,56 |
| en → ja_JP | 28,50 | 28,27 | 28,20 | 28,35 |
| en → de_DE | 53,45 | 53,72 | 53,76 | 53,66 |
| en → fr_FR | 59,17 | 58,43 | 58,65 | 58,19 |
| en → ko_KR | 32,83 | no disponible | no disponible | no disponible |

Media de las 10 direcciones en CPU de Mac: 41,13–41,22 chrF++ para el archivo int8 frente a 41,27 del modelo original en float32. En CPU y GPU de ambos teléfonos, 40 segmentos puntuaron 53,97–54,32 chrF++ frente a 53,33 del modelo original en los mismos 40.

Rendimiento de decodificación tras un prefill de 1.024 tokens:

| Dispositivo | Backend | Tokens/s |
|---|---|---|
| Galaxy S26 (Snapdragon SM8850, Adreno) | GPU | 26,27–26,82 |
| Galaxy S26 | CPU (4 hilos) | 11,59–14,12 |
| Pixel 11 Pro (PowerVR) | GPU | 13,90–14,01 |
| Pixel 11 Pro | CPU (4 hilos) | 4,99–8,42 |

Cada rango abarca tres iteraciones en un mismo proceso, medidas el 2026-11-30.

## Requisitos de hardware
- Tamaño del archivo: 1,83 GB (1.827.115.008 bytes), lo que determina el almacenamiento y la memoria necesarios para cargarlo.
- Memoria para inferencia: no se publica una cifra explícita de VRAM o RAM; el archivo int8 de 1,83 GB más el estado del runtime sugiere un consumo en el orden de 2–3 GB, aunque no está confirmado en la información disponible.
- GPU verificadas: Adreno del Galaxy S26 (SM-S942Q, Snapdragon SM8850) y PowerVR del Pixel 11 Pro, ambas con backend GPU de LiteRT-LM 0.20.0.
- CPU verificadas: Galaxy S26 y Pixel 11 Pro con 4 hilos; Mac arm64 con macOS 27.0.
- No verificado en: ordenadores Linux y Windows, iOS, ninguna NPU, y GPUs Android distintas de las dos citadas.
- Cabe en GPU de consumo: el modelo está diseñado para GPU integradas de móviles de gama alta; no se documenta su comportamiento en RTX 4090, A100 o H100.
- Despliegue: runtime LiteRT-LM (versión mínima 0.20.0), con comando `litert-lm run hy-mt3/Hy-MT3-1.8B_int8.litertlm --backend cpu --top-k 1 --prompt "…"`.
- Latencia y throughput: ver tabla de benchmarks; el rendimiento en GPU móvil (26 tokens/s en Galaxy S26) supera al de CPU (11–14 tokens/s) en el mismo dispositivo.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Hy-MT3-1.8B (este repo, int8) | 1,79B | 4.096 | 102 | Apache 2.0 | `.litertlm`, on-device |
| Hy-MT3-1.8B (original, Tencent) | 1,79B | no disponible | 102 | Apache 2.0 | Pesos originales en Transformers |
| Hy-MT3-7B (misma familia) | 7B | no disponible | 102 | no disponible en la información | Tamaño superior de la familia |
| Hy-MT3-30B-A3B (misma familia) | 30B totales / 3B activos (MoE) | no disponible | 102 | no disponible en la información | Tamaño superior de la familia |

No se dispone de datos de benchmarks comparativos frente a modelos de traducción de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias
- Contexto limitado a 4.096 tokens incluyendo prompt y traducción; los textos más largos deben trocearse.
- Se recomienda una sola conversación por texto: no se ha probado un segundo mensaje dentro de la misma conversación, y las comprobaciones de calidad usaron una conversación nueva por segmento.
- No verificado en Linux, Windows, iOS, NPU ni GPUs Android distintas de Adreno (Galaxy S26) y PowerVR (Pixel 11 Pro).
- Sin capacidades de visión, audio ni razonamiento; no es un modelo de propósito general.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso.
- Riesgo de alucinación y de degradación en pares de idiomas poco representados: los resultados de chrF++ son notablemente más bajos en en→zh_CN (≈29,6) y en→ja_JP (≈28,3) que en en→de_DE (≈53,7) o en→fr_FR (≈58,4).
- No se publica información sobre sesgos del modelo en la información disponible.
- La cuantización int8 puede introducir pequeñas diferencias de calidad frente al modelo original en float32 (41,13–41,22 frente a 41,27 chrF++ en la media de 10 direcciones).
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos del modelo base `tencent/Hy-MT3-1.8B` para confirmar compatibilidad.
- El rendimiento está "en ajuste" según el editor, por lo que las cifras de velocidad pueden cambiar en futuras actualizaciones.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/litert-community/Hy-MT3-1.8B
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
