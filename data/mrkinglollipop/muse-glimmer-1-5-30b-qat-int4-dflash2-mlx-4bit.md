# MrKingLollipop/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit

## Resumen

Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit es un modelo borrador (draft model) de decodificacion especulativa DFlash-2, empaquetado en formato MLX de 4 bits por el usuario MrKingLollipop a partir de los pesos QAT de `meta-models/Muse-Glimmer-1.5-30B-INT4-assistant`. No es un modelo autonomo: en tiempo de ejecucion, `DFlash2DraftModel.bind()` comparte `embed_tokens` y `lm_head` con el modelo objetivo `MrKingLollipop/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit`, por lo que debe desplegarse siempre emparejado con el.

Su relevancia radica en que permite acelerar la decodificacion del modelo objetivo en Apple Silicon mediante verificacion especulativa adaptativa, con tasas de aceptacion superiores al 90 % en tareas de codigo, JSON estructurado y razonamiento matematico, y ganancias de velocidad de hasta 5,5x con paridad greedy exacta del 100 % en los benchmarks publicados por el autor. El borrador tiene unos 2,8B de parametros en 5 capas y ocupa 1,87 GB en disco, lo que lo hace muy ligero frente al modelo objetivo de 30B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `DFlash2DraftModel` (transformer de 5 capas con convoluciones dinamicas causales y selector de candidatos) |
| Parametros totales | ~2,8B (segun la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | `sliding_window=2048` en las 5 capas (`use_cache: false`) |
| Tipos de cuantizacion | MLX 4-bit affine, `group_size=64`, escalas y sesgos en `bfloat16` (36 proyecciones QAT); 45 tensores sin cuantizar en `bfloat16` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 153 tensores, 1,87 GB (1,74 GiB) |

Otros parametros tecnicos relevantes: `hidden_size` 6656, `intermediate_size` 19968 (SwiGLU, `rms_norm_eps=1e-5`), atencion con 32 cabezas Q y 8 cabezas KV (`head_dim=128`), `block_size=16`, `mask_token_id=201818`, `target_layer_ids=[1, 13, 25, 37, 49]`, `conv_kernel_size=2`, `conv_group_size=16`, `selector_rank=256` y `selector_top_k=16`.

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa DFlash-2 con 5 capas transformer, atencion con ventana deslizante de 2048 tokens y sin cache (`use_cache: false`). Cada capa incorpora convoluciones dinamicas causales (`attention_conv` y `mlp_conv`, con `conv_kernel_size=2` y `conv_group_size=16`) que modelan dependencias locales entre posiciones del bloque especulativo. Incluye ademas un selector de candidatos con `selector_rank=256` y `selector_top_k=16`, compuesto por `hidden_projection`, `predecessor_codebook` y `successor_codebook` (codebooks de 202048 entradas de dimension 256), que propone los tokens candidatos a verificar por el modelo objetivo.

Los pesos provienen de la cuantizacion QAT de Meta (`fractional_q4` con `gs=256`), repackeados de forma bit-exacta a `group_size=64`: los codigos `uint4` se reinterpretan como `uint32` empaquetados y las escalas y sesgos se replican 4x en sub-bloques `gs=64` en `bfloat16`, con un error relativo RMS verificado inferior al 1 %. Los 45 tensores del selector de candidatos, las convoluciones y las normas se conservan sin cuantizar en `bfloat16`. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni el proceso de alineacion del modelo base.

## Capacidades

- Decodificacion especulativa DFlash-2: genera bloques de hasta 16 tokens candidatos que el modelo objetivo verifica en paralelo.
- Aceleracion de generacion de codigo en Python con paridad greedy exacta del 100 % frente a la decodificacion sin borrador.
- Aceleracion de extraccion de JSON estructurado con tasa de aceptacion del 97,6 %.
- Aceleracion de razonamiento matematico multi-paso con tasa de aceptacion del 91,2 %.
- Verificacion adaptativa (`dflash_verify_mode: "adaptive"`) para ajustar el esfuerzo especulativo en tiempo de ejecucion.
- Integracion con `mlx-vlm` (deteccion automatica de `--draft-kind dflash` desde `config.json`) y con oMLX 0.8.7 o superior.
- No es un modelo autonomo: no genera texto por si solo, requiere vincularse al modelo objetivo para compartir `embed_tokens` y `lm_head`.
- Capacidades multilingues: no disponible.

## Casos de uso

- Aceleracion de asistentes de codigo en local sobre Apple Silicon: emparejado con `Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit` en oMLX, eleva la decodificacion de 26,6 a 146,4 tok/s en tareas de codigo Python con temperatura 0, manteniendo la salida identica bit a bit.
- Extraccion de datos estructurados en pipelines: con una tasa de aceptacion del 97,6 % en JSON, reduce de 28,4 a 143,0 tok/s la generacion de salidas estructuradas para integracion con APIs y bases de datos.
- Razonamiento matematico interactivo: acelera de 28,1 a 107,4 tok/s la resolucion de problemas multi-paso en local, util para tutoria o validacion de calculos sin depender de la nube.
- Generacion de codigo en streaming con temperatura 1,0: alcanza 55,8 tok/s en respuestas de 600 tokens con aceptacion del 84,6 %, adecuado para autocompletado en editores y chats de programacion.
- Despliegue en estaciones de trabajo con memoria unificada: al ocupar solo 1,87 GB, el borrador cabe holgadamente junto al modelo objetivo de 30B en equipos Apple con 64-128 GB de memoria unificada.
- Evaluacion e investigacion de decodificacion especulativa: sirve como referencia reproducible para medir tasas de aceptacion y speedups en distintas cargas de trabajo con `mlx-vlm` u oMLX.
- Servicio de inferencia local con requisitos de privacidad: al ejecutarse integramente en el dispositivo, permite acelerar tareas de codigo y analisis de datos sin enviar prompts a servicios externos.

## Benchmarks y rendimiento

Resultados publicados por el autor en Apple M5 Max (GPU de 40 nucleos, 128 GB de memoria unificada) con oMLX 0.8.7, `dflash_verify_mode: "adaptive"` y `dflash_draft_quant_enabled: false`, emparejado con `Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit`:

| Carga de trabajo | Decodificacion base (DFlash OFF) | Decodificacion DFlash-2 (DFlash ON) | Tokens por ciclo | Tasa de aceptacion | Speedup | Paridad greedy |
|---|---:|---:|---:|---:|---:|:---:|
| Codigo Python (`is_valid_bst`, temp=0) | 26,6 tok/s | 146,4 tok/s | 9,55 | 93,4 % (169/181) | 5,51x | 100 % exacta |
| Extraccion JSON estructurada (temp=0) | 28,4 tok/s | 143,0 tok/s | 9,86 | 97,6 % (122/125) | 5,03x | 100 % exacta |
| Razonamiento matematico multi-paso (temp=0) | 28,1 tok/s | 107,4 tok/s | 6,68 | 91,2 % (208/228) | 3,83x | 100 % exacta |
| Codigo en streaming (600 tokens, temp=1,0) | no disponible | 55,8 tok/s | 4,96 | 84,6 % (47/...) | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria para el borrador: 1,87 GB (1,74 GiB) en disco para los pesos safetensors; en ejecucion comparte `embed_tokens` y `lm_head` con el modelo objetivo, por lo que el consumo adicional es minimo frente a los 30B del objetivo.
- Hardware objetivo: Apple Silicon con memoria unificada; los benchmarks se midieron en un Apple M5 Max con GPU de 40 nucleos y 128 GB de memoria unificada.
- No esta pensado para GPU NVIDIA (A100, H100, RTX 4090): el formato es MLX y depende de `mlx >= 0.32.5` y `mlx-vlm >= 0.8.1`.
- Opciones de despliegue: oMLX 0.8.7 o superior (con `dflash_enabled: true`, `dflash_draft_quant_enabled: false` y `is_hidden: true` en el borrador) y `mlx-vlm` mediante `python -m mlx_vlm.generate --draft-model ...`.
- Latencia y throughput: 146,4 tok/s en codigo Python, 143,0 tok/s en JSON y 107,4 tok/s en matematicas con temperatura 0 en M5 Max; 55,8 tok/s en streaming con temperatura 1,0.
- Aviso de configuracion: en oMLX 0.8.7 `dflash_draft_quant_enabled` es `true` por defecto; debe fijarse a `false` para evitar una doble cuantizacion del borrador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit | ~2,8B (borrador) | 2048 (ventana deslizante) | Borrador especulativo DFlash-2 para MLX | apache-2.0 | Hugging Face (MLX) |
| Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit | 30B (objetivo) | no disponible | Modelo objetivo emparejado | no disponible | Hugging Face (MLX) |
| meta-models/Muse-Glimmer-1.5-30B-INT4-assistant | 30B (origen QAT) | no disponible | Modelo base del que derivan los pesos | no disponible | Hugging Face |
| Borradores especulativos EAGLE/Medusa para MLX | no disponible | no disponible | Decodificacion especulativa generica | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria; la comparativa se limita a los modelos de la familia Muse-Glimmer referenciados en la model card.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo objetivo `Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit` no puede generar texto; `DFlash2DraftModel.bind()` comparte `embed_tokens` y `lm_head` con el objetivo.
- Exclusivo de Apple Silicon y del stack MLX; no es portable a CUDA sin reconversion.
- Configuracion critica en oMLX: dejar `dflash_draft_quant_enabled` en `true` (valor por defecto) provoca doble cuantizacion y degrada el borrador.
- La ventana deslizante de 2048 tokens y `use_cache: false` limitan el alcance de la especulacion a bloques locales; no sustituye el contexto del modelo objetivo.
- Los speedups publicados provienen de un unico hardware (Apple M5 Max) y de cargas concretas; el rendimiento en otros chips Apple o con otras tareas puede variar.
- El repack de `gs=256` a `gs=64` introduce un redondeo medio de escalas de ~0,5 % (1 ULP de BF16), aunque el error RMS relativo verificado es inferior al 1 %.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; dependen del modelo objetivo y del proceso de verificacion.
- La licencia apache-2.0 se aplica a este repositorio; deben verificarse las condiciones de los modelos base de Meta antes de un uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; el autor es un particular y no hay garantia de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/MrKingLollipop/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit
- Modelo objetivo emparejado: https://huggingface.co/MrKingLollipop/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit
- Modelo base QAT: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
- Paper referenciado (arXiv 2504.13181): https://arxiv.org/abs/2504.13181
- Paper referenciado (arXiv 2609.19969): https://arxiv.org/abs/2609.19969
