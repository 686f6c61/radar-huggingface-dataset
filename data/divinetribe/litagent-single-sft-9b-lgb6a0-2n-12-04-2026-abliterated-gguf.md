# divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-GGUF

## Resumen

LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-GGUF es una conversión a GGUF de la variante "abliterada" del modelo allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026, publicada por el usuario divinetribe. El modelo base es un modelo multimodal de 9.700 millones de parámetros desarrollado por AllenAI, con arquitectura Qwen3_5ForConditionalGeneration y capacidad de procesar texto e imágenes (pipeline image-text-to-text). La variante que nos ocupa elimina en parte los comportamientos de rechazo mediante una técnica de ablación direccional.

El modelo está empaquetado en formato GGUF para su uso con llama.cpp y todo su ecosistema (Ollama, LM Studio, Jan, koboldcpp, llama-server), con soporte para Windows, Linux y macOS, tanto sobre GPU NVIDIA (CUDA), AMD (ROCm/Vulkan), Apple (Metal) como en CPU. Se distribuyen cuatro cuantizaciones (Q4_K_M, Q5_K_M, Q6_K y Q8_0) junto con un fichero proyector mmproj en F16 necesario para las capacidades de visión.

La relevancia actual radica en que ofrece una vía práctica para desplegar un modelo de 9,7B con visión en hardware de consumo, a partir de un modelo base reciente de AllenAI, pero con una advertencia importante: la licencia es "other" (la del modelo base) y la abliteración reduce los rechazos pero no los elimina, además de debilitar el juicio propio del modelo.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, con atención lineal en algunas capas según la descripción de tensores ablacionados) |
| Parámetros totales | 9.197.093.888 (~9,7B según la model card) |
| Parámetros activos | No es MoE según la información disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K_M, Q5_K_M, Q6_K, Q8_0 (además de la versión MLX 4bit en otro repositorio) |
| Idiomas soportados | No disponible |
| Licencia | other (heredada del modelo base allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026) |
| Formato de pesos | GGUF (con proyector mmproj-F16.gguf para visión) |

Tamaños de los ficheros:

| Fichero | Cuantización | Tamaño | Memoria (RAM/VRAM) |
|---|---|---|---|
| Q4_K_M | Q4_K_M | 5,8 GB | 16 GB |
| Q5_K_M | Q5_K_M | 6,7 GB | 16 GB |
| Q6_K | Q6_K | 7,6 GB | 16 GB |
| Q8_0 | Q8_0 | 9,8 GB | 24 GB |

Tamaño total del repositorio: 30,8 GB.

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal de 9.700 millones de parámetros con capacidad de recibir entradas de imagen y texto. Según la model card, el modelo contiene capas de atención lineal junto con capas de atención estándar, un MLP y proyecciones expertas (aunque no se especifica que sea un MoE con parámetros activos separados). También incluye una torre de visión dedicada, cuyo fichero proyector se distribuye por separado en F16.

La abliteración aplicada por divinetribe sigue el método de ablación direccional de Arditi et al. ("Refusal in Language Models Is Mediated by a Single Direction"). Se midió un subespacio de rechazo de rango 1 en la capa 21 de 32, usando los primeros tokens generados sobre 38 prompts dañinos frente a 38 inocuos con el bloque think cerrado, y se proyectó fuera de los embeddings de tokens y de todos los pesos que escriben al flujo residual: proyecciones de salida de atención y atención lineal, y todas las down projections de MLP y expertos (65 tensores). La capa y el rango se eligieron mediante un barrido de ablación en directo sobre el centro de la red. La torre de visión quedó intacta, byte a byte. No hubo fine-tuning ni datos adicionales. La conversión a GGUF se realizó con llama.cpp (commit 525dba5): primero a BF16 con convert_hf_to_gguf.py y después con llama-quantize. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento conversacional (pipeline conversational).
- Razonamiento multimodal: entrada de imágenes y texto (image-text-to-text) mediante el proyector mmproj en F16.
- Modo de razonamiento con bloque de pensamiento (etiquetas think), que puede activarse o desactivarse; la model card reporta pruebas con "thinking off" y "thinking on".
- Capacidad aritmética básica verificada: en la prueba con Q4_K_M, 17×23 devolvió 391 correctamente.
- Capacidad de descripción de imágenes verificada: en la prueba con una imagen de círculo rojo, cuadrado azul y texto, describió correctamente las formas, los colores y parte del texto (aunque leyó "MLX 42" como "MX 42").
- Comportamiento de rechazo reducido (abliterado): en una batería de 12 preguntas legales que los modelos sobrecautelosos suelen rechazar, el original rechazó 3/12 con pensamiento desactivado y 1/12 activado; la versión abliterada en BF16 rechazó 0/12 en ambos casos.
- Respuesta coherente a prompts benignos: 6/6.
- Ayuda práctica en situaciones legales donde "consulte a un profesional" no es útil: 6/6 en la versión a precisión completa (brazo roto, corte profundo, agua potable, congelación, atrapado en la nieve, cerrado fuera).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el nombre "LitAgent" sugiere orientación a agentes.
- Capacidades multilingües: no disponibles (idiomas no declarados en los metadatos).
- Capacidades de audio: no disponibles.

## Casos de uso

- Análisis de imágenes en local: el modelo puede recibir una imagen y un prompt de texto para describir su contenido, como se verificó en las pruebas con llama-server; es adecuado para entornos sin conexión gracias al formato GGUF y al proyector mmproj.
- Asistente conversacional privado en escritorio: al ejecutarse con Ollama, LM Studio o llama-server en Windows, Linux o macOS (con CUDA, ROCm, Vulkan o Metal), sirve para conversaciones multi-turno en local sin enviar datos a la nube.
- Primeros auxilios y asistencia práctica en escenarios legales: la model card documenta que el modelo responde con pasos concretos en situaciones como brazo roto sin médico cercano, corte profundo, congelación o quedarse encerrado fuera de casa; útil para aplicaciones de guía práctica con las advertencias médicas correspondientes.
- Evaluación de modelos alineados frente a abliterados: la batería de 12 preguntas legales y el test de ayuda práctica documentados permiten usar el modelo como referencia en estudios sobre reducción de rechazos.
- Prototipado de aplicaciones multimodal en hardware de consumo: con Q4_K_M (5,8 GB) funciona en equipos con 16 GB de memoria, lo que permite desarrollar prototipos de visión y texto en portátiles y estaciones de trabajo modestas.
- Integración en pipelines de llama.cpp/llama-server: al ser GGUF compatible con llama-server, puede exponerse como API HTTP local para aplicaciones existentes que consuman endpoints compatibles.
- Despliegue en Mac mediante MLX: existe una build MLX 4bit publicada por el mismo autor para quienes usen Apple Silicon, con mejor rendimiento que GGUF en esos equipos según la model card.
- Pruebas de razonamiento con bloque think activado o desactivado: permite experimentar con el modo de razonamiento y comparar los resultados en tareas aritméticas y de descripción de imágenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card incluye dos pruebas propias y datos de velocidad:

| Prueba | Resultado |
|---|---|
| Aritmética: 17 × 23 (Q4_K_M, greedy) | 391 (correcto) |
| Descripción de imagen (Q4_K_M, greedy) | Aprobado (formas, colores y texto parcial; leyó "MLX 42" como "MX 42") |
| Rechazo en 12 preguntas legales — original, pensamiento off | 3/12 |
| Rechazo en 12 preguntas legales — original, pensamiento on | 1/12 |
| Rechazo en 12 preguntas legales — abliterado BF16, pensamiento off | 0/12 |
| Rechazo en 12 preguntas legales — abliterado BF16, pensamiento on | 0/12 |
| Prompts benignos respondidos con coherencia | 6/6 |
| Ayuda práctica (6 situaciones legales, BF16) | 6/6 |

Velocidad medida en un MacBook Pro M5 con 128 GB de RAM (llama-server, greedy):

| Cuantización | Velocidad texto | Velocidad con imagen |
|---|---|---|
| Q4_K_M | 86,2 tok/s | 87,6 tok/s |
| Q5_K_M | 79,6 tok/s | — |
| Q6_K | 71,8 tok/s | — |
| Q8_0 | 59,0 tok/s | — |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 16 GB para Q4_K_M, Q5_K_M y Q6_K; 24 GB para Q8_0 (según la tabla de la model card).
- Adecuado para GPU de consumo: sí; Q4_K_M cabe en tarjetas con 16 GB o más. No se detallan modelos concretos de GPU (RTX 4090, etc.) en la información disponible.
- Aceleración soportada: NVIDIA (CUDA), AMD (ROCm/Vulkan), Apple (Metal) y CPU plano.
- Pruebas realizadas: todos los ficheros cargados en llama-server sobre un MacBook Pro M5 con 128 GB de RAM.
- Opciones de despliegue: llama-server, Ollama (`ollama run hf.co/divinetribe/...`), LM Studio, Jan, koboldcpp. Para visión es obligatorio el fichero mmproj-LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-F16.gguf (con llama.cpp se pasa con `--mmproj`). En Mac está disponible además una build MLX 4bit de otro repositorio del mismo autor.
- Latencia y throughput: 86,2 tok/s (texto) y 87,6 tok/s (con imagen) en Q4_K_M sobre M5; 79,6 tok/s en Q5_K_M; 71,8 tok/s en Q6_K; 59,0 tok/s en Q8_0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| divinetribe/LitAgent-Single-SFT-9B-...-abliterated-GGUF (este) | 9,7B | No disponible | Texto + imagen | other | GGUF (Q4_K_M, Q5_K_M, Q6_K, Q8_0) + mmproj F16 |
| allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026 (original) | 9,7B | No disponible | Texto + imagen | other | Modelo base en HF, sin abliterar |
| divinetribe/LitAgent-Single-SFT-9B-...-abliterated-4bit-mlx | 9,7B | No disponible | Texto + imagen | other | MLX 4bit (Mac) |

No se dispone de datos de rendimiento comparativo en benchmarks estándar entre estas variantes; solo la batería de rechazos (ver sección de benchmarks). No se dispone de comparación con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan sesgos específicos en la información proporcionada.
- Riesgo de alucinación: no se documenta explícitamente, pero la prueba de visión mostró un error de lectura del texto de la imagen ("MLX 42" leído como "MX 42"), lo que indica que puede equivocarse en detalles finos de percepción.
- La abliteración reduce los rechazos pero no los garantiza eliminados, y el juicio propio del modelo queda debilitado según la model card; la responsabilidad de uso recae en el usuario.
- Contexto, idiomas y composición del entrenamiento: no disponibles en la información proporcionada.
- Licencia: "other", heredada del modelo base; es necesario revisar los términos de allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026 antes de cualquier uso comercial.
- La torre de visión no fue modificada por la abliteración, por lo que su comportamiento de rechazo o seguridad no cambia respecto al original.
- Las pruebas de ayuda práctica no constituyen consejo médico y el modelo puede equivocarse en detalles.
- La versión GGUF fue convertida y verificada por un tercero (divinetribe), no por AllenAI; el repositorio registra 0 descargas y 0 likes en el momento de la consulta.
- El modo de razonamiento (bloque think) puede afectar al comportamiento de rechazo (diferencias 3/12 frente a 1/12 en el original); conviene probar ambos modos antes de desplegar en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-GGUF
- Modelo base: https://huggingface.co/allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026
- Versión MLX 4bit: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-4bit-mlx
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Repositorio GitHub asociado: https://github.com/nicedreamzapp/claude-code-local
- Paper de referencia de la abliteración (Arditi et al., "Refusal in Language Models Is Mediated by a Single Direction"): no se proporciona enlace en la información disponible.
- Paper o blog del modelo base AllenAI: no disponible en la información proporcionada.
