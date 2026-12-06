# Alissonerdx/TE-PK-Minimax-H3

## Resumen

TE-PK-Minimax-H3 es una coleccion de adaptadores de text encoder (denominados "Plato's Key") publicada por el usuario Alissonerdx en Hugging Face, pensada para conectar modelos de lenguaje y vision-lenguaje modernos (Qwen 3.5, Qwen 3.8, Gemma 4, Inkling-2-Mini o cualquier modelo de `transformers`) como codificador de condicionamiento del modelo generativo MiniMax-H3 dentro de ComfyUI. No es un modelo de lenguaje en si, sino un conjunto de matrices de proyeccion y LoRAs empaquetadas en ficheros `.safetensors` que traducen el espacio latente de un LLM/VLM donante al espacio que espera el DiT de MiniMax-H3, sin modificar este ultimo.

El proyecto parte de una "Plato's Key" de entrenamiento cero basada en regresion Ridge en forma cerrada y evoluciona hacia una version que combina esa clave con segmentacion forzada de tokens Qwen y una proyeccion entrenada ligera mas una LoRA de text encoder de rango 32, todo en un unico fichero. La version recomendada (`*_pk_lora_vision_*`) anade ademas una matriz `W_vision` calibrada y una LoRA de vision tower de rango 16 para procesar imagenes de referencia y keyframes en flujos Ref2VA, RefPacks, FL2VA y FLF2V.

Su relevancia actual radica en que permite sustituir el text encoder nativo de MiniMax-H3 por LLMs/VLMs mas capaces (con mejor comprension multilingue y de audio hablado) manteniendo intacto el grafo de ComfyUI y el DiT, y en que incluye una herramienta de calibracion local (`PlatosKeyCalibrateCLIP`) que permite generar claves propias en GPUs de 8 GB de VRAM usando objetivos precalculados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores de proyeccion (Ridge en forma cerrada y proyeccion entrenada + LoRA) sobre text encoders LLM/VLM donantes; no es un transformer generativo propio |
| Parametros totales | no disponible (depende del modelo donante; los ficheros son adaptadores) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Compatible con `bf16`, `fp8`, `int8` y `nvfp4` en los pesos del text encoder |
| Idiomas soportados | Calibracion multilingue en 25 idiomas (dataset de calibracion); LoRA de vision calibrada en EN, ZH, PT, ES y RU |
| Licencia | Apache 2.0 |
| Formato de pesos | `.safetensors` (un unico fichero por variante) |

## Arquitectura y entrenamiento

El componente central es la "Plato's Key", una proyeccion lineal cerrada calculada mediante regresion Ridge que alinea los embeddings del text encoder donante con los objetivos del text encoder nativo de MiniMax-H3. La variante pura (`*_pk_ridge_*`) no requiere entrenamiento y reporta valores de R² entre 0.985 y 0.992. Sobre esa base, la variante `pk_lora` incorpora segmentacion forzada de tokens Qwen (de 5 capas `char_overlap` a 10 capas `forced_qwen_seg` en el trabajo en curso hacia v4), un proyector entrenado ligero y una LoRA de text encoder de rango 32, todo empaquetado en un solo `.safetensors`.

La variante de vision anade una matriz `W_vision` calibrada y una LoRA `vis_lora` de rango 16 aplicada solo a los modulos de vision del tower nativo del donante, calibrada sobre 420 prompts y 1.002 imagenes que cubren RefPacks de 1 a 9 imagenes, prompts multi-shot y cinco idiomas. El sistema enruta tokens visuales (tag 0) por `W_vision` y tokens de texto (tag 1) por `pk_lora`, emitiendo `minimax_token_tags` exactos. Incluye un mecanismo `inject_token0_sink` que restaura el vector de attention sink de token 0 de Qwen3-VL-32B (20 KB) en menos de 0.01 ms para evitar el recorte de palabras iniciales en el audio. La calibracion puede hacerse localmente con objetivos precalculados de la capa 50 de Qwen3-VL-32B (25 idiomas x 250 prompts + 250 escenas de vision + 1.024 muestras T2VA), sin necesidad de ejecutar el modelo de 32B.

## Capacidades

- Proyeccion de embeddings de LLMs/VLMs donantes (Qwen 3.5, Qwen 3.8, Gemma 4, Inkling-2-Mini y cualquier modelo de `transformers`) al espacio de condicionamiento de MiniMax-H3.
- Condicionamiento de texto para generacion de video/audio en MiniMax-H3 en modos T2VA, FL2VA y Ref2VA.
- Procesamiento de imagenes de referencia y keyframes mediante vision tower nativo del donante (variantes `pk_lora_vision`), con soporte de RefPacks de 1 a 9 imagenes.
- Soporte de prompts multi-shot y de dialogo hablado con correccion de inicio de audio (`inject_token0_sink`).
- Calibracion local de claves propias para cualquier LLM/VLM en GPUs de 8 GB de VRAM mediante `PlatosKeyCalibrateCLIP`.
- Compatibilidad con cuantizaciones `bf16`, `fp8`, `int8` y `nvfp4` sin cambios en el DiT.
- Integracion directa en ComfyUI como nodos personalizados (`PlatosKeyPatchCLIP`, `PlatosKeyHFTextEncoderLoader`).

## Casos de uso

- Generacion de video texto-a-video-con-audio (T2VA) en ComfyUI: el adaptador permite usar un LLM donante con mejor comprension de prompts largos y multilingues como condicionamiento, manteniendo el DiT de MiniMax-H3 sin tocar.
- Produccion multi-shot con dialogos: la segmentacion forzada de tokens Qwen y el arreglo de token 0 reducen el recorte de palabras iniciales y la distorsion entre subtokens, util para escenas con varios planos y habla.
- Referencia visual en Ref2VA y RefPacks: la variante `pk_lora_vision` enruta imagenes de referencia por el vision tower del donante, permitiendo condicionar la generacion por personajes u objetos de 1 a 9 imagenes.
- Keyframes en FL2VA y FLF2V: los keyframes se proyectan con `W_vision` y `vis_lora`, lo que facilita la interpolacion y el control temporal en flujos de imagen-a-video.
- Sustitucion de text encoder en pipelines existentes: al ser un unico `.safetensors` y no requerir cambios en el grafo, permite migrar de un encoder nativo a Qwen 3.5/3.8 o Gemma 4 sin reescribir workflows.
- Calibracion de encoders propios en hardware limitado: `PlatosKeyCalibrateCLIP` con objetivos precalculados permite generar una clave para un LLM/VLM nuevo en una GPU de 8 GB, util para equipos que quieren experimentar sin acceso a GPUs de 32B.
- Despliegue multilingue: la calibracion en 25 idiomas y la LoRA de vision en cinco idiomas permiten generar contenido en castellano, portugues, ruso, chino e ingles con un mismo adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas internas de fidelidad de la proyeccion: coseno de hasta 98.0 % para texto, coseno de vision de hasta 89.5 % en Qwen 3.5/3.8 y 86.8 % en Gemma 4/Inkling-2-Mini, y R² de 0.985 a 0.992 para la variante Ridge pura.

## Requisitos de hardware

- VRAM para inferencia: depende del text encoder donante; los adaptadores son ligeros y no anaden carga significativa. Un LLM/VLM de 32B en `bf16` requiere aproximadamente 64 GB, reducibles con `fp8`, `int8` o `nvfp4`.
- Calibracion local: `PlatosKeyCalibrateCLIP` puede ejecutarse en una GPU de 8 GB de VRAM usando objetivos precalculados de Qwen3-VL-32B, sin descargar ni ejecutar el modelo de 32B.
- GPUs recomendadas: A100 o H100 para donantes de 32B en `bf16`; RTX 4090 (24 GB) para donantes de menor tamano o cuantizados; GPUs de 8 GB para calibracion y para donantes pequenos.
- Cabe en GPU de consumo: si, con donantes cuantizados y para tareas de calibracion; el DiT de MiniMax-H3 y el donante de 32B completo no caben en una unica GPU de consumo.
- Opciones de despliegue: ComfyUI con los nodos personalizados `ComfyUI-H3-Text-Encoders`; el repo ocupa 263.2 GB, por lo que conviene descargar solo las variantes necesarias.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TE-PK-Minimax-H3 | Adaptadores de text encoder para MiniMax-H3 | no aplica (adaptadores) | no disponible | Apache 2.0 | Hugging Face |
| Text encoder nativo de MiniMax-H3 | Text encoder original del pipeline | no disponible | no disponible | no disponible | Incluido en MiniMax-H3 |
| Qwen 3.5 / Qwen 3.8 (donantes) | LLM/VLM | no disponible en la informacion | no disponible | no disponible | Hugging Face |
| Gemma 4 (donante) | LLM/VLM | no disponible en la informacion | no disponible | no disponible | Hugging Face |

La comparativa directa con otros adaptadores de text encoder para MiniMax-H3 no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo autonomo: requiere un LLM/VLM donante y el pipeline de MiniMax-H3 en ComfyUI para funcionar.
- La version para Qwen4-35B-A3B esta en desarrollo; la model card advierte de posibles palabras mal pronunciadas en audio con las primeras claves Qwen4 y recomienda usar Qwen 3.5, Gemma 4 o las claves `pk_lora_vision` mientras tanto.
- Requiere la version `v0.4.2+` del nodo personalizado para `vis_lora` y el loader de vision; versiones anteriores no cargan correctamente estas variantes.
- La calibracion de vision solo cubre cinco idiomas (EN, ZH, PT, ES, RU); el rendimiento en otros idiomas no esta documentado.
- El repo es muy grande (263.2 GB); la descarga completa puede ser inviable y conviene seleccionar variantes concretas.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible; al depender del donante, hereda los sesgos y limitaciones de este.
- La licencia Apache 2.0 cubre los adaptadores, pero el uso comercial del donante y de MiniMax-H3 depende de sus respectivas licencias, no detalladas aqui.

## Enlaces

- Hugging Face: https://huggingface.co/Alissonerdx/TE-PK-Minimax-H3
- Repositorio del nodo personalizado: https://github.com/alisson-anjos/ComfyUI-H3-Text-Encoders
- Documentacion PK_LORA: https://github.com/alisson-anjos/ComfyUI-H3-Text-Encoders/blob/main/docs/PK_LORA.md
- Documentacion CHAR_OVERLAP_V6: https://github.com/alisson-anjos/ComfyUI-H3-Text-Encoders/blob/main/CHAR_OVERLAP_V6.md
- Workflows: https://github.com/alisson-anjos/ComfyUI-H3-Text-Encoders/tree/main/workflows
- Dataset de calibracion: https://huggingface.co/datasets/Alissonerdx/PlatosKey-H3-Calibration-Dataset
