# balllvin/Nanbeige4.3-3B-Abliterated-Arete-QAD

## Resumen

Nanbeige4.3-3B Abliterated Arete QAD es una destilación con conciencia de cuantización (QAD) del modelo base balllvin/Nanbeige4.3-3B-Abliterated-Arete, publicada por el usuario balllvin. El objetivo es que el modelo funcione en cuantización de 4 bits (pesos Q4_K_M y caché KV de 4 bits) con una pérdida mínima de fidelidad respecto al profesor en BF16, algo especialmente problemático en esta arquitectura porque Nanbeige4.3-3B es un transformer con bucles (looped transformer): sus 22 capas físicas se recorren dos veces, dando 44 capas lógicas, de modo que el error de cuantización se acumula a lo largo del bucle.

El modelo se distribuye en safetensors BF16 (7,77 GiB) con el tokenizador oficial de 166.144 tokens, además de builds GGUF verificados (Q4_K_M, Q6_K, Q8_0) y un build MLX complementario en otro repositorio. Está pensado para ejecutarse en GPUs de 8 GB de VRAM y en portátiles Apple Silicon, con soporte de hasta 256K de contexto mediante KV en nvfp4 en el motor nativo del autor.

La relevancia actual radica en que demuestra que la destilación QAD puede recuperar buena parte de la fidelidad perdida por la cuantización agresiva en arquitecturas con capas recicladas, un caso donde la cuantización ingenua degrada notablemente la coincidencia top-1 con BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (22 capas físicas recorridas dos veces, 44 capas lógicas) |
| Parametros totales | 4.169.800.704 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 256K con KV nvfp4 en el motor nativo; 64K-96K en 8 GB de VRAM con KV de 4 bits; 32K en 8 GB con Q6_K |
| Tipos de cuantizacion | GGUF Q4_K_M, Q6_K, Q8_0; MLX mixto 4/6 bits (g64, 4.919 bpw); KV q4_0, nvfp4 y f16 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16), GGUF, MLX |

## Arquitectura y entrenamiento

El modelo parte de Nanbeige4.3-3B, un transformer con mecanismo de bucle que reutiliza 22 capas físicas en dos pasadas (44 capas lógicas). Sobre esa base se aplicó una ablación (abliterated) y posteriormente una destilación con conciencia de cuantización (QAD) de 3,15 millones de tokens y 192 pasos de optimizador, con pérdida KL sobre el vocabulario completo contra el profesor BF16 congelado (balllvin/Nanbeige4.3-3B-Abliterated-Arete).

El entrenamiento QAD apunta simultáneamente a pesos de 4 bits y caché KV de 4 bits, con el objetivo de que el modelo se ejecute en Q4_K_M con KV q4_0 o nvfp4. Los datos de evaluación son WikiText-24 (24 secuencias de 512 tokens) y un conjunto de contexto largo multidominio (16 secuencias de 2.048 tokens) disjunto del entrenamiento. No se detalla la composición del dataset de destilación ni si hubo etapas adicionales de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento y respuesta multi-turno con ventanas de contexto largas (hasta 256K con KV nvfp4).
- Ejecución eficiente en cuantización de 4 bits con fidelidad mejorada mediante QAD.
- Compatibilidad con endpoints estilo OpenAI (etiqueta endpoints_compatible) y servidores llama.cpp (`--jinja`).
- Soporte de decodificación especulativa DFlash2 en el motor nativo del autor.
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Asistente conversacional local en portátiles Apple Silicon: el build Q4_K_M (2,40 GiB) con el motor Metal del autor alcanza 184,85 tok/s con concurrencia 1 y 568,9 tok/s por HTTP con concurrencia 32, lo que permite servir un chatbot personal con baja latencia.
- Despliegue en GPU de 8 GB (RTX 3060/4060, RX 580): el Q4_K_M cabe con contexto de 64K a 96K usando KV de 4 bits, adecuado para resúmenes de documentos largos o análisis de conversaciones extensas en equipos de gama media.
- Procesamiento de contexto largo en chino e inglés: con KV nvfp4 hasta 256K en 20,7 GB, sirve para tareas de recuperación de información y preguntas sobre corpus extensos en ambos idiomas.
- Integración en pipelines de inferencia con llama.cpp: el GGUF Q4_K_M funciona con `llama-server -fa 1 -ctk q4_0 -ctv q4_0`, lo que facilita su inclusión en servicios existentes compatibles con la API de OpenAI.
- Investigación sobre cuantización: el repositorio incluye pesos BF16 maestros QAD y métricas de paridad frente al profesor, útil para estudiar el impacto de QAD en arquitecturas con bucles.
- Evaluación comparativa de motores de inferencia: los datos de rendimiento del motor nativo (Vulkan para RX 580, Metal para Apple Silicon) y de llama.cpp permiten comparar throughput y perplejidad entre backends.
- Prototipado en MLX: el build MLX mixto 4/6 bits (2,41 GiB) permite ejecutar el modelo con `mlx-lm` en Mac con 2,81 GB de RAM usando KV de 4 bits (g32), adecuado para pruebas rápidas de aplicaciones.

## Benchmarks y rendimiento

Los resultados publicados comparan la coincidencia top-1 y la divergencia KL frente al profesor BF16 congelado antes y después de QAD (3,15M tokens):

| Conjunto y modo | Top-1 pre-QAD | Top-1 post-QAD | Delta | KL pre-QAD | KL post-QAD | Reducción KL |
|---|---:|---:|---:|---:|---:|---:|
| WikiText-24, W4_K_M + Q4_0 KV | 74,08 % | 79,88 % | +5,80 pp | 0,2941 | 0,1789 | 39,2 % |
| Contexto 2.048 tokens, W4_K_M + Q4_0 KV | 72,72 % | 77,64 % | +4,92 pp | 0,5040 | 0,3284 | 34,8 % |

Perplejidad en llama.cpp (`-fa on -ctk q4_0 -ctv q4_0`) sobre WikiText-24:

| Configuración | Perplejidad WT24 |
|---|---:|
| Q4_K_M + q4_0 KV pre-QAD | 30,7125 |
| Q4_K_M + q4_0 KV post-QAD | 24,2704 |
| Q4_K_M + f16 KV post-QAD | 24,3284 |
| Q8_0 + f16 KV (referencia) | 23,7129 |
| Q6_K + KV de 4 bits | 24,15 |
| Q4_0 simétrico (no recomendado) | 30,63 |

La perplejidad con Q4_K_M + q4_0 KV baja un 21,0 % tras QAD y queda un 2,35 % por encima de la referencia Q8_0 + f16 KV.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa 2,40 GiB de pesos; Q6_K, 3,19 GiB; Q8_0, 4,13 GiB; BF16, 7,77 GiB. Con KV de 4 bits cabe en 8 GB de VRAM con contexto de 64K a 96K (Q4_K_M) o 32K (Q6_K).
- GPU recomendadas: RTX 3060/4060 y portátiles de 8 GB para Q4_K_M; AMD RX 580 de 8 GB mediante el motor Vulkan del autor; GPUs de 12+ GB para Q8_0.
- Apple Silicon: Q4_K_M con Metal 4 NAX alcanza 184,85 tok/s (C=1), 568,9 tok/s por HTTP (C=32) y 733,7 tok/s en prefill de 32K; KV nvfp4 hasta 256K en 20,7 GB. Con `mlx-lm` y KV de 4 bits (g32), 58,13 tok/s (C=1) en 2,81 GB de RAM.
- AMD RX 580: 36,4 tok/s (C=1) con el motor Vulkan del autor.
- Opciones de despliegue: llama.cpp/llama-server, `mlx-lm` (build MLX), motor nativo Balllvin/nanbeige-infer (Metal y Vulkan) y transformers con pesos BF16.
- Latencia y throughput: los valores anteriores son los únicos publicados; no hay datos de latencia por petición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización objetivo | Licencia | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B Abliterated Arete QAD (este) | 4,17B | Hasta 256K (nvfp4) | Q4_K_M + KV 4 bits | Apache 2.0 | QAD específico para arquitectura con bucles; PPL WT24 24,27 con KV 4 bits |
| balllvin/Nanbeige4.3-3B-Abliterated-Arete (profesor) | 4,17B | no disponible | BF16 | Apache 2.0 | Referencia BF16; sin QAD, la cuantización 4+4 bits degrada top-1 a 74,08 % |
| balllvin/Nanbeige4.3-3B-Abliterated-Arete-QAD-MLX | 4,17B | no disponible | MLX 4/6 bits (g64) | Apache 2.0 | Build MLX del mismo QAD; 2,41 GiB, 58,13 tok/s en Mac |

No se dispone de comparativas con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La coincidencia top-1 con BF16 no alcanza el 97 %: 44 capas apiladas con KV simétrico de 4 bits imponen un techo de aproximadamente 81,4 % incluso con BF16 + KV4.
- El uso de pesos Q4_0 simétricos (no coincidentes con el mapa de tensores Q4_K_M usado en QAD) degrada la perplejidad a 30,63; debe usarse Q4_K_M.
- El modelo está ablacionado, lo que puede eliminar salvaguardas de seguridad del modelo original; no se documenta el alcance de la ablación ni sus efectos sobre sesgos.
- Solo se declaran inglés y chino; el rendimiento en otros idiomas no está evaluado.
- Riesgo de alucinación no cuantificado en la información disponible; no hay benchmarks de razonamiento, código o matemáticas.
- El modelo requiere código personalizado (`custom_code`) en transformers y los motores nativos son mantenidos por el autor del repositorio, sin garantías de soporte.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de cambios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/balllvin/Nanbeige4.3-3B-Abliterated-Arete-QAD
- Modelo base: https://huggingface.co/balllvin/Nanbeige4.3-3B-Abliterated-Arete
- Build MLX: https://huggingface.co/balllvin/Nanbeige4.3-3B-Abliterated-Arete-QAD-MLX
- Motor de inferencia nativo: https://github.com/Balllvin/nanbeige-infer
- Motor Metal (mac): https://github.com/Balllvin/nanbeige-infer/tree/main/mac
- Motor Vulkan (pc): https://github.com/Balllvin/nanbeige-infer/tree/main/pc
