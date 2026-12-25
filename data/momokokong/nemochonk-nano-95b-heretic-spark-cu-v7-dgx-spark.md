# momokokong/NemoChonk-Nano-95B-Heretic-spark-cu-v7-DGX-Spark

## Resumen
NemoChonk-Nano-95B Heretic-spark-cu-v7-DGX-Spark es un paquete de inferencia y parches de software, publicado por el usuario momokokong, diseñado para ejecutar el modelo NemoChonk-Nano-95B-A7B-Heretic (derivado de mistralai/NemoChonk-Nano-95B-A7B-Preview) en una única NVIDIA DGX Spark con GPU GB10 Blackwell (sm_121a), arquitectura aarch64 y CUDA 13.1.115. No contiene pesos: distribuye binarios precompilados de spark.cu v7, parches unificados, un launcher genérico, checksums SHA-256 y JSON de benchmarks saneados, que deben emparejarse con los safetensors upstream.

El modelo presenta una arquitectura de mezcla de expertos (MoE, según el nombre 95B-A7B: 95.000 millones de parámetros totales y 7.000 millones activos) con capacidades de visión de tipo Pixtral y decodificación especulativa mediante un drafter EAGLE-3 de 3 taps de 210 MB. Es relevante en diciembre de 2026 porque optimiza la inferencia multimodal en hardware de escritorio DGX Spark con CUDA 13 y kernel gráfico sm_121a, incluyendo parches para evitar que el contexto se trunque en OCR de capturas de pantalla de formato ancho, y el modelo está marcado como heretic o uncensored (eliminación de ciertas restricciones de alineamiento).

La ficha describe ante todo el paquete de ejecución y el modelo asociado; las especificaciones de entrenamiento, datos o benchmarks no se detallan en la model card. Asimismo, la propia card indica que esta versión v7 queda superada por spark.cu v9.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) derivada de NemoChonk-Nano-95B-A7B-Preview; modelo base de la familia Mistral-5-Nano; visión Pixtral |
| Parámetros totales | 95B (según identificador 95B-A7B) |
| Parámetros activos | 7B (según identificador 95B-A7B) |
| Longitud de contexto | 262K tokens (max_seq configurado en la receta de despliegue) |
| Tipos de cuantización | No disponible en la información proporcionada; el ejecutable spark.cu v7 usa safetensors con pesos BF16/FP32 en el ViT (patch_conv FP32) |
| Idiomas soportados | Chino (tradicional, zh-TW), inglés |
| Licencia | MIT para el paquete; los pesos upstream se rigen por Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | safetensors (pesos upstream); drafter EAGLE-3 safetensors (~210 MB) |
| Hardware objetivo | 1 × NVIDIA DGX Spark (GB10 Blackwell sm_121a, aarch64, CUDA 13.1.115) |
| Drafter | EAGLE-3 3-Tap opcional (~210 MB, sin pérdida) |

## Arquitectura y entrenamiento
El paquete corresponde a un modelo MoE con 95B parámetros totales y 7B activos por token, orientado a inferencia multimodal. La visión se implementa con una torre de tipo Pixtral; los parches aplicados por el autor sustituyen el patch_conv en BF16 por FP32 en el ViT con 30 capas de flujo residual, reduciendo errores de acumulación numérica. Se añade un drafter EAGLE-3 de 3 taps (210 MB) para decodificación especulativa, entrenado por el autor con doble DGX Spark mediante RoCE DDP para chino tradicional y tool calling estilo OpenClaw.

Las modificaciones del motor spark.cu v7 incluyen: corrección del cálculo de effective_prompt_tokens y kv_pos en el planificador multimodal (de ~34 a 419 tokens reales en una imagen 860×335), alineación del preprocesado de imagen con cv2.INTER_CUBIC (a = -0,75, max_abs = 1,67e-6) para equivaler a mistral_common, y un reordenamiento del LM head en cuatro bandas para acelerar tokens CJK, símbolos y emojis (Band 0 con 156.546 entradas, 15.403 tokens CJK/UTF-8). El objetivo supervisado de la card (andginja/Mistral-5-Nano-95B-A7B-EAGLE3-3Tap) sirve como drafter en inglés general.

No se detallan el corpus de entrenamiento, el número de tokens vistos, la composición del dataset ni si hubo RLHF o DPO, fases de alineamiento, o innovaciones fuera de las mencionadas en la ingeniería de inferencia.

## Capacidades
- Generación de texto en chino tradicional e inglés, con soporte para prosa y código.
- Visión y OCR de imágenes, incluyendo capturas de pantalla de formato ancho, múltiples imágenes en la misma petición y combinaciones de imágenes distintas.
- Decodificación especulativa mediante EAGLE-3 3-Tap, con tasas de aceptación reportadas de 32,8 % en chino con el drafter autoentrenado.
- Tool calling y function calling estilo OpenClaw, con flujo de dos rondas en streaming.
- Soporte para flujo Think-Guard que evita la truncación en modo de razonamiento con temperatura 1,0, top_p 1,0 y min_p 0,005.
- Ejecución de pruebas unitarias de Python desde el modelo en tareas de verificación.
- Modo multimodal con soporte de imágenes reales, doble imagen idéntica y doble imagen distinta (tokens de prompt ~34 a 419 y ~797 respectivamente).
- Concurrencia: 4 flujos simultáneos de generación en chino (hasta 118,31 tok/s agregados).
- Pool de KV de 2.097.152 tokens y 8 slots en la configuración de referencia.

## Casos de uso
- OCR de capturas de pantalla en chino: la corrección del conteo de tokens (de ~34 a 419 en una imagen 860×335) y la alineación cv2.INTER_CUBIC permiten transcribir interfaces, chats e imágenes de texto denso sin truncar el contexto; pruebas de visión 4/4 con misses vacío.
- Atención al cliente en chino tradicional: aprovecha 262K de contexto y la ventana de KV de 2M con concurrencia de 4 flujos a 107,95–118,31 tok/s agregados para mantener conversaciones largas en producción.
- Generación de código en inglés y chino: con 80,02 tok/s en en_code_t0 y 74,97 tok/s en zh_code, adecuado para autocompletado y edición asistida en marcos donde no se desea censura (el modelo está marcado como heretic/uncensored).
- Agentes con tool calling: la integración con el drafter EAGLE-3 y el flujo OpenClaw con tool calling en streaming y Think-Guard facilitan tareas multi-paso en un único DGX Spark.
- Escritura creativa y generación de contenido sin censura: el tag uncensored indica que el ajuste de alineamiento limita censura adicional, lo que resulta útil en aplicaciones de ficción o contenido creativo que de otro modo rechazarían el modelo.
- Procesamiento por lotes y prefills largos: 8K a 4.564–4.609 tok/s y 32K a 4.299–4.337 tok/s, además de 6,98× de beneficio por caché de prefijo, favorecen tareas de resumen de documentos extensos en chino.
- Fine-tuning o experimentación en un DGX Spark: el paquete incluye parches unificados, launcher y checksums, útil para reproducir la inferencia y los benchmarks sin montar un entorno CUDA desde cero.

## Benchmarks y rendimiento
Resultados proporcionados en la model card (un único DGX Spark, 2M KV pool, 262K max_seq, 8 slots; Run 3 frente a Run 0 de referencia):

| Escenario | Medición |
|---|---|
| zh_prose_low_t0 | 76,64 tok/s (pico 77,95), +12,9 % |
| zh_prose_high_t0 | 65,98 tok/s, +9,7 % |
| openclaw_zh_emoji_t1 | 67,08 tok/s (pico 72,26), +14,5 % |
| en_code_t0 | 80,02 tok/s, +4,8 % |
| conc_4_zh (4 flujos) | 118,31 agg tok/s, +22,7 % |
| post_vision_decode | 77,40 tok/s, +19,2 % |
| Tech2Wild C1 | 100,7 tok/s (con drafter autoentrenado) y 101,4 tok/s (con blackfrost) |
| Vision OCR | 4/4, misses=[] |
| Tasa de aceptación total | 32,8 % |
| zh_prose_low | 69,20 tok/s |
| zh_code | 74,97 tok/s |
| openclaw_zh_emoji | 65,29 tok/s |
| conc_4_zh | 107,95 agg tok/s |
| High (rango) | 62,73–71,22 tok/s |
| Prefill 8K frío | 4.564–4.609 tok/s |
| Prefill 32K frío | 4.299–4.337 tok/s |
| Caché de prefijo | 6,98× |
| test_parity.py Vision QA | 547–551 ms (prompt_tokens=104) |
| Memoria disponible del host | 28,9–33,3 GiB sobre 121,6 GiB unificados |
| Comparativa Basalt | 43,16 tok/s en chino (inferior a NemoChonk) |
| DFlash2 (int4, block=8) | Aceptación 11,4 %, 32–38 % más lento en zh-TW |

La versión v7 queda indicada como superada por spark.cu v9.0: +34,7 % en zh-TW (76,6 a 103,2 tok/s), 115,6 en Tech2Wild C1 (+14,8 %), Warm 8K de 3,26× (184 a 56,4 ms) y +14 GiB de MemAvailable.

## Requisitos de hardware
- GPU objetivo: 1 × NVIDIA DGX Spark, GPU GB10 Blackwell sm_121a, aarch64, CUDA 13.1.115; el binario spark.cu v7 está precompilado para esta plataforma y no es portable a GPUs x86/Ampere sin recompilar.
- Memoria: el sistema dispone de 121,6 GiB de memoria unificada; con Vision y KV pool de 2.097.152 tokens quedan 28,9–33,3 GiB disponibles.
- VRAM estimada: no disponible en la información proporcionada; el modelo de 95B con 7B activos y los pesos en safetensors requieren espacio en memoria unificada; la card no cuantifica el uso de VRAM.
- GPU de consumo: no hay datos para RTX 4090 u otras GPUs de consumo; el paquete está dirigido exclusivamente a DGX Spark.
- Opciones de despliegue: binario propio spark.cu v7, launcher genérico incluido, patch unificado sobre andginja/spark.cu; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: Vision QA 547–551 ms; Warm 8K en v9.0 de 184 a 56,4 ms.
- Throughput: hasta 101,4 tok/s en Tech2Wild C1 y 118,31 tok/s agregados con 4 flujos en chino.
- Drafters opcionales: eagle3_v7_heretic_zhtw_oc.safetensors (~210 MB) recomendado para chino y tool calling, o eagle3_v7_blackfrost_wild_full3600.safetensors para inglés general.

## Comparativa con modelos similares

| Modelo / paquete | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B Heretic spark.cu v7 (este) | 95B totales / 7B activos | 262K | zh_prose_low 76,64 tok/s; Tech2Wild 101,4 tok/s | MIT (paquete); pesos bajo Mistral 5 Ecosystem Open-Weight | Binario para DGX Spark GB10 sm_121a |
| NemoChonk-Nano-95B Heretic spark.cu v9 | 95B / 7B activos | 262K | zh-TW 103,2 tok/s; Tech2Wild 115,6; Warm 8K 56,4 ms | Idéntica a v7 | Recomendado por el propio autor |
| Basalt (referenciado en la card) | no disponible | no disponible | 43,16 tok/s en chino | no disponible | No disponible |
| TensorFold/NemoChonk-Nano-95B-A7B-DFlash2 | 95B / 7B activos (int4, block=8) | no disponible | Aceptación 11,4 %, 32–38 % más lento en zh-TW | no disponible | no disponible |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / 7B activos | no disponible | no disponible | Mistral 5 Ecosystem Open-Weight License | Hugging Face |

Las comparativas con Basalt y DFlash2 provienen de la propia model card y no de benchmarks independientes.

## Limitaciones y advertencias
- La propia card indica que esta versión v7 está superada por spark.cu v9.0; usar v7 tiene peor latencia en Warm 8K y menor rendimiento en chino y Tech2Wild.
- La card indica que no se redistribuyen pesos: la licencia MIT solo afecta al código y parches, mientras que los pesos upstream (synthetic0x/NemoChonk-Nano-95B-A7B-Heretic y mistralai/NemoChonk-Nano-95B-A7B-Preview) están bajo Mistral 5 Ecosystem Open-Weight License, con restricciones para uso comercial que el usuario debe verificar.
- El binario está compilado específicamente para DGX Spark GB10 sm_121a y aarch64 con CUDA 13.1.115; no es portable a otras GPU o arquitecturas sin recompilación, y no se garantiza compatibilidad con versiones de CUDA distintas.
- El modelo ha sido ajustado como heretic/uncensored, lo que implica sesgos o contenido sin filtrar: no es adecuado como base para aplicaciones que exijan moderación estricta o cumplimiento regulatorio sin capas adicionales.
- Riesgo de alucinación no cuantificado: la card no aporta métricas de precisión de hechos ni de seguridad, y no se han publicado evaluaciones estándar como MMLU, HumanEval o GSM8K.
- Soporte lingüístico limitado a chino tradicional e inglés; no se ha evaluado el rendimiento en castellano ni en otros idiomas, aunque el tokenizador tenga cobertura multilingüe.
- La concordancia de la visión depende del parche cv2.INTER_CUBIC y de la ruta de preprocesado (max_abs 1,67e-6); desviaciones en la versión de OpenCV, de mistral_common o del pipeline de entrada pueden producir errores de OCR o de lectura de imágenes.
- La ventana de 262K y el pool de KV de 2M exigen descarga completa de safetensors; no hay datos de uso de VRAM publicados, por lo que hay que planificar el despliegue en memoria unificada de 121,6 GiB.
- No hay resultados independientes de terceros; las cifras son del propio autor y pueden no ser reproducibles fuera de la configuración exacta (Run 3 frente a Run 0, 8 slots, drafters concretos).
- La conversión a cuantizaciones int4 (DFlash2) muestra tasas de aceptación muy bajas (11,4 %) y penalización del 32–38 % en chino, por lo que no conviene combinar este modelo con cuantizaciones agresivas.

## Enlaces
- [Repositorio Hugging Face: NemoChonk-Nano-95B-Heretic-spark-cu-v7-DGX-Spark](https://huggingface.co/momokokong/NemoChonk-Nano-95B-Heretic-spark-cu-v7-DGX-Spark)
- [Versión recomendada v9.0 (supera a v7)](https://huggingface.co/momokokong/NemoChonk-Nano-95B-Heretic-spark-cu-v9-DGX-Spark)
- [Modelo base: mistralai/NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)
- [Modelo heretic: synthetic0x/NemoChonk-Nano-95B-A7B-Heretic](https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic)
- [Drafter EAGLE-3 3-Tap en chino y tool calling: momokokong/NemoChonk-Nano-95B-Heretic-EAGLE3-3Tap-zhTW](https://huggingface.co/momokokong/NemoChonk-Nano-95B-Heretic-EAGLE3-3Tap-zhTW)
- [Drafter EAGLE-3 3-Tap inglés: andginja/Mistral-5-Nano-95B-A7B-EAGLE3-3Tap](https://huggingface.co/andginja/Mistral-5-Nano-95B-A7B-EAGLE3-3Tap)
- [Repositorio de parches: github.com/momokokong/spark.cu](https://github.com/momokokong/spark.cu)
- [Repositorio upstream: github.com/andginja/spark.cu](https://github.com/andginja/spark.cu)
- Modelo comparado TensorFold/NemoChonk-Nano-95B-A7B-DFlash2: no se ha proporcionado el enlace en la información disponible.
