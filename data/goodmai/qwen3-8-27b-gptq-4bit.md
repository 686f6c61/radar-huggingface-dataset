# goodmai/Qwen3.8-27B-GPTQ-4bit

## Resumen

`goodmai/Qwen3.8-27B-GPTQ-4bit` es una cuantización de 4 bits en formato MLX affine (group size 64) del modelo multimodal `Qwen/Qwen3.8-27B`, publicada por el usuario goodmai y derivada del checkpoint `mlx-community/Qwen3.8-27B-GPTQ-4bit` (cuantizado originalmente por sady4850). El pipeline declarado es `image-text-to-text`, por lo que el modelo acepta entradas de texto e imagen y genera texto conversacional. La particularidad frente a la cuantización de referencia `mlx-community/Qwen3.8-27B-4bit` es que sustituye los códigos, escalas y sesgos obtenidos por redondeo al más cercano (RTN) por GPTQ en las 497 capas Linear cuantizadas del modelo de lenguaje.

El interés práctico de esta ficha es que la model card documenta de forma inusualmente detallada el impacto de la cuantización frente al modelo bf16 original: métricas de divergencia KL, porcentaje de cambios en el token top-1, perplejidad en wikitext-2 y UltraChat, y una prueba de reproducción de sesiones de agente de código. Con 16,1 GB de tamaño de repositorio y 15 GB de checkpoint, está pensado para ejecutarse en Apple Silicon mediante MLX.

La licencia es Apache 2.0 y el modelo base es Qwen3.8-27B. No se dispone de información sobre el número de parámetros activos, la longitud de contexto nativa ni los idiomas soportados en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) sobre Qwen3.8-27B; detalles internos no disponibles |
| Parametros totales | 27B (según el nombre del modelo base); recuento no verificado |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la prueba de agente usa contextos de 32K a 124K tokens) |
| Tipos de cuantizacion | 4-bit MLX affine, group size 64, con GPTQ en 497 capas Linear |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), librería `mlx` |
| Tamano del repositorio | 16,1 GB (checkpoint de 15 GB) |
| Modelo base | Qwen/Qwen3.8-27B |
| Pipeline | image-text-to-text |
| Descargas / likes | 75 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento del checkpoint `Qwen/Qwen3.8-27B` en el layout exacto de `mlx-community/Qwen3.8-27B-4bit`: cuantización affine de 4 bits de MLX con group size 64. Se re-cuantizaron 497 capas Linear (las 64 capas más `lm_head`), manteniendo intactos el embedding y la torre de visión del template. Las matrices Hessian se calcularon a partir del modelo bf16, una por entrada compartida, con amortiguación (damping) de 0,01 y block size de 128.

El proceso de GPTQ se adaptó al formato affine de MLX: la escala y el sesgo de cada grupo se calculan a partir de los pesos actualizados por el error y se redondean a bf16 antes de codificar, de modo que el resultado se des-cuantiza exactamente como está escrito. La calibración empleó 119 fragmentos de 2048 tokens: 64 fragmentos de conversaciones de entrenamiento de UltraChat (con plantilla de chat aplicada) y 55 fragmentos de `calibration_v5`. Al conservar tensores, formas, dtypes y configuración del template, el checkpoint es un reemplazo directo en `mlx-vlm`, `mlx-lm` y Splash, con el mismo tamaño y velocidad.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat.
- Comprensión de imágenes y texto (pipeline `image-text-to-text`), con torre de visión heredada del template.
- Razonamiento y generación de código, evidenciado por la prueba de reproducción de una sesión real de agente de código con llamadas a herramientas.
- Llamada a herramientas (tool calling) en contexto de agente: la prueba de replay mide "same calls", "same tools" y similitud de argumentos frente a una referencia Q8_0.
- Manejo de contextos largos en la práctica: la sesión de agente evaluada abarca de 32K a 124K tokens, aunque la longitud de contexto nativa no está documentada.
- Capacidades multilingües: no disponible.
- Modo de razonamiento o etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Agentes de código en local sobre Apple Silicon: el checkpoint está pensado para Splash y `mlx-vlm`, y la prueba de replay de 78 turnos con contextos de hasta 124K tokens demuestra que mantiene el 44% de llamadas idénticas a la referencia Q8_0 con 0 llamadas rotas. Es adecuado para sesiones de agente de larga duración en un Mac con memoria unificada amplia.
- Asistentes conversacionales multimodales en escritorio: al aceptar imagen y texto, puede usarse para preguntas sobre capturas de pantalla, documentos escaneados o diagramas en una aplicación local sin enviar datos a la nube.
- Despliegue con requisitos de privacidad: al ejecutarse íntegramente en local con MLX y licencia Apache 2.0, encaja en entornos donde no se permite enviar prompts a APIs externas.
- Evaluación comparativa de cuantizaciones: la model card publica métricas de KLD, flips y perplejidad frente a bf16 y frente a RTN, lo que lo convierte en un caso de estudio útil para decidir entre GPTQ y RTN en despliegues MLX.
- Prototipado de pipelines de visión-lenguaje: con la misma interfaz que `mlx-community/Qwen3.8-27B-4bit`, se puede sustituir el checkpoint sin cambiar código en `mlx-vlm` para probar mejoras de fidelidad en tareas de imagen-texto.
- Servidor REST local: la model card documenta `basalt serve --model goodmai/Qwen3.8-27B-GPTQ-4bit --rest`, lo que permite exponer el modelo como servicio HTTP en macOS para integrarlo en herramientas internas.

## Benchmarks y rendimiento

Calidad frente a bf16 en torch (A100), ambos checkpoints des-cuantizados al mismo modelo bf16. Textos: wiki = wikitext-2 test; chat = primeras 300 conversaciones de UltraChat test como texto plano. 30 fragmentos de 2048 tokens, evaluados en la segunda mitad de cada fragmento. KLD = KL(bf16 || quant); flips = el token top-1 difiere de bf16.

| Texto | Modelo | KLD media | KLD mediana | KLD p99 | Flips | PPL |
|---|---|---|---|---|---|---|
| wiki | bf16 | - | - | - | - | 6,370 |
| wiki | mlx-community 4bit (RTN) | 0,0562 | 0,0230 | 0,440 | 9,57% | 6,486 |
| wiki | este repo (GPTQ) | 0,0369 | 0,0122 | 0,315 | 7,37% | 6,475 |
| chat | bf16 | - | - | - | - | 8,692 |
| chat | mlx-community 4bit (RTN) | 0,1800 | 0,0312 | 3,233 | 13,13% | 8,109 |
| chat | este repo (GPTQ) | 0,0975 | 0,0127 | 1,743 | 9,05% | 8,752 |

Calidad frente a bf16 en Splash (teacher-logits, KV int8, M1 Pro):

| Texto | Modelo | KLD media | KLD mediana | KLD p99 | Flips | PPL |
|---|---|---|---|---|---|---|
| wiki | bf16 | - | - | - | - | 6,364 |
| wiki | mlx-community 4bit (RTN) | 0,0562 | 0,0221 | 0,469 | 9,58% | 6,479 |
| wiki | este repo (GPTQ) | 0,0399 | 0,0119 | 0,326 | 7,49% | 6,458 |
| chat | bf16 | - | - | - | - | 8,717 |
| chat | mlx-community 4bit (RTN) | 0,1906 | 0,0327 | 2,724 | 13,13% | 8,141 |
| chat | este repo (GPTQ) | 0,1002 | 0,0128 | 1,577 | 9,05% | 8,706 |

Replay de agente (ejecución independiente de @ghisguth, Splash 1.4.0-m1 en M2 Max, 78 turnos de una sesión real de agente de código, contextos de 32K a 124K, temperatura 0, comparado con Q8_0):

| Modelo | Mismas llamadas | Mismas herramientas | Similitud de argumentos | Llamadas rotas |
|---|---|---|---|---|
| mlx-community 4bit (RTN) | 31% | 79% | 0,88 | 0 |
| este repo (GPTQ) | 44% | 83% | 0,92 | 0 |

Velocidad en Splash idéntica al template: mediana por ventana de 2048 tokens de 14,10 s de prefill en ambos casos, y 23,00 s frente a 23,05 s para 127 ciclos de verificación. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint ocupa 15 GB en disco y el repositorio 16,1 GB; la inferencia requiere cargar esos pesos más la caché KV, por lo que conviene disponer de al menos 20-24 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (la model card reporta pruebas en M1 Pro y M2 Max). No está pensado para CUDA; la librería es `mlx`.
- Cabe en GPU de consumo: sí, en Mac con Apple Silicon de gama alta; no aplica a GPU NVIDIA de consumo porque el formato es MLX.
- Opciones de despliegue: `mlx-vlm` (`python -m mlx_vlm.generate`), `mlx-lm`, Splash y Basalt v0.11.0 (`basalt serve --model goodmai/Qwen3.8-27B-GPTQ-4bit --rest`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en Splash sobre M1 Pro, mediana de 14,10 s de prefill por ventana de 2048 tokens y 23,00 s para 127 ciclos de verificación. En el replay de agente en M2 Max, los ciclos por segundo están dentro del 2% respecto a la versión RTN.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Rendimiento frente a bf16 | Disponibilidad |
|---|---|---|---|---|---|---|
| goodmai/Qwen3.8-27B-GPTQ-4bit (este) | 27B | no disponible | 4-bit MLX affine + GPTQ | Apache 2.0 | KLD wiki 0,0369 / chat 0,0975; 7,37% flips en wiki | Hugging Face, 75 descargas |
| mlx-community/Qwen3.8-27B-4bit | 27B | no disponible | 4-bit MLX affine (RTN) | Apache 2.0 | KLD wiki 0,0562 / chat 0,1800; 9,57% flips en wiki | Hugging Face |
| mlx-community/Qwen3.8-27B-GPTQ-4bit | 27B | no disponible | 4-bit MLX affine + GPTQ | Apache 2.0 | Mismo checkpoint de origen que este repo | Hugging Face |
| Qwen/Qwen3.8-27B (bf16) | 27B | no disponible | bf16 | Apache 2.0 | Referencia | Hugging Face |

## Limitaciones y advertencias

- La cuantización a 4 bits introduce divergencia medible frente a bf16: un 7,37% de flips en el token top-1 en wikitext-2 y un 9,05% en UltraChat, con KLD media de 0,0369 y 0,0975 respectivamente.
- La perplejidad no es una medida fiable de fidelidad en este caso: el checkpoint RTN obtiene una PPL de chat inferior a la del propio bf16 (8,109 frente a 8,692), por lo que hay que mirar KLD y flips.
- El conjunto de calibración de chat (UltraChat train) está muy cerca del conjunto de evaluación (UltraChat test), de modo que las métricas de chat pueden ser optimistas; wikitext-2 es out-of-domain.
- En el replay de agente solo el 44% de las llamadas coinciden exactamente con la referencia Q8_0, aunque no se produjo ninguna llamada rota.
- No hay información sobre sesgos, idiomas soportados, longitud de contexto nativa ni comportamiento con etiquetas think.
- El formato es MLX: no es directamente utilizable en CUDA, vLLM, llama.cpp ni Ollama sin conversión adicional.
- El recuento de parámetros no está verificado y el tamaño de pesos no debe inferirse de él.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.8-27B antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/Qwen3.8-27B-GPTQ-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Checkpoint de origen: https://huggingface.co/mlx-community/Qwen3.8-27B-GPTQ-4bit
- Template de layout: https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
- Autor de la cuantización original: https://huggingface.co/sady4850
- Basalt v0.11.0: https://github.com/goodmai/basalt/releases/tag/v0.11.0
- Web de Basalt: https://bas-alt.vercel.app
- Botón de ejecución (chat): https://goodmai-run-with-basalt.static.hf.space/?model=goodmai%2FQwen3.8-27B-GPTQ-4bit&role=chat
- Botón de ejecución (inglés): https://goodmai-run-with-basalt.static.hf.space/?model=goodmai%2FQwen3.8-27B-GPTQ-4bit&role=chat&lang=en
- Splash: https://github.com/paperniuk/splash
- Discusión del replay de agente: https://github.com/paperniuk/splash/discussions/34#discussioncomment-19226461
- Perfil de @ghisguth: https://github.com/ghisguth
