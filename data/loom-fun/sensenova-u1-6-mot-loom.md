# loom-fun/SenseNova-U1.6-MoT-loom

## Resumen

SenseNova-U1.6-MoT-loom es un paquete de despliegue publicado por el usuario loom-fun que empaqueta el checkpoint original SenseNova-U1.6-8B-MoT (desarrollado por SenseNova) para su ejecución sobre GPUs AMD mediante el runtime Loom. No se trata de un modelo nuevo ni de un fine-tune: la model card indica explícitamente que el checkpoint safetensors es "unmodified" (sin modificar) y que lo que aporta el repositorio son programas `.loom` y una tarjeta `model.json` que permiten servir el modelo en hardware AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y Radeon AI PRO R9700 (gfx1201).

El modelo subyacente es un transformer multimodal de 8B parámetros con arquitectura Mixture-of-Transformers (MoT), orientado a generación de imágenes, edición de imágenes guiada por instrucción y respuesta visual a preguntas (VQA). El paquete expone presets concretos para generar imágenes de 256×256 y 1024×1024, editar imágenes de referencia de 1024×1024, y mantener conversaciones de chat o VQA en la R9700.

Su relevancia es fundamentalmente de infraestructura: demuestra que un modelo multimodal de 8B puede servirse en GPUs de consumo profesional AMD (no NVIDIA) mediante un stack propio (hrx-loom, loom-fetch, loom-serve), con mediciones de latencia publicadas y una API compatible con `/v1/images/generations` y `/v1/chat/completions`. El tamaño del repositorio es de 6,4 GB y la licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (MoT), multimodal (texto e imagen); detalles internos no disponibles |
| Parametros totales | 8B (según el nombre del checkpoint base SenseNova-U1.6-8B-MoT) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el paquete referencia pesos BF16 en las comparaciones de PSNR; no se documentan otras cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoint original de 8 shards) más programas `.loom` y `weights.loom` generados |

## Arquitectura y entrenamiento

La información disponible no describe el entrenamiento del modelo base: no se indica el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. Lo único que se sabe por el nombre y los tags es que se trata de un modelo SenseNova-U1.6 de 8B parámetros con arquitectura Mixture-of-Transformers, multimodal, capaz de generar y editar imágenes y de responder preguntas visuales.

Lo que sí está documentado es la capa de despliegue. Loom genera programas `.loom` que compilan las operaciones del modelo para las arquitecturas AMD gfx1151 (Strix Halo) y gfx1201 (R9700). En la R9700, la versión optimizada del generador 1024×1024 usa matrix cores (WMMA) para la cabeza de píxeles y la proyección visual: el tiempo de GPU en denoising bajó de 310,0 s a 70,0 s y el dispatch más largo pasó de 178,9 ms a 26,0 ms frente a la línea base escalar. La calidad se mantiene: 44,68 dB de PSNR RGB frente a 44,67 dB de la línea base, comparando contra la misma imagen BF16 del modelo original con el mismo ruido. Todos los presets de imagen fijan guidance en 1 o 4 según preset, schedule shift en 3 y 50 pasos Euler.

## Capacidades

- Generación de imágenes texto-a-imagen en resoluciones de 256×256 y 1024×1024.
- Edición de imágenes guiada por instrucción: recibe una imagen de referencia de 1024×1024 más una instrucción de edición y devuelve una imagen de 1024×1024.
- Respuesta visual a preguntas (VQA) mediante el preset `vqa-gfx1201-32gb`, servido por `/v1/chat/completions`.
- Conversación de chat en texto mediante el preset `chat-gfx1201-32gb`.
- API compatible con endpoints tipo OpenAI (`/v1/images/generations` y `/v1/chat/completions`), lo que facilita la integración con clientes existentes.
- Control de semilla (`seed`) en las peticiones de generación, lo que permite reproducibilidad.
- No se documentan capacidades de tool calling, agentes, audio ni modo thinking.

## Casos de uso

- Generación de ilustraciones y assets a 1024×1024 en estaciones de trabajo con R9700: el preset `image-1mp-gfx1201-32gb` produce una imagen en 76,1 s (primera petición HTTP con profiling nativo), adecuado para prototipado visual iterativo en local sin depender de servicios en la nube.
- Edición de imágenes por instrucción en flujos de diseño: el preset `edit-1mp-gfx1201-32gb` acepta una referencia de 1024×1024 y una instrucción textual, útil para variaciones controladas de un asset existente manteniendo la composición.
- Automatización de VQA sobre capturas o documentos visuales: el preset `vqa-gfx1201-32gb` responde preguntas sobre imágenes vía `/v1/chat/completions`, integrable en pipelines de extracción de información.
- Despliegue en hardware AMD de sobremesa o estación de trabajo: al funcionar sobre Strix Halo (gfx1151) y R9700 (gfx1201), permite montar un servicio de generación de imágenes en equipos sin GPU NVIDIA, con presupuesto de memoria configurable (por ejemplo, 64 GiB en el preset de Strix Halo).
- Prototipado de productos multimodales con API compatible OpenAI: al exponer `/v1/images/generations`, se puede apuntar un cliente existente al servidor local cambiando únicamente la URL base, lo que acelera la validación de ideas antes de migrar a infraestructura mayor.
- Generación de imágenes de baja resolución para tests y maquetas: el preset `image-256-gfx1151-64gb` genera 256×256 en 273,6 s (mediana de dos muestras en caliente), suficiente para pruebas de integración o placeholders en CI.
- Evaluación comparativa de stacks de inferencia AMD: el repositorio incluye un informe de mediciones (`REPORT.md`) con tiempos y PSNR, útil para equipos que comparan Loom frente a otras rutas de despliegue en ROCm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible. Sí se publican mediciones de latencia y fidelidad del despliegue:

| Preset | Salida | Guidance | Tiempo | Tipo de medición |
|---|---|---:|---:|---|
| `image-256-gfx1201-32gb` | 256×256 | 4 | ~165 s | Lanzamiento histórico a PNG |
| `image-1mp-gfx1201-32gb` | 1024×1024 | 4 | 76,1 s | Primera petición HTTP, profiling nativo |
| `edit-256-gfx1201-32gb` | 256×256 | 4 | ~167 s | Lanzamiento histórico a PNG |
| `edit-1mp-gfx1201-32gb` | 1024×1024 | 4 | ~378 s | Lanzamiento histórico a PNG |
| `image-256-gfx1151-64gb` | 256×256 | 1 | 273,6 s | HTTP en caliente, mediana de dos |
| `image-1mp-gfx1151-64gb` | 1024×1024 | 1 | 498,2 s | HTTP en caliente, una muestra |
| `edit-1mp-gfx1151-64gb` | 1024×1024 | 1 | 647,8 s | Primera petición HTTP, una muestra |

Además, la optimización con matrix cores en R9700 redujo el tiempo de denoising de 310,0 s a 70,0 s y el dispatch más largo de 178,9 ms a 26,0 ms, con un PSNR RGB de 44,68 dB frente a 44,67 dB de la línea base escalar. El autor advierte que estas cifras no son comparaciones controladas entre dispositivos.

## Requisitos de hardware

- GPU soportadas explícitamente: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201).
- Presets de Strix Halo configurados con un presupuesto de servicio de 64 GiB (`--memory_bytes=68719476736`), con `pool_backing=elastic`.
- Presets de R9700 configurados a 32 GB (`image-1mp-gfx1201-32gb`), con `pool_backing=fixed`.
- El autor recomienda mantener la caché del checkpoint en disco y servir un solo modelo de imagen a la vez en la R9700.
- Despliegue mediante `pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch` para descargar y materializar el preset, y `loom-serve` para levantar el servicio en `127.0.0.1:8080`.
- No se documentan requisitos para GPUs NVIDIA ni opciones con vLLM, llama.cpp, Ollama o TGI; el stack es específico de Loom sobre AMD.
- Throughput y latencia: ver tabla de la sección anterior. El mejor tiempo documentado es 76,1 s para una imagen de 1024×1024 en R9700.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de generación o edición de imágenes, ni datos de parámetros, contexto o licencia de alternativas que permitan una tabla rigurosa. El propio modelo base (SenseNova-U1.6-8B-MoT) sería el término de comparación natural, pero no se aportan sus especificaciones completas más allá del tamaño de 8B y la arquitectura MoT.

## Limitaciones y advertencias

- No es un modelo nuevo ni un fine-tune: es un paquete de despliegue del checkpoint original sin modificar. Cualquier limitación del modelo base SenseNova-U1.6-8B-MoT se hereda íntegramente.
- La model card no documenta sesgos, tasas de alucinación ni limitaciones idiomáticas; al no indicarse idiomas soportados, no se puede garantizar un comportamiento multilingüe correcto.
- El soporte está restringido a dos arquitecturas AMD concretas (gfx1151 y gfx1201); no hay rutas documentadas para NVIDIA, CPU u otras GPUs AMD.
- Las latencias son altas para uso interactivo: 76,1 s por imagen de 1024×1024 en el mejor caso y hasta 647,8 s para edición en Strix Halo. No es adecuado para aplicaciones que requieran respuesta en tiempo real.
- Las mediciones del autor no son comparaciones controladas entre dispositivos y algunas son muestras únicas (una sola medición), por lo que su variabilidad es desconocida.
- La licencia MIT se declara sobre el paquete de despliegue; conviene verificar por separado la licencia del checkpoint base SenseNova-U1.6-8B-MoT antes de un uso comercial, ya que la model card no la detalla.
- El repositorio tiene 320 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- El uso de `pipx install "hrx-loom[hf]==0.3.0"` fija una versión concreta del runtime; actualizaciones de Loom podrían romper la compatibilidad con los programas `.loom` generados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-fun/SenseNova-U1.6-MoT-loom
- Checkpoint base: https://huggingface.co/sensenova/SenseNova-U1.6-8B-MoT
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Informe de mediciones: REPORT.md (referenciado en la model card del repositorio)
- Muestra optimizada en R9700: assets/generation-r9700-wmma.png (referenciada en la model card)
- Cliente de edición: sensenova_u16/generation/edit.py (incluido en el repositorio)
