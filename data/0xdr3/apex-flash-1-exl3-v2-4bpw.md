# 0xdR3/apex-flash-1-exl3-v2-4bpw

## Resumen

`apex-flash-1-exl3-v2-4bpw` es una cuantización EXL3 v2 del modelo `cantina-security/apex-flash-1`, un modelo de pesos abiertos orientado a seguridad desarrollado por Cantina Security como post-entrenamiento por RL de `zai-org/GLM-5.3-Flash`. El checkpoint publicado por el usuario 0xdR3 empaqueta los pesos en formato EXL3 con una precisión media de 4,02 bits por peso (bpw) mediante el codebook `mul1`, reduciendo el modelo original de 321.000 millones de parámetros a 153,3 GiB (164,6 GB) repartidos en 23 shards de `safetensors`.

La cuantización está pensada específicamente para el motor de inferencia TensorFold y conserva sin cuantizar las embeddings, las normas, las puertas del router, las proyecciones pequeñas de atención lineal y el tower de visión, además de aplicar precisión variable (4 bits en expertos enrutados y capa MTP, 5-6 bits en atención y 6 bits en `lm_head`). El modelo es multimodal (pipeline `image-text-to-text`), soporta etiquetas think y decodificación especulativa tanto con un drafter externo DFlash2 como con la capa MTP integrada en el checkpoint. Por su enfoque en seguridad, su contexto de hasta 256K tokens y su licencia MIT, es relevante para equipos que necesitan desplegar análisis de vulnerabilidades, agentes de ciberseguridad o evaluación de exploits en infraestructura propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta `glm5_next`; derivado de `zai-org/GLM-5.3-Flash`) |
| Parametros totales | 82.245.681.246 según metadatos del Hub; la model card del autor describe el modelo base como de 321B parámetros |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 256K tokens (verificado en las pruebas de prefill del autor) |
| Tipos de cuantizacion | EXL3 v2 (`mul1`, `out_scales: auto`), 4,02 bpw de media; `head_bits: 6`, `mtp_bits: 4`; expertos enrutados y MTP a 4 bits, MLP densa y expertos compartidos a 4-5 bits, atención a 5-6 bits, `lm_head` a 6 bits; embeddings, normas, router y tower de visión sin cuantizar |
| Idiomas soportados | inglés (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (23 shards, 153,3 GiB / 164,6 GB) + `quantization_config.json` |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de la familia GLM-5.3-Flash de Z.ai, post-entrenado mediante refuerzo (RL) por Cantina Security para tareas de seguridad. La model card de esta cuantización no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas concretas de RLHF o DPO; solo indica la relación `quantized` respecto al checkpoint base.

La innovación técnica principal de este repositorio es la cuantización EXL3 v1.7.2 con codebook `mul1` y calibración de 250 × 2048, que aplica precisión variable por tipo de tensor para preservar la calidad en las capas sensibles (atención, `lm_head`, tower de visión) mientras comprime agresivamente los expertos MoE. Además, el checkpoint incluye una capa MTP (multi-token prediction) cuantizada a 4 bits en `layers.45` (incluida `eh_proj`) para decodificación especulativa interna, y es compatible con el drafter externo DFlash2. Está formateado para TensorFold con kernels nativos `mul1`, caché KV paginada en FP8 y soporte de visión.

## Capacidades

- Generación de texto conversacional y razonamiento con modo de pensamiento (etiquetas think).
- Procesamiento de imagen y texto (`image-text-to-text`), con tower de visión sin cuantizar.
- Capacidades orientadas a ciberseguridad: el modelo base está post-entrenado por RL para tareas de seguridad y evaluado en WebExploitBench (AgentCyberRange / CAGE).
- Decodificación especulativa mediante capa MTP integrada o drafter externo DFlash2.
- Contexto largo de hasta 256K tokens.
- Capacidades multilingües limitadas a inglés y chino.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Análisis de vulnerabilidades y evaluación de exploits: el modelo base está post-entrenado específicamente para seguridad y evaluado en el subconjunto público de 5 objetivos de WebExploitBench (`comfyui`, `jetlinks`, `prestashop`, `siyucms`, `white-jot...`), por lo que puede emplearse en entornos controlados de pentesting y rangos de ciberejercicio.
- Agentes de ciberseguridad multi-paso: con 256K tokens de contexto y decodificación especulativa, puede mantener cadenas largas de razonamiento sobre logs, tráfico de red y código de aplicaciones objetivo.
- Revisión de código con contexto extenso: el contexto de 256K permite analizar repositorios completos o ficheros de configuración grandes en una sola pasada, con un throughput de prefill de ~2.900-3.000 tok/s en 2× DGX Spark.
- Asistentes conversacionales bilingües inglés-chino: el modelo soporta ambos idiomas de forma nativa, adecuado para soporte técnico en organizaciones con equipos en esas regiones.
- Análisis de capturas de pantalla e interfaces: al ser multimodal con tower de visión sin cuantizar, puede interpretar imágenes de aplicaciones web durante auditorías o pruebas de UI.
- Despliegue en infraestructura propia con requisitos de licencia permisiva: la licencia MIT permite uso comercial sin restricciones, a diferencia del drafter DFlash2 (CC BY-NC-ND 4.0), por lo que conviene usar `DRAFTER=mtp` o `DRAFTER=none` en producción comercial.
- Evaluación comparativa de cuantizaciones: útil para investigadores que quieran medir la degradación de calidad de EXL3 4 bpw frente al checkpoint original en tareas de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card menciona una evaluación en WebExploitBench (AgentCyberRange / CAGE) sobre el subconjunto público de 5 objetivos, pero el texto proporcionado está truncado antes de mostrar los resultados numéricos.

Sí se publican datos de rendimiento de inferencia en 2× NVIDIA DGX Spark (TP=2, ConnectX-7 RoCE v2):

| Modo | Concurrencia | tok/s agregado | tok/s por stream | TTFT |
|---|---:|---:|---:|---:|
| DFlash2 | ×1 | 60,0 | 60,0 | 196 ms |
| DFlash2 | ×2 | 77,4 | 40,0 | 318 ms |
| DFlash2 | ×3 | 92,1 | 32,4 | 430 ms |
| DFlash2 | ×4 | 103,3 | 27,0 | 538 ms |
| MTP | ×1 | 48,6 | 48,6 | 200 ms |
| MTP | ×2 | 55,1 | 28,1 | 320 ms |
| MTP | ×3 | 66,9 | 22,7 | 429 ms |
| MTP | ×4 | 73,1 | 18,9 | 531 ms |

Prefill (DFlash2, contexto creciente): 2.928,1 tok/s a 4K (TTFT 1,63 s), 3.084,6 tok/s a 8K, 3.028,3 tok/s a 16K, 3.021,1 tok/s a 32K, 2.951,4 tok/s a 64K, 2.920,0 tok/s a 128K y 2.825,5 tok/s a 256K (TTFT 93,01 s). Con MTP los valores son ligeramente inferiores (2.621,3 tok/s a 256K, TTFT 100,23 s).

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 153,3 GiB (164,6 GB) en EXL3 4,02 bpw, por lo que no caben en una única GPU consumer ni en una A100 80 GB; se requiere un mínimo de ~2× 80 GB para pesos, más espacio para caché KV FP8 y activaciones.
- GPU recomendadas: el autor proporciona una receta probada para 2× NVIDIA DGX Spark (TP=2 sobre ConnectX-7 RoCE v2); en general, configuraciones multi-GPU con al menos 160-200 GB agregados de VRAM (H100/H200, A100 80 GB en pares o más, o nodos DGX).
- GPU consumer: no cabe en RTX 4090 ni en GPUs de 24-48 GB.
- Opciones de despliegue: motor TensorFold con la receta `apex-flash-1-exl3-4bpw-tensorfold-v2` (Docker, TP=2, API compatible con OpenAI en `http://<host>:8888/v1`); los kernels EXL3 `mul1` son nativos de TensorFold, por lo que no se indica soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 60 tok/s por stream con DFlash2 a concurrencia 1 (196 ms TTFT) y 103,3 tok/s agregados a concurrencia 4; con MTP integrado, 48,6 tok/s por stream a concurrencia 1 y 73,1 tok/s agregados a concurrencia 4, según las mediciones del autor en 2× DGX Spark.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| apex-flash-1-exl3-v2-4bpw | 82,2B según Hub (base descrito como 321B) | hasta 256K | MIT | Hugging Face, 23 shards safetensors, motor TensorFold |
| cantina-security/apex-flash-1 (base) | 321B (según model card) | no disponible | no disponible | Hugging Face |
| zai-org/GLM-5.3-Flash | no disponible | no disponible | no disponible | Hugging Face |
| incoai/GLM-5.3-Flash-DFlash2 (drafter) | no disponible | no disponible | CC BY-NC-ND 4.0 (no comercial) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El drafter externo DFlash2 (`incoai/GLM-5.3-Flash-DFlash2`) tiene licencia CC BY-NC-ND 4.0, no comercial; para uso comercial debe usarse `DRAFTER=mtp` o `DRAFTER=none`.
- El modelo está especializado en seguridad y post-entrenado por RL para tareas ofensivas; su uso debe restringirse a entornos autorizados y rangos de prueba.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- Riesgo de alucinación no evaluado en la información disponible; en tareas de seguridad, las salidas deben verificarse manualmente.
- La cuantización EXL3 a 4,02 bpw puede degradar la calidad respecto al checkpoint original; no se publican métricas de degradación.
- Los kernels EXL3 `mul1` son específicos de TensorFold; no hay constancia de soporte en otros motores de inferencia.
- El repositorio tiene 1 descarga y 0 likes en el momento de la consulta; es un checkpoint reciente y poco validado por la comunidad.
- Los metadatos del Hub indican 82,2B parámetros mientras la model card describe el base como de 321B; esta discrepancia debe resolverse antes de planificar hardware.
- La evaluación en WebExploitBench aparece truncada en la información disponible; no se pueden citar resultados numéricos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/0xdR3/apex-flash-1-exl3-v2-4bpw
- Modelo base: https://huggingface.co/cantina-security/apex-flash-1
- Motor de inferencia TensorFold: https://github.com/ashhart/TensorFold
- Receta de despliegue v2 para 2× DGX Spark: https://github.com/havok87/apex-flash-1-exl3-4bpw-tensorfold-v2
- WebExploitBench (AgentCyberRange): https://agentcyberrange.io/
