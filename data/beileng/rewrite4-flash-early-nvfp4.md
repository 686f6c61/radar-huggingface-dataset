# beileng/rewrite4-flash-early-nvfp4

## Resumen

`rewrite4-flash-early-nvfp4` es un checkpoint intermedio de la fase de SFT (paso 2742, versión `v18-sft`) de `rewrite4-flash`, un modelo MoE especializado en reescritura de texto en chino para novela web y rol conversacional. Lo publica el usuario `beileng` y deriva de `Qwen/Qwen4-35B-A3B`, un modelo base con arquitectura híbrida Gated DeltaNet + atención dispersa QSA y 256 expertos enrutados con 8 activos y 3B parámetros activos por token.

El modelo no es un generador creativo ni un modelo de continuación: su tarea es la "eliminación de estilo IA" sobre texto ya generado por otros LLM, manteniendo hechos, personajes y formato. Recibe la prosa degradada con anotaciones de probabilidad de cliché `【0.xxx】` (o `【NA】` si no hay clasificador), razona en etiquetas think sobre personajes, género pronominal, punto de vista y ambientación, y devuelve el texto reescrito con párrafos separados por `\n\n`.

Este repositorio concreto contiene una cuantización NVFP4 de precisión mixta (ModelOpt) de 46,9 GB, pensada para despliegue de alto rendimiento en vLLM y SGLang. El autor advierte explícitamente de que es una vista previa previa al RL (GRM + BRPO) y no la versión final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: Gated DeltaNet + QSA (atención dispersa) + 256 expertos enrutados (8 activos) + PLE/Engram + HyperConnections + MTP |
| Parametros totales | 35B (según el modelo base `Qwen/Qwen4-35B-A3B`); no disponible el desglose exacto en la información proporcionada |
| Parametros activos | 3B por token |
| Longitud de contexto | No disponible en la información proporcionada (el autor usa 14336 en sus pruebas) |
| Tipos de cuantizacion | NVFP4 W4A4 (`group_size=16`) en los 40×256 expertos enrutados; PLE en FP8 nativo; Gated DeltaNet, QSA, HyperConnections, expertos compartidos y cabeza MTP en BF16. Existe también una variante GGUF Q4_K_M publicada aparte |
| Idiomas soportados | Chino (`zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 46,9 GB; ~43,7 GiB de pesos) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `Qwen/Qwen4-35B-A3B`: un MoE de grano fino con 256 expertos enrutados de los que se activan 8 por token, combinado con capas Gated DeltaNet y atención dispersa QSA, una tabla de búsqueda PLE (Engram) de 20,5B parámetros y conexiones HyperConnections. Incorpora además una cabeza MTP (multi-token prediction) nativa para decodificación especulativa con `k=2`. En esta cuantización NVFP4, los expertos enrutados se almacenan en W4A4 con `group_size=16`, calibrados con 96 muestras de cuatro dominios del dataset `v18`; la tabla PLE permanece en FP8 y el resto de componentes en BF16 sin pérdida.

El entrenamiento corresponde a una fase puramente SFT sobre el dataset `v18`, que según el autor combina material clásico con 2064 muestras modernas de novela ligera japonesa cuidadosamente revisadas, con normalización de saltos de línea a `\n\n` y una nueva instrucción (`v16+`) para anclar personas gramaticales y hablantes en diálogos. El autor menciona técnicas de ajuste como el scheduler WSD con pico estable y decaimiento, y un learning rate diferencial de 2× para los expertos enrutados, orientadas a corregir el subajuste de la dispersión MoE. No se han publicado datos de RLHF/DPO en este checkpoint; el RL (GRM pairwise + BRPO en línea) está anunciado como trabajo futuro.

## Capacidades

- Reescritura de prosa en chino con preservación de hechos, personajes y ambientación.
- Diagnóstico interno en etiquetas think de personajes, género pronominal, punto de vista y problemas de ritmo antes de reescribir.
- Eliminación de clichés y "voz de IA" mediante puntuaciones de probabilidad externas (`【0.xxx】`) o marcas `【NA】`.
- Anclaje de persona gramatical y de hablante en diálogos multi-personaje, reduciendo confusiones de género y de interlocutor.
- Mantenimiento de formato: párrafos con `\n\n`, preservación de etiquetas especiales como `<MagicStatus>` y respeto de idioma.
- Decodificación especulativa nativa vía cabeza MTP (`k=2`).
- No es un modelo de creación ni de continuación: no genera tramas nuevas ni texto desde cero.
- No se documentan capacidades de tool calling, agentes, visión, audio ni matemáticas avanzadas.

## Casos de uso

- Limpieza de novelas web generadas por LLM: el modelo recibe capítulos con marcas de cliché y devuelve prosa con sintaxis natural, párrafos normalizados y sin muletillas, manteniendo la trama intacta. Es su caso de uso central y el que el autor valida en su benchmark de 13 textos.
- Reescritura de guiones de rol conversacional (RP): con instrucciones de anclaje de hablante, el modelo evita confundir personajes y géneros pronominales en escenas con varios interlocutores, algo crítico en chats multi-personaje.
- Post-procesado de pipelines editoriales: integrado en un flujo que primero genera con un LLM grande y luego pasa el texto por `rewrite4-flash` para eliminar "voz de IA" antes de publicar, con la ventaja de que solo activa 3B parámetros por token y permite alto throughput.
- Normalización de formato de manuscritos: unificar saltos de línea a `\n\n`, corregir errores tipográficos y eliminar frases mezcladas sin alterar el contenido factual.
- Traducción de estilo entre subgéneros: el autor indica que el dataset `v18` incorpora muestras de novela ligera japonesa moderna junto a material clásico, lo que permite adaptar el registro de un texto hacia un tono más ligero o más clásico.
- Servicio de reescritura en producción con vLLM/SGLang: gracias a la cuantización NVFP4 y a la cabeza MTP, el autor reporta más de 1200 tok/s en generación de cadenas de pensamiento largas con concurrencia en una sola GPU.
- Evaluación y selección de variantes: con la receta de muestreo a temperatura 0.98–1.05 y `min_p` 0.075–0.08, se pueden generar varias reescrituras y elegir la de menor solapamiento de 4-gramas con el original.

## Benchmarks y rendimiento

El autor publica una comparativa de cuatro generaciones sobre 13 textos de referencia, con contexto 14336 y `top_p=1.0`, `top_k=-1`, `repetition_penalty=1.0`. La tabla está truncada en la información disponible; solo se muestran las filas de la entrada original y parte de la fila `rewri`.

| Modelo / entrada | JEV medio ↓ | Frases residuales ≥0.20 ↓ | Frases residuales ≥0.35 ↓ | Solapamiento 4-gramas | Ratio de longitud | Cierre normal | `\n\n` puro | `<MagicStatus>` preservado |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Entrada AIGC original | 0.1692 | 173 | 92 | 1.000 | 1.000 | — | — | — |
| `rewrite4-flash` (fila truncada) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor indica que la cuantización NVFP4 no se ha reevaluado con la batería offline completa, aunque afirma que el modelo base en FP8 se comportó de forma estable en una prueba ciega de 13 textos × 3 semillas.

## Requisitos de hardware

- VRAM estimada: los pesos NVFP4 ocupan ~43,7 GiB, por lo que se necesita al menos una GPU de 48 GB (A6000, L40S, A100 80GB, H100) para cargar el modelo completo en una sola tarjeta. La variante GGUF Q4_K_M (~31 GiB) permite despliegue con offload parcial (`-ot`) en GPUs de 24 GB.
- GPUs recomendadas: A100 80GB, H100, L40S o A6000 para NVFP4 en vLLM/SGLang; RTX 4090/3090 (24 GB) solo con la variante GGUF Q4_K_M y descarga de capas a CPU/RAM.
- Despliegue: vLLM y SGLang para NVFP4; `llama.cpp` para GGUF. No se menciona soporte de Ollama ni TGI en la información disponible.
- Throughput: el autor reporta más de 1200 tok/s con concurrencia en una sola GPU para cadenas de pensamiento largas, gracias a los 3B activos y a la decodificación especulativa MTP `k=2`. No se proporcionan cifras de latencia por petición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `rewrite4-flash-early-nvfp4` (este) | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face | Checkpoint SFT previo a RL, cuantización NVFP4 |
| `rewrite4-medium` (autor) | 27B densos | no disponible | Apache 2.0 | Hugging Face | Generación anterior (`v15`), 2,5–4× más lento según el autor |
| `Qwen/Qwen4-35B-A3B` | 35B / 3B activos | no disponible | Apache 2.0 | Hugging Face | Modelo base generalista del que deriva |
| `rewrite4-flash-early-q4km` (autor) | 35B / 3B activos | no disponible | Apache 2.0 | Hugging Face | Misma versión en GGUF Q4_K_M, ~31 GiB |

No se dispone de datos de rendimiento comparativo con modelos de terceros en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio de SFT, no la versión final; el autor advierte de que el RL (GRM pairwise + BRPO) está pendiente.
- Solo soporta chino; no hay declaración de capacidades multilingües.
- No es un modelo de creación ni de continuación: usarlo para generar tramas nuevas o continuar historias no es su propósito.
- El autor indica que el modelo es solo para investigación y pide no usarlo para generación ilegal; la licencia Apache 2.0 no restringe el uso comercial, pero la model card incluye esa advertencia.
- Riesgo de alucinación en hechos y personajes si la instrucción no está bien construida; el autor recomienda usar `min_p` y evitar `top_p`/`top_k`, que según sus pruebas inducen errores gramaticales y sustituciones forzadas.
- La cuantización NVFP4 no se ha reevaluado con la batería offline completa; el rendimiento en esta precisión puede diferir del modelo en FP8/BF16.
- La tabla de benchmarks publicada está incompleta en la información disponible.
- No se documentan salvaguardas específicas frente a contenido sensible (el autor menciona "NSFW" como capacidad, lo que puede ser problemático en despliegues de producción).
- El tamaño de 46,9 GB y la dependencia de NVFP4 limitan el despliegue a GPUs de gama alta; en GPUs de 24 GB solo es viable la variante GGUF con offload.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beileng/rewrite4-flash-early-nvfp4
- Variante GGUF Q4_K_M: https://huggingface.co/beileng/rewrite4-flash-early-q4km
- Colección de checkpoints tempranos: https://huggingface.co/collections/beileng/rewrite4-flash-6b1d6649badee1f4161b53bb
- Colección principal `rewrite4`: https://huggingface.co/collections/beileng/rewrite4-6b12da71701a893f6d11a983
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
