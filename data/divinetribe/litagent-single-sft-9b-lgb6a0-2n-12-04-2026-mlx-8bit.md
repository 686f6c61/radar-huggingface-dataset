# divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-8bit

## Resumen

LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-8bit es una conversión a formato MLX en cuantización de 8 bits de un modelo multimodal de 9,7B parámetros desarrollado por AllenAI (modelo base `allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026`, afinado sobre SFT). La conversión la firma el usuario `divinetribe` y está orientada específicamente a equipos con Apple Silicon, empleando `mlx-vlm` como librería de inferencia y conservando intacta la torre de visión del modelo original.

Se trata de un modelo `image-text-to-text` basado en la arquitectura `Qwen3_5ForConditionalGeneration` (`qwen3_5`), con 9,7B parámetros. La cuantización de 8 bits con tamaño de grupo 64 reduce el peso a 10,4 GB repartidos en 2 shards (1260 tensores), aproximadamente la mitad de su tamaño en bf16, que su autor describe como prácticamente sin pérdida de calidad.

Su relevancia reside en que abre la ejecución local de un modelo multimodal de casi 10B en un Mac con 24 GB de memoria unificada o más, con cifras medidas de throughput (58,5 tokens/s en texto y 58,3 tokens/s con imagen, pico de 11,4 GB) tales que lo hacen viable para proyectos de agentes locales y procesamiento de imagen-texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (`qwen3_5`), transformer multimodal con torre de visión intacta |
| Parametros totales | 9,7B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits, group size 64 (MLX); versión alternativa en GGUF publicada por el mismo autor |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base de AllenAI) |
| Formato de pesos | safetensors (MLX, 10,4 GB en 2 shards, 1260 tensores) |

## Arquitectura y entrenamiento

La arquitectura es `qwen3_5`, multidireccional/multimodal: un transformer de tipo Qwen que integra una torre de visión, de modo que el modelo acepta imágenes y texto conjuntamente (pipeline `image-text-to-text`). La conversión a MLX conserva la torre de visión sin modificar y cuantiza el resto a 8 bits con group size 64.

Los datos de entrenamiento no están disponibles en la información proporcionada: no se indican número de tokens, composición del dataset, ni si se usaron métodos como RLHF, DPO o SFT (el nombre del modelo base incluye la denominación "SFT", pero no se detallan detalles del proceso). La conversión se realizó con mlx 0.32.5, mlx-vlm 0.8.4, mlx-lm 0.32.3.dev26+g3c5fda5c2, transformers 5.24.1 y huggingface_hub 1.33.0.

## Capacidades

- Generación de texto y conversación multi-turno (tag `conversational`).
- Comprensión de imágenes junto con texto (descripción, razonamiento visual; el modelo es `vision` y `multimodal`).
- Capacidad aritmética: en la prueba del autor, el modelo respondió correctamente a "17 x 23" con "391".
- Descripción de imágenes: en la prueba del autor, describió formas, colores y texto de una imagen de prueba.
- Soporte de chat template vía `mlx-vlm` (función `apply_chat_template`), con conmutación opcional a modo solo texto mediante `num_images=0`.
- Capacidad de agentes y tool calling: no disponible en la información proporcionada.
- Capacidades multilingües y de audio: no disponible en la información proporcionada.

## Casos de uso

- Comprensión de capturas de pantalla y documentos en un Mac personal: se puede invocar `mlx-vlm` con una imagen y una pregunta en lenguaje natural; la torre de visión intacta y el tamaño de 10,4 GB encajan en 24 GB de memoria unificada.
- Asistente local de conversación en Apple Silicon: el modelo soporta chat multi-turno con chat template; su throughput medido (58 tokens/s) permite respuestas interactivas en tiempo real.
- Procesamiento por lotes de imágenes en un Mac: mediante `mlx-vlm` en modo script, el modelo puede describir o etiquetar colecciones de fotos localmente sin conexión, a más de 50 tokens/s.
- Prototipado de agentes de visión (extracción de texto, descripción de gráficos, preguntas sobre imágenes): al ser un modelo `image-text-to-text` con licencia `other`, es adecuado para experimentación en entornos de investigación con Apple Silicon.
- Inferencia offline en entornos sin canal a servicios externos: la ejecución con MLX solo descarga los pesos una vez y después funciona en local, útil para tratamientos de datos sensibles.
- Evaluación de modelos multimodales en metal aplicación con LM Studio: el autor indica compatibilidad con LM Studio en su motor MLX, lo que permite uso interactivo de chat e imagen sin programación.
- Uso en flujos de conversión/portabilidad: el autor publica además una versión GGUF para Windows, Linux, Nvidia y AMD, permitiendo verificar el mismo modelo con cuantización 8-bit en distintos motores (en este caso, la variante MLX se suministra para Apple Silicon).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MLU, HumanEval, GSM8K, etc.). El autor sí documenta pruebas cualitativas y de velocidad ejecutadas en un MacBook Pro M5 de 128 GB con mlx-vlm y decodificación greedy:

| Prueba | Entrada | Resultado | Estado |
|---|---|---|---|
| Aritmética | "What is 17 times 23? Reply with just the number." | "391" | correcto |
| Visión | Imagen de prueba (círculo rojo, cuadrado azul, texto "MLX 42"); petición de describir formas, colores y texto | Descripción de círculo rojo, cuadrado azul y texto; identificó el texto como "MX42" | correcto (con imprecisión en el orden de caracteres) |
| Velocidad (texto) | — | 58,5 tokens/s | — |
| Velocidad (con imagen) | — | 58,3 tokens/s | — |
| Memoria pico | — | 11,4 GB | — |

## Requisitos de hardware

- VRAM (en Apple Silicon, memoria unificada): el autor recomienda 24 GB o más; el repositorio pesa 10,4 GB y la memoria pico medida es 11,4 GB.
- GPU recomendadas: Apple Silicon M1 o posterior (los pesos son de formato MLX, específico de Apple). En Windows, Linux, Nvidia o AMD el autor remite a la versión GGUF del mismo modelo.
- En GPU de consumo (tarjetas discretas): no es aplicable la variante MLX; no disponible para este formato.
- Opciones de despliegue: `mlx-vlm` (Python) y LM Studio en Mac con motor MLX. El autor proporciona también una build GGUF para otros sistemas.
- Latencia y throughput: 58,5 tokens/s en texto y 58,3 tokens/s con imagen en un MacBook Pro M5 de 128 GB; pico de memoria 11,4 GB (decodificación greedy).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LitAgent-Single-SFT-9B (MLX 8-bit) | 9,7B | no disponible | 58,5 tok/s texto / 58,3 tok/s imagen en M5 (prueba del autor) | other (AllenAI) | Hugging Face, formato MLX |
| LitAgent-Single-SFT-9B (original bf16) | 9,7B | no disponible | no disponible | other (AllenAI) | Hugging Face |
| LitAgent-Single-SFT-9B (GGUF) | 9,7B | no disponible | no disponible | other (AllenAI) | Hugging Face, formato GGUF |
| Modelos Qwen3_5 multimodales genéricos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de parámetros de modelos de la misma categoría en la información proporcionada; la comparación se limita a las variantes del mismo modelo base publicadas por el autor.

## Limitaciones y advertencias

- Licencia `other`, no especificada en detalle: es necesario revisar las condiciones del modelo base de AllenAI antes de cualquier uso comercial o de redistribución.
- La cuantización 8-bit con group size 64 introduce una pérdida de calidad descrita por el autor como "near-lossless", pero no cuantificada con benchmarks.
- En la prueba de visión el modelo transcribió "MLX 42" como "MX42": riesgo de errores en lectura de texto en imágenes (OCR impreciso).
- Riesgo de alucinación: no evaluado; no hay datos de benchmarks ni de tasa de errores.
- La ventana de contexto no está documentada en la información disponible, lo que impide planificar tareas que dependan de contexto largo.
- Idiomas soportados no documentados; no se garantiza el multilingüismo.
- Formato MLX exclusivo de Apple Silicon: no se puede ejecutar en GPU Nvidia/AMD ni en Windows/Linux sin usar la variante GGUF (que no es la misma conversión).
- No se documentan capacidades de tool calling, agentes o razonamiento multi-paso; no asumirlas en producción.
- Fecha del modelo base en el nombre (12-04-2026) y repositorio creado en diciembre de 2026: verificar vigencia y mantenimiento del proyecto.
- El autor recomienda 24 GB de memoria unificada como mínimo; máquinas con menos memoria no podrán cargar el modelo aunque el peso en disco sea 10,4 GB.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-8bit
- Modelo base: https://huggingface.co/allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026
- Variante GGUF del mismo autor: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Repositorio del autor (claude-code-local): https://github.com/nicedreamzapp/claude-code-local
- Librería de inferencia mlx-vlm: https://github.com/Blaizzy/mlx-vlm
