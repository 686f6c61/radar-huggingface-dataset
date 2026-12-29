# goodmai/Qwen3.5-4B-HiFloat4-MLX

## Resumen

goodmai/Qwen3.5-4B-HiFloat4-MLX es una cuantizacion en formato HiFloat4 (4 bits, punto flotante jerarquico con grupos de 64 y 16) del modelo Qwen3.5-4B, publicada por el usuario goodmai. El artefacto se ha generado con la herramienta basalt (repositorio de kodet), que convierte y verifica segun el protocolo Gate C el modelo base mlx-community/Qwen3.5-4B-4bit, y esta orientado a ejecucion nativa en Apple Silicon mediante kernelas Metal.

El resultado pesa 2,97 GB en safetensors y emplea 2.653.979.484 parametros almacenados en el formato cuantizado. En un Apple M4 Pro de 24 GB el modelo alcanza 50,74 tok/s en decodificacion y 196,93 tok/s en prefill, con un tiempo hasta el primer token (p50) de 0,142 s y un pico de memoria GPU de 4,28 GB. La relevancia actual reside en que demuestra un flujo de cuantizacion de 4 bits alternativo al estandar MLX, con kernelas propios sin fallback y verificacion de estado reciente (24 capas recurrentes, 0 no finitas).

Su proposito es ofrecer una inferencia conversacional y de generacion de texto compacta en portatiles y equipos de escritorio con chip de Apple, manteniendo la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente (tipo Qwen3.5, con 24 capas recurrentes segun la telemetria; detalles internos no disponibles) |
| Parametros totales | 2.653.979.484 (según metadatos del Hub, en pesos cuantizados) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | HiFloat4 (4 bits, punto flotante jerarquico, group1=64, group2=16); modelo base de partida en 4 bits MLX |
| Idiomas soportados | No disponible (el modelo base Qwen3.5 suele ser multilingue, pero no se especifica en la ficha) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (biblioteca mlx, cuantizacion HiFloat4) |

## Arquitectura y entrenamiento

La ficha no documenta el entrenamiento del modelo original Qwen3.5-4B: no hay datos sobre tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO. Lo que si se detalla es el proceso de cuantizacion: el artefacto se ha obtenido recuantizando mlx-community/Qwen3.5-4B-4bit con el comando `basalt models convert ... --to hifloat4`, ejecutado con el binario basalt (commit 692556b8124c, SHA-256 01ef236e5dde9f2e...). El formato HiFloat4 representa los pesos en 4 bits con dos niveles de agrupacion (grupos de 64 y de 16), lo que reduce el artefacto a 2,97 GB con un safetensors principal de SHA-256 719b944a5045cc9c.

El rasgo tecnico mas destacable es el uso de kernelas Metal nativos `basalt_hifloat4_prefill_gemm` (11.205 invocaciones, 0 fallback) y `basalt_hifloat4_qmv` (37.848 invocaciones, 0 fallback), con 49.053 hits totales y `silent_fallback=false`. La telemetria indica 24 capas recurrentes con 0 valores no finitos y 0 saturadas, y un ModelProbe que reporta perplejidad de 1,45 y entropia media de 0,77 nats. No se informa de tecnicas como decodificacion especulativa ni de atencion lineal.

## Capacidades

- Generacion de texto conversacional en modo chat, segun la etiqueta `conversational` de la ficha.
- Razonamiento con modo de pensamiento: la prueba de humo `is_prime` consumio 39 tokens de pensamiento (etiquetas think) antes de generar codigo.
- Generacion de codigo, aunque la prueba de humo no logro completar la funcion dentro del limite de 160 tokens.
- Capacidad de respuesta factual sencilla: respondio de forma literal a una pregunta sobre la capital de Francia.
- Soporte multilingue: no disponible en la ficha.
- Tool calling, function calling, uso de agentes y vision: no se documenta ninguna de estas capacidades en la informacion disponible.
- Ejecucion acelerada en Apple Silicon via kernelas Metal propietarios del formato HiFloat4.

## Casos de uso

- Asistente conversacional local en Mac: con 2,97 GB de pesos y 4,28 GB de pico de GPU, el modelo cabe en cualquier Apple Silicon con 16 GB o mas, y responde con un time-to-first-token de 0,142 s, adecuado para chat interactivo de escritorio sin conexion.
- Prototipado de aplicaciones de chat en macOS mediante `basalt serve --rest --model goodmai/Qwen3.5-4B-HiFloat4-MLX`, que expone una API REST local para integrar el modelo en herramientas de desarrollo.
- Recuperacion de informacion factual simple (preguntas y respuestas directas), como demostro la prueba con la capital de Francia, valido para asistentes de fichas o FAQ.
- Evaluacion de cuantizaciones alternativas para investigadores que quieran comparar HiFloat4 frente a MLX 4 bits estandar en el mismo modelo, midiendo perplejidad (1,45), throughput y entropia.
- Generacion de codigo auxiliar en entornos locales, como funciona pequenas o scripts, siempre que se dimensione el limite de tokens de salida por el gasto en tokens de pensamiento observado.
- Validacion de pipelines de cuantizacion de 4 bits en Apple Silicon para desarrolladores que quieran reproducir el protocolo Gate C de basalt con kernelas sin fallback.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las unicas metricas son la telemetria interna de basalt y el ModelProbe:

| Metrica | Valor medido |
|---|---|
| Tamano del artefacto | 2,97 GB |
| Throughput de decodificacion | 50,74 tok/s |
| Throughput de prefill | 196,93 tok/s |
| TTFT (p50) | 0,142 s |
| Ancho de banda logrado | 150,52 GB/s (55,1 % del pico de 273 GB/s) |
| Pico de memoria GPU | 4,28 GB |
| Kernelas Metal | 49.053 hits, 0 fallbacks, `silent_fallback=false` |
| Capas recurrentes | 24 (0 no finitas, 0 saturadas) |
| Perplejidad (ModelProbe) | 1,45 |
| Entropia media (ModelProbe) | 0,77 nats |
| Tasa de truncado de presupuesto (smoke de codigo) | 1,0 |

## Requisitos de hardware

- VRAM estimada: el pico medido en el pico de GPU es de 4,28 GB en Apple M4 Pro, con un artefacto en disco de 2,97 GB. No se dispone de mediciones en CUDA ni de estimaciones para otros formatos.
- GPU recomendadas: Apple Silicon (medido en Apple M4 Pro de 24 GB). No hay datos para A100, H100, RTX 4090 ni otras GPUs.
- Rocameces de consumidor: cabe en Apple Silicon de 16 GB o mas; la ejecucion requiere kernelas Metal de basalt, por lo que no esta indicado para GPU NVIDIA o AMD con este formato.
- Opciones de despliegue: `basalt serve --rest --model goodmai/Qwen3.5-4B-HiFloat4-MLX`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput medidos (Apple M4 Pro 24 GB): TTFT p50 de 0,142 s, 50,74 tok/s de decodificacion y 196,93 tok/s de prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Licencia | Rendimiento medido |
|---|---|---|---|---|---|
| goodmai/Qwen3.5-4B-HiFloat4-MLX | 2.653.979.484 (cuantizado) | HiFloat4 (4 bits), safetensors MLX | No disponible | Apache 2.0 | 50,74 tok/s decode, 0,142 s TTFT (M4 Pro) |
| mlx-community/Qwen3.5-4B-4bit | No disponible en la ficha | 4 bits MLX | No disponible | Apache 2.0 (lineage) | No disponible |
| Qwen3.5-4B original | 4B (nombre del modelo) | Pesos no cuantizados | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento de los modelos comparables en la informacion disponible; la unica alternativa documentada es el modelo base del que este artefacto se recuantiza.

## Limitaciones y advertencias

- El formato HiFloat4 depende de basalt y de sus kernelas Metal propietarios (`basalt_hifloat4_prefill_gemm`, `basalt_hifloat4_qmv`); si el binario no incluye esos kernelas o cambia su version, la inferencia no es portable a otros entornos como llama.cpp o vLLM.
- La prueba de humo de codigo (`is_prime`, max_tokens=160) se truncó antes de cerrar el bloque de codigo, con una tasa de truncado de 1,0; no hay evidencia de finalizacion completa de codigo ni de un pasa AST.
- Riesgo de alucinacion no medido con benchmarks publicos; la perplejidad 1,45 y la entropia 0,77 nats provienen de un ModelProbe interno y no sustituyen una evaluacion externa.
- No se especifican idiomas soportados ni longitud de contexto, por lo que no se puede garantizar comportamiento multilingue ni ventanas largas.
- La arquitectura tiene 24 capas recurrentes segun la telemetria; los fallos numericos en estado recurrente serian un riesgo en secuencias largas no evaluado.
- La ficha registra 0 descargas y 0 likes en el momento de la publicacion; es un artefacto reciente (creado el 29 de diciembre de 2026) sin validacion de terceros.
- Licencia Apache 2.0: permite uso comercial y modificaciones con atribucion, pero el modelo base Qwen3.5-4B no documenta su propia licencia en esta informacion.
- El comando de conversion usa un commit concreto de basalt y un SHA-256 de binario, de modo que la reproducibilidad depende de conservar esa version exacta.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/Qwen3.5-4B-HiFloat4-MLX
- Modelo base: https://huggingface.co/mlx-community/Qwen3.5-4B-4bit
- Repositorio de la herramienta de conversion (basalt): https://github.com/goodmai/basalt
