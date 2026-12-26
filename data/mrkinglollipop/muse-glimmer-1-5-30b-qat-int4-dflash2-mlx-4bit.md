# MrKingLollipop/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit

## Resumen

Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit es un modelo borrador (draft model) de decodificacion especulativa DFlash-2, publicado por el usuario MrKingLollipop en Hugging Face y empaquetado en formato MLX 4-bit para Apple Silicon. No es un modelo autonomo: se trata del asistente de decodificacion especulativa del modelo objetivo Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit, y en tiempo de ejecucion comparte los pesos `embed_tokens` y `lm_head` del modelo objetivo mediante `DFlash2DraftModel.bind()`.

El modelo deriva de los pesos QAT de Meta `meta-models/Muse-Glimmer-1.5-30B-INT4-assistant` y se ha recomprimido a una rejilla 4-bit con `group_size=64` y escalas en `bfloat16`, buscando una conversion practicamente sin perdida (error RMS relativo inferior al 1%). Su relevancia actual radica en que permite acelerar la generacion en chips Apple M5 con Metal 4/NAX: el autor reporta entre 5,5x y algo mas de 6x de velocidad de decodificacion frente a la ejecucion sin DFlash en cargas de codigo, con una tasa de aceptacion del 93,4 %. Cuenta con unos 2,8B parametros y 5 capas, con un peso en disco de 1,87 GB (153 tensores).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `DFlash2DraftModel` (transformer de 5 capas con convoluciones dinamicas causales y selector de candidatos) |
| Parametros totales | ~2,8B (segun la model card del autor) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana deslizante de 2048 en las 5 capas (`sliding_window=2048`), con `use_cache: false` |
| Tipos de cuantizacion | MLX 4-bit afina, `group_size=64`, escalas y sesgos en `bfloat16`; 45 tensores permanecen sin cuantizar en `bfloat16` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (1,87 GB / 1,74 GiB, 153 tensores), libreria `mlx` |

Parametros adicionales de arquitectura:

| Parametro | Valor |
|---|---|
| Hidden / intermediate size | 6656 / 19968 (SwiGLU, `rms_norm_eps=1e-5`) |
| Atencion | 32 cabezas Q / 8 cabezas KV, `head_dim=128` |
| Configuracion especulativa DFlash-2 | `block_size=16`, `mask_token_id=201818`, `target_layer_ids=[1, 13, 25, 37, 49]` |
| Convoluciones dinamicas | `conv_kernel_size=2`, `conv_group_size=16` (`attention_conv` y `mlp_conv` por capa) |
| Selector de candidatos | `selector_rank=256`, `selector_top_k=16` (codebooks `predecessor`/`successor` y `hidden_projection`) |
| Tamano del repo | 1,9 GB |
| Descargas / likes | 150 descargas, 0 likes |

## Arquitectura y entrenamiento

El componente principal es un `DFlash2DraftModel` de 5 capas que actua como borrador para decodificacion especulativa. Cada capa incorpora atencion con 32 cabezas de consulta y 8 de clave/valor (`head_dim=128`) con ventana deslizante de 2048 y sin cache, un bloque MLP SwiGLU (6656/19968) y dos convoluciones dinamicas causales por capa (`attention_conv` y `mlp_conv`, con kernel de 2 y grupo de 16). Sobre la salida, un selector de candidatos de rango 256 y top-k 16, respaldado por dos codebooks de tamano 202048 (`predecessor_codebook` y `successor_codebook`) y una proyeccion oculta, elige los tokens candidatos que se verificaran. La configuracion DFlash-2 usa un tamano de bloque de 16, el `mask_token_id` 201818 y toma estados ocultos de las capas objetivo 1, 13, 25, 37 y 49, de modo que el borrador condiciona su prediccion a la trayectoria interna del modelo grande.

No hay informacion sobre el proceso de entrenamiento de este borrador (datos, numero de tokens, composicion del dataset o uso de RLHF/DPO). La cuantizacion, en cambio, si esta detallada: se parte de los pesos QAT `fractional_q4 (gs=256)` de Meta y se reinterpretan los codigos `uint4` de manera bit-exacta como `uint32` empaquetado, replicando las escalas y sesgos 4 veces en subbloques de `gs=64`. Las escalas y sesgos se calculan en FP32 y se almacenan en `bfloat16`, con un redondeo relativo medio de en torno al 0,5 % (1 ULP de BF16) y un error RMS relativo verificado inferior al 1 %. Las 36 proyecciones cuantizadas (fachada de fusion `fc`, 5 capas x 7 proyecciones mas el `fc`) ocupan 108 tensores; los 45 tensores restantes (selector de candidatos, convoluciones dinamicas y normas) se conservan en `bfloat16` sin cuantizar.

## Capacidades

- Generacion de texto autoregresiva como componente auxiliar: no genera respuestas por si solo, sino propuestas de tokens que el modelo objetivo valida.
- Decodificacion especulativa DFlash-2 con bloques de 16 tokens y verificacion adaptativa (`dflash_verify_mode: "adaptive"`).
- Prediccion condicionada a estados ocultos del modelo objetivo (capas 1, 13, 25, 37 y 49) y fusionados por la proyeccion `fc`.
- Seleccion de candidatos mediante codebooks predecesor/sucesor y proyeccion oculta.
- Convoluciones dinamicas por capa que aportan dependencia local sobre la secuencia.
- Integracion con `mlx-vlm` (>= 0.8.1) y `mlx` (>= 0.32.5); deteccion automatica de `--draft-kind dflash` a partir de `config.json`.
- Integracion con oMLX 0.8.7+ como motor de borrador oculto (`"is_hidden": true`) del modelo objetivo.
- Capacidades multilingues, vision, audio o tool calling: no disponible (el borrador hereda el comportamiento del modelo objetivo, pero la ficha no documenta capacidades propias).

## Casos de uso

- Aceleracion de generacion de codigo en local sobre Apple Silicon: el borrador propone bloques de 16 tokens que se verifican contra el modelo objetivo; en la carga `is_valid_bst` a temperatura 0 el autor mide 146,4 tok/s frente a 26,6 tok/s sin DFlash (5,51x) con paridad exacta al modo greedy.
- Edicion de codigo en flujos interactivos: el autor reporta 162,0 tok/s en decodificacion de edicion de codigo con oMLX 0.8.9 y Metal 4/NAX, adecuado para asistentes de IDE con latencia baja.
- Despliegue de agentes multi-turno en local: con 4 agentes en paralelo el autor mide 188,4 tok/s agregados en extremo a extremo y 245,0 tok/s de decodificacion sumada, gracias a la reutilizacion de KV y al borrador ligero.
- Contextos largos con recuperacion fiable: a 16K de contexto el sistema sostiene 83,2 tok/s con un 100 % de recall en la prueba de aguja, util para resumen de documentos tecnicos o analisis de repositorios.
- Servidores de inferencia locales en estaciones de trabajo Mac: el drafter ocupa 1,87 GB y se carga junto al objetivo, por lo que encaja en maquinas con memoria unificada amplia (probado en M5 Max de 128 GB) sin cambiar el modelo principal.
- Evaluacion de tecnicas de decodificacion especulativa: el repositorio sirve como referencia reproducible de un drafter QAT 4-bit con codebooks, util para investigadores que comparan tasas de aceptacion y ganancias de throughput.
- Pruebas de cuantizacion post-carga: al mantener 45 tensores en `bfloat16` y documentar la bandera `dflash_draft_quant_enabled: false`, permite estudiar el efecto de la doble cuantizacion en la tasa de aceptacion.

## Benchmarks y rendimiento

El autor publica mediciones en un Apple M5 Max (GPU de 40 nucleos, Metal 4/NAX, 128 GB de memoria unificada) emparejado con el modelo objetivo Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit:

| Carga de trabajo | Decode base (DFlash OFF) | Decode DFlash-2 (ON) | Tokens/ciclo | Tasa de aceptacion | Mejora | Paridad greedy |
|---|---:|---:|---:|---:|---:|---|
| Codigo Python (`is_valid_bst`, `temp=0`) | 26,6 tok/s | 146,4 tok/s | 9,55 | 93,4 % (169/181) | 5,51x | 100 % exacta |

Resultados adicionales con oMLX 0.8.9 (DFlash-2 + `PackedLinear` NAX de M5):

| Metrica | Valor |
|---|---:|
| Decodificacion de codigo, flujo unico | 164,0-169,7 tok/s |
| Extremo a extremo en caliente | 154,3 tok/s |
| TTFT | 0,188 s |
| Decodificacion de edicion de codigo | 162,0 tok/s |
| Agregado 4 agentes (extremo a extremo) | 188,4 tok/s |
| Decodificacion sumada 4 agentes | 245,0 tok/s |
| Decodificacion a 16K de contexto | 83,2 tok/s (100 % de recall en aguja) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible: las cifras anteriores miden throughput y aceptacion del borrador, no calidad del modelo objetivo. La tabla de cargas del autor queda truncada en la model card en la segunda fila (JSON estructurado).

## Requisitos de hardware

- VRAM/memoria para el borrador: 1,87 GB (1,74 GiB) en disco para los 153 tensores; en ejecucion comparte `embed_tokens` y `lm_head` con el modelo objetivo, por lo que el consumo adicional es minimo.
- Hardware objetivo declarado: Apple Silicon; las etiquetas y mediciones apuntan a Apple M5 y en concreto a un M5 Max (40 nucleos de GPU, Metal 4/NAX, 128 GB de memoria unificada).
- GPU NVIDIA/AMD: no disponible; el formato MLX no es compatible con CUDA sin conversion.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente para el modelo objetivo mas el borrador; no se especifican requisitos minimos de RAM.
- Opciones de despliegue: oMLX 0.8.7+ (con `dflash_enabled: true`, `dflash_draft_model` apuntando a este repo, `dflash_draft_quant_enabled: false` y `"is_hidden": true` en el borrador) y `mlx-vlm >= 0.8.1` con `mlx >= 0.32.5` mediante `python -m mlx_vlm.generate --draft-model`.
- Latencia y throughput: TTFT de 0,188 s; entre 83,2 tok/s a 16K y 169,7 tok/s en codigo de flujo unico segun las mediciones del autor en M5 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit (este) | ~2,8B (borrador) | 2048 (ventana deslizante) | Borrador especulativo DFlash-2, QAT 4-bit, MLX | apache-2.0 | Hugging Face, 150 descargas |
| MrKingLollipop/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit | no disponible | no disponible | Modelo objetivo al que sirve este borrador | no disponible | Hugging Face (mismo autor) |
| meta-models/Muse-Glimmer-1.5-30B-INT4-assistant | no disponible | no disponible | Peso QAT de origen (`fractional_q4`, `gs=256`) | no disponible | Hugging Face |
| Otros borradores especulativos de misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion de resultados comparativos de calidad frente a otros borradores (por ejemplo, borradores tipo EAGLE o Medusa); la unica comparacion medida es contra la ejecucion sin DFlash (5,51x de mejora y 100 % de paridad greedy en la carga de codigo).

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo objetivo Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit no produce respuestas validas; depende de `DFlash2DraftModel.bind()` para compartir `embed_tokens` y `lm_head`.
- Riesgo de doble cuantizacion en oMLX 0.8.7+: `dflash_draft_quant_enabled` es `true` por defecto; es obligatorio fijarlo a `false` o se degrada el borrador.
- Ventana de contexto efectiva de 2048 tokens con `use_cache: false` en sus 5 capas: las cargas de contexto largo dependen del modelo objetivo, no del borrador.
- El aviso de la Hugging Face indica que el recuento de parametros no esta verificado; el dato de ~2,8B procede de la model card del autor.
- Uso comercial: la licencia declarada del repositorio es apache-2.0, pero no se detallan las condiciones de los pesos base de Meta; conviene revisar la licencia de `meta-models/Muse-Glimmer-1.5-30B-INT4-assistant` antes de produccion.
- Solo se ha validado en Apple M5 Max con oMLX 0.8.7/0.8.9 y `mlx-vlm >= 0.8.1`; en otras configuraciones (menos memoria unificada, versiones antiguas de `mlx`) el rendimiento no esta documentado.
- No hay informacion publicada sobre sesgos, tasas de alucinacion o idiomas soportados; al ser un borrador interno, estos riesgos recaen sobre el modelo objetivo.
- Parte de las cifras de rendimiento procede de una tabla truncada en la model card (fila de JSON estructurado), por lo que no se puede verificar completa.
- Ante la baja difusion del repositorio (150 descargas, 0 likes, publicado el 23 de diciembre de 2026), no hay evidencia independiente de la comunidad sobre su estabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/MrKingLollipop/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit
- Modelo objetivo: https://huggingface.co/MrKingLollipop/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit
- Modelo base QAT: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Paper referenciado (tag arxiv:2504.13181): https://arxiv.org/abs/2504.13181
- Paper referenciado (tag arxiv:2609.19969): https://arxiv.org/abs/2609.19969
- Repositorio `mlx-vlm`: no disponible en la informacion proporcionada
- Demo o blog del autor: no disponible en la informacion proporcionada
