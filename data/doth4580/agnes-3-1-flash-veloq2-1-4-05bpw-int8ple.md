# doth4580/Agnes-3.1-Flash-VeloQ2.1-4.05bpw-int8ple

## Resumen

Agnes-3.1-Flash-VeloQ2.1-4.05bpw-int8ple es un paquete de cuantización «todo en uno» publicado por doth4580 sobre el modelo base Agnes-AI/Agnes-3.1-Flash. El modelo original es un transformer híbrido recurrente con bloques GDN (recurrentes), atención dispersa global QSA, 48 capas con un bloque intermedio repetido tres veces, hiper-conexiones de 4 flujos y un MoE SwiGLU de 256 expertos con top-8, además de una memoria PLE de n-gramas por capa (160.003.584 × 128) y un borrador especulativo MTP.0 incorporado.

La aportación de esta variante es la cuantización VeloQ2.1: reduce el modelo de 118,51 GiB en BF16 a 41,69 GiB en disco (2,84× menor) mediante deduplicación de las capas repetidas (de 48 a 40 capas físicas con `layer_alias_map`), MoE en trellis TFP5 a 4,0676 bpw, columna vertebral no-MoE mantenida en BF16/FP32 y la tabla PLE en INT8+FP16 con grupos de 64 (44,36 dB de SNR). El resultado está pensado para ejecutarse íntegramente en memoria en una única GPU de 128 GB (DGX Spark / GB10) con contexto de 256K y escalado por tensor/pipeline/expert parallelism.

Es relevante ahora porque demuestra que es posible comprimir un modelo multimodal de 63,62B parámetros almacenados a menos de 45 GB sin degradar gravemente la calidad (99,43 % de aceptación en la cuantización conjunta), abriendo la inferencia de modelos de esta escala a hardware de escritorio profesional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido recurrente-GDN + atención dispersa global QSA, 48 capas con bloque intermedio repetido 3×, hiper-conexiones de 4 flujos, MoE SwiGLU de 256 expertos top-8 |
| Parámetros totales | 63,62B almacenados en BF16 (3.325.242.003 parámetros de pesos en metadatos del Hub; incluye tabla PLE) |
| Parámetros activos | No disponible |
| Longitud de contexto | 1M posiciones máximas (1.048.576); 256K recomendado en GB10 con 32 carriles concurrentes |
| Tipos de cuantización | VeloQ2.1 TFP5 (4,0676 bpw efectivos), INT8+FP16 grupo 64 para PLE, BF16/FP32 para columna vertebral no-MoE |
| Idiomas soportados | en, zh, code |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (custom code, contenedores TFP5 v5 con tablas LUT `pw_v5_tables.bin`, `ple_ngram_int8.bin`, `shard_hashes.json`) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida que combina capas recurrentes GDN con atención dispersa global QSA y un bloque intermedio de 4 capas (3× GDN + 1× QSA) que se ejecuta tres veces seguidas (L16..19, L20..23 y L24..27), lo cual genera 8 capas duplicadas byte a byte en BF16. Sobre esa columna vertebral se añaden 256 expertos SwiGLU con top-8, hiper-conexiones de 4 flujos, una tabla de embeddings por n-gramas PLE de 160.003.584 filas por 128 dimensiones y un borrador especulativo MTP.0 integrado para decodificación especulativa.

La cuantización VeloQ2.1 aplica calibración Hessiana multipaso sobre las 3 pasadas del bloque repetido, agrega los Hessianos de entrada (H16+k + H20+k + H24+k), eleva el límite global QSA de L19 a 4,3438 bpw y replaya la trayectoria cuantizada antes de calibrar L28..47 y MTP.0. El MoE enrutado se cuantiza con Viterbi de dos pasadas L=16, `CMPQ` con `cmpq_lambda = 0.05`, absorción de permutación de signos GHA (arXiv:2612.01389) y calibración sobre FragCal-DC (384 × 1024 tokens, descontaminado). Los expertos se almacenan en 41 contenedores TFP5 v5 verificados con XXH64 y la tabla PLE usa INT8 con escalas FP16 por grupo de 64 (132 B/fila, pulido MSE de 3 puntos). No se indica en la información disponible si hubo RLHF o DPO durante el entrenamiento del modelo base.

## Capacidades

- Generación de texto multimodal: entrada image-text-to-text (pipeline declarado en el Hub).
- Razonamiento multi-paso y seguimiento de instrucciones en inglés y chino.
- Generación de código (etiqueta `code` en idiomas soportados).
- Decodificación especulativa nativa gracias al borrador MTP.0 incluido en el paquete.
- Contexto largo de hasta 1M posiciones, con 256K operativo en GB10.
- Ejecución concurrente en 32 carriles VMM con 48 ranuras de estado recurrentes GDN y KV QSA independientes.
- Soporte multi-topología (TP=2,3,4,6,8) con hashes SHA-256 de segmentos precalculados.
- Soporte de agentes y tool calling: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos con imágenes: el contexto de hasta 1M posiciones permite procesar manuales, contratos o expedientes completos con figuras y tablas en una sola pasada, evitando técnicas de chunking y RAG complejas.
- Asistentes de código en producción: el soporte de chino e inglés más la etiqueta `code` permite generar y revisar código en repositorios bilingües; el borrador MTP.0 reduce la latencia en barras de autocompletado interactivas.
- Despliegue en estaciones DGX Spark / GB10: al caber completamente en memoria (41,69 GiB en disco, 23,7 s de arranque en caliente), es adecuado para prototipado en equipos de escritorio profesionales sin necesidad de clústeres H100.
- Atención al cliente multi-turno de alto contexto: 256K tokens activos y 32 carriles concurrentes permiten atender conversaciones largas con historial completo en paralelo en un único nodo.
- Investigación en cuantización de modelos MoE: la ficha técnica y los scripts de calibración permiten reproducir y comparar esquemas (TFP5, CMPQ, JointQ) frente a NVFP4 o FP8 en una arquitectura real de 63B parámetros.
- Reparto en inferencia especulativa de baja latencia: el paquete incluye el borrador MTP.0 ya cuantizado, por lo que se puede activar aceptación especulativa sin cargar pesos adicionales.
- Evaluación multilingüe EN/ZH: útil para prototipos de traducción técnica o atención al cliente bilingüe con soporte de imágenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos medidos corresponden a la telemetría de cuantización:

| Métrica | Resultado | Notas |
|---|---|---|
| H_SNR medio | 28,03 dB | Rango 26,66–32,29 dB en 40 pasos únicos + MTP.0 |
| W_SNR medio | 22,62 dB | Rango 22,13–24,32 dB; mínimo global 18,08 dB |
| Aceptación JointQ | 99,43 % | Viterbi L=16 dos pasadas |
| Bitrate MoE enrutado | 4,0676 bpw | base rx2=8 + rx2=10 quirúrgico + elevación L19 |
| Deduplicación del bloque repetido | 48 → 40 capas físicas | Ahorro de 3,12 GiB en disco y VRAM |
| Precisión columna vertebral no-MoE | 100 % BF16/FP32 | 11 shards, 1.256 tensores, 6,19 GiB |
| SNR global tabla PLE | 44,36 dB | 19,67 GiB frente a 40,82 GiB en BF16 |
| Throughput single-stream | ~56–80 tok/s | T=0,7, 48 pasos recurrentes + MTP.0 en GB10 |
| Arranque en caliente | 23,7 s | TP=1 en DGX Spark / GB10 |

## Requisitos de hardware

- VRAM estimada: 41,69 GiB (44,76 GB) en disco e íntegramente residente en memoria; requiere GPU con ≥ 48 GB reales para inferencia sin offload.
- GPU recomendadas: NVIDIA DGX Spark / GB10 con 128 GB (TP=1, validado), configuraciones multi-GPU H100/A100 escalando TP=2, 3, 4, 6 u 8.
- No cabe en GPU de consumo (RTX 4090 de 24 GB) sin cuantización adicional no incluida en este paquete.
- Opciones de despliegue: VeloEngine / veloGB10 (runtime propietario del autor). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: ~56–80 tok/s en decodificación con muestreo T=0,7 y decodificación especulativa activa en GB10; arranque en caliente 23,7 s.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar con modelos de la misma categoría (misma arquitectura híbrida recurrente-MoE y mismo tamaño 63B). Las alternativas más cercanas serían otros modelos MoE multilingües de ~60-70B (por ejemplo Mixtral-8x22B o DeepSeek-V3-Lite), pero no se han proporcionado sus métricas en esta búsqueda, por lo que la comparativa cuantitativa queda como **no disponible**.

## Limitaciones y advertencias

- El modelo base declara únicamente inglés, chino y código; no se garantiza calidad en otros idiomas (incluido el castellano).
- La cuantización TFP5 a 4,0676 bpw reduce la fidelidad de los expertos MoE (W_SNR medio 22,62 dB, mínimo global 18,08 dB); conviene validar tareas sensibles antes de producción.
- La licencia Apache 2.0 del modelo base cubre los pesos heredados; sin embargo, el formato VeloQ2.1 y los contenedores TFP5 v5 son custom code del autor, por lo que la compatibilidad con software de terceros (vLLM, TGI, llama.cpp) no está garantizada.
- El tamaño de contexto de 1M posiciones es el máximo del modelo, pero la ejecución documentada en GB10 se limita a 256K con 32 carriles concurrentes; los rangos mayores pueden no caber en memoria.
- La cuantización se calibró sobre FragCal-DC (384 × 1024 tokens descontaminados); dominios muy aleatorios pueden presentar mayor error de cuantización que el reportado.
- No se han publicado métricas de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, por lo que la calidad efectiva no puede compararse directamente con otros modelos.
- Riesgo de alucinación no medido en la información disponible; en modelos MoE cuantizados a 4 bpw suele aumentarse, por lo que se recomienda evaluación específica.
- Se declara soporte de tool calling / function calling como «no disponible»; no conviene asumir esa capacidad sin verificación directa.

## Enlaces

- Hugging Face: https://huggingface.co/doth4580/Agnes-3.1-Flash-VeloQ2.1-4.05bpw-int8ple
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.1-Flash
- Paper GHA: https://arxiv.org/abs/2612.01389
- Paper complementario: https://arxiv.org/abs/2612.02036
