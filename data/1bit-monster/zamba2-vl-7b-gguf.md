# 1bit-MONSTER/Zamba2-VL-7B-GGUF

## Resumen

Zamba2-VL-7B-GGUF es la conversión a formato GGUF del modelo multimodal Zyphra/Zamba2-VL-7B, publicada por el usuario 1bit-MONSTER. Combina el modelo de lenguaje híbrido Zamba2 de Zyphra con una torre de visión Qwen2.5-VL, lo que permite procesar texto e imágenes en una única arquitectura. El repositorio contiene dos ficheros: el modelo de lenguaje cuantizado en Q8_0 y la torre de visión en F16, junto con una plantilla de chat propia que coloca las imágenes de la misma forma que el modelo original.

La relevancia de esta publicación radica en que facilita la ejecución local del modelo mediante llama.cpp o el motor 1bit, sin necesidad de infraestructura de GPU de datacenter. El autor documenta validación frente a transformers (coseno por token de 0,99989 en CPU y 0,99944 en Vulkan) y métricas de calidad y velocidad medidas con herramientas de llama.cpp. El modelo base tiene 10.977.109.328 parámetros según los metadatos del Hub y se distribuye bajo licencia Apache 2.0 heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Zamba2 (lenguaje) + torre de visión Qwen2.5-VL |
| Parametros totales | 10.977.109.328 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (modelo de lenguaje), F16 (torre de visión) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Zamba2-VL-7B-Q8_0.gguf y mmproj-Zamba2-VL-7B-F16.gguf) |

## Arquitectura y entrenamiento

El modelo combina el bloque híbrido Zamba2 de Zyphra para el procesamiento de lenguaje con una torre de visión basada en Qwen2.5-VL. La model card no detalla la composición del dataset de entrenamiento, el número de tokens utilizados ni si se aplicaron técnicas de RLHF o DPO; esos datos no están disponibles en la información proporcionada. Tampoco se describe en detalle el mecanismo híbrido interno del bloque Zamba2 (mezcla de atención y capas recurrentes/SSM), aunque el autor menciona que no existe todavía una ruta "Loom" para dicho bloque en su versión de llama.cpp.

La conversión a GGUF es propia del proyecto 1bit engine e incluye un conversor específico (pull requests #16 y #17 en su fork de llama.cpp) y una plantilla de chat que replica la disposición de imágenes del modelo original. El autor documenta que la torre de visión se ha validado frente a transformers con un coseno por token de 0,99989 en CPU y 0,99944 en Vulkan, y que en una imagen sintética (cuadrado rojo, círculo azul y texto "HELLO 42") el modelo responde correctamente describiendo los elementos.

## Capacidades

- Generación de texto conversacional en formato chat.
- Comprensión de imágenes mediante la torre de visión Qwen2.5-VL (descripción de escenas, lectura de texto en imagen).
- Procesamiento multimodal texto + imagen en una única pasada.
- Compatible con endpoints (tag `endpoints_compatible` en el Hub).
- Soporte de plantilla de chat embebida (requiere `--jinja` en llama.cpp).
- Tool calling y function calling: no disponible en la información proporcionada.
- Razonamiento multi-paso y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Descripción automática de imágenes en local: el modelo puede generar descripciones textuales de imágenes en un equipo sin GPU dedicada, usando la ruta CPU de llama.cpp o el motor 1bit, gracias a la torre de visión F16 y al modelo de lenguaje Q8_0.
- Lectura de texto en capturas y documentos escaneados: la validación del autor con la imagen sintética "HELLO 42" demuestra capacidad de OCR básico; se puede usar para extraer texto de capturas en flujos internos.
- Asistente multimodal de escritorio: integrado mediante llama.cpp con `--jinja` y el fichero `mmproj`, permite conversaciones multi-turno que alternan texto e imágenes en aplicaciones de escritorio.
- Prototipado de pipelines multimodales: investigadores pueden evaluar el comportamiento del bloque híbrido Zamba2 con entrada visual antes de invertir en infraestructura GPU, usando las métricas de perplejidad y KLD documentadas.
- Evaluación comparativa de cuantizaciones: el repositorio publica métricas de KLD (0,000977 ± 0,000032) y coincidencia top-1 (98,456 %) frente a la referencia BF16, lo que lo hace útil como punto de referencia en estudios de cuantización.
- Despliegue en hardware AMD Strix Halo: el autor proporciona guía específica para Ryzen AI MAX+ 395; el modelo puede servirse con el motor 1bit en esa plataforma (con las salvedades sobre HRX GPU descritas en las limitaciones).
- Servicio de chat con imágenes en CPU: para entornos sin GPU, la ruta `--device cpu` procesa imágenes correctamente según la model card, adecuada para demos y pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de calidad de la cuantización y velocidad de inferencia en CPU:

| Metrica | Valor |
|---|---|
| Mean KLD (Q8_0 vs BF16, wikitext-2, 16×512) | 0,000977 ± 0,000032 |
| Same top-1 | 98,456 ± 0,193 % (SE agrupada por chunks 0,197 %) |
| Max KLD | 0,100515 |
| Prefill (pp512, CPU, Q8_0) | 19,6 ± 3,4 tok/s |
| Decode (tg128, CPU, Q8_0) | 4,6 ± 0,0 tok/s |
| Coseno de embeddings de visión (CPU) | 0,99989 |
| Coseno de embeddings de visión (Vulkan) | 0,99944 |

Instrumentos: `llama-perplexity --kl-divergence` y `llama-bench` sobre el fork de llama.cpp `f539ade26`, CPU con `-dev none -ngl 0 -t 4`, 3 repeticiones.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 13,0 GB en total; el fichero Q8_0 del modelo de lenguaje más la torre de visión F16 requieren aproximadamente esa cantidad de memoria si se cargan completos. No se proporcionan cifras exactas de VRAM pico.
- GPU recomendadas: no disponible en la información proporcionada; el autor documenta ejecución en CPU y en AMD Strix Halo (Ryzen AI MAX+ 395, Radeon 8060S y XDNA 2 NPU) mediante el motor 1bit.
- Cabe en GPU de consumo: no confirmado en la información; el tamaño de repo (13 GB) sugiere que cabría en GPUs con 16 GB o más, pero no hay medición publicada.
- Opciones de despliegue: motor 1bit (`1bit serve -m Zamba2-VL-7B-Q8_0.gguf --mmproj mmproj-Zamba2-VL-7B-F16.gguf --device hrx`), llama.cpp (fork del autor, con `--jinja`), y ruta CPU (`--device cpu`) para imágenes.
- Latencia y throughput estimados: en CPU, Q8_0, 4 hilos: 19,6 tok/s en prefill y 4,6 tok/s en decode. No hay datos para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zamba2-VL-7B-GGUF (este) | 10.977.109.328 | no disponible | Apache 2.0 | Hugging Face, GGUF |
| Zyphra/Zamba2-VL-7B (base) | no disponible | no disponible | Apache 2.0 | Hugging Face, safetensors |
| Qwen2.5-VL (torre de visión usada) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa.

## Limitaciones y advertencias

- En 1bit OS v2026.49-rc1, la GPU HRX no puede servir esta arquitectura: todas las peticiones devuelven "Compute error" por un nodo de copia de estado no soportado (engine#3491, medido el 2026-11-27 en Zamba2-2.7B/7B-Instruct). `llama-bench` sí funciona.
- En la misma versión, las peticiones de imagen en GPU HRX abortan en la torre de visión (engine#3549); las imágenes solo funcionan en la ruta CPU (`--device cpu`). El texto no se ve afectado.
- No existe ruta "Loom" para el bloque híbrido Zamba2 en el pin actual del fork (port en seguimiento en engine#3741).
- La receta de conversión (comando del cuantizador y sha256 de origen) no está registrada en la model card y solo se publica un nivel de cuantización (Q8_0); no hay escalera de vecinos para comparar.
- Riesgo de alucinación: no evaluado en la información disponible; como cualquier modelo de lenguaje generativo, es esperable en tareas de descripción visual y OCR.
- Sesgos conocidos: no disponible en la información proporcionada.
- Limitaciones de contexto e idioma: no disponible en la información proporcionada; el modelo no declara idiomas soportados.
- Licencia Apache 2.0 heredada del modelo base: permite uso comercial, pero conviene revisar las condiciones del modelo base Zyphra/Zamba2-VL-7B.
- El modelo está pensado para el ecosistema 1bit/llama.cpp; usarlo con otros runtimes (vLLM, TGI) no está documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Zamba2-VL-7B-GGUF
- Modelo base: https://huggingface.co/Zyphra/Zamba2-VL-7B
- Familia 1bit: https://huggingface.co/1bit-MONSTER#families
- Motor 1bit en GitHub: https://github.com/1bit-MONSTER/engine
- Fork de llama.cpp: https://github.com/1bit-MONSTER/llama.cpp
- Issue engine#3491 (error HRX): https://github.com/1bit-MONSTER/engine/issues/3491
- Issue engine#3549 (imágenes en HRX): https://github.com/1bit-MONSTER/engine/issues/3549
- Issue engine#3723 (auditoría de publicación): https://github.com/1bit-MONSTER/engine/issues/3723
- Issue engine#3741 (port Loom): https://github.com/1bit-MONSTER/engine/issues/3741
- PR llama.cpp#16: https://github.com/1bit-MONSTER/llama.cpp/pull/16
- PR llama.cpp#17: https://github.com/1bit-MONSTER/llama.cpp/pull/17
- PR llama.cpp#510: https://github.com/1bit-MONSTER/llama.cpp/pull/510
- Guía Strix Halo: https://1bit.gg/strix-halo.html
- Modelos medidos: https://1bit.gg/models.html
- Metodología de medición: https://1bit.gg/bench.html
- Notas semanales en Hugging Face: https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
