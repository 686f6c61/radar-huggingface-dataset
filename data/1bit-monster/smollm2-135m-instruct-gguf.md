# 1bit-MONSTER/SmolLM2-135M-Instruct-GGUF

## Resumen

SmolLM2-135M-Instruct-GGUF es un reempaquetado en formato GGUF del modelo SmolLM2-135M-Instruct de Hugging Face TB, publicado por el usuario 1bit-MONSTER. No se trata de un modelo nuevo ni de una cuantización propia: el autor aloja sin modificar los bytes del fichero Q4_K_M generado por unsloth a partir del checkpoint original. El propósito del repositorio es servir como espejo con métricas de rendimiento medidas para el motor de inferencia 1bit engine sobre hardware AMD Strix Halo (Ryzen AI Max+ 395 con GPU Radeon 8060S).

El modelo base es un transformer decoder-only de 134.515.008 parámetros, entrenado para instrucciones en inglés, con licencia Apache 2.0. Al estar en formato GGUF, es ejecutable con llama.cpp y con cualquier runtime compatible (Ollama, llm.cpp, 1bit engine y otros). El repositorio ocupa 0,1 GB y contiene un único fichero cuantizado a 4 bits (Q4_K_M).

Su relevancia es acotada pero práctica: es una de las opciones más pequeñas y ligeras disponibles para inferencia local en CPU o GPUs integradas, con un throughput muy alto (452 tokens/s en generación en la configuración medida). El propio autor advierte de que la cuantización Q4_K_M no alcanza su umbral de calidad interno (85,7 % de coincidencia en top-1 frente al F16), por lo que recomienda usar Q8_0 o superior cuando la calidad prime sobre el tamaño.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base SmolLM2-135M-Instruct) |
| Parámetros totales | 134.515.008 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | Q4_K_M (único fichero incluido en el repo) |
| Idiomas soportados | No disponibles (el modelo base está orientado al inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El fichero reempaquetado deriva del checkpoint SmolLM2-135M-Instruct, un transformer decoder-only de 135 millones de parámetros. No se detalla en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO en el ajuste de instrucciones. Tampoco se describe ninguna innovación técnica específica del modelo base en la model card del repositorio GGUF.

El trabajo técnico de este repositorio se limita a dos cosas: re-hostear los bytes de la cuantización Q4_K_M de unsloth (revisión `9e6855bc4be717fca1ef21360a1db4b29d5c559a`) sin modificarlos, y medir su rendimiento en la configuración 1bit engine sobre Strix Halo. La cuantización Q4_K_M reduce el peso a 4 bits por parámetro con mezcla de tipos K-quant, lo que permite ejecutar el modelo en entornos con muy poca memoria.

## Capacidades

- Generación de texto conversacional en modo instrucción (el modelo base es `-Instruct`).
- Razonamiento básico y respuesta a preguntas simples.
- Capacidad de iniciar y mantener conversaciones de un solo turno típicamente; el contexto exacto no está documentado en la información proporcionada.
- Soporte de `endpoints_compatible` según las etiquetas del repositorio (compatible con la API de endpoints).
- Cuantización única Q4_K_M, optimizada para huella mínima (repo de 0,1 GB).
- Sin capacidades de visión, audio, tool calling ni modo de razonamiento explícito documentadas en la información disponible.

## Casos de uso

- Clasificación o etiquetado de texto en local: con 135M de parámetros y 452 tokens/s en generación, el modelo puede procesar volúmenes grandes de texto en un único dispositivo de bajo coste para tareas de filtrado o categorización simple.
- Chatbot embebido en aplicaciones de escritorio o móviles: el peso de 0,1 GB permite distribuirlo como recurso dentro de una aplicación sin depender de la nube, cumpliendo restricciones de privacidad.
- Prototipado rápido de pipelines de generación: sirve como modelo de pruebas para validar integraciones con llama.cpp, Ollama o el 1bit engine antes de escalar a modelos mayores, con tiempos de arranque muy bajos.
- Inferencia en CPU o GPU integrada en entornos Linux: los 28.097 tok/s en prefill y 452 tok/s en generación medidos en Strix Halo lo hacen viable para demos interactivas en hardware de consumo sin GPU discreta.
- Extracción de información simple y autocompletado en herramientas CLI: encaja en scripts que necesitan una respuesta de formato corto y controlado (plantillas, resúmenes de una línea) sin latencia perceptible.
- Base para experimentos de cuantización y evaluación: al estar reempaquetado con métricas de divergencia (85,7 % top-1, KLD 0,0522 frente a F16), puede servir como referencia en estudios sobre degradación de cuantizaciones GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad estándar (MMLU, HumanEval, GSM8K) en la información disponible. Sí existen mediciones de rendimiento del motor y de fidelidad de la cuantización:

| Métrica | Valor | Contexto |
|---|---|---|
| pp512 (prefill) | 28.097 ± 385 tok/s | Strix Halo, 1bit engine, llama.cpp build 5776842df, `llama-bench -p 512 -n 128 -r 3`, 2026-11-27 |
| tg128 (generación) | 452 ± 0,9 tok/s | Mismo entorno y fecha |
| pp512 (Vulkan, retirado) | 30.637 tok/s | 2026-09, backend Vulkan ya eliminado |
| tg128 (Vulkan, retirado) | 562 tok/s | 2026-09 |
| Coincidencia top-1 frente a F16 | 85,7 % | 8 × 512 de wikitext-2, CPU, 2026-12-16, `llama-perplexity --kl-divergence` |
| Divergencia KL media | 0,0522 | Mismo experimento |

El propio autor marca el resultado del 85,7 % como por debajo de su umbral de calidad del 95 % para cuantizaciones publicadas y recomienda Q8_0 o superior si la calidad es prioritaria.

## Requisitos de hardware

- VRAM estimada: el fichero Q4_K_M ocupa unos 0,1 GB, por lo que cabe en cualquier GPU con más de 200 MB libres, en CPU y en dispositivos integrados.
- GPU recomendadas: funciona en AMD Radeon 8060S (Strix Halo) según las mediciones publicadas; cualquier GPU con soporte de llama.cpp (NVIDIA, AMD, Apple Silicon) es suficiente por tamaño. En GPU discreto el modelo queda limitado por el ancho de banda de memoria, no por vRAM.
- Cabe en GPU de consumo: sí, en cualquiera con más de 200 MB, incluido hardware de gama de entrada y aceleradores integrados.
- Opciones de despliegue: llama.cpp (vía `llama-cli` / `llama-server`), Ollama, 1bit engine (`1bit serve -m SmolLM2-135M-Instruct-Q4_K_M.gguf --device hrx`), y cualquier runtime compatible con GGUF.
- Latencia y throughput: 28.097 tok/s en prefill y 452 tok/s en generación en Ryzen AI Max+ 395 (Radeon 8060S) con 1bit engine sobre llama.cpp.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SmolLM2-135M-Instruct-GGUF (este repo) | 135M | No disponible | Apache 2.0 | GGUF Q4_K_M | Reempaquetado de unsloth, medido en Strix Halo |
| SmolLM2-135M-Instruct (base, HuggingFaceTB) | 135M | No disponible | Apache 2.0 | Safetensors | Checkpoint original en FP32/BF16 |
| unsloth/SmolLM2-135M-Instruct-GGUF | 135M | No disponible | Apache 2.0 | GGUF (varias cuantizaciones) | Fuente directa de los bytes de este repo |
| Otros modelos de ~135M | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Cuantización Q4_K_M explícitamente marcada por el autor como por debajo de su umbral de calidad (85,7 % de coincidencia top-1 frente a F16, barra del 95 %).
- El modelo base es de 135M parámetros: la capacidad de razonamiento, coherencia en conversaciones largas y precisión factual es muy limitada; es propenso a alucinaciones y errores en tareas complejas.
- No hay datos documentados sobre longitud de contexto, idiomas oficialmente soportados ni sesgos. El modelo base está orientado al inglés; el rendimiento en castellano no está verificado.
- Licencia Apache 2.0, permisiva para uso comercial, pero heredada del modelo base; no se añaden restricciones adicionales por parte del reempaquetador.
- El repositorio declara compatibilidad con `endpoints_compatible`, pero no se documenta configuración de servidor ni formato de prompt de instruct específico.
- Al ser un espejo de los bytes de unsloth, cualquier problema de calidad de la cuantización Q4_K_M no puede corregirse modificando este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/SmolLM2-135M-Instruct-GGUF
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Cuantización de origen (unsloth): https://huggingface.co/unsloth/SmolLM2-135M-Instruct-GGUF
- Motor 1bit (GitHub): https://github.com/1bit-MONSTER/engine
- Guía Strix Halo: https://1bit.gg/strix-halo.html
- Modelos medidos: https://1bit.gg/models.html
- Metodología de medición: https://1bit.gg/bench.html
- Notas de laboratorio semanales: https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
