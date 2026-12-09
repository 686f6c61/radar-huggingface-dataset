# Alissonerdx/TE-PK-Minimax-H3

## Resumen

TE-PK-Minimax-H3 es una colección de adaptadores de text encoder (denominados "Plato's Key") desarrollada por Alissonerdx para su uso con el modelo MiniMax-H3 en ComfyUI. No se trata de un modelo de lenguaje generativo al uso, sino de un conjunto de ficheros `.safetensors` que permiten sustituir el text encoder nativo de MiniMax-H3 por modelos LLM/VLM de propósito general como Qwen 4 35B-A3B, Qwen 3.5, Qwen 3.8, Google Gemma 4 o Inkling-2-Mini. El objetivo es reutilizar la capacidad de comprensión multilingüe y de razonamiento de estos modelos como codificador de condicionamiento para tareas de generación de vídeo y audio (T2VA, FL2VA, Ref2VA) sin modificar el DiT subyacente.

La propuesta técnica combina una proyección lineal en forma cerrada (Ridge regression, "Plato's Key" puro sin entrenamiento) con una segmentación forzada de tokens Qwen y un LoRA de proyección de rango 32 sobre las capas 30 a 39 del text encoder. Todo ello se empaqueta en un único fichero `.safetensors` compatible con precisiones bf16, fp8, int8 y nvfp4. La versión más reciente recomendada es `Qwen4-35B-A3B W4A8 v5`, de 248 MB, que integra alineamiento `forced_qwen_seg` de 10 capas y el LoRA conjunto.

El repositorio tiene un tamaño total de 263,7 GB, lo que refleja que aloja múltiples variantes (text-only, vision, ridge, ridge_charov, ridge_4layer) para distintos modelos donantes. La licencia es Apache 2.0 y el proyecto se distribuye junto a un nodo personalizado de ComfyUI (`ComfyUI-H3-Text-Encoders`) y un dataset de calibración (`PlatosKey-H3-Calibration-Dataset`). Es relevante ahora porque permite a usuarios con GPUs de consumo (incluso 8 GB de VRAM) construir sus propias claves de condicionamiento sin necesidad de ejecutar modelos de 32B en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de proyección (Ridge regression + LoRA de rango 32) sobre text encoder transformer; no es un modelo generativo autónomo |
| Parametros totales | No disponible (el fichero principal `pk_lora` ocupa 248 MB; el repo completo 263,7 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16, fp8, int8, nvfp4 (según la model card) |
| Idiomas soportados | PT, EN, ES, ZH, RU (según validaciones de la model card); no se declara una lista oficial de idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El componente central es un adaptador que transforma las representaciones internas de un LLM/VLM donante (Qwen 4 35B-A3B, Qwen 3.5, Qwen 3.8, Gemma 4, Inkling-2-Mini) en el espacio de condicionamiento que espera MiniMax-H3. La base es "Plato's Key", una proyección lineal calculada en forma cerrada mediante Ridge regression (sin entrenamiento), que alcanza valores de R² entre 0,985 y 0,992 según la model card. Sobre esa base se añade una segmentación forzada de tokens Qwen (`forced_qwen_seg`) de 10 capas y un LoRA de proyección de rango 32 aplicado a las capas 30 a 39 del text encoder, lo que mejora la calidad de audio hablado y de diálogo multi-plano en tokenizadores de familias distintas.

La variante de visión (`*_pk_lora_vision_*.safetensors`) incorpora además una matriz de proyección `W_vision` calibrada y un LoRA de torre de visión de rango 16 (`vis_lora.*`) sobre los modelos Qwen 3.5/3.8 y Gemma 4 E4B/E2B. Esta calibración se realizó sobre 420 prompts y 1.002 imágenes que cubren RefPacks de 1 a 9 imágenes, prompts multi-plano y cinco idiomas (EN, ZH, PT, ES, RU). El sistema enruta automáticamente las imágenes de referencia por la torre de visión nativa del donante y aplica `vis_lora` solo a los módulos visuales, proyectando tokens visuales con `W_vision` y tokens de texto con `pk_lora`, sin afectar a los prompts puramente textuales. La calibración puede hacerse localmente con `PlatosKeyCalibrateCLIP` usando objetivos precalculados de Qwen3-VL-32B capa 50 (25 idiomas, 250 prompts, 250 escenas de visión H3 y 1.024 muestras SMD T2VA), sin necesidad de descargar ni ejecutar el modelo de 32B.

## Capacidades

- Sustitución del text encoder nativo de MiniMax-H3 por LLMs/VLM de propósito general en flujos T2VA (texto a vídeo y audio), FL2VA (first-last frame a vídeo y audio) y Ref2VA (referencias a vídeo y audio).
- Condicionamiento multilingüe: validado en portugués, inglés, español, chino y ruso.
- Diálogo hablado con calidad mejorada gracias al LoRA de proyección y a la segmentación forzada de tokens.
- Generación multi-plano (multi-shot) con coherencia entre planos.
- Condicionamiento visual mediante torre de visión nativa del donante para RefPacks de 1 a 9 imágenes y keyframes.
- Corrección automática del inicio de habla (`inject_token0_sink`) que restaura el vector de atención Token-0 de Qwen3-VL-32B (20 KB) en menos de 0,01 ms para evitar palabras iniciales cortadas.
- Compatibilidad con bf16, fp8, int8 y nvfp4 sin cambios en el DiT.
- Construcción de claves propias para cualquier LLM/VLM local o de HuggingFace, incluso en GPUs de 8 GB de VRAM.
- No se declara soporte de tool calling, function calling ni razonamiento agéntico multi-paso; el adaptador es un componente de condicionamiento, no un agente.

## Casos de uso

- Producción de vídeo con diálogo hablado multilingüe: el adaptador permite usar Qwen 4 35B-A3B como encoder de condicionamiento para generar clips de 15 s con diálogo en PT/EN/ES y referencias múltiples, manteniendo la calidad de audio sin reentrenar el DiT.
- Doblaje y localización de vídeo: al validarse en cinco idiomas, se puede condicionar MiniMax-H3 con el mismo prompt traducido a PT, EN, ES, ZH o RU y mantener coherencia de escena y sincronía de habla.
- Publicidad y vídeo multi-plano: la variante `pk_lora` con segmentación forzada permite generar secuencias de 25 s con múltiples planos y diálogo continuo, útil para spots cortos.
- Flujos first-last frame (FL2VA): usando keyframes como entrada (`images`), el adaptador enruta las imágenes por la torre de visión del donante y condiciona la interpolación de vídeo y audio entre ambos fotogramas.
- Referencia visual con RefPacks: para generar vídeo a partir de 1 a 9 imágenes de referencia (personaje, producto, escenario), la variante `*_pk_lora_vision_*` aplica `W_vision` y `vis_lora` para preservar la identidad visual en el resultado.
- Sustitución de text encoder en pipelines ComfyUI existentes: usuarios que ya tienen flujos MiniMax-H3 pueden cambiar el encoder por Qwen o Gemma sin modificar el grafo, solo actualizando el nodo `ComfyUI-H3-Text-Encoders` a v0.11.2+ y colocando el `.safetensors` en `ComfyUI/models/clip_projections/`.
- Calibración de claves propias en hardware limitado: investigadores con una GPU de 8 GB pueden generar su propia Plato's Key para cualquier LLM/VLM usando el dataset de calibración y los objetivos precalculados, sin ejecutar el modelo de 32B.

## Benchmarks y rendimiento

La model card reporta métricas internas de calidad de proyección, no benchmarks estándar de NLP (MMLU, HumanEval, GSM8K). Se presentan a continuación los valores citados:

| Metrica | Valor reportado |
|---|---|
| Similitud coseno texto (`pk_lora`, Qwen 3.5/3.8) | hasta 98,0 % |
| Similitud coseno visión (`vis_lora`, Qwen 3.5/3.8) | hasta 89,5 % |
| Similitud coseno visión (`vis_lora`, Gemma 4 / Inkling-2-Mini) | hasta 86,8 % |
| Comillas / quotes (`pk_lora` text-only) | 96,4 % |
| R² Ridge puro (`pk_ridge`) | 0,985 – 0,992 |
| Validación end-to-end | 15 s multi-referencia multilingüe (PT/EN/ES) y 25 s multi-plano |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explícita; el fichero `pk_lora` principal ocupa 248 MB, por lo que el adaptador en sí es ligero. El consumo real vendrá determinado por el LLM/VLM donante (Qwen 4 35B-A3B, Qwen 3.5, Gemma 4) y por el modelo MiniMax-H3.
- GPU recomendadas: no disponibles en la información proporcionada. La model card menciona que la calibración de claves propias puede hacerse en una GPU de 8 GB de VRAM.
- Cabe en GPU de consumo: sí para la calibración (`PlatosKeyCalibrateCLIP` en 8 GB); para inferencia dependerá del donante y de MiniMax-H3.
- Opciones de despliegue: ComfyUI con el nodo personalizado `ComfyUI-H3-Text-Encoders` (v0.11.2+ recomendado, v0.4.2+ mínimo para `vis_lora` y visión en el loader HF). Se mencionan `PlatosKeyPatchCLIP` y `PlatosKeyHFTextEncoderLoader` como nodos de carga.
- Latencia y throughput: no disponibles. La corrección `inject_token0_sink` se ejecuta en menos de 0,01 ms.

## Comparativa con modelos similares

No se dispone de información sobre adaptadores equivalentes de otros autores en la documentación proporcionada. Se comparan a continuación las variantes internas del propio proyecto:

| Variante | Contenido | Tamano | Uso recomendado |
|---|---|---|---|
| `*_pk_lora_vision_*.safetensors` | `pk_lora` texto + `W_vision` + `vis_lora` rango 16 | No disponible | Predeterminada para T2VA, FL2VA y Ref2VA con imágenes |
| `*_pk_lora_*.safetensors` | `pk_lora` text-only con `forced_qwen_seg` + LoRA rango 32 | 248 MB (Qwen4 v5) | Solo prompts de texto; menor tamano |
| `*_pk_ridge_*.safetensors` | Plato's Key Ridge puro sin entrenamiento | No disponible | Referencia zero-training, R² 0,985–0,992 |
| `*_pk_ridge_charov_*.safetensors` | Ridge lineal zero-training (Gemma 4) | No disponible | Alternativa legacy para Gemma 4 |
| `*_pk_ridge_4layer_*.safetensors` | Ridge legacy word-span | No disponible | Compatibilidad con flujos antiguos |

## Limitaciones y advertencias

- No es un modelo generativo autónomo: es un adaptador de condicionamiento; no debe evaluarse con benchmarks de LLM ni usarse para generación de texto directa.
- Dependencia estricta de la versión del nodo: se requiere `ComfyUI-H3-Text-Encoders` v0.4.2+ para `vis_lora` y visión en el loader HF, y v0.11.2+ para la variante Qwen4 v5; versiones anteriores pueden producir resultados incorrectos.
- La lista oficial de idiomas no está declarada; las validaciones se limitan a PT, EN, ES, ZH y RU.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al heredar el comportamiento del LLM/VLM donante, los sesgos de este se propagan al condicionamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso de los modelos donantes (Qwen, Gemma, Inkling) queda sujeto a sus propias licencias, que no se detallan en la información proporcionada.
- El repositorio de 263,7 GB puede implicar descargas largas; conviene seleccionar solo la variante necesaria.
- Las métricas reportadas (similitud coseno, R²) son internas del proyecto y no equivalen a evaluaciones independientes de calidad de vídeo o audio.
- La corrección `inject_token0_sink` está pensada para el vector Token-0 de Qwen3-VL-32B; su aplicabilidad a otros donantes no se detalla.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Alissonerdx/TE-PK-Minimax-H3
- Fichero principal Qwen4 v5 (`pk_lora`): https://huggingface.co/Alissonerdx/TE-PK-Minimax-H3/resolve/main/Qwen4/minimax_h3_32b_pk_lora_qwen4_35b_a3b_w4a8.safetensors
- Text encoder Qwen4 GPTQ: https://huggingface.co/Alissonerdx/TE-PK-Minimax-H3/resolve/main/text_encoders/qwen4_35b_a3b_w4a8_gptq.safetensors
- Dataset de calibración: https://huggingface.co/datasets/Alissonerdx/PlatosKey-H3-Calibration-Dataset
- Repositorio del nodo ComfyUI: https://github.com/alisson-anjos/ComfyUI-H3-Text-Encoders
- Workflows de ejemplo: https://github.com/alisson-anjos/ComfyUI-H3-Text-Encoders/tree/main/workflows
