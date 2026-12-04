# mchen04/Qwen4-35B-A3B-REAP128-6bit-MLX

## Resumen

Qwen4-35B-A3B-REAP128-6bit-MLX es una conversión cuantizada a MLX del modelo multimodal Qwen/Qwen4-35B-A3B, preparada por el usuario mchen04 para inferencia en Apple Silicon con la librería mlx-vlm. El modelo base es un transformer de mezcla de expertos (MoE) con capacidades de visión y lenguaje desarrollado por el equipo Qwen (Alibaba), y esta variante aplica una poda de expertos REAP-128 (50 % de expertos eliminados) junto con cuantización afín de 6 bits con tamaño de grupo 64, manteniendo los pesos en formato safetensors y la tabla de embeddings n-gram PLE en un almacén mmap externo.

El propósito de esta ficha es evaluar una versión pensada específicamente para ejecutarse en un Apple M4 Mac mini con 24 GiB de memoria unificada, un objetivo agresivo para un modelo que en su forma original no cabe en ese hardware. La relevancia actual radica en que demuestra que es posible servir un MoE multimodal de gran tamaño en hardware de consumo Apple mediante poda de expertos, cuantización selectiva y gestión externa de la memoria de embeddings.

El checkpoint ocupa 31,87 GiB en disco, de los cuales 15,14 GiB son pesos residentes y 16,69 GiB corresponden al PLE externo. Con 19.367.565.203 parámetros reales en safetensors, la ventana de contexto y los idiomas soportados no se detallan en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capacidades de visión y lenguaje (qwen4_moe) |
| Parámetros totales | 19.367.565.203 (según safetensors del repo) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (probado hasta 4096 tokens) |
| Tipos de cuantización | 6 bits afín, group size 64, gates de 8 bits, PLE mmap 6 bits gs=32 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), PLE externo en mmap (ple-store.json, ple-q6.rows) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con módulos de visión, orientado a tareas image-text-to-text. Esta variante concreta no ha sido reentrenada: se trata de una conversión de pesos del checkpoint original (revisión fijada 849378c8db0d4537b7c6731738147378729d8920) mediante cuantización afín de 6 bits con group size 64 y poda de expertos REAP-128, que elimina el 50 % de los expertos del MoE. La model card indica de forma contradictoria "Expert pruning: none; all base experts retained" en la sección Method, aunque el nombre del modelo y la tabla de variantes confirman el uso de REAP-128; se recomienda tratar este punto con cautela.

La innovación técnica principal es la gestión de la tabla de embeddings n-gram PLE: se mantiene en un almacén mmap externo (ple-store.json con un único descriptor de fichero sobre ple-q6.rows) referenciado desde text_config.ple_storage, de modo que no consume memoria GPU cableada. La cuantización efectiva medida es de 6,714 bits por peso en residente y 6,861 bits incluyendo el PLE. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto y comprensión de imágenes (pipeline image-text-to-text).
- Respuesta a preguntas visuales: color, forma, OCR y conteo (evaluado con 4 imágenes generadas con Pillow, 3/4 correctas).
- Razonamiento de texto y respuesta a preguntas (10/10 en el conjunto de QA de texto del protocolo de verificación).
- Generación de código y matemáticas: evaluado indirectamente mediante perplejidad en prosa, código y matemáticas (PPL 3,769 con semilla 42).
- Inferencia multimodal con mlx-vlm sobre Apple Silicon.
- No se documenta soporte explícito de tool calling, function calling, agentes o modo thinking en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente multimodal local en Mac: ejecutar un modelo visión-lenguaje en un M4 Mac mini de 24 GiB sin conexión a la nube, útil para prototipado y demos privadas donde los datos no deben salir del dispositivo.
- Descripción y análisis de imágenes en lotes pequeños: el modelo responde a preguntas sobre color, forma, texto (OCR) y conteo, adecuado para tareas de etiquetado asistido o verificación visual en local.
- Generación de texto y código en entornos de desarrollo Apple: integrable en flujos de trabajo con mlx-vlm para autocompletado o explicación de fragmentos, aprovechando los 27 tok/s de decodificación medidos.
- Evaluación de técnicas de compresión: sirve como referencia práctica para investigar poda de expertos (REAP) y cuantización selectiva en hardware de consumo, con métricas reproducibles de perplejidad y QA.
- Procesamiento de documentos con OCR ligero: la capacidad de lectura de texto en imágenes permite extraer información de capturas o formularios simples en un pipeline local.
- Investigación académica sobre eficiencia de MoE: el checkpoint y su recibo de benchmarks permiten reproducir experimentos de memoria y latencia en Apple Silicon con contextos de 128 a 4096 tokens.

## Benchmarks y rendimiento

Resultados medidos en un Apple M4 Mac mini con 24 GiB de RAM unificada, decodificación greedy (temperature=0.0), 1 calentamiento y 3 repeticiones por contexto, max_tokens=64:

| Métrica | Valor |
|---|---|
| Tamaño en disco | 31,87 GiB |
| Pesos residentes | 15,14 GiB |
| PLE externo | 16,69 GiB |
| Bits efectivos por peso (residente) | 6,714 |
| Bits efectivos por peso (incl. PLE) | 6,861 |
| Perplejidad held-out (semilla 42) | 3,769 |
| QA de texto held-out | 10/10 (100,0 %) |
| QA de visión held-out | 3/4 (75,0 %) |
| Memoria MLX pico | 17,14 GiB |

| Contexto | Prompt tok/s mediana (mín-máx) | Decode tok/s mediana (mín-máx) | Tokens generados | Memoria MLX pico | Errores |
|---|---|---|---|---|---|
| 128 | 263,1 (262,8-263,1) | 27,3 (27,0-27,3) | 64 | 15,74 GiB | 0 |
| 1024 | 336,3 (336,1-336,3) | 27,0 (27,0-27,0) | 64 | 16,47 GiB | 0 |
| 4096 | 332,1 (331,8-332,2) | 25,5 (25,4-25,6) | 64 | 17,14 GiB | 0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/unified memory: 15,14 GiB de pesos residentes; pico medido de 17,14 GiB con contexto de 4096 tokens. El preflight exige que los pesos residentes no superen 0,85 de la RAM total (20,40 GiB de 24,00 GiB).
- Hardware objetivo: Apple M4 Mac mini con 24 GiB de memoria unificada (probado); no se documentan pruebas en otros equipos Apple Silicon.
- GPU recomendadas: Apple Silicon (M4 probado); no se documenta compatibilidad con GPU NVIDIA (A100, H100, RTX 4090).
- Cabe en GPU de consumo: sí, en Apple Silicon con al menos 24 GiB de memoria unificada; variantes de 6 y 8 bits sin poda no caben en 24 GiB.
- Despliegue: mlx-vlm (main, probado en commit f7fcdbe30c6258aee2c4cc0455f61ecfa0bd3c0d), mlx 0.32.5, transformers 5.26.0, tiktoken, xgrammar y torchvision. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 25,5-27,3 tok/s de decodificación y 263-336 tok/s de prompt según contexto, medidos en M4 Mac mini.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-REAP128-6bit-MLX | 19.367.565.203 (safetensors) | no disponible | 6 bits afín + PLE mmap | apache-2.0 | Hugging Face (mlx-vlm) |
| Qwen4-35B-A3B (base) | no disponible | no disponible | original (sin cuantizar) | apache-2.0 | Hugging Face |
| Variante unpruned 4-bit | no disponible | no disponible | 4 bits | apache-2.0 | no publicada (no cabe en 24 GiB) |
| Variante unpruned 2-bit | no disponible | no disponible | 2 bits | apache-2.0 | no publicada (calidad degradada) |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La model card contiene una contradicción: la sección Method afirma "Expert pruning: none; all base experts retained", mientras que el nombre del modelo y la tabla de variantes indican poda REAP-128 al 50 %. Verificar antes de usar en producción.
- La poda de expertos puede degradar la calidad en dominios poco representados; la perplejidad de 3,769 y el 3/4 en QA de visión sugieren cierta pérdida frente al modelo original, aunque no se aportan cifras del base para comparar.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan medidas específicas de mitigación.
- Idiomas soportados no disponibles: no se puede confirmar cobertura multilingüe.
- Longitud de contexto no disponible; solo se ha validado hasta 4096 tokens.
- Requiere hardware Apple Silicon con al menos 24 GiB de memoria unificada y versiones muy concretas de software (mlx-vlm main, mlx 0.32.5, transformers 5.26.0); no es portable a GPU NVIDIA con las herramientas documentadas.
- El PLE externo depende de un fichero mmap (ple-store.json, ple-q6.rows); su gestión incorrecta puede romper la carga del modelo.
- Licencia apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B.
- Las variantes de 2 bits sin poda muestran calidad inaceptable (PPL 1312,34, 0/10 QA de texto), lo que evidencia la sensibilidad del modelo a cuantizaciones agresivas.

## Enlaces

- Hugging Face: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP128-6bit-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Librería mlx-vlm: no disponible en la información proporcionada
- Paper o blog del modelo base: no disponible en la información proporcionada
