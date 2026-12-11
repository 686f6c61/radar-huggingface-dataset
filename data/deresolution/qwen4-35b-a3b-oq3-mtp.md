# deresolution/Qwen4-35B-A3B-oQ3-mtp

## Resumen

Qwen4-35B-A3B-oQ3-mtp es una cuantización de precisión mixta del modelo Qwen4-35B-A3B, publicada por el usuario deresolution mediante la herramienta oQ (oMLX v0.8.6rc1) y distribuida en formato MLX para su ejecución en hardware Apple Silicon. El checkpoint combina pesos del modelo de lenguaje, la torre de visión, una cabeza MTP (multi-token prediction) y una tabla de embeddings N-gram, todo ello empaquetado en safetensors con una media efectiva de 4,345 bits por peso (3,976 bits/peso excluyendo la tabla N-gram).

El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) con 35.038B parámetros lógicos en el componente de lenguaje, aunque el checkpoint completo almacena 56.823B pesos contando la tabla N-gram (20.480B) y la cabeza MTP (0.859B). La cuantización reduce el peso en disco a 30,9 GB, lo que permite ejecutarlo en equipos con 32 GB de memoria unificada, como el Apple M5 empleado en los benchmarks del autor.

La relevancia de esta ficha radica en que documenta un caso práctico de cuantización agresiva (3-4 bits) con preservación de capacidades multimodales y decodificación especulativa, orientada a inferencia local en Mac. No obstante, la información pública es limitada: no se detallan la licencia, los idiomas ni los datos de entrenamiento del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con torre de visión y cabeza MTP; librería MLX |
| Parámetros totales | 56.823.261.843 (checkpoint completo); 35.038B en el modelo de lenguaje |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (benchmarks hasta 65.536 tokens; 128K no evaluado) |
| Tipos de cuantización | Afín 3, 4, 5, 6 y 8 bits (grupo 64 y 128), BF16, N-gram afín 4 bits (grupo 32); media 4,345 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El checkpoint es una cuantización del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos con 35.038B parámetros lógicos en el módulo de lenguaje. A este se añaden tres componentes diferenciados: una torre de visión de 0,447B parámetros (0,832 GiB en disco), una cabeza MTP de 0,859B parámetros (0,458 GiB) para decodificación multi-token predictiva y una tabla de embeddings N-gram de 20.480B parámetros (11,921 GiB) cuantizada a 4 bits con grupo 32. La distribución de bits es heterogénea: el 56,7% de los pesos lógicos se almacena a 3 bits (grupo 64), mientras que capas selectivas se conservan a 4, 5, 6 y 8 bits, y un 0,827% permanece en BF16.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens procesados ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La innovación técnica destacable del checkpoint es la preservación de la cabeza MTP, que permite decodificación especulativa adaptativa (profundidad máxima 2) y se compara en los benchmarks con la verificación DFlash2. La cuantización fue realizada con oMLX v0.8.6rc1 y el autor indica que se re-cuantizó el 2026-12-07, por lo que versiones anteriores deben descartarse.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento de imágenes mediante la torre de visión incluida (0,447B parámetros).
- Decodificación multi-token predictiva (MTP) con profundidad adaptativa máxima de 2, orientada a reducir la latencia de generación.
- Verificación especulativa alternativa mediante DFlash2, seleccionable en tiempo de ejecución.
- Soporte de decodificación con caché KV en FP16 y cuantización TurboQuant (desactivada en los benchmarks del autor).
- Offload a SSD de la tabla de embeddings N-gram (PLE SSD offload), que permite ejecutar el modelo en equipos con memoria unificada limitada.
- Procesamiento por lotes continuo (continuous batching) con tamaño de lote 2 en las pruebas publicadas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint ocupa 30,9 GB y cabe en un Mac con 32 GB de memoria unificada, lo que permite ejecutar un MoE de 35B parámetros en hardware de consumo sin GPU dedicada. Los benchmarks del autor confirman un pico de 20,24 GiB durante la generación con prompts de 64K.
- Procesamiento de documentos con imágenes: la torre de visión integrada permite tareas de OCR, descripción de capturas o extracción de datos de PDFs escaneados, ejecutadas íntegramente en local sin enviar datos a la nube.
- Asistentes de código en local: el perfil de benchmark "Code (Python)" y la generación sostenida de 42-64 tokens/s en el M5 lo hacen viable para autocompletado y revisión de código en entornos de desarrollo sin conexión.
- Prototipado de agentes con contexto largo: la ventana evaluada hasta 65.536 tokens y el TTFT de 60,3 s en ese límite permiten mantener conversaciones multi-turno con historiales extensos, aunque la latencia de prefill limita la interactividad en prompts muy largos.
- Investigación en cuantización: la distribución heterogénea de bits (3 a 8 bits más BF16) y la comparación MTP frente a DFlash2 publicada por el autor sirven como referencia para estudiar el impacto de la cuantización mixta en modelos MoE multimodales.
- Despliegue con offload en equipos ajustados: la tabla N-gram de 20.480B parámetros puede descargarse a SSD, reduciendo la presión sobre la memoria unificada y permitiendo ejecutar el modelo con menos de 32 GB si se acepta penalización de latencia.
- Evaluación comparativa de decodificación especulativa: los enlaces al leaderboard de oMLX permiten reproducir y comparar las configuraciones MTP y DFlash2 en condiciones controladas.

## Benchmarks y rendimiento

El autor publica mediciones de throughput en un Apple M5 (10 núcleos GPU, 32 GB, macOS 27.2.1, oMLX 0.8.6rc1), con 128 tokens generados y prompts de 1K a 64K.

| Prompt (tokens) | TTFT (ms) | Prefill (tok/s) | Generación (tok/s) | E2E (s) | Memoria pico (GiB) |
|---:|---:|---:|---:|---:|---:|
| 1.024 | 927,6 | 1.104,0 | 59,8 | 3,070 | 17,96 |
| 4.096 | 3.140,7 | 1.304,2 | 58,2 | 5,342 | 18,36 |
| 8.192 | 6.490,5 | 1.262,2 | 59,4 | 8,651 | 18,40 |
| 16.384 | 13.840,1 | 1.183,8 | 64,4 | 15,831 | 18,80 |
| 32.768 | 29.111,4 | 1.125,6 | 60,7 | 31,228 | 19,28 |
| 65.536 | 60.290,6 | 1.087,0 | 42,1 | 63,348 | 20,24 |

Con lote 2 y prompt de 1K: prefill de 1.029,3 tok/s, generación de 71,1 tok/s, TTFT medio de 1.976,6 ms y E2E de 5,548 s. La configuración DFlash2 alcanza 45,0 tok/s de generación y 1.143,5 tok/s de prefill a 64K, frente a 42,1 y 1.087,0 con MTP (incrementos del 6,9% y 5,2%, comparación indicativa según el autor). No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el checkpoint pesa 30,9 GB en disco; los benchmarks registran un pico de 20,24 GiB con prompts de 64K y 17,96 GiB con 1K, gracias al offload de la tabla N-gram a SSD.
- GPU recomendadas: Apple Silicon con al menos 32 GB de memoria unificada (el autor valida M5 de 10 núcleos GPU). No hay datos para GPU NVIDIA o AMD, ya que el formato es MLX.
- GPU de consumo: cabe en un Mac de 32 GB; con 64 GB o más se puede desactivar el offload y reducir la latencia. No es ejecutable en GPUs consumer tipo RTX 4090 mediante MLX.
- Opciones de despliegue: oMLX (v0.8.6rc1 o superior) con perfiles MTP o DFlash2; llama.cpp, vLLM, TGI y Ollama no soportan el formato MLX de este checkpoint.
- Latencia y throughput: 42-64 tokens/s de generación y 1.087-1.304 tokens/s de prefill en M5; TTFT de 0,93 s con 1K y 60,3 s con 64K. Utilización GPU del 98,7-99,3% en las pruebas.
- Advertencia operativa: el autor reporta un timeout de unload/reclaim tras el barrido completo, con memoria activa residual de 16,27 GB, resuelto reiniciando el servidor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ3-mtp | 56,823B totales (35,038B LM) | no disponible (evaluado a 64K) | MLX safetensors | no disponible | Hugging Face, 156 descargas |
| Qwen4-35B-A3B (base) | 35B LM | no disponible | no disponible | no disponible | no disponible en la información |
| Alternativas MLX de 3-4 bits | no disponible | no disponible | MLX | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas concretas de la misma categoría (mismo tamaño o misma tarea). La comparación interna más relevante es la de los perfiles MTP y DFlash2 del propio checkpoint, documentada en la sección de benchmarks.

## Limitaciones y advertencias

- La licencia no está declarada en la información disponible; no se puede confirmar el uso comercial del checkpoint ni del modelo base.
- No se especifican los idiomas soportados; el comportamiento multilingüe es incierto.
- La cuantización a 3 bits en el 56,7% de los pesos lógicos puede degradar la calidad frente al modelo base; el autor no publica evaluaciones de precisión más allá del piloto de exactitud mencionado (100 ejemplos por tarea, resultados no incluidos en la información).
- El checkpoint depende de MLX y oMLX; no es portable a ecosistemas CUDA (vLLM, TGI) ni a llama.cpp/Ollama sin conversión adicional.
- El offload de la tabla N-gram a SSD introduce dependencia de la velocidad de disco y puede aumentar la latencia en equipos con almacenamiento lento.
- Riesgo de alucinación: no evaluado en la información disponible; aplicable el riesgo genérico de los modelos de lenguaje.
- Sesgos conocidos: no documentados.
- El autor reporta un timeout de unload/reclaim tras ejecuciones largas que deja memoria residual; en producción conviene monitorizar y reiniciar el servidor.
- El prompt de 128K no ha sido evaluado; el contexto máximo real es desconocido.
- La model card advierte de que las mediciones pueden variar con la carga del sistema y la temperatura; no son reproducibles de forma estricta.
- El checkpoint fue re-cuantizado el 2026-12-07; copias anteriores deben descartarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/deresolution/Qwen4-35B-A3B-oQ3-mtp
- Repositorio de oQ/oMLX: https://github.com/jundot/omlx
- Leaderboard MTP 1K: https://omlx.ai/benchmarks/performance/184q8zjx
- Leaderboard MTP 4K: https://omlx.ai/benchmarks/performance/rf0fm9i7
- Leaderboard MTP 8K: https://omlx.ai/benchmarks/performance/8opu0utx
- Leaderboard MTP 16K: https://omlx.ai/benchmarks/performance/8rk3yrwm
- Leaderboard MTP 32K: https://omlx.ai/benchmarks/performance/ok9z5x9n
- Leaderboard MTP 64K: https://omlx.ai/benchmarks/performance/nkjmcarn
- Leaderboard DFlash2 1K: https://omlx.ai/benchmarks/performance/n7llmeta
- Leaderboard DFlash2 4K: https://omlx.ai/benchmarks/performance/821k5qp7
- Leaderboard DFlash2 8K: https://omlx.ai/benchmarks/performance/2fjv6uoe
- Leaderboard DFlash2 16K: https://omlx.ai/benchmarks/performance/bmgtv0rb
- Leaderboard DFlash2 32K: https://omlx.ai/benchmarks/performance/od8t9gcc
- Leaderboard DFlash2 64K: https://omlx.ai/benchmarks/performance/7648wnul
- DFlash parcial 1K: https://omlx.ai/benchmarks/performance/c4y959xn
- DFlash parcial 4K: https://omlx.ai/benchmarks/performance/3crl9g8l
- DFlash parcial 8K: https://omlx.ai/benchmarks/performance/zu6f2gno
- DFlash parcial 16K: https://omlx.ai/benchmarks/performance/s1ok6fqv
