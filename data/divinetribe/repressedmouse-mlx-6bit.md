# divinetribe/RepressedMouse-MLX-6bit

## Resumen

RepressedMouse-MLX-6bit es una conversion cuantizada a 6 bits del modelo multimodal `Eas00000n/RepressedMouse`, publicada por el usuario `divinetribe` para ejecucion en Apple Silicon mediante la libreria `mlx-vlm`. El modelo original emplea la arquitectura `Gemma4UnifiedForConditionalGeneration` (`gemma4_unified`) con 12.0B parametros y capacidad de procesar imagen y texto de forma conjunta (pipeline `image-text-to-text`). La conversion mantiene la torre de vision intacta y cuantiza el resto de pesos a 6 bits con grupo de 64, reduciendo el tamano del repositorio a 9.8 GB repartidos en dos shards y 1335 tensores.

El valor practico de esta ficha reside en que ofrece una via de despliegue local de un modelo multimodal de 12.0B en Macs con memoria unificada de 24 GB o superior, sin depender de GPUs Nvidia. Segun las pruebas del autor en un MacBook Pro con chip M5 y 128 GB, el modelo alcanza 31.8 tokens/s en texto y 24.5 tokens/s con imagen, con un pico de memoria de 10.6 GB. La licencia Apache 2.0 del modelo base facilita su uso comercial, aunque el autor no publica informacion sobre idiomas soportados, datos de entrenamiento ni benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Gemma4UnifiedForConditionalGeneration` (`gemma4_unified`), multimodal vision-lenguaje |
| Parametros totales | 12.0B (segun model card del autor) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits, group size 64 (version MLX); existe tambien version GGUF en otro repo del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 1335 tensores, 9.8 GB en 2 shards |

## Arquitectura y entrenamiento

La arquitectura declarada es `gemma4_unified` (`Gemma4UnifiedForConditionalGeneration`), un modelo multimodal de tipo vision-lenguaje que combina una torre de vision con un modelo de lenguaje para tareas `image-text-to-text`. En esta conversion MLX, la torre de vision se conserva sin cuantizar, mientras que el resto de pesos se cuantiza a 6 bits con group size 64, una configuracion que el autor describe como cercana a la calidad de 8 bits con una reduccion de tamano de aproximadamente una cuarta parte. Los tags del repositorio incluyen `qwen`, lo que sugiere componentes de la familia Qwen en el modelo base, aunque la model card no detalla la composicion interna.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO u otro ajuste por preferencias. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. La conversion se realizo con `mlx 0.33.0`, `mlx-vlm 0.8.6`, `mlx-lm 0.32.3.dev26+g3c5fda5c2`, `transformers 5.24.1` y `huggingface_hub 1.33.0`.

## Capacidades

- Generacion de texto conversacional en formato chat, con soporte de plantilla de chat via `apply_chat_template`.
- Comprension de imagenes: descripcion de contenido visual, formas, colores y texto presente en la imagen (verificado por el autor con una imagen de prueba).
- Razonamiento aritmetico basico: el autor verifico el calculo 17 x 23 = 391 con decodificacion greedy.
- Modo solo texto: funciona con `num_images=0` y sin argumento `image`.
- Procesamiento multimodal imagen-texto en una sola pasada (`image-text-to-text`).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, modo thinking ni capacidades de audio.
- Capacidades multilingues: no disponible.

## Casos de uso

- Descripcion automatica de imagenes en local: el modelo puede generar descripciones textuales de fotografias en una Mac sin conexion a servicios en la nube, usando el pipeline `image-text-to-text` con `mlx-vlm`.
- Asistente conversacional privado en Apple Silicon: con 12.0B parametros y 10.6 GB de pico de memoria, es viable ejecutar un chatbot local con plantilla de chat en equipos de 24 GB o mas de memoria unificada.
- Procesamiento de documentos con imagenes en escritorio: extraccion de texto y descripcion de capturas o diagramas integrados en flujos de trabajo locales de macOS.
- Prototipado de aplicaciones VLM en Python: la API de `mlx-vlm` (`load`, `generate`, `apply_chat_template`) permite integrar el modelo en scripts de investigacion sin infraestructura GPU.
- Evaluacion comparativa de cuantizacion 6 bits frente a 8 bits o GGUF: el repositorio sirve como referencia para medir el impacto de la cuantizacion MLX en calidad y velocidad en chips Apple.
- Despliegue en LM Studio con motor MLX: el autor indica compatibilidad con LM Studio en Mac, lo que facilita pruebas de usuario final sin escribir codigo.
- Uso educativo y de demostracion: tareas de pregunta-respuesta sobre imagenes en entornos docentes con hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni tablas comparativas). El autor solo reporta dos pruebas cualitativas y metricas de velocidad:

| Metrica | Valor | Contexto |
|---|---|---|
| Velocidad en texto | 31.8 tokens/s | MacBook Pro M5, 128 GB, `mlx-vlm`, greedy |
| Velocidad con imagen | 24.5 tokens/s | MacBook Pro M5, 128 GB, `mlx-vlm`, greedy |
| Pico de memoria | 10.6 GB | Inferencia multimodal |
| Prueba aritmetica | 17 x 23 = 391 (correcto) | Greedy decoding |
| Prueba de vision | Descripcion correcta de formas, colores y texto "MLX 42" | Greedy decoding |

## Requisitos de hardware

- Memoria unificada recomendada: 24 GB o mas en Apple Silicon (M1 o posterior), segun el autor.
- Pico de memoria medido: 10.6 GB durante inferencia multimodal en un M5 de 128 GB.
- Tamano en disco: 9.8 GB en 2 shards safetensors.
- Cabe en Macs consumer con 24 GB de memoria unificada; no esta pensado para GPUs Nvidia o AMD (para esas plataformas el autor remite a `divinetribe/RepressedMouse-GGUF`).
- Opciones de despliegue: `mlx-vlm` en Python o LM Studio con motor MLX en macOS.
- Throughput medido: 31.8 tokens/s en texto y 24.5 tokens/s con imagen en M5 de 128 GB; no hay datos de latencia ni de otros chips (M1, M2, M3, M4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RepressedMouse-MLX-6bit | 12.0B | no disponible | MLX safetensors, Apple Silicon | Apache 2.0 | Hugging Face (77 descargas, 15 likes) |
| Eas00000n/RepressedMouse (base) | 12.0B | no disponible | no disponible en la informacion | Apache 2.0 | Hugging Face |
| divinetribe/RepressedMouse-GGUF | no disponible | no disponible | GGUF, Windows/Linux/Nvidia/AMD | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento de ninguno de los tres modelos que permitan una comparativa cuantitativa; la comparativa se limita a formato, plataforma y licencia.

## Limitaciones y advertencias

- No hay informacion sobre sesgos del modelo base ni sobre evaluaciones de seguridad.
- Riesgo de alucinacion no cuantificado: solo se han publicado dos pruebas cualitativas del autor.
- No se documenta la longitud de contexto soportada, lo que impide planificar tareas de contexto largo.
- Idiomas soportados no disponibles; no se garantiza un rendimiento adecuado en castellano.
- La cuantizacion a 6 bits puede introducir degradacion respecto al modelo base en tareas complejas; el autor afirma calidad cercana a 8 bits, pero no aporta mediciones.
- El modelo esta restringido a Apple Silicon con `mlx-vlm` o LM Studio; no funciona directamente en GPUs Nvidia o AMD sin recurrir a la version GGUF.
- Requiere al menos 24 GB de memoria unificada, lo que excluye Macs de 8 GB o 16 GB.
- Aunque la licencia declarada es Apache 2.0, la model card no incluye el texto de licencia ni condiciones adicionales; conviene verificar la licencia del modelo base antes de uso comercial.
- Repositorio con pocas descargas (77) y creado recientemente (26 de diciembre de 2026); la madurez y el soporte son limitados.
- El recuento de parametros de 12.0B proviene de la model card del autor y no esta verificado por el hub.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/divinetribe/RepressedMouse-MLX-6bit
- Modelo base: https://huggingface.co/Eas00000n/RepressedMouse
- Version GGUF: https://huggingface.co/divinetribe/RepressedMouse-GGUF
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Repositorio GitHub del autor: https://github.com/nicedreamzapp/claude-code-local
- Perfil GitHub del autor: https://github.com/nicedreamzapp
