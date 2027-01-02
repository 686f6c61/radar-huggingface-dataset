# nameless-traveler/Rewrite4-Gufeng-V4-LoRA

## Resumen

Rewrite4-Gufeng-V4-LoRA es un adaptador LoRA personalizado para MLX, entrenado sobre el modelo base Qwen/Qwen4-35B-A3B (familia Qwen4, arquitectura MoE) y sobre el checkpoint intermedio beileng/rewrite4-flash-in-brpo-bf16. Lo desarrolla el usuario nameless-traveler como trabajo derivado no oficial, orientado a edicion literaria y reescritura de texto en chino. El adaptador corresponde al checkpoint Small64-G Step140 RAW y se distribuye unicamente como LoRA: no es un modelo completo ni un formato PEFT.

Su relevancia radica en la implementacion de un formato propio denominado DenseLoRA+SwitchLoRA, con 140 targets (124 densos y 16 enrutados a expertos) que combinan rank denso 12 con rank 8 sobre 64 de los 256 expertos del MoE. El repositorio incluye scripts de fusion, validacion tensor a tensor y un export experimental a GGUF F16 en fase de verificacion sin pruebas en runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA adaptador sobre MoE transformer (base Qwen4-35B-A3B); DenseLoRA+SwitchLoRA |
| Parametros totales | 27.321.344 elementos entrenables en el adaptador (no es modelo completo) |
| Parametros activos | no disponible (adaptador sobre MoE con 256 expertos, 64 seleccionados por capa) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Adaptador en BF16; export GGUF experimental en F16 (F32 no publicado) |
| Idiomas soportados | zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter MLX) y GGUF F16 experimental; no PEFT |

## Arquitectura y entrenamiento

El adaptador opera sobre un modelo base MoE con 256 expertos y aplica dos componentes: una LoRA densa de rank 12 con matrices A `[in,12]` y B `[12,out]` sobre 124 targets densos en las capas 16 a 31 (60 proyecciones linear-attn, 16 self-attn, 48 shared-expert), y una SwitchLoRA dispersa de rank 8 unicamente sobre los 64 expertos seleccionados por capa (`selected_experts.json`). Los 192 expertos no seleccionados no tienen filas LoRA. El adaptador pesa 54.679.974 bytes (52,15 MiB) en BF16 con 280 tensores (A/B por target).

El entrenamiento corresponde al paso Small64-G Step140 RAW; no se detallan en la informacion disponible el volumen de tokens, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO. Se menciona un checkpoint intermedio `beileng/rewrite4-flash-in-brpo-bf16` (posiblemente variante BRPO, no verificable con los datos dados). El repositorio incluye scripts propios de fusion (`fuse_v2_lora.py`), conversion MLX a GGUF (`mlx_to_gguf_lora.py`) y validacion tensor a tensor (`validate_gguf_export.py`), junto con un informe tecnico y comprobaciones SHA256 de todos los ficheros publicados. La fusion re-decuantiza y recomprime, por lo que no es una suma in-place exacta W+DeltaW.

## Capacidades

- Generacion de texto en chino orientada a edicion literaria y reescritura.
- Reescritura estilo "rewrite4" segun la nomenclatura del proyecto y sus tags.
- Integracion con el ecosistema MLX (carga mediante Splash 1.9.2/DFlash2 tras fusion al modelo base).
- Export experimental a GGUF F16 compatible con builds de llama.cpp con soporte a Qwen4exp LoRA; validado a nivel de tensor, no en runtime.
- Soporte de tool calling, agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: restringido a zh segun la model card.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Edicion literaria en chino: el adaptador permite reescribir pasajes manteniendo estilo y coherencia, aplicado tras fusionar sobre el base y servir con Splash, aprovechando que el LoRA esta entrenado especificamente para tareas de reescritura.
- Flujos editoriales de prepublicacion: se integra en pipelines MLX que reciben borradores en chino y generan variantes estilisticas, beneficiandose del bajo tamano del adaptador (52 MiB) para versionado por estilo.
- Investigacion sobre LoRA dispersa en MoE: sirve como referencia reproducible para experimentar con DenseLoRA+SwitchLoRA sobre expertos seleccionados, con scripts de fusion y validacion incluidos.
- Evaluacion de cuantizacion y fusion: el repositorio proporciona herramientas para medir el error introducido por re-decuantizar y recomprimir al fusionar, un caso de uso tecnico directo para ingenieria de inferencia.
- Experimentacion con GGUF LoRA en llama.cpp: util para desarrolladores que quieran validar el formato GGUF F16 en builds con soporte Qwen4exp, aunque en fase experimental y sin prueba de runtime.
- Generacion de variantes de texto para datasets de entrenamiento: al ser un LoRA pequeno y de licencia Apache-2.0, permite generar reescrituras en chino como augmentacion para otros pipelines.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que se completo una evaluacion de pequeno tamano sobre el modelo fusionado, pero no se aportan cifras de MMLU, HumanEval, GSM8K ni otras metricas.

## Requisitos de hardware

- El adaptador LoRA en si ocupa 52,15 MiB en BF16; requiere el modelo base Qwen4-35B-A3B (MoE) fusionado o compatible para inferencia real.
- VRAM estimada: no disponible concretamente; depende del base de 35B en su configuracion MixedQuant y del runtime MLX.
- El export GGUF F16 experimental pesa ~175,52 MiB (solo el adaptador); el modelo base completo en GGUF no se proporciona aqui.
- Configuracion de despliegue: MLX en Apple Silicon con Splash 1.9.2/DFlash2 para el modelo fusionado; llama.cpp en fase experimental para el GGUF F16.
- GPU recomendadas: no especificadas; con base MoE de 35B y MLX, orientado a equipos Apple con memoria unificada; no hay datos de vLLM/TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Rewrite4-Gufeng-V4-LoRA | LoRA sobre MoE (Qwen4-35B-A3B) | 27,3 M entrenables | no disponible | no disponible | Apache-2.0 | HF (nameless-traveler) |
| Rewrite4-Gufeng-V4-MLX | Modelo fusionado | base MoE 35B | no disponible | no disponible | Apache-2.0 | HF repo hermano |
| Rewrite4-flash-in-brpo-bf16 | Checkpoint intermedio | no disponible | no disponible | no disponible | no disponible | HF (beileng) |
| Qwen/Qwen4-35B-A3B | Base MoE | 35B (A3B activos) | no disponible | no disponible | no disponible | HF (Qwen) |

## Limitaciones y advertencias

- No es un formato PEFT: no puede cargarse con `AutoModel` de PEFT ni con el flag `--lora` de Splash 1.9.2 si se pretende cubrir los targets de expertos enrutados; Splash 1.9.2 en su ruta PEFT no soporta routed experts y perderia los 16 Switch targets.
- No es un modelo completo: es imprescindible disponer del base no fusionado y compatible en arquitectura y cuantizacion (bits, group, affine) para que la fusion sea valida.
- El export GGUF F16 esta en estado experimental: solo se ha validado a nivel de tensor (max abs 2,07e-6, max relFro 1,96e-4 en F16), sin pruebas de carga ni de generacion en llama.cpp.
- La fusion no es sin perdidas: re-decantiza y recomprime, con posible error de cuantizacion documentado.
- Idiomas: el adaptador esta etiquetado unicamente para zh; no hay garantias en castellano ni en otros idiomas.
- Sesgos y tasa de alucinacion: no disponibles de forma especifica; al ser un LoRA de reescritura literaria, puede reproducir sesgos estilisticos del base y del dataset de entrenamiento.
- Licencia Apache-2.0 permite uso comercial segun los terminos de la licencia, pero al ser un trabajo derivado no oficial no hay garantias del autor ni soporte.
- Los scripts de fusion y conversion requieren rutas y dependencias especificas (MLX, NumPy, safetensors, gguf-py, builds concretos de llama.cpp), con riesgo de rotura si las versiones cambian.

## Enlaces

- Hugging Face: https://huggingface.co/nameless-traveler/Rewrite4-Gufeng-V4-LoRA
- Modelo fusionado MLX: https://huggingface.co/nameless-traveler/Rewrite4-Gufeng-V4-MLX
- Informe tecnico: ./REWRITE_V4_TECHNICAL_REPORT.md (dentro del repositorio)
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint intermedio: https://huggingface.co/beileng/rewrite4-flash-in-brpo-bf16
- Issue relacionado en llama.cpp: referencia #34019 (mencionado en la model card)
