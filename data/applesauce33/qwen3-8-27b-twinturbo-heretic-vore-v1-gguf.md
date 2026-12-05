# applesauce33/Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1-GGUF

## Resumen

Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1 (GGUF) es una cuantizacion en formato GGUF del modelo de mismo nombre desarrollado por el usuario applesauce33, un fine-tune de rol y escritura creativa para adultos construido sobre una base Qwen3.8 de 27.000 millones de parametros. El modelo se distribuye en dos variantes de cuantizacion (Q6_K y Q4_K_M) generadas directamente desde los pesos nativos en BF16 mediante llama.cpp, con plantilla de chat embebida y la capa MTP intacta. Esta pensado para inferencia local en entornos de escritorio y servidores pequenos, y su orientacion es explicitamente NSFW (18+), con entrenamiento sobre corpus de ficcion adulta y tropos fantasticos concretos.

La relevancia de esta ficha es doble: por un lado documenta un caso de fine-tune "Heretic" (sin censura) sobre una arquitectura Qwen3.8 con atencion Gated DeltaNet, y por otro ilustra el flujo habitual de publicacion de cuantizaciones GGUF para backends como LM Studio, KoboldCpp, Ollama y llama.cpp. El modelo base declara licencia Apache 2.0 y un unico idioma soportado (ingles). No cuenta con descargas ni valoraciones en el momento de redactar esta ficha, y su repo ocupa 39,4 GB.

Conviene subrayar que se trata de un modelo de nicho, orientado a roleplay y escritura creativa, no a tareas de produccion general. Los datos tecnicos disponibles provienen de la model card y de los metadatos de Hugging Face; cualquier aspecto no documentado se marca como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion Gated DeltaNet (familia Qwen3.8 / qwen3_5), capa MTP incluida |
| Parametros totales | 27.320.697.856 (27,3 B) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 131.072 tokens (segun configuracion de vLLM de la model card) |
| Tipos de cuantizacion | Q6_K (~22,6 GB), Q4_K_M (~17,1 GB); el modelo base ofrece BF16 (~55,6 GB) y FP8 blockwise 128x128 (~30,9 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base BF16) |

## Arquitectura y entrenamiento

El modelo se basa en la familia Qwen3.8 (etiquetada internamente como qwen3_5 / qwen3_8), con atencion Gated DeltaNet segun la model card, que exige versiones recientes de LM Studio y KoboldCpp con soporte nativo para dicha arquitectura. Incluye una capa MTP (multi-token prediction) conservada en la conversion a GGUF, y la atencion global declara `num_kv_heads = 4`, lo que condiciona el tensor parallelism a valores de 1, 2 o 4 (se desaconseja TP=3). El modelo es un fine-tune LoRA fusionado a fuerza 0,80 sobre la base Qwen3.8 27B, orientado a rol y escritura creativa sin censura ("Heretic"), y entrenado sobre un corpus curado de ficcion adulta con tropos fantasticos especificos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO. La model card menciona un "Twin-Turbo" modo instruct sin thinking (zero-thinking) activable mediante `enable_thinking: false`, ademas de un modo con razonamiento habilitado por defecto en las configuraciones de vLLM. La conversion a GGUF se realizo directamente desde BF16 con llama.cpp, preservando la plantilla de chat embebida.

## Capacidades

- Generacion de texto conversacional multi-turno orientada a roleplay y ficcion creativa.
- Escritura creativa en ingles con estilos y tropos adultos (NSFW, 18+), incluyendo el tropo vore declarado en el nombre.
- Modo "Heretic": sin censura ni filtros de contenido incorporados en el fine-tune.
- Modo de razonamiento opcional (thinking) con parser `qwen3` en vLLM; tambien modo instruct sin thinking ("Twin-Turbo").
- Soporte de plantilla de chat embebida, compatible con endpoints OpenAI (`/v1/chat/completions`).
- Compatibilidad con backends de inferencia local: llama.cpp, LM Studio, KoboldCpp, Ollama y vLLM (BF16/FP8 en el modelo base).
- Capacidades de tool calling / function calling: no disponible (no documentadas en la model card).
- Capacidades de agentes y razonamiento multi-paso: no disponible (no documentadas).
- Capacidades multilingues: solo ingles declarado.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Roleplay conversacional local con SillyTavern: el modelo se conecta via API compatible con OpenAI en LM Studio (`localhost:1234`), KoboldCpp (`localhost:5001`) u Ollama (`localhost:11434`), y su contexto de 131.072 tokens permite mantener historiales largos de personaje y escenario sin truncar.
- Escritura creativa asistida para adultos: generacion de narrativa de ficcion con tropos fantasticos concretos, aprovechando el fine-tune sin censura para evitar rechazos en genero adulto consentido.
- Prototipado de personajes y bots de rol: el modo sin thinking ("Twin-Turbo") reduce latencia y produce respuestas directas, adecuado para demos interactivas en tiempo real.
- Investigacion sobre alineacion y censura: el modelo sirve como caso de estudio de fine-tunes "Heretic" y de como el ajuste LoRA a fuerza 0,80 modifica el comportamiento de rechazo respecto a la base.
- Despliegue en estacion de trabajo con una sola GPU de 24 GB: la variante Q4_K_M (~17,1 GB) cabe en RTX 3090/4090, permitiendo inferencia local sin infraestructura cloud.
- Servicio self-hosted para una comunidad pequena: con Q6_K (~22,6 GB) en una RTX 5090 de 32 GB se puede servir con contexto amplio y cuantizacion de cache KV Q8_0, usando llama-server o KoboldCpp como backend.
- Evaluacion comparativa de cuantizaciones: el par Q4_K_M / Q6_K permite medir la perdida de calidad frente a BF16 y FP8 en tareas de generacion creativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones de calidad de rol, y unicamente aporta estimaciones cualitativas de rendimiento (por ejemplo, que FP8 ofrece aproximadamente el doble de velocidad de decodificacion que BF16).

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M ~17,1 GB de pesos; Q6_K ~22,6 GB; a ello hay que sumar la cache KV (cuantizable a Q8_0) y el contexto, por lo que conviene reservar varios GB adicionales.
- GPU recomendadas: RTX 3090 o RTX 4090 (24 GB) para Q4_K_M; RTX 5090 (32 GB) para Q6_K con contexto amplio; doble 3090/4090 o Mac con 48-64 GB de memoria unificada como alternativas.
- Modelo base BF16 (~55,6 GB): RTX PRO 6000, H100, H200 o B200 (80-192 GB). FP8 (~30,9 GB): GPU de 48-96 GB o 2x RTX 5090 con TP=2.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con Q4_K_M y en RTX 5090 con Q6_K.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio, KoboldCpp, Ollama y vLLM (para BF16/FP8 del modelo base). En vLLM se recomienda `--enable-prefix-caching`, `--reasoning-parser qwen3` y tensor parallelism 1, 2 o 4.
- Latencia y throughput estimados: no disponible de forma numerica; la model card solo afirma que FP8 decodifica aproximadamente 2x mas rapido que BF16.
- Nota para Blackwell: con CUDA < 13.0 en FP8, prefijar `VLLM_USE_DEEP_GEMM=0` para usar los kernels CUTLASS/Triton de vLLM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1 (GGUF) | 27,3 B | 131.072 | Apache 2.0 | GGUF (Q6_K, Q4_K_M); base BF16 y FP8 | Fine-tune NSFW de rol; sin benchmarks publicados |
| Gemma-4-31B-Heretic-RP-Vore-v1 (applesauce33) | 31 B (segun nombre) | no disponible | no disponible | Repo de Hugging Face del mismo autor | "Hermano" entrenado sobre el mismo corpus curado |
| Base Qwen3.8 27B (upstream) | 27,3 B | no disponible | no disponible | Pesos originales | Modelo generalista sin fine-tune Heretic; referencia de partida |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada, por lo que la comparacion se limita a parametros, contexto declarado, licencia y disponibilidad.

## Limitaciones y advertencias

- Contenido NSFW explicito (18+): el modelo esta entrenado sobre ficcion adulta y tropos concretos (vore); no es apto para uso general ni para menores. La propia model card lo restringe a adultos que consienten.
- Sin censura ("Heretic"): no incorpora filtros de rechazo, por lo que puede generar contenido ofensivo, ilegal o danino si se le induce; requiere moderacion externa en cualquier despliegue publico.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; al ser un fine-tune creativo, la precision factual no es su objetivo y probablemente sea inferior a la de la base.
- Idioma: solo ingles declarado; el rendimiento en castellano no esta documentado y no deberia asumirse.
- Contexto: aunque vLLM se configura con 131.072 tokens, el contexto efectivo en GGUF depende de la VRAM disponible y de la cuantizacion de cache KV; valores altos degradan el rendimiento.
- Licencia Apache 2.0: permite uso comercial segun los terminos de la licencia, pero el contenido generado sigue sujeto a la legislacion aplicable y a las politicas de las plataformas de distribucion; conviene revisar las condiciones del modelo base upstream.
- Compatibilidad de backends: requiere versiones recientes de LM Studio, KoboldCpp y llama.cpp con soporte para la arquitectura Gated DeltaNet de Qwen3.8; versiones antiguas no cargaran el modelo.
- Tensor parallelism limitado: con `num_kv_heads = 4`, usar TP=3 puede fallar o degradar el rendimiento.
- Sin traccion comunitaria: 0 descargas y 0 likes en el momento de la ficha, lo que implica ausencia de validacion externa sobre calidad o estabilidad.
- Sin benchmarks: no hay evidencia cuantitativa de calidad frente a la base BF16 ni frente a otros fine-tunes de rol.

## Enlaces

- Repositorio GGUF: https://huggingface.co/applesauce33/Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1-GGUF
- Modelo base BF16: https://huggingface.co/applesauce33/Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1
- Variante FP8: https://huggingface.co/applesauce33/Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1-FP8
- Modelo hermano Gemma 4 31B: https://huggingface.co/applesauce33/Gemma-4-31B-Heretic-RP-Vore-v1
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada.
