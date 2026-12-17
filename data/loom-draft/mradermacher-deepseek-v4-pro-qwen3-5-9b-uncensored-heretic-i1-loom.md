# loom-draft/mradermacher-DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-loom

## Resumen

Este repositorio es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por `loom-port` a partir de un checkpoint GGUF cuantizado en Q4_K_M del modelo `DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1`, distribuido originalmente por `mradermacher`. No es un modelo entrenado de cero ni un fine-tuning nuevo: es un artefacto de portabilidad que traduce el GGUF a programas ejecutables por el runtime `hrx-loom` sobre GPUs AMD (ROCm), pensado para el acelerador integrado Strix Halo (gfx1151).

El modelo subyacente, segun la nomenclatura del autor original, es un transformer de aproximadamente 9.000 millones de parametros derivado de una familia Qwen3.5, con modificaciones de "uncensored" y "heretic" (ablacion de rechazos) y un supuesto origen DeepSeek-V4-Pro. El paquete Loom expone una API compatible con OpenAI (`/v1/chat/completions`), con una ventana de contexto de 40.960 tokens por peticion, un maximo de 4.096 tokens de salida y concurrencia de una sola peticion.

Su relevancia es acotada pero tecnica: es un ejemplo temprano de compilacion de pesos GGUF a un runtime nativo de AMD fuera de llama.cpp, y la propia tarjeta advierte de que se trata de un "draft runtime" que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servir. El repositorio tiene 0 descargas, 0 likes y un tamano de 0,0 GB en el momento de la consulta, por lo que la evidencia de funcionamiento es escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5 segun la nomenclatura del checkpoint); detalles internos no disponibles |
| Parametros totales | ~9.000 millones (inferido del sufijo "9B"); cifra exacta no disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF); no se listan otras variantes en este repositorio |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado como programas `.loom` y `weights.loom` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Runtime | `hrx-loom` (build concreto de loom-port `c78994a957`, ROCm/hrx-system `4804a0259e`) |
| Modelo base | `mradermacher/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF` |
| Tamano del repositorio | 0,0 GB (segun metadatos de Hugging Face) |
| Fecha de creacion | 2026-12-17 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo subyacente. La nomenclatura del checkpoint (`DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1`) sugiere una base de la familia Qwen3.5 de 9B con modificaciones de "uncensored" (eliminacion o reduccion de comportamientos de rechazo) y "heretic" (ablacion de direcciones de rechazo), pero no se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF, DPO o tecnicas de alineacion. Tampoco se documenta ninguna innovacion tecnica como decodificacion especulativa (la tarjeta la marca como "not applicable" en el paquete Loom) o atencion lineal.

Lo que si esta documentado es la capa de despliegue: `loom-port` (commit `c78994a957`) genera, sin intervencion de un LLM en el bucle, programas `.loom` y un archivo `weights.loom` a partir del GGUF Q4_K_M, junto con `tokenizer.json` y `llm_config.json`. El paquete se ejecuta sobre `loom-serve` con `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizacion en GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). La tarjeta declara explicitamente que es un "draft runtime": las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlo todavia, y hay que compilar `loom-serve` desde el mismo commit de loom-port con Bazel.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno extensas.
- Salida maxima de 4.096 tokens por respuesta.
- Tool calling / function calling: estado "not determined" en la tarjeta; no hay evidencia registrada.
- Razonamiento / modo thinking: estado "not determined"; el campo "reasoning effort" se marca como no aplicable.
- Entrada de imagen: no soportada por Loom, aunque la tarjeta indica que el modelo original si la tiene.
- Entrada y salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Decodificacion especulativa: no aplicable.
- Concurrencia: una sola peticion simultanea.
- Capacidades multilingues: no disponibles (no se declaran idiomas).

## Casos de uso

- Asistente conversacional local en equipos con GPU AMD Strix Halo: el paquete se sirve con `loom-serve` y expone un endpoint compatible con OpenAI, de modo que clientes existentes (por ejemplo, interfaces tipo chat o scripts con el SDK de OpenAI) pueden apuntar a `http://127.0.0.1:8080/v1/chat/completions` sin cambios de codigo.
- Analisis de documentos largos: la ventana de 40.960 tokens permite cargar informes, contratos o articulos completos en una sola peticion y hacer preguntas sobre ellos, siempre que la salida se limite a 4.096 tokens.
- Evaluacion de runtimes alternativos a llama.cpp: el repositorio incluye puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) pensadas para comparar la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF, lo que lo convierte en un banco de pruebas para validar kernels generados.
- Prototipado de inferencia en hardware AMD integrado: util para desarrolladores que quieren medir latencia y throughput en gfx1151 antes de comprometerse con un despliegue en produccion, aunque las mediciones de rendimiento de este paquete aun no se han vuelto a medir.
- Generacion de codigo y texto en entornos sin GPU NVIDIA: al ejecutarse sobre ROCm, ofrece una alternativa para flujos de generacion asistida en estaciones de trabajo AMD, con la reserva de que el tool calling no esta verificado.
- Experimentacion con modelos "uncensored": investigadores que estudian el efecto de la ablacion de rechazos pueden comparar este checkpoint con su base sin modificar, aunque la licencia MIT y la falta de documentacion sobre el entrenamiento limitan las conclusiones reproducibles.
- Integracion en pipelines de CI para pruebas de regresion de inferencia: las puertas de correccion y el formato `REPORT.md` con comandos y valores de cada ejecucion permiten automatizar comparaciones token a token frente a llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta del paquete incluye una seccion "Performance vs llama.cpp" para Strix Halo (gfx1151), pero indica explicitamente que "the results for this package are not yet re-measured". Todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured", es decir, sin evidencia registrada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Para un modelo de ~9B en Q4_K_M, la estimacion habitual ronda los 6-7 GB de pesos, mas la memoria del pool fijo (`--pool_backing=fixed`) y el contexto de 40.960 tokens; el paquete no publica cifras medidas.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la tarjeta. No se documentan resultados en otras GPU.
- Compatibilidad con GPU de consumo: el hardware de referencia es un acelerador integrado AMD; no hay datos para RTX 4090, A100 ni H100, y el runtime es especifico de ROCm/hrx-system.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`, pero requiere compilar desde el commit `c78994a957` de loom-port para este paquete) y Lemonade (`lemonade pull loom-draft/...`), aunque la tarjeta advierte de que Lemonade todavia no puede servirlo.
- Parametros de ejecucion recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.
- Latencia y throughput: no disponibles; no se han vuelto a medir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Loom, Q4_K_M) | ~9B | 40.960 tokens | `.loom` / `hrx-loom` (draft) | MIT | Repo con 0 descargas; runtime no publicado |
| `mradermacher/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF` | ~9B | No disponible | GGUF / llama.cpp | No disponible en la informacion | Modelo base del paquete |
| Alternativas de ~9B en GGUF (familia Qwen3.5, Llama 3.1 8B, Gemma 2 9B) | 8-9B | 8k-128k segun modelo | GGUF / llama.cpp, Ollama, vLLM | Variables | Ampliamente disponibles |

La comparacion cuantitativa con alternativas no esta disponible: no hay benchmarks publicados para este paquete ni datos de rendimiento medidos en Strix Halo. La diferencia principal frente a un GGUF convencional no es de calidad del modelo, sino de runtime: este repositorio sustituye llama.cpp por programas `.loom` generados para ROCm.

## Limitaciones y advertencias

- Runtime en estado draft: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir el paquete; es necesario compilar `loom-serve` desde el commit `c78994a957` de loom-port con Bazel.
- Sin evidencia de correccion: todas las puertas de la tarjeta figuran como "not yet re-measured", por lo que no hay prueba registrada de que la salida coincida con la referencia de llama.cpp.
- Tool calling, razonamiento y muestreo sin determinar: no se puede asumir soporte de function calling ni de modo thinking en produccion.
- Sin soporte de vision en Loom, aunque el modelo original la tenga.
- Concurrencia limitada a una peticion simultanea y salida maxima de 4.096 tokens, lo que restringe escenarios de alto trafico o respuestas muy largas.
- Modelo "uncensored" / "heretic": la ablacion de rechazos puede aumentar la probabilidad de contenido inapropiado o de respuestas a peticiones daninas; requiere filtros y politicas de uso en produccion.
- Riesgo de alucinacion no cuantificado: no hay evaluaciones publicadas de fidelidad ni de sesgos.
- Idiomas soportados no declarados; no se puede garantizar calidad multilingue.
- Licencia MIT en el paquete, pero la licencia y las condiciones del checkpoint base no se detallan en la informacion disponible; conviene verificarlas antes de uso comercial.
- Repositorio con 0 descargas y 0 likes, creado y actualizado el mismo dia (2026-12-17): madurez y mantenimiento no verificables.
- Los resultados de busqueda web recuperados corresponden a Loom (la herramienta de grabacion de video) y a la marca de ropa Loom, no al runtime Loom de ROCm; no aportan informacion tecnica relevante.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/mradermacher-DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-loom
- Checkpoint GGUF base: https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF
- Runtime ROCm/hrx-system (Loom): https://github.com/ROCm/hrx-system
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor local): https://lemonade-server.ai/docs/guide/install/
