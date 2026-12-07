# austindixson/throttlelm

## Resumen

throttlelm es un servidor de inferencia compatible con la API de OpenAI, escrito sobre MLX y diseñado específicamente para ejecutar el modelo Qwen3.8-Flash-Next en Apple Silicon. Lo desarrolla austindixson y se publica bajo licencia MIT. El repositorio de Hugging Face contiene únicamente el motor de inferencia (paquete Python `flash_engine`); los pesos del modelo se distribuyen por separado en otro repositorio del mismo autor.

El proyecto existe para resolver un problema concreto: el modelo objetivo es un mixture-of-experts de 512 expertos con un diseño híbrido de atención recurrente y dispersa, y el autor quería un único servidor capaz de mantener varias sesiones de agente activas en un solo Mac sin releer el mismo prompt largo en cada turno. Para ello implementa batching continuo, prefill troceado, caché de prefijos en dos niveles (RAM y SSD) y decodificación especulativa.

La relevancia actual del proyecto es doble: por un lado demuestra que es viable servir un MoE de gran tamaño cuantizado a 4 bits en hardware de consumo de Apple (M3 Max con 128 GB); por otro, documenta con mediciones reales las técnicas de optimización necesarias para ello. No obstante, la información disponible sobre el modelo subyacente (arquitectura, entrenamiento, benchmarks propios) es muy limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (512 expertos) con atención híbrida recurrente y dispersa; `model_type: qwen4_exp` |
| Parámetros totales | 147.462.750.099 (pack de 4 bits, según metadatos safetensors) |
| Parámetros activos | no disponible |
| Longitud de contexto | 32.768 tokens (límite anunciado por `/v1/models`; configurable vía `FE_CONTEXT_LENGTH`) |
| Tipos de cuantización | Pesos en 4 bits afín; caché KV en Q8 con tamaño de grupo 64 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX); pesos alojados en repositorio separado |

## Arquitectura y entrenamiento

El motor envuelve un modelo identificado internamente como Qwen3.8-Flash-Next, con `model_type: qwen4_exp` y un pack de pesos denominado Flash-V31-map. La arquitectura es un mixture-of-experts de 512 expertos combinado con un diseño híbrido de atención recurrente y atención dispersa. El pack cuantizado a 4 bits contiene 147.462.750.099 parámetros según los metadatos de safetensors, y durante las pruebas MLX reportó 85,3 GB de memoria activa.

La información disponible no detalla el proceso de entrenamiento: no se especifican el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. Lo que sí se documenta con precisión es la capa de optimización de inferencia: batching continuo de hasta 8 peticiones por paso de decodificación, prefill troceado en bloques de 2048 tokens con preempción de peticiones cortas (umbral de 512 tokens), caché de prefijos en dos niveles con bloques KV de 256 tokens encadenados por hash y checkpoints del estado recurrente cada 2048 tokens (4 GB en RAM, 16 GB en SSD), y decodificación especulativa que combina la cabeza de predicción multi-token del propio modelo (hasta 4 tokens de borrador) con prompt-lookup decoding (hasta 5 tokens adicionales), con una compuerta que desactiva el borrador cuando la tasa de aceptación es baja.

## Capacidades

- Generación de texto con decodificación greedy y muestreo, con streaming SSE.
- Razonamiento separado en el campo `reasoning_content`, con modo thinking desactivado por defecto (`FE_DEFAULT_THINKING=0`).
- Entrada de visión a través de partes de imagen al estilo OpenAI (`FE_VISION=1`).
- Tool calling / function calling en la API de chat completions.
- Salida estructurada mediante `response_format` con `json_object` y `json_schema`.
- Soporte de agentes y sesiones múltiples concurrentes gracias al batching continuo y a la caché de prefijos compartida.
- Decodificación especulativa integrada (MTP y PLD) para acelerar la generación.
- Compatibilidad con la API de OpenAI: `/v1/chat/completions`, `/v1/models`, `/health` y `/v1/cache/stats`.
- Capacidades multilingües: no disponible.

## Casos de uso

- Servicio de agentes concurrentes en un solo Mac: el batching continuo de hasta 8 peticiones por paso y la caché de prefijos en dos niveles permiten mantener varias sesiones de agente activas compartiendo el mismo system prompt sin repetir el prefill completo.
- Asistente de código en local: el motor admite tool calling y salida estructurada, de modo que puede integrarse en flujos de edición de código con llamadas a herramientas y respuestas JSON validadas por esquema.
- Procesamiento de documentos largos con visión: la entrada de imágenes estilo OpenAI y el contexto de 32.768 tokens permiten tareas de extracción o resumen sobre capturas y documentos escaneados.
- Backend compatible con OpenAI para herramientas existentes: cualquier cliente que hable el protocolo de OpenAI (streaming, `include_usage`, `cached_tokens`) puede apuntar al servidor sin cambios de código.
- Pipelines de razonamiento multi-paso: el campo `reasoning_content` separa la traza de razonamiento de la respuesta final, lo que facilita el registro y la auditoría en flujos de agentes.
- Prototipado e investigación en Apple Silicon: los flags `FE_*` permiten activar y desactivar cada optimización por separado para medir su impacto, lo que lo hace útil como banco de pruebas de técnicas de inferencia.
- Despliegue de un MoE grande en hardware de consumo: con 85,3 GB de memoria activa en un M3 Max de 128 GB, sirve como referencia para equipos que no disponen de GPUs de datacenter.

## Benchmarks y rendimiento

Mediciones del 7 de diciembre de 2026 en un Apple M3 Max de 128 GB con macOS 26.7.3 y MLX 0.32.5, pesos Flash-V31-map en 4 bits afín, decodificación greedy (`temperature: 0`), `max_tokens: 128`, tres ejecuciones por prueba y mediana reportada.

| Prueba | Directo (tok/s) | Vía proxy (tok/s) |
|---|---|---|
| 1 stream, relato | 54,7 (54,6–54,7) | 54,5 (52,5–54,7) |
| 1 stream, edición de código | 85,0 (84,9–85,2) | 84,9 (dato truncado en la información disponible) |

El resto de la tabla de benchmarks (pruebas multi-stream y otras cargas) no está disponible en la información proporcionada. No se han publicado resultados de benchmarks del modelo subyacente (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Mac con Apple Silicon obligatoriamente; todas las mediciones se hicieron en un M3 Max con 128 GB.
- Memoria activa reportada por MLX: 85,3 GB con el pack de 4 bits, por lo que no cabe en máquinas con menos memoria unificada.
- Python 3.11 o superior y MLX 0.32.5 o superior.
- Los pesos deben estar en disco local (unos 147.000 millones de parámetros en 4 bits); se descargan con `hf download` desde el repositorio de pesos.
- Caché de prefijos configurable: 4 GB en RAM y 16 GB en SSD por defecto.
- Despliegue mediante el propio servidor `flash_engine.server` o el script `tools/engine_service.sh`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido en un solo stream: entre 54,7 y 85,0 tok/s según la carga (relato frente a edición de código). No hay datos de latencia ni de throughput agregado multi-stream en la información disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos ni datos de modelos alternativos de la misma categoría (MoE de gran tamaño servidos en Apple Silicon o en local).

## Limitaciones y advertencias

- Requiere hardware Apple Silicon de gama alta: 85,3 GB de memoria activa implica un Mac con al menos 128 GB; no es desplegable en GPUs convencionales ni en equipos de consumo pequeños.
- La información sobre el modelo subyacente es escasa: no se documentan idiomas soportados, composición del dataset de entrenamiento, parámetros activos ni resultados de evaluación de calidad.
- El repositorio de Hugging Face contiene solo el motor; sin descargar los pesos del repositorio separado el servidor no es funcional.
- La licencia MIT se aplica al motor; la licencia de los pesos del modelo subyacente debe verificarse en su propio repositorio, ya que la información disponible no la especifica.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; deben evaluarse empíricamente antes de un uso en producción.
- El contexto está limitado a 32.768 tokens por defecto, muy por debajo de las ventanas de modelos actuales de gran contexto.
- Las mediciones de rendimiento provienen de una única máquina y un único día; no hay datos de latencia bajo carga sostenida ni de escalado más allá de 8 peticiones concurrentes.
- El modo thinking está desactivado por defecto; los flujos que dependan de razonamiento explícito deben solicitarse explícitamente en la petición.

## Enlaces

- Repositorio del motor en Hugging Face: https://huggingface.co/austindixson/throttlelm
- Código fuente: https://github.com/austindixson/throttlelm
- Pesos del modelo: https://huggingface.co/austindixson/Qwen3.8-Flash-Next-Unsloth-V3.1-MLX
- Notas de diseño: docs/DESIGN.md (dentro del repositorio de GitHub)
- Script de benchmark: tools/engine_bench.py (dentro del repositorio de GitHub)
