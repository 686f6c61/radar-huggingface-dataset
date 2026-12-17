# MrKingLollipop/Sabi-Noema-1.5-MLX-4bit

## Resumen

Sabi-Noema-1.5-MLX-4bit es una conversión cuantizada en 4 bits para Apple Silicon (formato MLX) del modelo sabicap/sabi-noema-1.5, desarrollado por los autores de Sabi (Aryan Seth, Siddhant Kharbanda y Atmadeep Banerjee). El modelo parte de la arquitectura Qwen3.8-27B y le añade LoopRes (R=2), una técnica de profundidad recurrente que repite las capas 16 a 47 en una segunda pasada, de modo que el backbone de 64 capas ejecuta 96 visitas de capa por token. La conversión la firma MrKingLollipop y está pensada para servir en Mac con chip de Apple.

La relevancia de esta ficha está en que el paquete incluye un runner y servidor MLX propio (sabi_noema_loopres_mlx.py) que parchea mlx_lm.models.qwen3_5 para ejecutar la segunda pasada de LoopRes y los 23 tensores FP32 del router de profundidad, que las herramientas estándar (mlx-lm sin parche, vLLM, SGLang o llama.cpp sin soporte LoopRes) omiten silenciosamente. El modelo está orientado a tareas de código, uso de herramientas y flujos agénticos, con un footprint en disco de 14,14 GiB (solo backbone de texto, sin torre de visión).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida basada en Qwen3_5 (atención completa + Gated-DeltaNet) con LoopRes R=2 (96 visitas de capa: 16 preludio + 32 pasada 1 + 32 pasada 2 + 16 coda) |
| Parámetros totales | No disponible (el recuento de parámetros del repo está sin verificar y no se debe inferir el tamaño) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | MLX affine 4-bit con group_size=64 (498 módulos Linear/Embedding; norms, conv1d y A_log sin cuantizar); router LoopRes en FP32 exacto (23 tensores) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX, 12 shards; 14,14 GiB en disco) |

## Arquitectura y entrenamiento

El modelo es una conversión del checkpoint sabicap/sabi-noema-1.5, que a su vez se construye sobre Qwen3.8-27B con la modificación LoopRes (R=2) descrita en arXiv:2611.31094. La arquitectura combina capas de atención completa con capas Gated-DeltaNet (atención lineal recurrente), y LoopRes introduce una segunda pasada sobre las capas 16 a 47 mediante un router de profundidad de 23 tensores que decide el enrutamiento en 9 sitios (superbloques más exit_attn). El resultado son 96 visitas de capa por token en lugar de las 64 almacenadas.

La conversión a MLX 4-bit mantiene los 23 tensores del router en FP32 sin cuantizar, con una diferencia máxima absoluta inferior a 1e-5 frente a la referencia FP32 en PyTorch (vllm_loopres) en los 9 sitios de enrutamiento. El aislamiento de caché (A_FULL) se resuelve con 96 slots independientes: 24 KVCache de atención completa y 72 ArraysCache(size=2) para el estado recurrente de Gated-DeltaNet, con una paridad inferior a 1e-4 entre prefill por chunks y decodificación token a token. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento en inglés.
- Generación de código: el ejemplo de la model card es una función Python para fusionar intervalos solapados con casos límite.
- Soporte de tool calling y function calling (etiqueta tool-use).
- Flujos agénticos y razonamiento multi-paso (etiqueta agentic).
- Modo de razonamiento con etiquetas think: la model card recomienda eliminar las trazas de razonamiento de turnos anteriores en agentes multi-turno con herramientas.
- Capacidades multilingües: solo inglés según la metadata.
- Visión: no incluida en esta conversión (se omiten los pesos de la torre de visión para un serving más ligero).

## Casos de uso

- Asistente de código local en Mac: el modelo puede generar funciones y tests directamente en Apple Silicon con 14,14 GiB en disco, útil para desarrolladores que quieren inferencia privada sin GPU dedicada.
- Agente de herramientas en local: con tool calling y etiquetas think, se puede integrar en un bucle agéntico que ejecute comandos y llame a APIs, siempre que se use el runner que activa LoopRes R=2.
- Servidor compatible con OpenAI en local: el script incluye un modo --serve basado en mlx_lm.server con LoopRes activo, adecuado para prototipos y demos en red local.
- Automatización de tareas de razonamiento multi-paso: la segunda pasada de LoopRes sobre las capas 16-47 está pensada para mejorar el razonamiento profundo en problemas complejos.
- Evaluación e investigación de LoopRes: el paquete permite reproducir la paridad FP32 del router y experimentar con la profundidad recurrente en MLX.
- Prototipado de pipelines de CI/CD con verificación de código: se puede usar como paso de generación de parches o tests en un flujo local antes de integrar en un pipeline mayor.
- Chat técnico en inglés con contexto multi-turno: aunque la longitud de contexto no está publicada, el soporte de caché aislada por visita permite conversaciones con historial, recomendando eliminar trazas de razonamiento previas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: 14,14 GiB en disco para el backbone de texto en 4-bit; se necesita memoria unificada suficiente para cargar los pesos más la caché (96 slots de caché por visita de capa).
- GPU recomendadas: Apple Silicon (MLX); no hay soporte documentado para GPUs NVIDIA en esta conversión.
- Cabe en consumer GPU: no aplica (es un formato MLX para Apple Silicon); en Mac se requiere un chip con al menos 16 GB de memoria unificada, y 32 GB o más es recomendable para contexto largo.
- Opciones de despliegue: MLX (mlx-lm parcheado con sabi_noema_loopres_mlx.enable()), runner CLI incluido, servidor HTTP compatible con OpenAI incluido (--serve). vLLM, SGLang y llama.cpp no ejecutan LoopRes R=2 sin soporte específico.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sabi-Noema-1.5-MLX-4bit | No disponible | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (MLX) |
| sabicap/sabi-noema-1.5 (base) | No disponible | No disponible | Sin datos en la información | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B | No disponible | No disponible | Sin datos en la información | No disponible | Hugging Face |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de rendimiento ni de contexto para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Requiere activar el parche sabi_noema_loopres_mlx.enable() antes de cargar con mlx_lm; de lo contrario se omite la segunda pasada de LoopRes y los 23 tensores del router, con resultados incorrectos.
- Solo inglés: no hay soporte multilingüe declarado.
- Longitud de contexto no publicada; no se debe asumir un valor concreto.
- Riesgo de alucinación no cuantificado; no hay benchmarks publicados.
- En agentes multi-turno con herramientas, la model card recomienda eliminar las trazas de razonamiento de turnos anteriores del historial.
- La torre de visión se ha omitido en esta conversión, por lo que no hay capacidades de imagen.
- Licencia Apache 2.0: permite uso comercial con atribución, pero conviene revisar las condiciones del modelo base y de Qwen3.8-27B.
- El recuento de parámetros del repositorio está sin verificar; no se debe inferir el tamaño del modelo a partir de él.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/MrKingLollipop/Sabi-Noema-1.5-MLX-4bit
- Modelo base: https://huggingface.co/sabicap/sabi-noema-1.5
- Arquitectura base: https://huggingface.co/Qwen/Qwen3.8-27B
- Blog de Sabi: https://www.sabi.com/blog/sabi-noema-1-5
- Paper LoopRes: https://arxiv.org/abs/2611.31094
