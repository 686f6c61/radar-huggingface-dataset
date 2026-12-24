# canada-quant/GLM-5.4-Hopper-W4A8-MXFP8Src

## Resumen
GLM-5.4-Hopper-W4A8-MXFP8Src es una cuantización de precisión reducida del modelo zai-org/GLM-5.4, elaborada por Canada Quant Labs Inc. (CQL), que lo destina a GPUs NVIDIA Hopper (SM90a), tanto sobre 8x H100 de 80 GB como sobre 8x H200 de 141 GB. El modelo base es un MoE multimodal de 754.000 millones de parámetros con arquitectura LoopLM, capacidades de entrada de imagen y texto y una ventana de contexto declarada de 1 millón de tokens. Esta variante parte de la publicación oficial MXFP8 y cuantiza los expertos enrutados de las 76 capas MoE a MXFP4 E2M1 de grupo 32 (W4A8, activaciones FP8), mientras mantiene en FP8 por bloques de 128 las proyecciones de atención, índice, MLP denso y expertos compartidos, y en BF16 los 892 tensores restantes: norma, embeddings, lm_head, router gates y los 24 bloques del codificador de visión.

El resultado es el tier más compacto de la suite Hopper de CQL, con 384,2 GiB de pesos (~51,37 GiB por GPU en 8x H100), lo que deja más espacio para caché KV y mejora el decodificado en un solo flujo. La model card reporta 135,2 tok/s en 8x H200 y 125,8 tok/s en 8x H100 en decodificado de un solo flujo, así como 1.012.125 tokens de contexto en la prueba de aguja en un pajar (NIAH) sobre 8x H200.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal LoopLM (106 ranuras efectivas con loop_cycles=2 sobre 78 capas físicas) |
| Parametros totales | 754.000 millones (según model card: "754B multimodal LoopLM MoE") |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 de tokens (verificado con NIAH de 1.012.125 tokens en 8x H200) |
| Tipos de cuantizacion | MXFP4 E2M1 (grupo 32, W4A8) en expertos enrutados; FP8 E4M3 por bloques de 128 (W8A8) en atención, índice, MLP denso y expertos compartidos; BF16 en 892 tensores (norma, embeddings, lm_head, gates, visión) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (compatible con librería vllm, compressed-tensors) |

## Arquitectura y entrenamiento
Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. La model card de esta cuantización describe GLM-5.4 como un MoE multimodal LoopLM de 754.000 millones de parámetros con 78 capas físicas que, bajo loop_cycles=2, ejecuta 106 ranuras de cálculo. El modelo combina un cuerpo troncal de 75 capas MoE más una capa MTP (Multi-Token Prediction, capa 78), y un codificador de visión de 24 bloques con un merger asociado. En total, 76 capas MoE incluyen la capa MTP.

La cuantización aplica MXFP4 E2M1 con UE8M0 a las 58.368 proyecciones de expertos enrutados (coseno medio 0,993070, mínimo 0,991947, sin valores no finitos), FP8 E4M3 por bloques de 128 a las 676 proyecciones de atención, índice, MLP denso (capas L0-L2) y expertos compartidos (coseno medio 0,999663, mínimo 0,999582), y mantiene en BF16 el resto de parámetros (892 tensores). Según la model card, la verificación del enrutado de kernels de vllm/vllm-openai:glm54 confirma que las 75 capas MoE del troncal más la capa MTP (78) usan HummingGroupedExperts (pesos float4e2m1, activaciones float8_e4m3fn), 510 lineales del troncal y 8 de la MTP usan FlashInferFp8DeepGEMMDynamicBlockScaledKernel, y 218 lineales del troncal y 5 de la MTP (visión, gates, embeddings, cabeza) se ejecutan sin cuantizar en bfloat16.

## Capacidades
- Generación de texto y razonamiento en modo de esfuerzo configurable (low, high, max), con un presupuesto de salida de hasta 131.072 tokens en las pruebas verificadas.
- Generación de código y resolución de programas (HumanEval, GSM8K, AIME 2025).
- Multimodal de entrada texto-imagen (pipeline image-text-to-text), con codificador de visión de 24 bloques preservado en BF16.
- Soporte de tool calling en paralelo, verificado 10/10 en la model card.
- Salida en JSON estricto, verificado 10/10.
- Capacidad de contexto largo: prueba NIAH de 1 millón de tokens superada.
- MTP (predicción multi-token) explotada por la capa 78, con decodificación especulativa MTP-3 en vLLM.
- Bucle LoopLM con control de estabilidad: las pruebas de "long-output loop stability" (8/8) y "dual-bank cycle-0/1 SWA" (8/8) pasan según la model card.
- Capacidades multilingües: no especificadas.

## Casos de uso
- Atención al cliente multi-turno con historial extenso: la ventana de 1 millón de tokens permite mantener decenas de miles de turnos de interlocución sin recortar contexto; el modelo se despliega en 8x H200 para explotar el contexto nativo de 1M y la caché KV ampliada.
- Generación de código en producción: soporta tool calling en paralelo y JSON estricto, lo que permite integrarlo en pipelines CI/CD mediante llama con esquema JSON forzado para revisiones de código, generación de pruebas y extracción de entidades.
- Agentes con razonamiento de varios pasos: el modo de esfuerzo max con presupuesto de 131.072 tokens de salida sirve para agentes que planifican, llaman a herramientas y autocorrigen; la estabilidad del bucle LoopLM (8/8 sin fugas de bucle) reduce el riesgo de bucles infinitos.
- Resolución de problemas matemáticos complejos: puntúa 29/30 en AIME 2025 en esfuerzo max, lo que lo sitúa como opción para asistencia en investigación matemática y tutoría avanzada.
- Análisis de documentos multimodales largos: al conservar el codificador de visión en BF16 y disponer de 1M de contexto, puede procesar informes extensos con figuras y tablas para tareas de extracción y resumen.
- Búsqueda de agujas en grandes bases documentales: la verificación NIAH de 1M tokens permite usarlo en sistemas de recuperación y respuesta sobre corpus de varios cientos de miles de tokens sin fragmentar en trozos.
- Evaluación de modelos y reproducción de benchmark: la model card documenta resultados de GSM8K, HumanEval, MMLU-Pro y AIME 2025 contra la referencia GLM-5.4-FP8, útil para estudios de degradación por cuantización.

## Benchmarks y rendimiento
Todos los datos proceden de la model card del autor y comparan esta cuantización con la referencia GLM-5.4-FP8 (705 GiB). `max_output_tokens = 131,072`.

| Benchmark | Esfuerzo | GLM-5.4-FP8 (705 GiB) | Hopper-W4A8-MXFP8Src (384 GiB) |
|---|---|---|---|
| GSM8K (n=100) | low | 99,00 % | 99,00 % |
| GSM8K (n=100) | high | 98,00 % | 98,00 % |
| GSM8K (n=100) | max | 98,00 % | 98,00 % |
| HumanEval (n=164) | low | 94,51 % (155/164) | 95,12 % (156/164) |
| HumanEval (n=164) | high | 98,17 % (161/164) | 99,39 % (163/164) |
| HumanEval (n=164) | max | 98,78 % (162/164) | 98,78 % (162/164) |
| MMLU-Pro (n=100) | low | 86,00 % | 81,00 % |
| MMLU-Pro (n=100) | high | 88,00 % | 86,00 % |
| MMLU-Pro (n=100) | max | 85,00 % | 85,00 % |
| AIME 2025 (n=30) | low | 63,33 % (19/30) | 73,33 % (22/30) |
| AIME 2025 (n=30) | high | 83,33 % (25/30) | 90,00 % (27/30) |
| AIME 2025 (n=30) | max | 93,33 % (28/30) | 96,67 % (29/30) |

Otras pruebas declaradas: NIAH de 1.012.125 tokens superada a 195,7 tok/s de decodificado en 8x H200; 8/8 en sondas de bucle dual-bank cycle-0/1 SWA (H100 y H200); 8/8 en estabilidad de salida larga con tope de 131K; 10/10 en tool calling en paralelo y 10/10 en JSON estricto.

Rendimiento (vllm/vllm-openai:glm54, TP=8 + EP=8 + MTP-3): en 8x H100 80GB SXM5 con 229K de contexto, 125,8 tok/s a C=1 con 7,95 ms de ITL; en 8x H200 141GB SXM5 con contexto nativo de 1M, 135,2 tok/s a C=1. Los datos de concurrencia superiores (C>1) y TTFT para 8x H200 no aparecen completos en la información proporcionada y se indican como no disponibles.

## Requisitos de hardware
- VRAM estimada: 384,2 GiB de pesos totales; unos 51,37 GiB por GPU en 8x H100 80GB y 52,08 GiB por GPU en 8x H200 141GB, más caché KV posterior (en 8x H100 la model card indica 229K de contexto con TP=8, y full 1M con DCP=8 + MTP-3; en 8x H200 es nativo 1M + MTP-3).
- GPU recomendadas: 8x H100 80GB SXM5 y 8x H200 141GB SXM5 (SM90a). Es un artefacto específicamente dirigido a Hopper; no está indicado para arquitecturas anteriores sin adaptación de kernels.
- GPU de consumo: no cabe en GPUs consumer (la carga mínima excede con holgura cualquier VRAM consumer actual).
- Opciones de despliegue: imagen vllm/vllm-openai:glm54 con TP=8 + EP=8 + MTP-3; la model card describe enrutado de kernels verificado (HummingGroupedExperts, FlashInferFp8DeepGEMMDynamicBlockScaledKernel) y soporte de compressed-tensors. No hay menciones a llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 125,8 tok/s en 8x H100 (C=1, ITL 7,95 ms) y 135,2 tok/s en 8x H200 (C=1); 195,7 tok/s de decodificado en la prueba NIAH de 1M. Los datos de concurrencia (C alto) y TTFT no están completos en la información disponible.

## Comparativa con modelos similares
Modelos de la misma suite Hopper de CQL, todos derivados de zai-org/GLM-5.4:

| Modelo | Fuente | Cuantización troncal MoE | MTP capa 78 | Tamaño (GiB) | Punto fuerte | Licencia |
|---|---|---|---|---|---|---|
| GLM-5.4-Hopper-W4A8 | BF16 | MXFP4 (g=32, W4A8) | FP8 por bloques de 128 | 388,4 | Precisión máxima de la suite; cero doble cuantización; visión 3/3; recomendado por defecto | MIT |
| GLM-5.4-Hopper-W4A8-MXFP8Src (este) | MXFP8 | MXFP4 (g=32, W4A8) | MXFP4 (g=32) | 384,2 | Huella más pequeña y decodificado C=1 más rápido (135,2 tok/s en H200) | MIT |
| GLM-5.4-W4A16-GPTQ-MTP | BF16 (GPTQ en dos pasadas) | Hessian GPTQ INT4 (g=32, W4A16) | BF16 completo | 418,7 | Decodificado de un solo flujo más rápido (147,9 tok/s en H200); MTP en BF16 | MIT |

Alternativas fuera de la suite: no disponibles en la información proporcionada. La referencia de precisión completa citada por la model card es GLM-5.4-FP8 (705 GiB).

## Limitaciones y advertencias
- La cuantización introduce degradación medible: en MMLU-Pro low cae de 86,00 % a 81,00 % (5 puntos porcentuales) y en high de 88,00 % a 86,00 %; en el resto de benchmarks las diferencias son pequeñas o favorables a la cuantización en esfuerzos bajos, pero se trata de muestras pequeñas (n=30 en AIME, n=100 en GSM8K y MMLU-Pro, n=164 en HumanEval).
- La doble cuantización (partir de MXFP8 para los expertos que acaban en MXFP4) es un caveat de precisión frente a la variante W4A8 parcialmente desde BF16; la propia model card recomienda la variante desde BF16 como opción por defecto para máxima precisión multimodal.
- El modelo está diseñado para SM90a (Hopper); desplegarlo en GPUs Ampere, Ada o Blackwell requiere kernels compatibles no descritos en la información disponible.
- Idiomas soportados: no disponibles; se desconoce si el modelo mantiene capacidades multilingües tras la cuantización.
- Riesgo de alucinación: no documentado en la model card; el modo de esfuerzo max con presupuesto de salida de 131K puede aumentar coste y latencia, y el "loop" de arquitectura LoopLM exige control de bucles (el autor reporta 8/8 sin fugas en sus pruebas, pero no es garantía en entradas arbitrarias).
- La licencia MIT del artefacto no está acompañada de restricciones descritas, pero el uso comercial real depende también de los términos y del comportamiento del modelo base GLM-5.4; consulta la ficha del modelo base antes de llevarlo a producción.
- La model card indica pendiente la verificación de velocidad y NIAH de 8x H100 con DCP=8 y 1M de contexto; los datos de concurrencia C>1 no están completos en la información disponible.
- No hay información sobre rendimiento en idiomas distintos del inglés ni sobre evaluación de sesgos.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/canada-quant/GLM-5.4-Hopper-W4A8-MXFP8Src
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Variante de precisión máxima de la suite: https://huggingface.co/canada-quant/GLM-5.4-Hopper-W4A8
- Variante GPTQ INT4 con MTP en BF16: https://huggingface.co/canada-quant/GLM-5.4-W4A16-GPTQ-MTP
- Laboratorio responsable: https://cql.ca
