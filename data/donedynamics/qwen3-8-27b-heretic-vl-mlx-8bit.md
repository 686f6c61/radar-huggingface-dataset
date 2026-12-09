# donedynamics/Qwen3.8-27B-heretic-VL-MLX-8bit

## Resumen

Qwen3.8-27B-heretic-VL-MLX-8bit es una conversión cuantizada a 8 bits en formato MLX del modelo abliterado `trohrbaugh/Qwen3.8-27B-heretic-ara`, manteniendo intacta la torre de visión. Lo publica el usuario donedynamics y está diseñado específicamente para ejecutarse en Apple Silicon mediante la librería `mlx-vlm`. El linaje completo es `Qwen/Qwen3.8-27B` → `trohrbaugh/Qwen3.8-27B-heretic-ara` → esta build MLX. El modelo base es un derivado "heretic" (abliterado) del Qwen3.8-27B original, al que se le ha eliminado quirúrgicamente el comportamiento de rechazo, de modo que responde a peticiones que un modelo alineado convencionalmente declinaría.

La relevancia de esta ficha está en que combina tres cosas poco habituales en un mismo artefacto: cuantización de 8 bits para Apple Silicon, preservación de la torre de visión (333 de los 2180 tensores pertenecen a `vision_tower`) y una cabeza de predicción multi-token (MTP) que acelera la decodificación de forma significativa. Con 27.781.427.952 parámetros totales y un repositorio de 30 GB repartido en 6 shards, es una opción orientada a equipos con memoria unificada amplia (Mac Studio, MacBook Pro con mucha RAM) que quieran inferencia multimodal local sin depender de GPUs dedicadas.

El modelo resuelve el problema de ejecutar un LLM multimodal de ~28B en hardware Apple sin renunciar a la visión ni a la capacidad de razonamiento extendido, y añade decodificación especulativa vía MTP para multiplicar el throughput. La licencia Apache 2.0 facilita su uso comercial, aunque la naturaleza abliterada exige evaluación propia antes de exponerlo a usuarios finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5) con torre de visión y cabeza de predicción multi-token (MTP); formato MLX |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (esta build); la familia incluye 4-bit, 6-bit, 8-bit y bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 6 shards; shard separado `model-mtp.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer multimodal de la familia Qwen3.5, con una torre de visión acoplada al modelo de lenguaje. La conversión a MLX preserva tanto el tower de lenguaje como el de visión, algo que no ocurre si se usa `mlx-lm` en lugar de `mlx-vlm` (la primera convierte solo el tower de lenguaje y descarta la visión silenciosamente). El modelo incorpora además una cabeza de predicción multi-token (MTP) de una sola capa densa con 15 tensores, tomada del repositorio fuente heretic, que se almacena en un shard propio (`model-mtp.safetensors`).

Sobre el entrenamiento del modelo base no se proporcionan datos en la información disponible: no se especifican tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO. Lo que sí se documenta es la modificación heretic/abliterated, que elimina el comportamiento de rechazo del Qwen3.8-27B original. La build MLX no añade alineación ni la elimina: solo cambia formato y precisión. La innovación técnica destacable es la MTP: la cabeza redacta unos pocos tokens por delante y el modelo completo los verifica en un único forward pass, de modo que los borradores aceptados cuestan un paso en lugar de varios. Cada token sigue siendo decisión del modelo completo; la cabeza solo decide cuántos se comprueban a la vez. En las pruebas del autor, con MTP activado y `mtp_adaptive_max_depth` a 7, se alcanzan 80,8 tok/s en un prompt de 4K (3,66x de aceleración, 88% de aceptación de borradores) y 149,3 tok/s en una tarea de copy edit (6,68x, 100% de aceptación).

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes (image-text-to-text): lectura de formas, colores, posiciones y texto dentro de imágenes.
- Razonamiento extendido con modo thinking, controlable mediante los argumentos `enable_thinking` y `reasoning_effort` de la plantilla de chat.
- Decodificación especulativa mediante cabeza MTP, con aceleración de hasta 6,68x según el tipo de tarea.
- Capacidad de respuesta sin rechazos (abliterated): contesta prompts que un modelo alineado declinaría.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modo thinking y la MTP son compatibles con flujos multi-paso.
- Capacidades multilingües: no disponible.
- Otras capacidades especiales (audio, etc.): no disponible.

## Casos de uso

- Análisis de imágenes en local: el modelo lee imágenes y devuelve descripciones estructuradas (formas, colores, posiciones, texto embebido). Adecuado para inspección de capturas, documentos escaneados o paneles, ejecutándose íntegramente en un Mac sin enviar datos a la nube.
- Asistente de razonamiento con thinking mode: para tareas que requieren cadena de razonamiento larga (análisis, planificación, depuración), activando `enable_thinking` con `reasoning_effort: xhigh` y un presupuesto de `max_tokens` amplio.
- Generación de texto de alta velocidad en Apple Silicon: con MTP activado en oMLX se alcanzan 80-149 tok/s, lo que lo hace viable para edición de texto, reescritura y copy editing en local.
- Servicio con API compatible con OpenAI: mediante `omlx serve` se expone el modelo como endpoint OpenAI-compatible, lo que permite integrarlo en aplicaciones existentes que ya consumen la API de OpenAI sin cambios de código.
- Procesamiento de documentos con imagen y texto combinados: al mantener la torre de visión, puede recibir un prompt multimodal de 470 tokens (imagen + texto) y responder sobre el contenido, útil para extracción de datos de formularios o facturas.
- Experimentación en investigación sobre alineación y abliteration: al ser un derivado heretic con licencia Apache 2.0, sirve para estudiar el comportamiento de modelos sin rechazo y comparar contra el Qwen3.8-27B original.
- Prototipado de pipelines multimodales sin GPU: equipos con Mac Studio o MacBook Pro de memoria unificada amplia pueden desarrollar y probar flujos de visión-lenguaje antes de migrar a infraestructura con GPU.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de velocidad del autor, no benchmarks de calidad estándar (MMLU, HumanEval, GSM8K). Se presentan tal cual, con la advertencia de que son una única ejecución en una sola máquina (Mac Studio M3 Ultra, 512 GB de memoria unificada, macOS 26.5.2, `mlx-vlm` 0.6.13, prompt multimodal de 470 tokens).

| Build | Tamano | Bits/peso | Generacion | Memoria pico |
|---|---|---|---|---|
| 4-bit | 15,0 GB | 4,695 | 38,9 tok/s | 19,2 GB |
| 6-bit | 21,3 GB | 6,661 | 29,2 tok/s | 27,0 GB |
| 8-bit (esta) | 27,5 GB | 8,627 | 23,1 tok/s | 34,7 GB |
| bf16 | 51,0 GB | 16 | 13,2 tok/s | 55,8 GB |

| Prompt | Thinking | MTP off | MTP on | Aceleracion | Aceptacion de borradores |
|---|---|---|---|---|---|
| 4K | off | 22,1 tok/s | 80,8 tok/s | 3,66x | 88% |
| copy edit | off | 22,4 tok/s | 149,3 tok/s | 6,68x | 100% |

El procesamiento de prompt (prefill) se mantuvo en 303-331 tok/s en las cuatro builds; la diferencia entre builds aparece en la generación, no en el prefill. La memoria pico de esta build (34,7 GB) supera en 4-6 GB a la versión solo texto, debido a la torre de visión y a las activaciones de parches de imagen.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 34,7 GB de memoria pico para esta build de 8 bits; 19,2 GB para 4-bit, 27,0 GB para 6-bit y 55,8 GB para bf16.
- Hardware de referencia: Mac Studio M3 Ultra con 512 GB de memoria unificada. El modelo requiere Apple Silicon con memoria unificada suficiente; no está pensado para GPUs NVIDIA.
- Cabe en consumer hardware Apple: sí, en equipos con al menos ~36 GB de memoria unificada para la build de 8 bits (MacBook Pro M-series con 36 GB o más); la build de 4 bits cabe en ~20 GB.
- Opciones de despliegue: `mlx-vlm` (obligatorio para visión; `mlx-lm` descarta la torre de visión), y oMLX (`omlx serve`) para servir una API compatible con OpenAI.
- Versiones mínimas: `mlx-lm` 0.32.0 o superior y `mlx-vlm` para que la cabeza MTP se cargue correctamente. Con `mlx-lm` 0.31.x o anterior, el modelo interpreta la cabeza MTP como señal de checkpoint no convertido, desplaza los pesos de normalización y genera basura; es imprescindible actualizar antes.
- Latencia y throughput: 23,1 tok/s en generación sin MTP; con MTP activado, 80,8 tok/s en prompt de 4K y 149,3 tok/s en copy edit. Prefill de 303-331 tok/s. Time to first token: no disponible en el fragmento proporcionado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-heretic-VL-MLX-8bit (esta) | 27,78B | no disponible | Si | Apache 2.0 | MLX safetensors 8-bit | Abliterado, MTP, Apple Silicon |
| Qwen3.8-27B-heretic-VL-MLX-4bit | 27,78B | no disponible | Si | Apache 2.0 | MLX safetensors 4-bit | Misma familia, 38,9 tok/s, 19,2 GB |
| Qwen3.8-27B-heretic-MLX-* (solo texto) | 27,78B | no disponible | No | Apache 2.0 | MLX safetensors | Sin torre de visión, 4-6 GB menos de memoria pico |
| trohrbaugh/Qwen3.8-27B-heretic-ara | 27,78B | no disponible | Si | Apache 2.0 | safetensors (fuente) | Modelo base heretic sin conversión MLX |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento frente a alternativas de otros fabricantes; la comparación disponible es dentro de la propia familia de builds MLX.

## Limitaciones y advertencias

- Modelo abliterado: se le ha eliminado el comportamiento de rechazo, por lo que responderá a prompts que un modelo alineado declinaría. Requiere evaluación propia y filtrado adicional antes de exponerlo a usuarios finales.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; al ser un modelo abliterado sin alineación añadida, el riesgo de respuestas inventadas debe asumirse como presente y no mitigado por el publicador.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no se documentan en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la naturaleza abliterada traslada al usuario la responsabilidad sobre el contenido generado y su adecuación legal.
- Dependencia de versión: usar `mlx-lm` 0.31.x o anterior provoca generación corrupta por el manejo incorrecto de la cabeza MTP; es obligatorio usar 0.32.0 o superior.
- La MTP altera la salida: con la cabeza activada, la respuesta greedily no es idéntica a la de sin MTP (coinciden los primeros 608 de 1560 caracteres en la prueba del autor), porque verificar varios tokens en un pase cambia el orden de las sumas y puede inclinar empates.
- Solo Apple Silicon: el formato MLX no es portable a GPUs NVIDIA ni a CPU convencional; para otros entornos hay que recurrir al modelo base en safetensors.
- Los datos de velocidad proceden de una sola ejecución en una sola máquina y un solo prompt; son una guía de orden de magnitud, no un benchmark reproducible.
- El modo thinking está activado por defecto y consume tokens antes de la respuesta; con `max_tokens` pequeño puede devolver solo razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-VL-MLX-8bit
- Modelo base heretic: https://huggingface.co/trohrbaugh/Qwen3.8-27B-heretic-ara
- Qwen3.8-27B original: https://huggingface.co/Qwen/Qwen3.8-27B
- Build 4-bit: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-VL-MLX-4bit
- Build 6-bit: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-VL-MLX-6bit
- Build bf16: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-VL-MLX-bf16
- Build solo texto 4-bit: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-MLX-4bit
