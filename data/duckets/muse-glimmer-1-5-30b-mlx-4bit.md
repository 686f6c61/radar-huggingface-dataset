# Duckets/Muse-Glimmer-1.5-30B-MLX-4bit

## Resumen

Muse-Glimmer-1.5-30B-MLX-4bit es una conversion cuantizada a 4 bits en formato MLX del checkpoint multimodal Muse Glimmer 1.5 de Meta, un transformer causal denso de aproximadamente 30.000 millones de parametros que procesa texto, imagen y video. La conversion la firma el usuario Duckets y esta pensada para ejecucion local en Apple Silicon mediante la libreria mlx-vlm, con pesos en safetensors y una licencia Apache 2.0 heredada del modelo base.

El modelo resuelve el problema de desplegar un modelo multimodal de gran tamano en hardware de consumo con memoria unificada: los pesos ocupan unos 18,2 GiB repartidos en cuatro shards, con cuantizacion afin de 4 bits y grupo de 64 (5,243 bits por peso). Su rasgo diferencial es una ventana de contexto de 1.048.576 tokens y el soporte de decodificacion especulativa DFlash-2 mediante un drafter externo, que eleva el throughput de unos 32 tok/s a mas de 120 tok/s en un M5 Max.

Es relevante ahora porque permite ejecutar un modelo de 30B con vision y video, contexto de un millon de tokens y tool calling en un Mac Studio, con una plantilla de chat corregida para ser compatible con LM Studio, llama.cpp (minja) y jinja2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso multimodal (52 capas de texto + torre de vision de 50 capas) |
| Parametros totales | ~30B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.048.576 tokens (`max_position_embeddings: 1048576`) |
| Tipos de cuantizacion | 4-bit afin, group size 64 (5,243 bits por peso) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (incluye `USAGE_POLICY.md` de Meta) |
| Formato de pesos | Safetensors MLX (4 shards, 2.272 tensores, ~18,2 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso de unos 30B parametros con capacidad multimodal completa: 52 capas de texto, una torre de vision de 50 capas, un `vision_adapter` y un `vision_projection`. El pipeline declarado es `image-text-to-text` y el procesador incluye tanto `MuseGlimmerImageProcessor` como `MuseGlimmerVideoProcessor`, lo que confirma soporte de imagen y video. La configuracion admite `reasoning_effort` (por ejemplo `"low"`), lo que indica un modo de razonamiento configurable.

Esta ficha corresponde a una conversion cuantizada, no a un entrenamiento nuevo: los pesos BF16 originales de Meta se convierten con mlx-vlm 0.8.5 en un Mac Studio M5 Max de 128 GB aplicando cuantizacion afin de 4 bits con grupo de 64. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La conversion incluye la plantilla de chat corregida: la original de Meta usaba los constructos `sameas` y `unique(case_sensitive=true)`, rechazados por el parser de LM Studio (`@huggingface/jinja`), y se sustituyeron por comparaciones `==`/`!=` y un bucle de deduplicacion explicito, con salida byte-identica verificada en jinja2, minja y `@huggingface/jinja`.

## Capacidades

- Generacion de texto y razonamiento con nivel de esfuerzo configurable (`reasoning_effort`).
- Comprension de imagen: el pipeline es `image-text-to-text` y el repo incluye los pesos completos de la torre de vision.
- Comprension de video: el procesador incluye `MuseGlimmerVideoProcessor`.
- Tool calling y function calling: la plantilla de chat cubre function tools, deferred namespace tools y tool calls/results.
- Razonamiento multi-paso y contenido de razonamiento (la plantilla renderiza reasoning content).
- Contexto ultra largo de hasta 1.048.576 tokens.
- Decodificacion especulativa DFlash-2 con drafter externo compatible.
- Conversacional multi-turno con y sin system prompt.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de documentos largos: con 1.048.576 tokens de contexto, el modelo puede ingerir libros completos, expedientes o bases de codigo extensas en una sola pasada sin troceado, lo que simplifica pipelines de resumen y extraccion.
- Atencion al cliente multimodal: el modelo acepta imagenes junto con texto, por lo que puede gestionar conversaciones multi-turno en las que el usuario envia capturas de pantalla, facturas o fotos de producto y pide resolucion.
- Generacion de codigo asistida: soporta tool calling y contenido de razonamiento, lo que permite integrarlo en agentes de programacion que invocan herramientas y ejecutan pasos intermedios.
- Procesamiento de video para moderacion o etiquetado: el `MuseGlimmerVideoProcessor` permite describir y clasificar clips, util en pipelines de revision de contenido.
- Agentes autonomos multi-paso: la combinacion de contexto de un millon de tokens, tool calling y reasoning content lo hace adecuado para tareas que requieren mantener estado y ejecutar llamadas encadenadas.
- Despliegue local en Apple Silicon: con mlx-vlm o LM Studio, un equipo con memoria unificada suficiente puede servir el modelo sin GPU dedicada, util para prototipado y entornos con requisitos de privacidad.
- Inferencia acelerada en produccion local: emparejado con el drafter DFlash-2 se alcanzan 120,7 tok/s en un M5 Max, suficiente para asistentes interactivos en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento proporcionados son de throughput en un Mac Studio M5 Max (128 GB):

| Modo | Throughput |
|---|---|
| mlx-vlm greedy simple | 31,8–32,0 tok/s |
| Con drafter DFlash-2, ajustes por defecto | 75,3–79,2 tok/s |
| Con drafter DFlash-2, `draft_block_size=14` | 120,7 tok/s |

La salida greedy del prompt de codigo fue identica con y sin drafter.

## Requisitos de hardware

- VRAM/memoria estimada: ~18,2 GiB de pesos en 4 bits (2.272 tensores en 4 shards), mas overhead de KV cache; con contexto de 1M tokens el KV cache puede crecer de forma significativa.
- Hardware de referencia: Mac Studio M5 Max con 128 GB de memoria unificada, donde se realizo la conversion y las mediciones.
- Cabe en GPU de consumo: en Apple Silicon con memoria unificada de 32 GB o superior en teoria, aunque el contexto de 1M exige mucha mas; en GPU NVIDIA no esta soportado de forma nativa por ser formato MLX.
- Opciones de despliegue: mlx-vlm 0.8.5+ con mlx 0.33+, LM Studio (carga directa del formato MLX), y llama.cpp/minja solo para la plantilla de chat, no para los pesos MLX.
- Latencia y throughput: 31,8–32,0 tok/s sin drafter y hasta 120,7 tok/s con DFlash-2 en M5 Max.
- El drafter DFlash-2 (`Avifenesh/Muse-Glimmer-1.5-30B-INT4-assistant-MLX`, 1,87 GB) es un modelo externo no incluido en este repo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Duckets/Muse-Glimmer-1.5-30B-MLX-4bit | ~30B denso | 1.048.576 | MLX safetensors 4-bit | Apache 2.0 | Conversion afin 4-bit, plantilla corregida |
| meta-models/Muse-Glimmer-1.5-30B | ~30B denso | 1.048.576 | BF16 original | Apache 2.0 | Checkpoint oficial de Meta |
| meta-models/Muse-Glimmer-1.5-30B-INT4 | ~30B denso | 1.048.576 | INT4 QAD | Apache 2.0 | Cuantizacion con distillation de Meta |
| Avifenesh/Muse-Glimmer-1.5-30B-INT4-MLX | ~30B denso | 1.048.576 | MLX INT4 | Apache 2.0 | Repack MLX de los pesos INT4 de Meta |

No se dispone de comparativas con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Es una conversion afin 4-bit desde BF16, no los pesos INT4 con quantization-aware distillation de Meta; puede haber una perdida de calidad frente a `meta-models/Muse-Glimmer-1.5-30B-INT4`.
- El recuento de parametros del repositorio no esta verificado; el tamano de ~30B proviene del nombre del modelo.
- Solo es ejecutable en el ecosistema MLX (Apple Silicon); no hay pesos GGUF en este repo y el `mmproj` GGUF de Glimmer 1.5 usa un proyector distinto, por lo que no es intercambiable.
- El contexto de 1M tokens implica un KV cache muy grande; en la practica el contexto efectivo dependera de la memoria disponible.
- No se dispone de informacion sobre sesgos, idiomas soportados ni tasas de alucinacion.
- La licencia Apache 2.0 incluye un `USAGE_POLICY.md` de Meta que conviene revisar antes de uso comercial.
- El drafter DFlash-2 es un modelo externo con su propia licencia y no viene incluido.
- En LM Studio, si se copian archivos manualmente a `~/.lmstudio/models/`, hay que reiniciar la aplicacion para refrescar el indice.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Duckets/Muse-Glimmer-1.5-30B-MLX-4bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Version INT4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Repack MLX INT4: https://huggingface.co/Avifenesh/Muse-Glimmer-1.5-30B-INT4-MLX
- Drafter DFlash-2: https://huggingface.co/Avifenesh/Muse-Glimmer-1.5-30B-INT4-assistant-MLX
