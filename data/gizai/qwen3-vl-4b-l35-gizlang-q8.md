# gizai/Qwen3-VL-4B-L35-Gizlang-Q8

## Resumen

Qwen3-VL-4B-L35-Gizlang-Q8 es un paquete de pesos preconvertidos publicado por gizai sobre el modelo base Qwen/Qwen3-VL-4B-Instruct. No es un checkpoint estándar en safetensors, GGUF o FP8, sino un paquete en el formato propietario gizstack: las primeras 35 capas del transformer del modelo base se almacenan en un formato de libro de códigos (codebook) de 8 bits, junto con una torre de visión de 831 MB. El paquete completo ocupa 5,20 GB y está pensado para funcionar como codificador de texto multimodal compartido por dos pipelines de difusión: FLUX.3 [klein] y Krea 2 Turbo.

El modelo no se ejecuta con vLLM, Transformers ni llama.cpp. Requiere el stack GizStack, cuyos motores de inferencia `@giz/llm` y `@giz/ai-media` son binarios cerrados y gratuitos bajo la GizStack Inference Free License, mientras que el compilador, el runtime, el IR de kernels GPU y la CLI son código abierto en github.com/gizai/gizlang. El objetivo declarado es eliminar dependencias de Python, PyTorch, ComfyUI y el toolkit CUDA para servir la codificación de texto de los modelos de imagen, con un único directorio cargado en memoria que sirve a ambos pipelines a través de un endpoint compatible con OpenAI `POST /v1/embeddings`.

Con 3.949.167.360 parámetros en el modelo base (aproximadamente 4B), licencia Apache-2.0 y soporte declarado de inglés, chino, coreano, japonés y multilingüe, el interés práctico está en su uso como componente de inferencia para generación y edición de imágenes en GPUs de consumo, no como modelo de chat o razonamiento general. La model card reporta una aceleración de 4,75× en la codificación de texto frente a ComfyUI en una RTX 4080 SUPER.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL), primeras 35 capas en formato codebook de 8 bits + torre de visión de 831 MB |
| Parámetros totales | 3.949.167.360 (modelo base Qwen3-VL-4B-Instruct) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8 (8 bits, codebook); el paquete se distribuye en ramas de formato, con `cb8` como rama `main` |
| Idiomas soportados | en, zh, ko, ja, multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | gizstack (formato propietario; no safetensors estándar, no GGUF, no NVFP4/FP8) |
| Tamaño del paquete | 5,20 GB |
| Pipeline declarado | feature-extraction |
| Modelo base | Qwen/Qwen3-VL-4B-Instruct |
| Descargas en el Hub | 72 |
| Fecha de creación | 2026-12-07 |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-4B-Instruct es un transformer multimodal con torre de visión, orientado a instrucciones. Este paquete no reentrena ni ajusta el modelo: aplica una conversión de formato sobre el checkpoint original. Concretamente, las primeras 35 capas del transformer se almacenan en un formato de libro de códigos de 8 bits (rama `cb8`), y se conserva la torre de visión de 831 MB. La model card menciona el uso de Hadamard en las etiquetas del repositorio, lo que sugiere una transformada de Hadamard aplicada en el proceso de cuantización, aunque no se detalla el procedimiento completo.

No se proporciona información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo base original y no se reproducen en esta ficha. La innovación técnica destacable no está en el entrenamiento sino en el empaquetado y el runtime: un único directorio de 5,20 GB se carga una sola vez en memoria y sirve simultáneamente a FLUX.3 [klein] (32 capas) y a Krea 2 Turbo (35 capas más la torre de visión para imágenes de referencia), con caché de embeddings de visión por SHA-256. Según la model card, la conversión se realiza en el momento de la descarga, sin coste adicional de conversión.

## Capacidades

- Extracción de características (feature extraction) y generación de embeddings de texto para pipelines de difusión, expuesta mediante un endpoint compatible con OpenAI `POST /v1/embeddings`.
- Codificación de texto multimodal: procesa tanto texto como imágenes de referencia a través de la torre de visión, lo que habilita la edición de imágenes con referencias.
- Servicio compartido: una única instancia cargada en memoria alimenta simultáneamente los pipelines FLUX.3 [klein] y Krea 2 Turbo.
- Caché de embeddings de visión por SHA-256 para imágenes de referencia repetidas.
- Soporte multilingüe declarado: inglés, chino, coreano, japonés y multilingüe.
- No está pensado como modelo de chat, razonamiento, código o tool calling; su función es actuar como codificador dentro de un stack de generación de imágenes y vídeo.
- Capacidades de generación y edición de imágenes delegadas a los modelos de difusión downstream (FLUX.3 [klein], Krea 2 Turbo), no al codificador en sí.

## Casos de uso

- Generación de texto a imagen en producción: servir el codificador una vez y generar imágenes de 1024×1024 con FLUX.3 [klein] en 1,95 s con caché de pasos o 3,29 s en modo completo sobre una RTX 4080 SUPER, aprovechando la codificación de texto de 0,04 s.
- Edición de imágenes con múltiples referencias: usar la torre de visión para codificar imágenes de referencia y aplicar ediciones de tipo "cambia el fondo a una calle de Tokio nevada de noche", con tiempos de 4,25 s (una referencia) y 6,86 s (dos referencias) en 1248×832.
- Despliegue en GPUs de consumo de 8 GB: ejecutar FLUX.3 [klein] con streaming automático de VRAM/RAM en una RTX 4060 Laptop, obteniendo 8,2–10,2 s en caliente sin errores de memoria ni flags de bajo VRAM.
- Pipelines de imagen y edición con Krea 2 Turbo: generar y editar a 1024×1024 en 8 pasos con SVDQuant W4A4, reutilizando exactamente la misma carpeta de codificador de 5,20 GB que FLUX.3.
- Sustitución de ComfyUI en entornos sin Python: servir el codificador con la CLI `giz` en Linux, macOS o Windows sin PyTorch, sin toolkit CUDA y sin telemetría, reduciendo la superficie de dependencias en producción.
- Generación de vídeo con audio: emplear el mismo stack para MiniMax-H3 (832×480, 124 fotogramas, 6 pasos) en 31,5 s sobre una RTX 4070 Ti SUPER, o LTX-2.5 Distilled en 16,9–17,3 s.
- Prototipado de investigación en difusión: comparar pipelines de imagen y vídeo bajo un único runtime con mediciones reproducibles en GPUs de 8 GB y 16 GB.

## Benchmarks y rendimiento

Los datos publicados en la model card son mediciones del stack GizStack, no benchmarks académicos del modelo base. Se reproducen a continuación tal cual.

| Modelo / carga | Hardware | Gizlang | Baseline (misma GPU) | Aceleración |
|---|---|---:|---:|---|
| FLUX.3 [klein] — codificación de texto (Qwen3-VL-4B Q8) | RTX 4080 SUPER 16 GB | 0,04 s | ComfyUI: 0,19 s | 4,75× |
| FLUX.3 [klein] — imagen 1024×1024, 16 pasos | RTX 4080 SUPER 16 GB | 1,95 s (caché) / 2,33 s (INT4) / 3,29 s (completo) | ComfyUI: 3,31 s | 1,70× |
| FLUX.3 [klein] — edición multi-referencia 1248×832 | RTX 4080 SUPER 16 GB | 4,25 s (1 ref) / 6,86 s (2 refs) | ComfyUI: 6,63 s / 11,77 s | 1,56× / 1,72× |
| FLUX.3 [klein] — 1024×1024, streaming automático | RTX 4060 Laptop 8 GB | 8,2–10,2 s en caliente | no disponible | sin OOM |
| Krea 2 Turbo — imagen y edición 1024×1024, 8 pasos | RTX 4060 Laptop 8 GB | 15–17 s en caliente | no disponible | comparte codificador |
| Z-Image Turbo — imagen 1024×1024, 8 pasos | RTX 4060 Laptop 8 GB | 9,0–9,5 s en caliente | no disponible | 10,8 s en 16 GB |
| Ming-Image 0.2 Design — 1024×1024, 12 pasos | GPU NVIDIA 8 GB+ | 3 s de arranque en frío del codificador | no disponible | streaming INT4/INT8 |
| MiniMax-H3 — vídeo y audio 832×480, 124 frames, 6 pasos | RTX 4070 Ti SUPER 16 GB | 31,5 s (4,29 s/paso, 5,73 s VAE) | WanGP: 85 s | 2,70× |
| FastH3 Omni (Ref2VA) — 832×480, 107 frames, 1 ref | RTX 4090 / RTX 4070 Ti SUPER | 18,9 s / 29,3 s | no disponible | 8 pasos destilados |
| LTX-2.5 Distilled — vídeo 832×480, 97 frames | RTX 4070 Ti SUPER / RTX 4060 | 16,9–17,3 s / 43–47 s | no disponible | streaming por bloques en 8 GB |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el paquete pesa 5,20 GB en disco; en memoria se carga una única instancia compartida por ambos pipelines. La model card demuestra funcionamiento en GPUs de 8 GB (RTX 4060 Laptop) con streaming automático de VRAM/RAM.
- GPU recomendadas: RTX 4080 SUPER (16 GB) para el rendimiento de referencia; RTX 4090 para las cargas más exigentes; RTX 4070 Ti SUPER (16 GB) para vídeo; RTX 4060 Laptop (8 GB) como mínimo práctico demostrado.
- Cabe en GPU de consumo: sí, con 8 GB o más, sin necesidad de flags de bajo VRAM.
- Opciones de despliegue: exclusivamente la CLI `giz` y el runtime GizStack (`giz serve`, `giz image`), instalables vía `npm install -g @gizai/cli` o binario directo. No es compatible con vLLM, Transformers, llama.cpp, Ollama ni TGI.
- Latencia y throughput: codificación de texto de 0,04 s en RTX 4080 SUPER; generación de imagen de 1,95–3,29 s; edición multi-referencia de 4,25–6,86 s; vídeo de 16,9 s a 47 s según GPU y resolución.
- Requisitos de software: cero Python, cero PyTorch, cero ComfyUI, cero toolkit CUDA; disponible para Linux, macOS y Windows.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Runtime | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-VL-4B-L35-Gizlang-Q8 (este) | 3,95B (base) | no disponible | gizstack Q8 | Apache-2.0 | GizStack (motores cerrados gratuitos) | Hugging Face, 72 descargas |
| Qwen/Qwen3-VL-4B-Instruct (base) | 3,95B | no disponible | safetensors | Apache-2.0 | Transformers, vLLM y otros | Hugging Face, oficial |
| Codificador estándar de FLUX.3 [klein] vía ComfyUI | no disponible | no disponible | según checkpoint | según upstream | ComfyUI (Python/PyTorch) | upstream oficial |

La comparación relevante es frente al modelo base sin convertir y frente al mismo codificador servido a través de ComfyUI. Frente al primero, este paquete ofrece un formato de 8 bits con runtime sin Python y una aceleración de 4,75× en codificación de texto; frente a ComfyUI, reduce el tiempo de codificación de 0,19 s a 0,04 s en la misma GPU. No se dispone de comparaciones con otros codificadores multimodales de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- El formato gizstack es propietario: vLLM, Transformers y llama.cpp no pueden cargarlo. La portabilidad queda atada al stack GizStack.
- Los motores de inferencia `@giz/llm` y `@giz/ai-media` son binarios cerrados bajo la GizStack Inference Free License, aunque el compilador, el runtime y la CLI sean de código abierto. Esto limita la auditabilidad del núcleo de inferencia.
- El modelo no es un modelo de chat ni de razonamiento general; usarlo fuera de la función de codificación de texto multimodal no es su propósito declarado.
- Los pesos downstream de difusión (FLUX.3, Krea 2 Turbo) se descargan por separado de sus repositorios oficiales y bajo sus propias licencias; los modelos con acceso restringido como FLUX.3 requieren aceptar los términos upstream y configurar `HF_TOKEN`.
- No se dispone de información sobre sesgos, riesgo de alucinación o limitaciones idiomáticas específicas de esta conversión; corresponden al modelo base Qwen3-VL-4B-Instruct.
- La longitud de contexto no está documentada en la información disponible, lo que impide planificar cargas con prompts largos.
- El número de descargas (72) y de likes (0) es bajo, lo que sugiere poca validación comunitaria independiente del rendimiento reportado.
- Los benchmarks publicados son mediciones del autor sobre hardware concreto y no han sido replicados de forma independiente.
- La licencia Apache-2.0 del paquete no cubre necesariamente los binarios cerrados del runtime, que se rigen por su propia licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gizai/Qwen3-VL-4B-L35-Gizlang-Q8
- Rama de formato `cb8`: https://huggingface.co/gizai/Qwen3-VL-4B-L35-Gizlang-Q8/tree/cb8
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Documentación del formato gizstack: https://gizstack.com/docs/platform/llm-formats#gizstack-the-gizstack-weights-format
- Licencia del runtime de inferencia: https://gizstack.com/license#gizstack-inference
- Repositorio del compilador y CLI: https://github.com/gizai/gizlang
- Instalador: https://gizstack.com/install
- Plataforma giz.ai: https://giz.ai
- Paquete relacionado Ming-Image 0.2 Design: https://huggingface.co/gizai/Ming-Image-0.2-Design-Text-GizStack
