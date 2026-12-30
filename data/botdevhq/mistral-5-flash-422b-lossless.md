# botdevhq/Mistral-5-Flash-422B-Lossless

## Resumen

Mistral-5-Flash-422B-Lossless es un reempaquetado sin pérdida (bit-exact) del modelo Mistral 5 Flash 422B, publicado por el usuario botdevhq y derivado del checkpoint `mistralai/NemoChonk-Flash-422B-A24B-Preview`. Se trata de un modelo de generación de texto de tipo mezcla de expertos (MoE) con 422.000 millones de parámetros totales y 24.000 millones activos, adaptado para ejecutarse en Macs con Apple Silicon mediante el runtime `botdev-metal` (versión 0.13.3), orientado específicamente a equipos de 512 GB como el Mac Studio con M5 Ultra.

El reempaquetado conserva sin modificar todos los pesos originales: los expertos MoE en formato nativo MXFP4 y los pesos densos, de atención, de embedding y de salida en BF16. La model card reporta métricas de integridad como `changed_bf16 = 0` y `max_abs_vs_bf16 = 0.0`, con cero expertos podados, de ahí la denominación "lossless". Ocupa 240,5 GiB en disco repartidos en 31 shards de safetensors (el repositorio en Hugging Face suma 186,0 GB), una cifra que coincide con el build comprimido MLX de 256 GB citado en la propia ficha, que alcanza el 98,5 % de la calidad lossless.

La relevancia de este checkpoint es práctica: permite ejecutar en local un modelo de 422B parámetros sobre hardware de consumo profesional (Apple Silicon de gama alta) con decodificación de 3 tokens por paso, caché de prefijos y soporte para múltiples agentes concurrentes sin swap, algo impensable con runtimes genéricos. El modelo está publicado bajo la licencia Mistral 5 Ecosystem Open-Weight.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE); arquitectura de fondo no detallada en la información disponible |
| Parámetros totales | 422B |
| Parámetros activos | 24B |
| Longitud de contexto | 131.072 tokens en la configuración recomendada (ampliable a 262.144 en Mac de 512 GB) |
| Tipos de cuantización | MXFP4 (expertos MoE nativos) y BF16 (pesos densos, atención, embeddings y salida); compresión MLX en el build alternativo de 256 GB |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`license: other`, `license_name: mistral-5-ecosystem-open-weight`) |
| Formato de pesos | safetensors (31 shards, incluye `SHA256SUMS` y `source_bf16.json`) |

## Arquitectura y entrenamiento

El checkpoint es un MoE con 422B parámetros totales y 24B activos, donde los expertos residen en MXFP4 nativo y el resto de capas (atención, capas densas, embeddings y cabeza de salida) en BF16. No se detalla en la información disponible el número de expertos, el tipo de atención (MHA, GQA) ni si incorpora innovaciones como decodificación especulativa o atención lineal; sí se menciona en la model card el uso de "native 3-token prediction", lo que sugiere decodificación especulativa nativa de 3 tokens por paso.

No hay datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF, DPO u otras técnicas de alineación. Lo que sí está documentado es el proceso de reempaquetado: se conservan íntegros los pesos del checkpoint original `mistralai/NemoChonk-Flash-422B-A24B-Preview` sin poda de expertos ni modificaciones en BF16, verificado mediante `SHA256SUMS` y el archivo `source_bf16.json`. El runtime asociado, `botdev-metal v0.13.3`, añade caché de prefijos con hasta 4-8 slots, cuantización de KV en BF16, batch de contexto de hasta 81.920 tokens y liberación por inactividad.

## Capacidades

- Generación de texto autoregresiva en inglés u otros idiomas no confirmados (idiomas no disponibles en la información).
- Razonamiento multi-paso y soporte de agentes concurrentes: la model card reporta pruebas de 4 agentes simultáneos a ~73K tokens de contexto con 99,6 % de acierto en KV cache.
- Tool calling y function calling con caché de prefijos de conversaciones multi-turno (99,85 % de hit rate en `/v1/chat/completions` y `/v1/messages`).
- Caché de prefijos con slots dedicados (hasta 4 u 8) para reutilización entre sesiones o turnos.
- Decodificación especulativa nativa de 3 tokens por paso (modo "native 3-token prediction").
- Interfaz de servidor compatible con endpoints estilo OpenAI (`/v1/chat/completions`) y Anthropic (`/v1/messages`).
- Modo sin visión activable mediante `--no-vision`; las capacidades multimodales del modelo base no están confirmadas en la información proporcionada.

## Casos de uso

- Atención al cliente multi-turno con contexto largo: el modelo mantiene 131K tokens de ventana con KV en BF16 y caché de prefijos, lo que permite reutilizar la conversación entre turnos con casi un 100 % de aciertos de caché y servir a varios usuarios en paralelo (hasta 4-8 slots concurrentes según la configuración).
- Agentes de código y automatización de tareas: el soporte de tool calling junto con la caché de prefijos de 99,85 % en endpoints de chat permite integrar el modelo en pipelines con llamadas repetidas a funciones y reutilización de prefijos largos (conversaciones, repositorios, historiales).
- Búsqueda y razonamiento "needle in a haystack" en documentos extensos: los resultados reportados de 4/4 needles con 0 bleeds a ~73K tokens de contexto lo hacen adecuado para RAG con documentos largos y recuperación multi-documento.
- Inferencia local en Apple Silicon de gama alta: despliegue en un Mac Studio de 512 GB con M5 Ultra permitido por el empaquetado MXFP4/BF16, con 250,9 GiB de asignación GPU y sin swap, ideal para investigación o prototipado on-premise sin GPU NVIDIA.
- Evaluación y benchmarking de modelos MoE grandes en local: al ser un repack bit-exact del checkpoint original, permite reproducir resultados del modelo base sin cuantización adicional ni poda de expertos, útil para auditorías de calidad.
- Servidores de inferencia compatibles con clientes OpenAI y Anthropic: la exposición de endpoints `/v1/chat/completions` y `/v1/messages` hace posible sustituir un backend remoto por este modelo local sin reescribir las integraciones existentes.
- Investigación de interpretabilidad y análisis de pesos: al conservar los pesos BF16 originales y los expertos MXFP4 sin modificar, se puede estudiar la estructura MoE y los expertos activados sin artefactos de compresión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card aporta únicamente métricas de rendimiento del runtime `botdev-metal v0.13.3` sobre un M5 Ultra de 512 GB:

| Carga | Resultado medido |
|---|---|
| Decodificación en solitario (predicción nativa de 3 tokens) | 44-46 tok/s (25,1 tok/s base) |
| Lectura de prompt 4K en caché vacía | 1.654 tok/s (1.365 tok/s en frío a 76K) |
| 4 agentes concurrentes a ~73K de contexto | 79-92 tok/s totales (99,6 %+ de hit de KV, 4/4 needles, 0 bleeds) |
| Caché de prefijos multi-turno con tool calling | 99,85 % de hit rate en `/v1/chat/completions` y `/v1/messages` |

## Requisitos de hardware

- RAM/VRAM: el empaquetado lossless ocupa 240,5 GiB en disco y 263,5 GiB pico de memoria "wired" en el M5 Ultra de 512 GB con contexto 131K, KV BF16 y 4 slots concurrentes. No cabe en GPU consumer con 24/48 GB.
- GPU recomendada: Apple Silicon de gama alta con 512 GB de memoria unificada (Mac Studio M5 Ultra). Para Mac de 256 GB existe el build alternativo `botdevhq/Mistral-5-Flash-422B-MLX-256GB` (186,0 GiB, 98,5 % de lossless).
- GPU NVIDIA: no hay datos de despliegue en NVIDIA en la información disponible; el empaquetado está orientado a Apple Silicon mediante `botdev-metal`.
- Despliegue: runtime `botdev-metal v0.13.3` (macOS arm64, descargable desde `botdevhq/mlx-serve-releases`, SHA-256 `6e92aeb6...`), invocado con `botdev-metal serve`. No se mencionan vLLM, llama.cpp, Ollama ni TGI como opciones válidas.
- Latencia y throughput: 44-46 tok/s en solitario; 1.654 tok/s de lectura de prompt 4K; 79-92 tok/s con 4 agentes a ~73K de contexto; 99,85 % de hit de caché de prefijos en tool calling. El modo `--ctx-size 262144` o `--max-concurrent 8` es posible en Mac de 512 GB pero requiere más memoria.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Mistral-5-Flash-422B-Lossless | 422B totales / 24B activos | 131K (ampliable a 262K en 512 GB) | Mistral 5 Ecosystem Open-Weight | Hugging Face (botdevhq), runtime botdev-metal | Repack bit-exact del checkpoint original; orientado a Apple Silicon |
| `mistralai/NemoChonk-Flash-422B-A24B-Preview` | 422B / 24B activos | No disponible | No disponible | Hugging Face (mistralai) | Modelo base del que deriva este repack; pesos originales sin modificar |
| `botdevhq/Mistral-5-Flash-422B-MLX-256GB` | 422B / 24B activos | No disponible | Mistral 5 Ecosystem Open-Weight | Hugging Face (botdevhq) | Build comprimido de 186,0 GiB (98,5 % de lossless) para Mac de 256 GB |

## Limitaciones y advertencias

- Modelo base de tipo preview: el checkpoint de origen es `...-Preview`, por lo que su calidad y estabilidad en producción no están garantizadas.
- Idiomas soportados no especificados; no se puede confirmar cobertura multilingüe.
- No hay benchmarks publicados de MMLU, HumanEval, GSM8K ni similares: la evaluación de calidad es responsabilidad del usuario.
- Licencia Mistral 5 Ecosystem Open-Weight: si el usuario o un afiliado opera un negocio de Model-as-a-Service o supera 1.000 millones de dólares de ingresos en 12 meses, debe solicitar una licencia separada a Mistral antes del uso. La sección 3 exime pruebas internas temporales. Mantener `LICENSE.md` y las atribuciones al redistribuir los pesos.
- Restricciones de hardware severas: requiere ~263,5 GiB de memoria unificada en el M5 Ultra de 512 GB para funcionar sin swap con 131K de contexto; no cabe en GPUs consumer de 24-48 GB ni en Macs de 256 GB sin recurrir al build comprimido alternativo.
- Dependencia de un runtime concreto (`botdev-metal v0.13.3`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Este repack es independiente de Mistral AI y NVIDIA; no está avalado por dichos fabricantes.
- No se han publicado métricas de sesgos ni de riesgo de alucinación en la información disponible.
- El modo `--no-vision` está activado por defecto en la configuración recomendada; las capacidades de visión del modelo base no están confirmadas.

## Enlaces

- Hugging Face: https://huggingface.co/botdevhq/Mistral-5-Flash-422B-Lossless
- Licencia (referencia en el repo): LICENSE.md
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Build comprimido para 256 GB: https://huggingface.co/botdevhq/Mistral-5-Flash-422B-MLX-256GB
- Runtime botdev-metal (releases): https://huggingface.co/botdevhq/mlx-serve-releases
- Instalación de botdev-local / botdev-metal: https://bot.dev/local
- Contacto para licencias comerciales: https://mistral.ai/contact/
