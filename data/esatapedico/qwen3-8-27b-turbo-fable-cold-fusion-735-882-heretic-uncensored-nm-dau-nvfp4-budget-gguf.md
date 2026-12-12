# esatapedico/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU-NVFP4-BUDGET-GGUF

## Resumen

Este repositorio contiene dos archivos GGUF compactos derivados del modelo `DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU`, un fine-tuning de Qwen3.8-27B (arquitectura densa híbrida con Gated DeltaNet y Gated Attention, 64 capas, 262.144 tokens de contexto nativo y torre de visión nativa). El autor de la conversión es `esatapedico`, que publica una familia completa de cuantizaciones NVFP4 de este tune; aquí se ofrecen los dos miembros de menor huella de memoria, etiquetados BUDGET y STARVED.

La característica técnica central es el uso de un backbone nativo en NVFP4 de 448 tensores, idéntico byte a byte en toda la familia TURBO (13,69 GB), al que se le ha eliminado la cabeza MTP de decodificación especulativa. El resultado son dos ficheros de aproximadamente 14,6-14,7 GB que caben en una única GPU Blackwell de 16 GB de VRAM, sin necesidad de ruta `draft-mtp` en llama.cpp.

El modelo base incorpora el tune "Heretic Uncensored" con capas DPO y un merge 735/882 sobre Qwen3.8-27B, orientado a reducir los rechazos del modelo original. Esta conversión preserva el backbone NVFP4 íntegro y fija las cabezas a los tipos más pequeños (Q2_K y Q3_K) para minimizar el espacio, a costa de una pérdida de precisión en la proyección de salida y los embeddings. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido (Gated DeltaNet + Gated Attention), 64 capas, sin cabeza MTP |
| Parametros totales | 26.895.998.912 (26,9 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | NVFP4 nativo en backbone (448 tensores); lm_head y token_embd en Q2_K o Q3_K según variante; 849 tensores F32 (norms, scales, gates) |
| Idiomas soportados | Inglés y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con proyector de visión `mmproj-BF16.gguf` |
| Tamano del repo | 59,6 GB |
| Variantes incluidas | BUDGET (14,72 GB, lm_head Q3_K + token_embd Q2_K); STARVED (14,59 GB, Q2_K en ambos) |
| Tensores por fichero | 1.299 (448 backbone NVFP4 + 849 F32 + 2 cabezas) |
| Requisito de hardware | GPU Blackwell `sm_120` con kernels NVFP4 (GGML tipo 40) en llama.cpp reciente |
| Modo de razonamiento | Etiquetas think (presets oficiales de Qwen3.8) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 27B parámetros con una arquitectura híbrida que combina capas Gated DeltaNet (atención lineal con estado recurrente) y capas de Gated Attention clásica, distribuidas a lo largo de 64 capas. Esta combinación busca reducir el coste computacional en contextos muy largos manteniendo la calidad de atención completa donde es necesaria. Incorpora además una torre de visión nativa, lo que lo convierte en un modelo multimodal texto-imagen.

El tune "TURBO Fable Cold Fusion 735-882 Heretic Uncensored" aplica sobre Qwen3.8-27B un merge de modelos (identificado como 735/882) más capas de DPO orientadas a eliminar comportamientos de rechazo, de ahí la etiqueta "Heretic Uncensored". No se dispone de información sobre el volumen de tokens de entrenamiento ni la composición exacta del dataset en la información proporcionada.

La innovación técnica de esta conversión concreta es la preservación byte a byte del backbone NVFP4 (verificada con SHA-256 por tensor) mientras se elimina la cabeza MTP de decodificación especulativa, fijando `qwen35.nextn_predict_layers=0`. Esto permite cargar los ficheros en cualquier build de llama.cpp sin la ruta `draft-mtp`, a cambio de renunciar a la decodificación especulativa. La re-release del 11 de diciembre de 2026 añadió 192 tensores `.scale` acompañantes para compatibilidad con builds posteriores al PR #28898, manteniendo los pesos idénticos bit a bit.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de 262.144 tokens.
- Razonamiento con modo thinking (etiquetas think) e modo instruct, con presets de muestreo diferenciados.
- Comprensión de imágenes mediante la torre de visión nativa emparejada con el proyector `mmproj-BF16.gguf`.
- Capacidades multilingües (etiqueta `multilingual`; el autor declara inglés como idioma principal).
- Generación de código y matemáticas heredada del modelo base Qwen3.8-27B (no se detallan métricas específicas en la información disponible).
- Soporte de conversación y endpoints compatibles (etiqueta `endpoints_compatible`).
- Comportamiento "uncensored": el tune Heretic reduce los rechazos del modelo original.
- Sin decodificación especulativa MTP en estas variantes (la cabeza fue eliminada).

## Casos de uso

- Despliegue en estación de trabajo con GPU Blackwell de 16 GB: el caso de uso principal declarado por el autor; permite servir un modelo de 27B con contexto nativo de 262K en una RTX 5060 Ti/5070 de 16 GB usando llama-server con kernels NVFP4.
- Procesamiento de documentos largos: con 262.144 tokens de contexto se pueden ingerir informes completos, bases de código o expedientes en una sola pasada sin chunking, útil para resumen y extracción de entidades.
- Análisis de imágenes con OCR y descripción: cargando el proyector de visión se pueden transcribir capturas, diagramas o documentos escaneados; si la VRAM aprieta, se puede prescindir del proyector (unos 1 GB) y operar solo texto.
- Asistente conversacional sin filtros para investigación: el tune Heretic Uncensored está pensado para escenarios donde los rechazos del modelo alineado resultan un obstáculo (red teaming, escritura creativa adulta, análisis de contenido sensible), siempre bajo responsabilidad del operador.
- Evaluación comparativa de cuantizaciones: al compartir backbone NVFP4 idéntico con los tiers MTP de la familia, sirve para medir el impacto aislado de la precisión del lm_head y los embeddings (Q2_K frente a Q3_K) en la calidad de salida.
- Prototipado local de pipelines multimodales: con llama.cpp y `--mmproj` se puede montar un servidor compatible con la API de OpenAI en hardware de consumo para pruebas de agentes y tool calling antes de escalar a infraestructura mayor.
- Fine-tuning y destilación de referencia: los GGUF permiten generar datos sintéticos con un modelo de 27B en local, útil para aumentar datasets de modelos más pequeños.

## Benchmarks y rendimiento

El autor indica explícitamente que las pruebas realizadas son "naive, single run, not comparable across setups", con un payload sintético en inglés de unos 75 kB (28 fragmentos de 512 tokens) ejecutado directamente en GPU mediante herramientas de llama.cpp. No se publican cifras de MMLU, HumanEval, GSM8K ni comparaciones formales en la información disponible.

| Aspecto | Dato disponible |
|---|---|
| Benchmarks académicos (MMLU, HumanEval, GSM8K) | No disponible |
| Metodología declarada | Sanity check de carga y generación, single run, no reproducible entre setups |
| Hardware de las pruebas | GPU Blackwell vía llama.cpp (modelo no especificado) |
| Payload | Sintético en inglés, ~75 kB, 28 chunks x 512 tokens |
| Throughput / latencia | No disponible |

## Requisitos de hardware

- VRAM estimada: unos 14,6-14,7 GB para los pesos; con caché KV para contexto largo y el proyector de visión (~1 GB) se superan los 16 GB si se usa el contexto completo, por lo que en una tarjeta de 16 GB hay que limitar `--ctx-size` o prescindir del proyector.
- GPU recomendadas: cualquier GPU Blackwell con `sm_120` (RTX 5060 Ti 16 GB, RTX 5070, RTX 5080, RTX 5090, RTX PRO Blackwell). Imprescindible soporte de kernels NVFP4 (GGML tipo 40) en llama.cpp.
- GPU no compatibles: tarjetas Ampere (RTX 30xx) y Ada (RTX 40xx) no soportan NVFP4 nativo; para esas arquitecturas hay que recurrir a otras variantes de la familia con cuantización no NVFP4.
- Cabe en GPU de consumo: sí, en las Blackwell de 16 GB o más; el autor lo plantea como el objetivo principal del repo.
- Opciones de despliegue: llama.cpp y llama-server con `--flash-attn on`; requiere un build reciente (posterior al PR #28898 para los ficheros con tensores `.scale`). No se menciona compatibilidad con vLLM, TGI u Ollama en la información disponible.
- Flags recomendados: `--ctx-size 262144`, `--flash-attn on`, `--temp 0.7 --top-p 0.95 --top-k 20` (instruct); para thinking, `temp 1.0 / top_p 0.95 / top_k 20`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| Este modelo (BUDGET/STARVED) | 26,9 B | 262.144 | NVFP4 + Q2_K/Q3_K en cabezas | Apache 2.0 | Minima huella en Blackwell 16 GB, sin MTP |
| Familia MTP del mismo autor (`esatapedico/...-NVFP4-GGUF`) | 26,9 B | 262.144 | NVFP4 + cabeza MTP | Apache 2.0 | Mayor calidad y decodificación especulativa, más VRAM |
| Modelo base `DavidAU/Qwen3.8-27B-...Heretic-Uncensored-NM-DAU` | 26,9 B | 262.144 | Pesos completos (safetensors) | Apache 2.0 | Referencia de calidad, requiere mucha más VRAM |
| `unsloth/Qwen3.8-27B-GGUF` | 27 B | 262.144 | GGUF estándar (Q4, Q5, etc.) | Apache 2.0 | Sin tune Heretic, sin NVFP4, proyector de visión idéntico |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de precisión: las cabezas lm_head y token_embd están fijadas a Q2_K (STARVED y BUDGET en embeddings) y Q3_K (BUDGET en lm_head), lo que degrada la calidad frente a los tiers MTP de la familia; el propio autor lo reconoce como "accuracy trade-offs".
- Sin decodificación especulativa: la cabeza MTP fue eliminada, por lo que se pierde la aceleración asociada en generación.
- Dependencia de hardware: requiere GPU Blackwell `sm_120` y un llama.cpp con kernels NVFP4; no funciona en Ampere, Ada ni CPU de forma práctica.
- Contexto completo inviable en 16 GB: los 262.144 tokens nativos no caben junto con los pesos y la caché KV en una tarjeta de 16 GB; hay que reducir contexto o usar cuantización de caché.
- Modelo "uncensored": el tune Heretic reduce deliberadamente los rechazos, lo que implica mayor riesgo de generar contenido dañino, sesgado o inexacto; requiere moderación externa en producción.
- Riesgo de alucinación: inherente a los modelos de 27B sin verificación; no se han publicado evaluaciones de factualidad.
- Idiomas: el autor declara inglés como principal; el soporte multilingüe no está cuantificado y el castellano no se menciona explícitamente.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el tune intermedio pueden arrastrar obligaciones adicionales; conviene revisar las licencias de `DavidAU/Qwen3.8-27B-...` y de Qwen3.8-27B.
- Fecha de creación futura (2026-09-02) y actualización (2026-12-11): metadatos coherentes con el ecosistema descrito, pero conviene verificar la vigencia de los builds de llama.cpp referenciados.
- Solo 1 like y 1.663 descargas: comunidad pequeña, sin validación independiente de calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/esatapedico/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU-NVFP4-BUDGET-GGUF
- Familia NVFP4 completa (con MTP): https://huggingface.co/esatapedico/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU-NVFP4-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU
- Proyector de visión de referencia: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Sitio del autor: https://www.esatapedico.com
