# momokokong/NemoChonk-Nano-95B-Heretic-spark-cu-v7-DGX-Spark

## Resumen

NemoChonk-Nano-95B-Heretic `spark.cu v7` es un paquete de inferencia precompilado, no un modelo de pesos, publicado por el usuario momokokong para ejecutar el modelo NemoChonk-Nano-95B-A7B (una variante "Heretic" sin censura derivada de Mistral-5-Nano) sobre una única NVIDIA DGX Spark con GPU GB10 Blackwell (`sm_121a`, `aarch64`, CUDA 13.1.115). El repositorio distribuye el binario `spark-cu-v7-visfix-cjk-aarch64-sm121a-cu131`, parches unificados, scripts de arranque y JSON de benchmarks saneados; los pesos deben descargarse por separado de los repositorios upstream.

El modelo subyacente es un Mixture-of-Experts de 95B parámetros totales con unos 7B activos por token (A7B), con visión Pixtral integrada y soporte de decodificación especulativa mediante un drafter EAGLE-3 de 3 taps (210 MB, sin pérdida). La contribución principal de este paquete son tres correcciones de OCR y multi-imagen en la ruta de visión (alineación de `effective_prompt_tokens`/`kv_pos`, preprocesado `cv2.INTER_CUBIC` y `patch_conv` en FP32) más una optimización del LM head por bandas para CJK, símbolos y emoji que acelera la decodificación en chino tradicional entre un 10% y un 22%.

Es relevante ahora porque demuestra que un MoE de 95B puede servir en hardware de escritorio de NVIDIA con memoria unificada (121,6 GiB) alcanzando 65-118 tok/s en decodificación y 4,3-4,6k tok/s de prefill, algo que normalmente requiere un nodo multi-GPU. La ficha se centra en el paquete de inferencia y en las características del modelo objetivo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con torre de visión Pixtral; decodificación especulativa EAGLE-3 (3 taps) |
| Parametros totales | 95B (según nombre del modelo) |
| Parametros activos | ~7B (A7B) |
| Longitud de contexto | Hasta 262.144 tokens (`max_seq`); pool KV de 2.097.152 tokens con 8 slots |
| Tipos de cuantizacion | No disponible en la información proporcionada (el binario opera sobre safetensors del modelo upstream; se menciona un drafter alternativo DFlash2 en int4 block=8) |
| Idiomas soportados | Chino tradicional (zh) e inglés (en) |
| Licencia | MIT para el paquete de inferencia; los pesos upstream están bajo Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | Safetensors (modelo principal y drafter EAGLE-3); binario ELF aarch64 sm_121a |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de 95B parámetros con ~7B activos, derivado de `mistralai/NemoChonk-Nano-95B-A7B-Preview` y refinado en la variante `synthetic0x/NemoChonk-Nano-95B-A7B-Heretic`, que aplica una intervención de tipo "abliteration" orientada a eliminar rechazos (uncensored). Incluye una torre de visión Pixtral para entrada multimodal de imágenes. Sobre el modelo se añade un drafter EAGLE-3 de 3 taps (210 MB) que permite decodificación especulativa sin pérdida, entrenado en dos DGX Spark con RoCE DDP para la variante en chino tradicional y tool calling.

En el lado del runtime, `spark.cu v7` introduce tres correcciones técnicas: (1) el cálculo de `effective_prompt_tokens` y `kv_pos` tras expandir la rejilla `[IMG]`, que antes truncaba prompts multimodales de ~35 a 419-797 tokens reales; (2) el cambio de `INTER_AREA` a `cv2.INTER_CUBIC` (`a=-0.75`, `max_abs=1.67e-6`) para alinear el preprocesado con `mistral_common`; y (3) el cálculo de `patch_conv` del ViT en FP32 con 30 capas de flujo residual, lo que mejora la similitud coseno de la verificación de visión de 0,95175 a 0,99523 y reduce el tiempo de 973 ms a 679 ms. Además, se añade una reordenación del vocabulario en cuatro bandas (Band 0 = 156.546 entradas, MTP hot = 80.939) que agrupa los 15.403 tokens CJK/símbolo/emoji al inicio para evitar el escaneo completo de 262.144 filas del LM head.

## Capacidades

- Generación de texto en chino tradicional e inglés con decodificación especulativa EAGLE-3 (aceptación media del 32,8%).
- Razonamiento multi-paso y modo de pensamiento (etiquetas think) con mecanismo `Think-Guard` para evitar truncamientos.
- Generación de código: verificación de 677/677 tokens consistentes en `en_code_t0` y ejecución de tests unitarios de Python.
- Visión y OCR multimodal: lectura de capturas de pantalla anchas (860×335), múltiples imágenes en el mismo prompt y comparación de imágenes distintas.
- Tool calling y function calling multi-turno con streaming (validado en OpenClaw con `temp=1.0, top_p=1.0, min_p=0.005`).
- Capacidades de agente y razonamiento multi-paso con encadenamiento de llamadas a herramientas.
- Multilingüe limitado a chino tradicional e inglés; el vocabulario incluye 15.403 tokens CJK/símbolo/emoji.
- Modo sin censura (uncensored/heretic) con respuestas sin rechazos en 3/3 pruebas.

## Casos de uso

- Atención al cliente en chino tradicional: el modelo gestiona conversaciones multi-turno con hasta 262K tokens de contexto y 8 slots concurrentes, adecuado para historiales largos y consultas con emoji, donde rinde a 65-72 tok/s.
- OCR de capturas de pantalla en producción: las correcciones de visión permiten extraer texto de capturas anchas (860×335) y de múltiples imágenes en un mismo prompt con 4/4 aciertos y `misses=[]`, útil para digitalización de documentos y tickets.
- Generación de código asistida: con tool calling y 80 tok/s en `en_code_t0`, puede integrarse en pipelines de CI/CD para revisión de código, generación de tests unitarios y ejecución de scripts Python.
- Agentes autónomos con OpenClaw: el drafter EAGLE-3 entrenado para tool calling en chino tradicional ofrece 67 tok/s con emoji y streaming multi-turno, adecuado para agentes que llaman a APIs y ejecutan acciones encadenadas.
- Servicio de inferencia en hardware de escritorio: con 28,9-33,3 GiB de memoria libre sobre 121,6 GiB unificados y 4,3-4,6k tok/s de prefill, permite desplegar un MoE de 95B en una única DGX Spark sin nodo multi-GPU.
- Procesamiento por lotes con caché de prefijo: el prefix cache de 6,98x y el pool KV de 2M tokens facilitan tareas de resumen y análisis de documentos largos repetidos sobre la misma base.
- Asistencia de escritura en chino tradicional: 76,64 tok/s en prosa de baja temperatura y 65,98 en alta, con soporte de emoji y salida sin censura para contenido editorial.

## Benchmarks y rendimiento

Los datos siguientes provienen de los benchmarks del autor sobre una única DGX Spark (2M KV pool, 262K max_seq, 8 slots), comparando el drafter `EAGLE3-3Tap-zhTW` (Run 3) frente a la línea base (Run 0):

| Benchmark | Run 0 (base) | Run 3 (zhTW) | Mejora |
|---|---|---|---|
| zh_prose_low_t0 (tok/s) | 67,88 | 76,64 (pico 77,95) | +12,9% |
| zh_prose_high_t0 (tok/s) | 60,14 | 65,98 | +9,7% |
| openclaw_zh_emoji_t1 (tok/s) | 58,59 | 67,08 (pico 72,26) | +14,5% |
| en_code_t0 (tok/s) | 76,35 | 80,02 | +4,8% |
| conc_4_zh (agg tok/s) | 96,44 | 118,31 | +22,7% |
| post_vision_decode (tok/s) | 64,94 | 77,40 | +19,2% |
| Tech2Wild C1 (tok/s) | 99,4 | 100,7 | +1,3% |
| Vision OCR | — | 4/4, misses=[] | — |
| Tasa de aceptación EAGLE-3 | — | 32,8% | — |

Otros datos medidos:

| Métrica | Valor |
|---|---|
| Prefill 8K (cold) | 4.564-4.609 tok/s |
| Prefill 32K (cold) | 4.299-4.337 tok/s |
| Prefix cache | 6,98x |
| Vision QA oficial (`test_parity.py`) | 547-551 ms, prompt_tokens=104 |
| Verificación de visión (`--verify-vision`) | cos=0,99523 en 679 ms (antes 0,95175 en 973 ms) |
| Decodificación zh_code | 74,97 tok/s |
| Comparativa DFlash2 (int4 block=8) | aceptación 11,4%, -32% a -38% en single-stream |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el paquete está diseñado para 1× NVIDIA DGX Spark con 121,6 GiB de memoria unificada; con el modelo, la torre de visión y el pool KV de 2.097.152 tokens quedan 28,9-33,3 GiB libres.
- GPU soportada: exclusivamente GB10 Blackwell (`sm_121a`) sobre `aarch64` con CUDA 13.1.115; el binario está compilado para esa arquitectura.
- No cabe en GPU de consumo convencional (RTX 4090, 3090, etc.) por el tamaño de 95B parámetros y la dependencia de `sm_121a`; no hay soporte documentado en A100/H100.
- Despliegue: runtime propietario `spark.cu` (fork de `andginja/spark.cu`) con binario precompilado, script de arranque genérico y parches; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificación de 65-118 tok/s según tarea y concurrencia; prefill de 4,3-4,6k tok/s; Vision QA en ~550 ms.
- Drafter opcional: 210 MB adicionales para EAGLE-3 de 3 taps (sin pérdida).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-Heretic (este) | 95B totales, ~7B activos | 262K | 65-118 tok/s decodificación, 4,3-4,6k tok/s prefill | MIT (runtime) + Mistral 5 Open-Weight (pesos) | Hugging Face, binario sm_121a |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` | 95B totales, ~7B activos | No disponible | No disponible | Mistral 5 Ecosystem Open-Weight | Hugging Face |
| `synthetic0x/NemoChonk-Nano-95B-A7B-Heretic` | 95B totales, ~7B activos | No disponible | No disponible | Mistral 5 Ecosystem Open-Weight | Hugging Face |
| `TensorFold/NemoChonk-Nano-95B-A7B-DFlash2` | 95B totales, ~7B activos | No disponible | Aceptación 11,4%, -32% a -38% en single-stream | No disponible | Hugging Face |

Los tres primeros son variantes del mismo modelo base; no se dispone de datos de benchmarks comparativos frente a modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es necesario descargar por separado `synthetic0x/NemoChonk-Nano-95B-A7B-Heretic` o `mistralai/NemoChonk-Nano-95B-A7B-Preview`, sujetos a la Mistral 5 Ecosystem Open-Weight License, más restrictiva que la licencia MIT del runtime.
- El binario está compilado exclusivamente para `sm_121a` (GB10 Blackwell, aarch64, CUDA 13.1.115); no funciona en otras GPU sin recompilación.
- El modelo es "uncensored/heretic": no aplica filtros de rechazo, lo que implica riesgo de generar contenido inapropiado y responsabilidad plena del operador en producción.
- Idiomas limitados a chino tradicional e inglés; el rendimiento en otros idiomas no está medido y el vocabulario CJK está optimizado para chino tradicional, no simplificado.
- Riesgo de alucinación no cuantificado en la información disponible; los benchmarks publicados son de rendimiento, no de calidad factual.
- La tasa de aceptación del drafter EAGLE-3 es del 32,8%, lo que limita la ganancia de la decodificación especulativa.
- Los benchmarks proceden del propio autor, con 0 descargas y 0 likes en el momento de la consulta; no hay validación independiente.
- Repositorio con tamaño de 0,0 GB y creado en diciembre de 2026: la disponibilidad a largo plazo de los artefactos no está garantizada.
- El paquete depende de un fork de `spark.cu`; los parches unificados deben aplicarse sobre la revisión `b4737c7ad3` del upstream.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/momokokong/NemoChonk-Nano-95B-Heretic-spark-cu-v7-DGX-Spark
- Modelo base (uncensored): https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic
- Modelo base (preview): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Drafter EAGLE-3 zhTW: https://huggingface.co/momokokong/NemoChonk-Nano-95B-Heretic-EAGLE3-3Tap-zhTW
- Drafter EAGLE-3 upstream: https://huggingface.co/andginja/Mistral-5-Nano-95B-A7B-EAGLE3-3Tap
- Fork de spark.cu: https://github.com/momokokong/spark.cu
- Upstream spark.cu: https://github.com/andginja/spark.cu
- Modelo DFlash2 comparado: https://huggingface.co/TensorFold/NemoChonk-Nano-95B-A7B-DFlash2
