# mlx-community/GLiDE-27B-8bit

## Resumen

GLiDE-27B es un modelo de decisión (decision model) desarrollado por Fastino, publicado en Hugging Face bajo el identificador `fastino/GLiDE-27B`. A diferencia de un modelo conversacional, no genera texto: recibe un estado (texto, JSON y/o imágenes) y una o varias preguntas tipadas, y devuelve en un único forward pass por pregunta una distribución de probabilidad sobre las opciones posibles. Soporta tres tipos de pregunta: `choice` (clasificación entre 1 y 255 opciones), `noul` (probabilidad de verdadero/falso) y `score` (nivel ordinal con nivel esperado).

La ficha que nos ocupa, `mlx-community/GLiDE-27B-8bit`, es una conversión a 8 bits en formato MLX para Apple Silicon, con script de inferencia autónomo y servidor HTTP incluidos. El checkpoint ocupa 28,2 GB en disco y requiere 32,7 GB de memoria pico en el conjunto de pruebas del autor, por lo que se recomienda un Mac con 48 GB de memoria o más. La conversión mantiene el 99,6 % de las respuestas top idénticas al modelo sin cuantizar (560 de 562 preguntas de test) con una KL media de 0,0002.

El modelo está etiquetado con arquitectura `qwen3_5` y pipeline `text-classification`, con capacidades multimodales (imágenes) y soporte de código personalizado (`custom-code`). Su relevancia radica en que ofrece una alternativa determinista y de baja latencia a la generación de texto para tareas de enrutamiento, clasificación y puntuación estructurada, sin coste de decodificación autoregresiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 híbrida: 16 capas de atención completa no causal + 48 capas Gated DeltaNet causales, con profundidad recurrente (capas 24-35 y 36-47 se ejecutan dos veces con paso de Euler amortiguado) |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; el nombre indica 27B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el autor menciona prompts de hasta 8.000 tokens en la comparativa con la versión 4-bit) |
| Tipos de cuantizacion | 8-bit (esta versión); existe versión 4-bit (`mlx-community/GLiDE-27B-4bit`) y bf16 sin cuantizar (`fastino/GLiDE-27B`) |
| Idiomas soportados | No disponible |
| Licencia | `fastino-community` (licencia `other` con enlace a LICENSE) |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

GLiDE-27B emplea una arquitectura híbrida basada en Qwen3.5 con dos tipos de capas: 16 capas de atención completa no causal, donde cada token ve todo el prompt y solo se enmascara el padding, y 48 capas Gated DeltaNet que permanecen causales. Además, las capas 24-35 y 36-47 se ejecutan dos veces y se combinan mediante un paso de Euler amortiguado (parámetro `midloop` en `decision_config.json`). La cabeza de salida no es un vocabulario lingüístico, sino un readout de decisión de 255 vías almacenado como `language_model.lm_head`, que se lee en el último token y aplica softmax únicamente sobre las opciones de la pregunta.

El prompt sigue la plantilla `glide-v1`: un turno de usuario con el contexto, la pregunta y las opciones, seguido de un turno de asistente que termina en `Answer: (`. Las imágenes se codifican con el vision encoder y sus tokens se colocan antes del texto del estado, con posiciones rotatorias multimodales. Cada imagen se redimensiona a un máximo de 1024 x 1024 píxeles (hasta 1.024 tokens de imagen). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La conversión a MLX 8-bit requiere código propio: `mlx_lm.load` y `mlx_vlm.load` no producen resultados correctos con este checkpoint. El script `glide_mlx.py` es un port del paquete `glide` v1.2.0 con el mismo formato de petición y respuesta. Sin la atención no causal, la respuesta top difiere del modelo sin cuantizar en 32 de 474 preguntas de test (KL media 0,059 frente a 0,0002); sin la profundidad recurrente, difiere en 18 de 474 (KL media 0,024).

## Capacidades

- Clasificación de decisión con tres tipos de pregunta: `choice` (hasta 255 opciones con probabilidades y confianza), `noul` (probabilidad de verdadero/falso con confianza derivada) y `score` (nivel ordinal con nivel esperado y probabilidades).
- Procesamiento de estados multimodales: texto, JSON e imágenes (PIL, rutas de archivo, bytes, base64 o data URLs).
- Procesamiento por lotes mediante `decide_batch`, que devuelve una respuesta por petición o un `RequestError` para peticiones no servibles.
- Servidor HTTP con el formato System One del modelo original.
- Inferencia en un único forward pass por pregunta, sin generación de tokens (output_tokens = 0).
- No es un modelo de chat: no genera texto libre ni mantiene conversaciones multi-turno.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible.
- Modo de razonamiento explícito: no disponible.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket y metadatos del cliente como estado JSON, y devuelve con una sola pasada la intención (`choice`), si debe escalarse hoy (`noul`) y la prioridad (`score`). El ejemplo de la model card muestra exactamente este flujo con confianza de 0,9627 en la intención y 0,9036 en la prioridad.
- Moderación de contenido y detección de spam: con preguntas `noul` sobre el texto de entrada, el modelo devuelve P(verdadero) y una confianza derivada, lo que permite fijar umbrales de decisión sin generar texto.
- Clasificación de documentos con imágenes: al aceptar imágenes junto al estado textual, puede clasificar capturas, formularios escaneados o documentos fotografiados en categorías predefinidas.
- Puntuación ordinal de calidad: con preguntas `score` y descripciones de niveles, sirve para evaluar reseñas, respuestas de soporte o contenido generado en escalas de 3 a 5 niveles, devolviendo el nivel más probable y el nivel esperado.
- Enrutamiento de consultas en pipelines RAG: dado un estado con la consulta y el contexto recuperado, decide qué herramienta o índice debe atenderla, con hasta 255 opciones disponibles.
- Evaluación automática de respuestas de modelos: como juez de decisión, clasifica si una respuesta cumple criterios definidos mediante preguntas `choice` o `noul`, con probabilidades calibradas (KL 0,0002 frente al modelo sin cuantizar).
- Procesamiento por lotes en servidor: `decide_batch` permite puntuar varias peticiones juntas, adecuado para trabajos offline de etiquetado o auditoría sobre Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí incluye métricas de fidelidad de la cuantización frente al modelo sin cuantizar:

| Metrica | bf16 (referencia) | 8-bit (este modelo) | 4-bit |
|---|---|---|---|
| Tamano en disco | 52,2 GB | 28,2 GB | 15,4 GB |
| Memoria pico en el conjunto de test | 56,7 GB | 32,7 GB | 19,9 GB |
| Respuesta top identica (562 preguntas) | referencia | 560 (99,6 %) | 551 (98,0 %) |
| KL media frente al modelo sin cuantizar | - | 0,0002 | 0,0044 |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 28,2 GB en reposo; 32,7 GB de pico en el conjunto de pruebas del autor; más para entradas largas (la versión 4-bit necesita 16-20 GB para prompts de hasta 8.000 tokens).
- Hardware objetivo: Apple Silicon exclusivamente (formato MLX). Se recomienda un Mac con 48 GB de memoria o más.
- GPU recomendadas: no aplica para CUDA; el modelo está pensado para chips de Apple (el ejemplo de la model card se ejecuta en un M5 Max).
- Cabe en GPU consumer: no en el sentido habitual (NVIDIA); en Apple Silicon cabe en equipos con 48 GB o más de memoria unificada.
- Opciones de despliegue: script `glide_mlx.py` (CLI y servidor HTTP) con el paquete `glide_mlx`; requiere `mlx`, `mlx-vlm`, `transformers` (solo tokenizador) y `pillow`, sin torch. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma numérica; el autor indica que cada pregunta se resuelve en un único forward pass y que `decide_batch` procesa varias peticiones juntas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mlx-community/GLiDE-27B-8bit | ~27B (no verificado) | No disponible | MLX 8-bit | fastino-community | Hugging Face, Apple Silicon |
| mlx-community/GLiDE-27B-4bit | ~27B (no verificado) | No disponible | MLX 4-bit | fastino-community | Hugging Face, Apple Silicon |
| fastino/GLiDE-27B (bf16) | ~27B (no verificado) | No disponible | safetensors bf16 | fastino-community | Hugging Face |

Las tres variantes comparten arquitectura y licencia; difieren en tamaño, memoria pico y fidelidad de probabilidades frente al modelo sin cuantizar. No se dispone de información sobre modelos comparables de otros autores con la misma tarea de decisión.

## Limitaciones y advertencias

- No es un modelo de chat ni de generación de texto: no produce respuestas lingüísticas, solo probabilidades sobre opciones predefinidas.
- Requiere el código incluido (`glide_mlx.py`): `mlx_lm.load` y `mlx_vlm.load` dan resultados incorrectos con este checkpoint.
- La atención no causal y la profundidad recurrente son componentes críticos; omitirlas degrada la fidelidad (32 y 18 respuestas top distintas de 474, respectivamente).
- Licencia `fastino-community` con condiciones no detalladas en la información disponible; verificar el archivo LICENSE antes de uso comercial.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento en castellano ni en otros idiomas.
- Longitud de contexto máxima no disponible; la comparativa con la versión 4-bit menciona prompts de hasta 8.000 tokens, pero no se confirma como límite.
- Riesgo de alucinación: no aplica en el sentido habitual (no genera texto), pero las probabilidades pueden estar mal calibradas fuera de la distribución de entrenamiento; la confianza devuelta debe validarse en producción.
- El recuento de parámetros del repositorio no está verificado; no inferir tamaño de pesos ni VRAM a partir de él.
- Dependencia de Apple Silicon: no hay soporte CUDA documentado para esta conversión.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de uso en producción.

## Enlaces

- Hugging Face (esta conversión): https://huggingface.co/mlx-community/GLiDE-27B-8bit
- Modelo base: https://huggingface.co/fastino/GLiDE-27B
- Versión 4-bit: https://huggingface.co/mlx-community/GLiDE-27B-4bit
- Repositorio MLX: https://github.com/ml-explore/mlx
- Paper referenciado: arxiv:2611.26509 (enlace no disponible en la información proporcionada)
