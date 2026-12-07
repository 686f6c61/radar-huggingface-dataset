# albert1041/Qwen4-35B-A3B-QuinaryLUT-v14

## Resumen

Qwen4-35B-A3B-QuinaryLUT-v14 es una cuantización extrema del modelo MoE Qwen/Qwen4-35B-A3B (Apache-2.0) realizada por el desarrollador independiente albert1041. El checkpoint reduce los 105,8 GiB de pesos en BF16 del modelo original a 10,904 GiB mediante una técnica propietaria denominada QuinaryLUT, que combina cuantización trellis de pares alternos a aproximadamente 2,28 bits por peso (BPW) para los 32,21B de parámetros enrutados del MoE, junto con capas fusionadas en W8A16 y cuantización Q4 por grupos para DeltaNet y lm_head. El resultado es un modelo que, según el autor, cabe en GPUs de 12-16 GB con un consumo activo de VRAM de 11,06 GiB incluyendo caché KV de 36K tokens y decodificación especulativa MTP.

La relevancia de este checkpoint es doble. Por un lado, demuestra que es posible ejecutar un modelo de 57B parámetros totales (con 3,45B parámetros almacenados en safetensors según el repositorio) en hardware de consumo, algo impensable con cuantizaciones convencionales de 4 bits. Por otro lado, introduce innovaciones técnicas específicas para la arquitectura Qwen4, como el tratamiento diferenciado de los mezcladores residuales de 4 flujos (que colapsan si se cuantizan a Q4) y un kernel FlashDecode con codebook Lloyd-Max en registros de warp.

El modelo se distribuye en formato safetensors limpio, sin pickle, y requiere la librería propietaria `quinarylut` (no compatible con vLLM, llama.cpp ni Ollama de forma nativa). La licencia es Apache-2.0, heredada del modelo base, lo que permite uso comercial con las mismas condiciones que el original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con DeltaNet, 4-stream hyper-connections, QSA y MTP nativo (basada en Qwen4-35B-A3B) |
| Parametros totales | 3.455.540.387 (safetensors reportados); el autor declara 57B en el modelo base y 32,21B enrutados en el MoE |
| Parametros activos | No disponible (el modelo base es A3B, pero el autor no desglosa activos en la ficha) |
| Longitud de contexto | Hasta 144.571 tokens en VRAM con 12 GB y 895.440 tokens con 16 GB (con caché KV Q4); ventana nativa no especificada |
| Tipos de cuantizacion | QuinaryLUT trellis ~2,28 BPW (MoE enrutado), W8A16 (HC/QSA/Shared), Q4-g128 (DeltaNet/lm_head), Q4-g32 (MTP nativo), Q4-KV Lloyd-Max para caché |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (zero-pickle, sharded, 10,904 GiB) |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento (PTQ) del Qwen4-35B-A3B, un transformer MoE con 40 capas y 256 expertos por capa, que incorpora DeltaNet (atención lineal), cuatro flujos de hyper-connections residuales, QSA (atención de consulta compartida) y una cabeza MTP (multi-token prediction) nativa de 4 flujos. La cuantización se aplica de forma selectiva: los 32,21B parámetros enrutados del MoE se comprimen con una trellis de pares alternos a tasas entre 1,50 y 2,00 BPW; las capas HC/QSA/Shared se mantienen en W8A16 fusionado para evitar el colapso de PPL que el autor documenta al cuantizarlas a Q4 (de 7,664 a 25,126 PPL); DeltaNet y lm_head usan Q4-g128; y la cabeza MTP nativa usa Q4-g32.

El proceso de calibración es "0-train" (sin reentrenamiento) con un pulido KL Top-64 de 12 pasos en H100 sobre un conjunto balanceado libre de fugas (Wiki-TR + MBPP-TR + GSM8K-TR, sin solapamiento con test). El autor reporta una PPL de WikiText-2 TEST de 7,562 con cabeza Q4, frente a 7,399 con cabeza BF16 y 7,739 del BF16 nativo. La innovación técnica principal es el kernel `qlut_v14_moe.cu` con codebook gaussiano Lloyd-Max de 16 entradas en registros de warp (`__shfl_sync`) y decodificación especulativa EAGLE-3 MTP de 5 pasos, que según el autor logra tokens 100% idénticos al modo B=1.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredadas del modelo base Qwen4-35B-A3B.
- Generación de código: el autor reporta 30/30 en HumanEval ejecutable en vivo con verificación real de Python.
- Razonamiento matemático: 30/30 en GSM8K test con coincidencia numérica exacta.
- Razonamiento de olimpiada: 6/6 en problemas "Hard Olympiad" según verificación ejecutable del autor.
- Codificación multi-turno de contexto largo: 5/5 en escenarios de 17K tokens.
- Recuperación en contexto largo (NIAH): 4/4 en 4K, 8K, 16K y 32K tokens.
- Diálogo multi-turno con estado: 6/6 sin deriva, con recall exacto de turnos previos a 1.350+ tokens.
- Decodificación especulativa MTP nativa con 5 pasos EAGLE-3.
- Modo de pensamiento: el autor indica explícitamente que las evaluaciones se realizan "sin etiquetas think", pero no detalla si el modelo soporta modo thinking nativo.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no documentadas explícitamente, aunque el soporte de contexto largo y MTP las hace plausibles.
- Capacidades multilingües: no disponible.
- Visión y audio: no disponible (el pipeline es text-generation).

## Casos de uso

- Despliegue en GPUs de consumo para generación de código: con 11,06 GiB de VRAM activa, el modelo cabe en una RTX 3060 de 12 GB o RTX 4070, permitiendo autocompletado y generación de funciones Python con verificación ejecutable reportada de 30/30 en HumanEval. Adecuado para desarrolladores individuales que quieren un modelo de 57B en local.
- Asistente de razonamiento matemático en estación de trabajo: los 30/30 en GSM8K y 6/6 en olimpiada con verificación numérica exacta lo hacen apto para tutoría o resolución de problemas paso a paso en entornos sin conexión.
- Análisis de documentos largos: la caché KV Q4 permite hasta 144.571 tokens en 12 GB y 895.440 en 16 GB, útil para resumir o consultar repositorios de código, expedientes o libros completos en una sola pasada.
- Agente de codificación multi-turno: los 5/5 en escenarios de 17K tokens y los 6/6 en diálogo con estado sin deriva permiten mantener conversaciones de depuración o refactorización largas sin perder el hilo.
- Servicio de inferencia de bajo coste en cloud: con 327,5 tok/s en L40S y 152,3 tok/s en L4, el modelo ofrece throughput propio de un modelo mucho mayor con una fracción del coste de VRAM, adecuado para APIs de generación de texto con presupuesto ajustado.
- Investigación en cuantización extrema: el checkpoint y sus kernels documentados (trellis, Lloyd-Max, SHFL-LUT) sirven como referencia reproducible para estudiar los límites de la PTQ en MoE a ~2 BPW.
- Prototipado de recuperación en contexto largo (RAG): los 4/4 en NIAH hasta 32K con velocidades de 205-237 tok/s en L40S lo hacen viable para pipelines RAG con muchos documentos recuperados.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| WikiText-2 TEST PPL (32x512, Q4 head) | 7,562 | vs 7,399 BF16-head y 7,739 BF16 nativo; PTQ 0-train + 12-step KL polish |
| HumanEval ejecutable (30 tareas, MTP) | 30/30 (100%) | Verificación real de Python, greedy, sin etiquetas think |
| GSM8K test (30 tareas, MTP) | 30/30 (100%) | Coincidencia numérica exacta |
| Hard Olympiad | 6/6 | Verificación ejecutable |
| Multi-turn 17K coding | 5/5 | Verificación ejecutable |
| NIAH 4K / 8K / 16K / 32K | 4/4 (100% HIT) | 237,9 / 236,2 / 208,6 / 205,7 tok/s en L40S; 111,9 / 110,3 / 105,6 / 76,7 tok/s en L4 |
| Diálogo multi-turno 6 turnos | 6/6 sin deriva | 224-294 tok/s en L40S; 104-135 tok/s en L4 |
| Throughput L40S (EAGLE-3 math) | 327,5 tok/s | 205,7 tok/s a 32K contexto; 153,2 tok/s en B=1 |
| Throughput L4 (EAGLE-3 coding) | 152,3 tok/s | 79,3 tok/s en B=1; 100% bit-exact (24/24 checks) |
| Delta Q4-KV vs BF16-KV | -0,037 PPL | 3,94x más pequeño, prácticamente sin pérdida |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval completo, GSM8K completo) en la información disponible; los datos anteriores son los reportados por el autor con sus propias metodologías y tamaños de muestra reducidos (30 tareas).

## Requisitos de hardware

- VRAM estimada para inferencia: 11,06 GiB activos con MTP y caché KV Q4 de 36K tokens; pesos totales en GPU 10,904 GiB (10,70 GiB con W8A16 + MTP).
- GPU recomendadas: NVIDIA L40S (327,5 tok/s) y L4 (152,3 tok/s) son las validadas por el autor; como proxies, RTX 4090 (1008 GB/s) y RTX 4070 (504 GB/s) ofrecerían mayor ancho de banda que L4.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB (144.571 tokens en VRAM), RTX 4070 12 GB, RTX 4060 Ti 16 GB y RTX 5060 Ti 16 GB (895.440 tokens).
- Opciones de despliegue: exclusivamente la librería `quinarylut` (motores `V14EngineQwen4` y `V145EngineQwen4`) con kernels CUDA propios; no compatible con vLLM, llama.cpp, Ollama ni TGI según la información disponible.
- Latencia y throughput: 327,5 tok/s en L40S (205,7 tok/s a 32K), 152,3 tok/s en L4; B=1 de 153,2 tok/s (L40S) y 79,3 tok/s (L4); carga en caliente de 0,01 s con `ple_mode="mmap"` y 0,00 GiB de RAM residente en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-QuinaryLUT-v14 | 3,45B en safetensors (57B declarados en base) | Hasta 895K tokens con KV Q4 en 16 GB | QuinaryLUT ~2,28 BPW | Apache-2.0 | Hugging Face, requiere librería propietaria |
| Qwen/Qwen4-35B-A3B (BF16) | 57B totales | No disponible | BF16 (105,8 GiB) | Apache-2.0 | Hugging Face, requiere GPU de 80 GB+ |
| Qwen4-35B-A3B-QuinaryLUT-v15 (Experimental) | No disponible | No disponible | QuinaryLUT extrema (7,53 GiB) | Apache-2.0 | Hugging Face, rama de investigación para 8 GB |

No se dispone de datos de benchmarks comparables de otras cuantizaciones del mismo modelo base (por ejemplo, GPTQ, AWQ o GGUF) en la información proporcionada, por lo que la comparativa de rendimiento se limita a los datos del propio autor frente al BF16 nativo (PPL 7,562 vs 7,739).

## Limitaciones y advertencias

- Los benchmarks reportados usan muestras muy reducidas (30 tareas en HumanEval y GSM8K, 6 en olimpiada) y metodologías propias del autor; no equivalen a los conjuntos completos estándar.
- La cuantización a ~2,28 BPW introduce degradación medible (PPL 7,562 frente a 7,399 del BF16-head) y el autor documenta un "acantilado de sensibilidad" en los mezcladores residuales de 4 flujos que colapsa la PPL si se cuantizan incorrectamente; márgenes de error en dominios no evaluados son plausibles.
- El modelo requiere la librería `quinarylut` y kernels CUDA propios; no es compatible con el ecosistema estándar (vLLM, llama.cpp, Ollama, TGI), lo que limita su integración en producción y añade dependencia de un único mantenedor.
- Riesgo de alucinación inherente al modelo base, no evaluado específicamente en la información disponible.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe más allá del inglés de los benchmarks.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el checkpoint cuantizado; conviene verificar la licencia del modelo base Qwen4-35B-A3B antes de desplegar.
- El repositorio tiene 0 likes y 967 descargas en el momento de la consulta, con fecha de creación de diciembre de 2026; es un artefacto reciente y poco validado por la comunidad.
- El tamaño reportado en safetensors (3,45B parámetros) no coincide con los 57B declarados en la model card; esta discrepancia debe tenerse en cuenta al planificar recursos.

## Enlaces

- Hugging Face: https://huggingface.co/albert1041/Qwen4-35B-A3B-QuinaryLUT-v14
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de la librería y kernels: https://github.com/AlbertCodex/quinarylut
- Rama experimental v15: https://huggingface.co/albert1041/Qwen4-35B-A3B-QuinaryLUT-v15
