# dhyabi/Qwen4-35B-A3B-1GB-GGUF

## Resumen

Qwen4-35B-A3B-1GB-GGUF es una re-cuantización del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario dhyabi, acompañada de un runner propio (`q4lean`, construido sobre llama.cpp) que permite ejecutar el modelo manteniendo el conjunto residente del proceso por debajo de 1 GiB de RAM. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 55.518.065.792 parámetros totales según los safetensors del repositorio base, y la variante aquí publicada se distribuye en formato GGUF en cinco shards que suman 22 GiB en disco.

La relevancia de esta ficha no está en el modelo en sí, sino en la técnica de despliegue: demuestra que un MoE de decenas de miles de millones de parámetros puede generar texto en un portátil de 4 núcleos con 16 GiB de RAM manteniendo una calidad próxima al original (retención del 92,1 % en una evaluación de 200 preguntas de opción múltiple). Es un caso práctico de cuantización agresiva combinada con carga bajo demanda de expertos y un gestor de memoria residente.

Conviene subrayar que los pesos por sí solos no proporcionan ese comportamiento: cargados en llama.cpp estándar consumen mucha más memoria. La cifra de 1 GiB exige usar el runner incluido en el repositorio, con su parche del motor y su script de compilación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre transformer; 8 de 256 expertos enrutados por capa y token |
| Parámetros totales | 55.518.065.792 (según safetensors del modelo base) |
| Parámetros activos | no disponible (el nombre indica 3B activos, no confirmado en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ4_NL (tabla de embeddings n-gram con hash), Q2_K (expertos gate/up y down), Q4_K (atención Q), Q6_K (embeddings y mapas de hiperconexión), Q8_0 (routers); shard alternativo con mapas en 16 bits y routers en float32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (5 shards, 22 GiB en disco) |

## Arquitectura y entrenamiento

El modelo base es un transformer con capas de mezcla de expertos: cada capa dispone de 256 expertos enrutados, de los cuales se activan 8 por token. La publicación no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esa información corresponde a la model card del modelo original de Qwen, no incluida aquí. La model card menciona una cabeza de predicción multi-token y capacidades de visión en el modelo original, pero esta variante GGUF es solo texto y no incluye ni la visión ni dicha cabeza.

La innovación técnica de esta publicación es el runner `q4lean`. Su funcionamiento: los pesos densos que necesita cada token y que caben en memoria se fijan (primero la matriz de salida); el resto de pesos densos nunca se cargan enteros, sino que en cada multiplicación de matrices cada hilo lee del fichero un tile de filas del tamaño de la caché a un buffer privado y lo multiplica de inmediato; los expertos enrutados se leen bajo demanda en una arena de tamaño fijo con reemplazo LRU; y un hilo gestor vigila el conjunto residente y descarta páginas cacheadas antes de alcanzar el presupuesto. El repositorio incluye el código fuente, un parche del motor de llama.cpp (fijado al commit 64812a7) y el script de compilación.

## Capacidades

- Generación de texto conversacional en formato ChatML (etiquetas `im_start`/`im_end`), con soporte de etiquetas think para modo de razonamiento (desactivado en la evaluación publicada).
- Razonamiento y respuesta a preguntas de opción múltiple: la evaluación con 150 preguntas MMLU y 50 de ARC dio 0,760 de precisión con el shard por defecto y 0,780 con el shard alternativo, frente a 0,825 del modelo original alojado.
- Ejecución en CPU sin GPU, con AVX-512, manteniendo el RSS del proceso bajo 1 GiB.
- Generación determinista respecto a la ejecución sin límite de memoria: el texto generado bajo el límite de 1 GiB es idéntico token a token al generado sin límite.
- Servidor de chat local en navegador (`tools/chat_server.py` y `tools/chat.html`) con medidores de memoria y CPU en vivo.
- No incluye visión ni cabeza de predicción multi-token.
- Soporte de tool calling, function calling, agentes y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Inferencia de un MoE grande en portátiles modestos: un equipo con 4 núcleos, 16 GiB de RAM y SSD NVMe puede generar texto a 6,24 tokens/s con el runner incluido, lo que permite probar y validar el modelo sin acceso a GPU.
- Evaluación y experimentación con cuantización extrema: útil para estudiar el impacto de Q2_K en expertos y de IQ4_NL en embeddings sobre la calidad final, con una retención medida del 92,1 % respecto al original.
- Despliegue en contenedores con límite duro de memoria: la model card reporta una ejecución en Linux bajo un límite estricto de 1 GiB superada con una versión anterior del runner, lo que abre la puerta a entornos con restricciones de RSS muy severas.
- Banchmarking de técnicas de carga bajo demanda: el código del runner, el parche del motor y el log completo de medidas (`RESULTS.md`) sirven como base reproducible para investigar decodificación con pesos en disco.
- Generación de texto por lotes en segundo plano: el runner acepta un fichero `jobs.jsonl` con prompts y escribe resultados en `out.jsonl`, adecuado para tareas desatendidas en máquinas sin GPU.
- Chat local de demostración: el servidor y la interfaz web incluidos permiten montar una demo conversacional con monitorización de memoria, útil para talleres o pruebas de concepto.

## Benchmarks y rendimiento

Datos medidos por el autor en un Intel i7-1068NG7 (4 núcleos, AVX-512), 16 GiB de RAM, NVMe, macOS, solo CPU:

| Métrica | Shard denso por defecto | Shard `alt/` |
|---|---|---|
| Velocidad (8 prompts nuevos, 96 tokens cada uno) | 6,24 tok/s | 3,37 tok/s (ajustes antiguos del runner) |
| Memoria residente máxima | 942 MiB (prueba de velocidad), 954 MiB (evaluación) | 905–945 MiB |
| Precisión (200 preguntas: 150 MMLU + 50 ARC) | 0,760 | 0,780 |
| Modelo original alojado, mismas preguntas | 0,825 | 0,825 |
| Retención (local / original) | 0,921 | 0,946 |
| Mismo modelo y máquina sin límite de memoria | 11,2 tok/s | 8,7 tok/s |

La evaluación es de 200 preguntas de opción forzada con el modo de razonamiento desactivado; no es una suite completa de benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo documentado (ejecución solo CPU); no disponible para despliegue en GPU.
- GPU recomendadas: no disponible; el runner está pensado para CPU.
- ¿Cabe en GPU de consumo? No disponible; el diseño se orienta a RAM del sistema, no a VRAM.
- Memoria del sistema: el proceso se mantiene bajo 1 GiB de RSS, pero los ficheros de pesos ocupan 22 GiB en disco y el sistema operativo cachea las partes usadas; una máquina con poca RAM libre o disco lento será más lenta.
- Almacenamiento: SSD NVMe recomendado; los pesos se leen del disco bajo demanda.
- Opciones de despliegue: runner `q4lean` incluido (compilado sobre llama.cpp con parche propio, sin BLAS porque la build con Accelerate BLAS da respuestas incorrectas); llama.cpp estándar carga los pesos pero con mucho más consumo de memoria; vLLM, Ollama y TGI no están documentados para esta variante.
- Latencia y throughput: 6,24 tok/s con el shard por defecto y 11,2 tok/s sin límite de memoria, en el hardware indicado; el shard alternativo es más lento (3,37 tok/s con ajustes antiguos del runner).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| dhyabi/Qwen4-35B-A3B-1GB-GGUF | 55,5B totales (MoE) | no disponible | GGUF (5 shards) | Apache-2.0 | Cuantización extrema + runner de 1 GiB de RSS |
| Qwen/Qwen4-35B-A3B (original) | 55,5B totales (MoE) | no disponible | safetensors | Apache-2.0 | Modelo completo, requiere hardware convencional |
| ggml-org/Qwen4-35B-A3B-GGUF | 55,5B totales (MoE) | no disponible | GGUF | Apache-2.0 | Cuantizaciones estándar para llama.cpp |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Los 1 GiB se refieren al conjunto residente del proceso; la caché de ficheros del sistema operativo queda fuera, por lo que el rendimiento depende del disco y de la RAM libre.
- Las cifras están medidas solo en macOS sobre Intel; la prueba en contenedor Linux con límite duro de 1 GiB se hizo con una versión anterior del runner y no se ha repetido con la actual.
- La evaluación es de 200 preguntas de opción forzada con razonamiento desactivado; no equivale a una suite completa de benchmarks.
- Solo texto: no incluye visión ni la cabeza de predicción multi-token del modelo original.
- La cuantización Q2_K en expertos y Q4_K en atención puede degradar tareas distintas a las evaluadas (código, matemáticas, contextos largos); no hay datos al respecto.
- El shard alternativo mejora la precisión (0,780 frente a 0,760) a costa de velocidad y de mayor tamaño (1,9 GiB frente a 1,7 GiB).
- La build con Accelerate BLAS produce respuestas incorrectas; hay que compilar sin BLAS.
- Sesgos conocidos y riesgo de alucinación: no disponible en la información proporcionada; heredables del modelo base.
- Licencia Apache-2.0, igual que el original, sin restricciones adicionales conocidas para uso comercial.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; es una publicación reciente (creada el 2026-12-13) sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/dhyabi/Qwen4-35B-A3B-1GB-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de origen: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp (commit 64812a7)
