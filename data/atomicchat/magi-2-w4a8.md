# AtomicChat/MAGI-2-W4A8

## Resumen

MAGI-2-W4A8 es una cuantización independiente en formato W4A8 (pesos de 4 bits, activaciones de 8 bits) del modelo generativo MAGI-2 de Sand AI, realizada por AtomicChat. Se trata de un modelo de difusión de vídeo con audio estéreo integrado (pipeline text-to-video / text-to-audio-video) orientado a inferencia local en ComfyUI sobre GPUs de consumo, en particular la RTX 5090.

El modelo base MAGI-2 emplea una arquitectura de mezcla de expertos (MoE) con aproximadamente 272.000 millones de parámetros totales, según los metadatos del Hub. La cuantización W4A8 reduce el repositorio a 274,98 GB distribuidos en 41 fragmentos safetensors, frente a los pesos completos en precisión nativa, lo que permite ejecutar el modelo en equipos con 32 GB de VRAM mediante streaming de pesos desde NVMe, con caché limitada a 14 GiB en GPU y 144 GiB en memoria host paginada.

Es relevante ahora porque demuestra que un modelo de vídeo-audio de escala masiva puede ejecutarse localmente en una única GPU de consumo: la inferencia completa de un clip de 5,2 segundos (65 fotogramas a 640×352, 12,5 fps, audio estéreo a 44,1 kHz) tarda 237,54 segundos de principio a fin en una RTX 5090. Su licencia comunitaria restringe el uso a fines no comerciales sin autorización previa de Sand AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre difusión de vídeo y audio (text-to-audio-video) |
| Parametros totales | 272.077.777.064 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A8 (pesos de 4 bits, activaciones de 8 bits, INT8 para expertos enrutados); la colección incluye también W3A8 (3 bits) y QuIP# E8P (2 bits) |
| Idiomas soportados | no disponible |
| Licencia | magi-model-community-license-agreement-v1.0 (uso no comercial; uso por entidades con ánimo de lucro requiere autorización previa por escrito de Sand AI) |
| Formato de pesos | safetensors (41 fragmentos, 274,98 GB) |

## Arquitectura y entrenamiento

MAGI-2-W4A8 es una modificación cuantizada del modelo base sand-ai/MAGI-2 (revisión b2622a9d6c127c66ca73d28a73fdd7050f9e171c). La arquitectura del modelo base es una mezcla de expertos (MoE) aplicada a una tarea de difusión de vídeo con generación de audio estéreo simultánea. No se detalla en la información disponible el número de capas, la dimensión de los expertos, la composición del conjunto de datos de entrenamiento, el número de tokens de vídeo o audio vistos, ni si se emplearon técnicas de alineación como RLHF o DPO.

La aportación técnica de esta versión es la cuantización W4A8: los pesos se almacenan en 4 bits y las activaciones se mantienen en 8 bits, con multiplicación de matrices INT8 aplicada específicamente a los expertos enrutados en el muestreador nativo. El modelo está pensado para ejecutarse en ComfyUI mediante un nodo de integración propio (ComfyUI-MAGI2-Atomic), con gestión de caché en dos niveles (GPU y memoria host paginada) para cargar los expertos bajo demanda desde NVMe.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con resolución de 640×352 y 512×281 en los ejemplos publicados.
- Generación simultánea de audio estéreo a 44,1 kHz sincronizado con el vídeo (text-to-audio-video).
- Muestreo de 16 pasos Euler; 5 segundos solicitados producen 65 fotogramas a 12,5 fps.
- Integración con flujos de ComfyUI mediante el nodo personalizado de AtomicChat.
- Inferencia local con streaming de pesos desde almacenamiento NVMe.
- No se documentan capacidades como tool calling, razonamiento multi-paso, visión o lenguajes de programación.

## Casos de uso

- Generación de clips cortos sin conexión: crear vídeos de unos 5 segundos con audio estéreo integrado a partir de un prompt de texto, ejecutando el modelo completamente en local sobre una RTX 5090.
- Prototipado de producción audiovisual: iterar sobre guiones y prompts antes de recurrir a servicios en la nube, con un coste estimado de gráfico de 0,096 USD por ejecución en una GPU alquilada a 1,4522 USD/h.
- Investigación en modelos de difusión con audio: comparar los tres puntos de la colección de AtomicChat (Q2 QuIP# E8P, Q3 W3A8 y Q4 W4A8) sobre el mismo seed y prompt para estudiar el efecto de la cuantización en la calidad por fotograma.
- Educación y divulgación: demostrar en un aula o laboratorio cómo se ejecuta un MoE de 272.000 millones de parámetros con streaming de pesos en una GPU de consumo.
- Integración en pipelines de ComfyUI: añadir el nodo ComfyUI-MAGI2-Atomic a grafos existentes para automatizar la generación de vídeo con audio en flujos de trabajo internos de investigación no comercial.
- Evaluación de cuantizaciones en local: usar el modelo como referencia práctica para medir el compromiso entre tamaño de checkpoint (137 GB, 215 GB o 275 GB), tiempo de inferencia (2m 43s a 3m 58s) y puntuación MUSIQ.

## Benchmarks y rendimiento

Los datos publicados por AtomicChat corresponden a una única escena (un labrador en Marte, seed 45, 16 pasos Euler, sin LoRA). No hay resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, pues el modelo no es de texto.

| Checkpoint | Tamano | Ruta nativa | Tiempo hasta MP4 | MUSIQ 640×352 | MUSIQ 512×281 |
|---|---:|---|---:|---:|---:|
| Q2 · QuIP# E8P | 137,27 GB | BF16 MMA | 2m 43s | 56,41 | 53,90 |
| Q3 · W3A8 | 214,73 GB | INT8 MoE | 2m 49s | 63,36 | 59,51 |
| Q4 · W4A8 | 274,98 GB | INT8 MoE | 3m 58s | 63,60 | 61,58 |

Métricas de ejecución de Q4 en una RTX 5090 (32 GB VRAM, 178,8 GiB de RAM host, NVMe):

| Medicion | Resultado |
|---|---:|
| Muestreador incluyendo inicialización | 227,87 s |
| Grafo completo hasta MP4 | 237,54 s |
| Pico observado de VRAM | 22,65 GiB |
| Pico de RSS combinado del proceso | 157,44 GiB |
| Lecturas de expertos enrutados desde NVMe | 1684,81 GB |
| Coste estimado del grafo a USD 1,4522/h | USD 0,096 |

El propio autor advierte de que una sola escena no permite establecer una clasificación general de calidad y que las rutas de cómputo de E8P y de la cuantización INT8 son distintas.

## Requisitos de hardware

- VRAM: el pico observado con Q4 en la configuración publicada es de 22,65 GiB, gracias a una caché limitada a 14 GiB en la GPU y streaming del resto.
- RAM host: el pico de RSS combinado fue de 157,44 GiB sobre una máquina con 178,8 GiB disponibles; conviene disponer de al menos 160 GiB de memoria.
- Almacenamiento: repositorio de 274,98 GB en 41 fragmentos safetensors; se recomienda NVMe rápido, dado que se leyeron 1684,81 GB de expertos enrutados en una sola generación.
- GPU recomendadas: RTX 5090 con 32 GB de VRAM es la plataforma de referencia probada. No hay datos publicados para A100, H100, RTX 4090 u otras tarjetas; con 24 GB o menos no se garantiza la ejecución sin validación adicional.
- Opciones de despliegue: ComfyUI con el nodo ComfyUI-MAGI2-Atomic. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que además no se dirigen a este tipo de modelo.
- Latencia y rendimiento: 237,54 segundos por clip de 5,2 segundos (65 fotogramas, 640×352, 12,5 fps) en la RTX 5090 con Q4; 2m 43s y 2m 49s para Q2 y Q3 respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAGI-2-W4A8 (AtomicChat) | 272.077.777.064 | no disponible | 237,54 s hasta MP4 en RTX 5090; MUSIQ 63,60 a 640×352 | Comunitaria, uso no comercial | Hugging Face, safetensors W4A8 |
| MAGI-2-W3A8 (AtomicChat) | 272.077.777.064 (base) | no disponible | 214,73 GB, 2m 49s; MUSIQ 63,36 a 640×352 | Comunitaria, uso no comercial | Hugging Face, safetensors W3A8 |
| MAGI-2-E8P-2bit (AtomicChat) | 272.077.777.064 (base) | no disponible | 137,27 GB, 2m 43s; MUSIQ 56,41 a 640×352 | Comunitaria, uso no comercial | Hugging Face, safetensors QuIP# E8P |
| Otros modelos de vídeo-audio de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

Los tres puntos de la colección comparten el mismo modelo base sand-ai/MAGI-2 y se diferencian en tamaño, ruta de cómputo y puntuación MUSIQ. No se dispone de información sobre alternativas de otros desarrolladores para comparar licencia y rendimiento.

## Limitaciones y advertencias

- Licencia restrictiva: uso exclusivamente no comercial según la MAGI Model Community License v1.0. Cualquier uso por una entidad con ánimo de lucro, incluso evaluación interna, requiere autorización previa por escrito de Sand AI. Se aplican las secciones III a V y el Anexo 1, con restricciones de redistribución, entrenamiento de otros modelos y uso aceptable.
- Requisitos de memoria muy altos: pese a la cuantización a 4 bits, el checkpoint ocupa 275 GB y el pico de RSS fue de 157,44 GiB, lo que impide su ejecución en máquinas de escritorio convencionales.
- Coste de E/S: más de 1,6 TB de lecturas de NVMe por generación implican que un disco lento degradará gravemente la latencia.
- Evaluación limitada: los datos de calidad provienen de una única escena con un único seed; el propio autor indica que no permiten un ranking general. Q2 muestra la mayor consistencia y el menor movimiento, y el salto de Q3 a Q4 en MUSIQ cambia según la resolución empleada.
- Riesgo de artefactos propios de la difusión de vídeo y audio: no se documentan métricas de fidelidad temporal, coherencia de movimiento ni calidad perceptual del audio.
- Gran brecha entre calidad y movimiento: no hay datos de FVD, CLIPScore ni métricas de sincronía audio-vídeo en la información disponible.
- Idiomas soportados no documentados: se desconoce el comportamiento de los prompts en castellano u otros idiomas.
- No se documenta comportamiento en cuanto a sesgos, alucinaciones o seguridad del contenido generado.

## Enlaces

- [AtomicChat/MAGI-2-W4A8 en Hugging Face](https://huggingface.co/AtomicChat/MAGI-2-W4A8)
- [Modelo base sand-ai/MAGI-2](https://huggingface.co/sand-ai/MAGI-2/tree/b2622a9d6c127c66ca73d28a73fdd7050f9e171c)
- [Licencia](https://huggingface.co/AtomicChat/MAGI-2-W4A8/blob/main/LICENSE)
- [NOTICE](https://huggingface.co/AtomicChat/MAGI-2-W4A8/blob/main/NOTICE)
- [Pesos](https://huggingface.co/AtomicChat/MAGI-2-W4A8/tree/main)
- [AtomicChat/MAGI-2-W3A8](https://huggingface.co/AtomicChat/MAGI-2-W3A8)
- [AtomicChat/MAGI-2-E8P-2bit](https://huggingface.co/AtomicChat/MAGI-2-E8P-2bit)
- [Colección MAGI-2 482B by Atomic Chat](https://huggingface.co/collections/AtomicChat/magi-2-482b-by-atomic-chat)
- [Repositorio ComfyUI-MAGI2-Atomic](https://github.com/AtomicBot-ai/ComfyUI-MAGI2-Atomic)
- [Benchmarks de calidad en RTX 5090](https://github.com/AtomicBot-ai/ComfyUI-MAGI2-Atomic/tree/main/benchmarks/rtx-5090-quality)
- [Benchmarks de tiempos y controles](https://github.com/AtomicBot-ai/ComfyUI-MAGI2-Atomic/tree/main/benchmarks/rtx-5090-single)
- [Vídeo original Q4](https://huggingface.co/AtomicChat/MAGI-2-W4A8/resolve/main/assets/labrador.mp4?download=true)
- [Grafo API medido](https://huggingface.co/AtomicChat/MAGI-2-W4A8/resolve/main/atomic_q4_labrador_5090_api.json?download=true)
- [CSV de tiempos](https://huggingface.co/AtomicChat/MAGI-2-W4A8/resolve/main/assets/checkpoints.csv)
- [CSV de calidad](https://huggingface.co/AtomicChat/MAGI-2-W4A8/resolve/main/assets/quality.csv)
- [Sitio de Atomic Chat](https://atomic.chat/?utm_source=huggingface&utm_medium=referral&utm_campaign=hf_magi_2_w4a8&utm_content=btn_atomic)
- [Discord de Atomic Chat](https://discord.gg/8wGSsvmg4V)
- [X de Atomic Chat](https://x.com/atomic_chat_hq)
