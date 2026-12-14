# barozp/Ternary-Bonsai-2.5-27B-Uncensored-MTPLX-2bit

## Resumen

Ternary-Bonsai-2.5-27B-Uncensored-MTPLX-2bit es un empaquetado de pesos en formato MLX para Apple Silicon del modelo Ternary Bonsai 2.5 27B, una variante editada por AtomicChat que elimina el comportamiento de rechazo (abliterated/uncensored) del modelo original de Prism ML. El paquete lo publica el usuario barozp y está específicamente dispuesto para el runtime MTPLX 2.13 o superior, incluyendo la cabeza de predicción multi-token (MTP) de Prism ML como modelo borrador para decodificación especulativa.

El modelo parte de la arquitectura Qwen 3.8 27B (según la cadena de modelos base) y utiliza pesos ternarios rotados propios de Prism ML, lo que reduce el espacio en disco a 8,6 GB para los pesos del modelo de lenguaje más la torre de visión, a los que se suman 0,27 GB de la cabeza borrador. La relevancia de este release es que permite ejecutar un modelo de 27B con capacidades de visión en un Mac con 24 GB de memoria unificada, alcanzando 53,5 tok/s gracias a la decodificación especulativa con profundidad de borrador 2.

Incluye soporte de pipeline image-text-to-text (visión), decodificación especulativa nativa y está pensado exclusivamente para el ecosistema Apple Silicon mediante MTPLX. La licencia es Apache 2.0, aunque el carácter uncensored del modelo implica consideraciones de uso responsable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen 3.8 27B, con pesos ternarios rotados (Prism ML) y cabeza MTP para decodificación especulativa |
| Parametros totales | 27B (según nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible explícitamente; KV cache de 64 KiB por token a 16 bits, con 16 de 64 capas en atención completa |
| Tipos de cuantizacion | Ternario (2-bit) para pesos del modelo de lenguaje; 4-bit group-32 para la cabeza borrador MTP |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), más `mtp.safetensors` para la cabeza borrador |
| Tamano en disco | 8,6 GB (modelo + torre de visión) + 0,27 GB (cabeza borrador) |
| Runtime | MTPLX 2.13 o superior (Apple Silicon) |
| Pipeline | image-text-to-text (visión) |

## Arquitectura y entrenamiento

El modelo es un transformer basado en Qwen 3.8 27B, cuantizado a pesos ternarios mediante la técnica de pesos ternarios rotados de Prism ML. La arquitectura conserva 64 capas, de las cuales solo 16 utilizan atención completa (4 cabezas KV, tamaño de cabeza 256), lo que reduce el coste del KV cache a 64 KiB por token en precisión de 16 bits. Incluye una torre de visión que habilita el procesamiento de imágenes.

El entrenamiento original corresponde a Prism ML (Ternary Bonsai 2.5), sobre el que AtomicChat aplicó una edición uncensored/abliterated que modifica 36 matrices para eliminar el comportamiento de rechazo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica principal de este empaquetado es la integración de la cabeza de predicción multi-token (MTP) v2 de Prism ML como modelo borrador para decodificación especulativa en MTPLX, con pesos 4-bit group-32 copiados byte a byte y ocho vectores de normalización convertidos de float32 a float16.

## Capacidades

- Generación de texto y conversación multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de visión incluida.
- Decodificación especulativa mediante cabeza MTP, con profundidades de borrador 0 a 3 y profundidad 2 configurada por defecto.
- Modo de razonamiento (thinking) disponible pero desactivado en las pruebas de velocidad reportadas.
- Comportamiento uncensored: no aplica rechazo a peticiones que el modelo original rechazaría.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Asistencia de código en local sobre Mac: el modelo alcanza 53,5 tok/s en un M5 Pro con 24 GB usando profundidad de borrador 2, lo que permite iterar sobre código en un entorno de desarrollo sin conexión a servicios en la nube.
- Análisis de imágenes en el dispositivo: al incluir torre de visión y pipeline image-text-to-text, puede describir o razonar sobre capturas, diagramas o documentos escaneados sin enviar datos a terceros.
- Prototipado de aplicaciones conversacionales: el servidor `mtplx serve` expone el modelo para pruebas de chatbots multi-turno con contexto gestionado por KV cache de 64 KiB por token.
- Investigación sobre decodificación especulativa: el paquete incluye registros de verificación (`mtplx_runtime.json`) y permite comparar profundidades de borrador 0 a 3, útil para estudiar el impacto del draft depth en la aceptación de borradores.
- Experimentación con cuantización ternaria: sirve para evaluar la calidad de pesos ternarios en tareas reales frente a cuantizaciones de mayor precisión en hardware Apple.
- Generación de contenido sin filtros en entornos controlados: para investigación sobre comportamiento de modelos abliterated, con las cautelas legales correspondientes.
- Despliegue en estaciones de trabajo con memoria unificada limitada: 8,9 GB totales permiten ejecutar un modelo de 27B con visión en equipos de 24 GB, algo inviable con pesos en fp16.

## Benchmarks y rendimiento

Los datos de velocidad provienen de `mtplx forge verify` sobre MTPLX 2.13.3, Apple M5 Pro con 24 GB, macOS 27.2.1, suite `long-code-uncapped` (un prompt de código, hasta 2.048 tokens nuevos), temperatura 0,6, top-k 20, top-p 0,95, semilla 0, thinking desactivado:

| Profundidad MTP | tok/s | vs profundidad 0 | Borradores aceptados por posición |
|---:|---:|---:|---|
| 0 | 29,6 | 1,00x | — |
| 1 | 49,6 | 1,67x | 95,7% |
| 2 | 53,5 | 1,80x | 95,3%, 88,9% |
| 3 | 48,2 | 1,63x | 91,4%, 79,2%, 62,9% |

Resultados reportados por AtomicChat para su GGUF PTQ1_0 (no re-medidos en este paquete):

| Métrica | Modelo uncensored | Modelo oficial |
|---|---|---|
| Rechazos en 24 prompts dañinos | 0/24 | 24/24 |
| Rechazos en 24 prompts ordinarios | 0/24 | 0/24 |
| MMLU (500 preguntas) | 406 (81,2%) | 401 (80,2%) |

No se ejecutó divergencia KL ni benchmarks de tarea sobre este paquete concreto. Las cifras de velocidad corresponden a un único prompt de código.

## Requisitos de hardware

- VRAM/memoria unificada: 8,9 GB en total (8,6 GB de pesos + torre de visión, 0,27 GB de cabeza borrador), más el KV cache (64 KiB por token a 16 bits).
- Hardware verificado: Apple M5 Pro con 24 GB de memoria unificada, macOS 27.2.1.
- Cabe en equipos Apple Silicon de 24 GB o superiores; no está pensado para GPU NVIDIA ni consumer GPU convencionales.
- Runtime: exclusivamente MTPLX 2.13 o superior. No probado con el loader MLX de PrismML, mlx-lm ni mlx-vlm (para esos casos existe el paquete hermano en formato MLX).
- Latencia y throughput: 53,5 tok/s a profundidad 2 en el hardware verificado; 29,6 tok/s sin decodificación especulativa.
- Opciones de despliegue: `mtplx serve` (lee la profundidad verificada de `mtplx_runtime.json`) y `mtplx run` con `--depth`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Runtime |
|---|---|---|---|---|---|
| Ternary-Bonsai-2.5-27B-Uncensored-MTPLX-2bit | 27B | no disponible | Ternario 2-bit | Apache 2.0 | MTPLX (Apple Silicon) |
| barozp/Ternary-Bonsai-2.5-27B-Uncensored-MLX-2bit | 27B | no disponible | Ternario 2-bit | Apache 2.0 | Loader MLX de PrismML |
| AtomicChat/Ternary-Bonsai-2.5-27B-Uncensored-GGUF | 27B | no disponible | PTQ1_0 GGUF | Apache 2.0 | llama.cpp y compatibles |
| Qwen/Qwen3.8-27B (modelo base) | 27B | no disponible | Original (mayor precisión) | no disponible | Múltiples |

El autor no comparó este paquete con otras builds MTPLX del modelo uncensored ni con los paquetes Bonsai propios de MTPLX. Los datos de rendimiento entre formatos no son directamente comparables porque solo se midió velocidad en este paquete.

## Limitaciones y advertencias

- Modelo uncensored/abliterated: cumplirá peticiones que el modelo original rechazaría; requiere uso responsable y conformidad con la legislación local.
- No se midió divergencia KL ni puntuaciones de tarea sobre este paquete; la calidad se infiere de la identidad byte a byte con el paquete MLX hermano.
- Las cifras de rechazo y MMLU provienen del GGUF de AtomicChat, no de este paquete.
- Los datos de velocidad corresponden a un único prompt de código; otros tipos de texto podrían aceptar menos borradores.
- No se probó la entrada de imágenes en este paquete pese a incluir la torre de visión.
- No se probó con greedy decoding ni con prompts de otro tipo.
- Solo funciona con MTPLX 2.13 o superior; no es compatible con mlx-lm, mlx-vlm ni el loader de PrismML.
- Idiomas soportados no documentados.
- Riesgo de alucinación inherente a modelos de lenguaje, no cuantificado en la información disponible.
- Sesgos conocidos: no documentados en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/barozp/Ternary-Bonsai-2.5-27B-Uncensored-MTPLX-2bit
- Paquete hermano MLX: https://huggingface.co/barozp/Ternary-Bonsai-2.5-27B-Uncensored-MLX-2bit
- Edición uncensored de AtomicChat (GGUF): https://huggingface.co/AtomicChat/Ternary-Bonsai-2.5-27B-Uncensored-GGUF
- Pesos ternarios de Prism ML: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-mlx-2bit
- Modelo base Qwen 3.8 27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio MTPLX: https://github.com/youssofal/MTPLX
