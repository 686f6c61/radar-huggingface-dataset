# LTM-Lab/Qwen3.8-40B-Ultimate-Heretic-Uncensored-Build2-v17

## Resumen

Qwen3.8-40B-Ultimate-Heretic-Uncensored-Build2-v17 es un modelo multimodal de tipo image-text-to-text publicado por LTM-Lab, derivado del checkpoint DavidAU/Qwen3.8-40B-Ultimate-Heretic-Uncensored-Build2 (Build2), que a su vez parte de la familia Qwen3.5/Qwen3.6. El autor lo presenta como una conversión del checkpoint original a una arquitectura de memoria episódica denominada V17 (`Qwen3_5V17ForConditionalGeneration`), manteniendo los pesos congelados y añadiendo código remoto de configuración y modelado.

El modelo conserva el backbone de 96 capas de DavidAU, del que 24 capas de atención completa alimentan las claves y valores de la memoria episódica, e incluye una cabeza MTP (multi-token prediction) heredada del checkpoint fuente. Con 39.958.026.224 parámetros en safetensors (aproximadamente 40B) y un repositorio de 79,9 GB en bfloat16, está pensado para despliegue en servidor con SGLang y una GPU de 96 GB.

La propuesta diferencial no es tanto el ajuste fino (abliterated/uncensored, multi-stage tuning, 27 modos de razonamiento y 27 de instruct según los tags del autor) como la capa de memoria persistente: almacena eventos con posiciones de token y factores de estado recurrente, permite recuperarlos entre peticiones y reinicios mediante un volumen Docker, y añade mecanismos de "sueño" (replay en reposo), procedimientos reutilizables y pronóstico temporal de eventos. Es relevante para quienes investigan memoria de largo plazo en LLM y agentes con estado persistente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (atención completa + capas recurrentes/SSM) con memoria episódica V17; clase `Qwen3_5V17ForConditionalGeneration`, config `qwen_dense_v17_memory_config`; 96 capas, 24 de atención completa para memoria |
| Parámetros totales | 39.958.026.224 (≈40B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 65.536 tokens en la configuración de servicio SGLang del autor |
| Tipos de cuantización | Pesos publicados en bfloat16; el ejemplo de servicio usa KV cache en fp8_e4m3; no se documentan GGUF ni otras cuantizaciones de pesos |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi (16 idiomas según los tags de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16), con código remoto Python (`configuration_qwen_dense_v17.py`, `modeling_qwen_dense_v17.py`) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint Build2 de DavidAU, un transformer de 96 capas con mezcla de atención completa y capas recurrentes (el ejemplo de servicio configura `--linear-attn-backend triton` y `--mamba-ssm-dtype float32`, lo que apunta a componentes de tipo SSM/Mamba en las capas lineales). La conversión V17 no reentrena los pesos: los ficheros BF16 conservan los hashes del release anterior y el autor indica explícitamente que los pesos permanecen congelados. Lo que añade es una capa de memoria episódica: las 24 capas de atención completa producen keys y values que se almacenan como eventos junto con posiciones de token y, en las capas recurrentes, factores de estado; ante un nuevo prompt, las queries "votan" por eventos anteriores y el lector carga los spans KV seleccionados en la atención, pudiendo reinstaurar el estado recurrente de eventos recordados directamente.

Sobre el entrenamiento original (Build2 y sus predecesores) la información disponible es escasa: los tags mencionan multi-stage tuning, GAIN Training, Cold Fusion y fine-tuning con Unsloth sobre los datasets DavidAU/Polar-STRICT-Datasets y DavidAU/F451-STRICT-Datasets, además de un proceso de abliteration/heretic para eliminar rechazos. No se especifican número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. La cabeza MTP del checkpoint fuente se conserva y el despliegue de referencia usa decodificación especulativa EAGLE con 3 pasos y 4 tokens draft.

## Capacidades

- Generación de texto conversacional multi-turno con 16 idiomas declarados (incluido español).
- Modos de razonamiento e instruct: los tags del autor declaran 27 modos de razonamiento, 27 de instruct y 9 modos "Xhigh" de razonamiento, con etiquetas think para el modo de pensamiento.
- Procesamiento image-text-to-text: pipeline declarado como multimodal, heredado del backbone de 96 capas con soporte de imagen.
- Tool calling y function calling: el servicio de referencia activa `--tool-call-parser qwen3_coder` y `--reasoning-parser qwen3-thinking`.
- Memoria episódica persistente: recuperación de observaciones por ID de evento, distinción entre ocurrencias con texto idéntico, reinstauración de estado recurrente y persistencia entre reinicios del servidor mediante volumen Docker.
- Procedimientos reutilizables: cadenas confirmadas (p. ej. equipo → pieza de repuesto → ubicación) pueden convertirse en consultas reutilizables que requieren un ejemplo positivo independiente y un control negativo antes de activarse.
- Pronóstico temporal de eventos: a partir de observaciones con marca de tiempo devuelve probabilidades del siguiente estado y cuantiles de espera restante, con registros de auditoría de predicciones y resultados.
- Escritura creativa, ficción, roleplay y generación de código según los tags del autor (Coder AI Construct, creatividad multigénero).
- Sin censura declarada (abliterated/uncensored): el modelo no aplica rechazos por defecto según la model card.

## Casos de uso

- Asistentes con memoria de largo plazo: el modelo puede recordar datos de sesiones anteriores (por ejemplo, un código de taquilla indicado semanas antes) porque los eventos se almacenan con ID propio y se recuperan por votación de queries, sobreviviendo a reinicios del servicio SGLang.
- Agentes de atención al cliente multi-sesión: con 65.536 tokens de contexto y memoria episódica persistente, puede mantener el hilo de incidencias entre conversaciones distintas y distinguir correcciones del usuario sobre datos previos.
- Automatización de almacén o inventario: los procedimientos reutilizables (equipo → repuesto → estantería) permiten construir consultas verificadas con control negativo antes de aplicarlas a nuevos sujetos, útil en asistentes de operaciones internas.
- Mantenimiento predictivo con marcas de tiempo: el pronóstico de evento siguiente y los cuantiles de espera restante sirven para estimar cuándo ocurrirá la próxima transición de estado de un equipo a partir de observaciones históricas.
- Análisis de documentos e imágenes: el pipeline image-text-to-text permite extraer información de capturas, diagramas o fotos y almacenarla como observaciones recuperables en la memoria episódica.
- Generación de código en pipelines internos: con tool calling y el parser qwen3_coder, puede integrarse en flujos de CI/CD o en asistentes de desarrollo que consultan herramientas externas.
- Escritura creativa y roleplay de largo aliento: la memoria de eventos evita perder detalles de personajes o tramas entre capítulos, y los modos creativos cubren múltiples géneros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas equivalentes, ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos BF16 ocupan unos 79,9 GB, por lo que se necesita una GPU de 96 GB (el autor indica una configuración de partida para una GPU de 96 GB con `--mem-fraction-static 0.92`).
- GPU recomendadas: H100 80 GB no es suficiente para los pesos completos en BF16 más caché; H200 141 GB, A100 80 GB (solo con cuantización, no documentada) o GPUs de 96 GB como la RTX PRO 6000 Blackwell. El autor no documenta configuraciones para GPUs de consumo.
- GPU de consumo: no cabe en GPUs consumer de 24-48 GB en BF16 sin cuantización adicional, que no está documentada en la información disponible.
- Opciones de despliegue: SGLang mediante la imagen Docker `lovewin10/sglang-v17` (con backend flashinfer para atención, triton para atención lineal y decodificación especulativa EAGLE); la librería declarada es transformers con código remoto, pero no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La configuración de referencia usa 2 slots de petición simultáneos (`--max-running-requests 2`), 16.384 tokens de prefill máximo y KV cache en fp8_e4m3 con `--max-mamba-cache-size 8`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Memoria persistente | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-40B-Ultimate-Heretic-Uncensored-Build2-v17 | ≈40B (39.958.026.224) | 65.536 tokens (config. de servicio) | Sí, episódica V17 con store en disco | Apache 2.0 | Hugging Face, 94 descargas |
| LTM-Lab/Qwen3.8-40B-Ultimate-Heretic-Uncensored-Build2-v16 (predecesor) | ≈40B | No disponible | No documentada | Apache 2.0 | Hugging Face |
| DavidAU/Qwen3.8-40B-Ultimate-Heretic-Uncensored-Build2 (fuente) | ≈40B | No disponible | No | No disponible en la información | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada; la comparación se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo sin censura (abliterated/heretic): no aplica rechazos por defecto, lo que implica riesgo de generar contenido dañino, ilegal o sesgado; requiere filtros y moderación externos en producción.
- Riesgo de alucinación no evaluado: no hay benchmarks publicados que cuantifiquen fiabilidad factual ni razonamiento.
- La memoria episódica depende de la imagen Docker propietaria `lovewin10/sglang-v17` y de código remoto con `--trust-remote-code`; auditar ambos antes de desplegar en entornos sensibles.
- El store de memoria persiste en un volumen Docker; su formato (FORMAT 8) y su gestión no están documentados en detalle, lo que complica la portabilidad y el borrado selectivo de datos.
- Contexto de servicio limitado a 65.536 tokens y 2 peticiones concurrentes en la configuración de referencia, lo que restringe el throughput en producción.
- No se documentan cuantizaciones de pesos (GGUF, AWQ, GPTQ), por lo que el despliegue queda ligado a GPUs de 96 GB o superiores.
- La model card está parcialmente en chino tradicional y los detalles de entrenamiento (tokens, datasets, RLHF/DPO) son escasos; la procedencia de los datos de ajuste (Polar-STRICT y F451-STRICT) no está auditada en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero la cadena de modelos base (Qwen y ajustes de DavidAU) debería verificarse por si impone condiciones adicionales.
- Solo 94 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy reducido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LTM-Lab/Qwen3.8-40B-Ultimate-Heretic-Uncensored-Build2-v17
- Checkpoint fuente fijado (v16): https://huggingface.co/LTM-Lab/Qwen3.8-40B-Ultimate-Heretic-Uncensored-Build2-v16/tree/4155a2c99189810bfeaf306e67415f2dcd21d3fb
- Modelo base original de DavidAU: https://huggingface.co/DavidAU/Qwen3.8-40B-Ultimate-Heretic-Uncensored-Build2
- Imagen Docker SGLang V17: https://hub.docker.com/r/lovewin10/sglang-v17
