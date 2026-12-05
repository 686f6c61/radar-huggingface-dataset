# hermitdave/Qwen4-35B-A3B-RCO-3.5bpw

## Resumen

Qwen4-35B-A3B-RCO-3.5bpw es una cuantizacion mixta de precision del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario hermitdave. Se trata de una variante de 3,5 bits por peso (bpw) generada con el pipeline RCO (rco-mlx) sobre el checkpoint original de Qwen, con el objetivo de reducir el peso del modelo de forma sustancial manteniendo la fidelidad respecto al profesor en BF16. El resultado es un artefacto de 30,3 GB que se carga tanto en el runtime oMLX (0.8.5+) como modelo de vision-lenguaje, como en mlx-lm como modelo de texto.

El modelo base es un MoE de 35B parametros totales con aproximadamente 3B activos (256 expertos enrutados, top-8), 40 capas mas una capa MTP (multi-token prediction), hidden size 2048 y arquitectura `qwen4_exp` orientada a tareas de imagen-texto. La cuantizacion emplea asignacion RCO: expertos en 3 bits uniformes, modulos no-expertos con sensibilidad aumentada e imatrix ponderada con refit LSQ, dando un promedio nominal de 3,5053 bpw.

La relevancia de esta ficha es doble: por un lado, documenta una tecnica de cuantizacion mixta aplicada a un MoE multimodal de ultima generacion; por otro, expone con transparencia las metricas de fidelidad y rendimiento (PPL, KL, zero-shot, tok/s, aceptacion de MTP) frente a una alternativa de la comunidad (mlx-community oQ4e-mtp), lo que permite evaluar el compromiso tamano-calidad antes de desplegar en Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4_exp` VLM (`qwen4_moe` conditional generation), transformer MoE con capa MTP |
| Parametros totales | 57.077.541.523 (safetensors); 35B segun model card (256 expertos enrutados, top-8) |
| Parametros activos | ~3B (top-8 de 256 expertos) + cabeza MTP de 1 capa |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | RCO mixed-precision affine, group_size 64 (PLE shards group 32), imatrix-weighted LSQ refit; 3,5 bpw nominal (3,5053 bpw en asignacion DP, expertos uniformes 3-bit); escalas y sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | MLX packed affine, layout runtime oMLX; safetensors en repo |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 40 capas mas una capa MTP, hidden size 2048 y 256 expertos enrutados con activacion top-8, lo que resulta en aproximadamente 3B parametros activos sobre 35B totales. La variante `qwen4_exp` esta configurada como modelo condicional de generacion (`Qwen4MoeForConditionalGeneration`) con torre visual (`vision_tower`) y procesador `Qwen4VLProcessor`, de ahi su pipeline `image-text-to-text`. La capa MTP anade prediccion multi-token con profundidad fija 1, usada para decodificacion especulativa en el runtime oMLX.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la model card proporcionada. La cuantizacion RCO se aplico en layout de texto mlx-lm y posteriormente se convirtio al layout runtime oMLX mediante renombrados (`model.layers.*` a `language_model.model.layers.*`, `lm_head.*` a `language_model.lm_head.*`, `model.visual.*` a `vision_tower.*`), reempaquetado de shards PLE (384 tensores), division de hiper-conexiones en down [256] + `block_inject_weight` [4] (80 modulos) y almacenamiento de escalas/sesgos en BF16 nativo para habilitar la elegibilidad `hc_fused`. La calibracion uso la imatrix publicada en `hermitdave/Qwen4-35B-A3B-imatrix`.

## Capacidades

- Generacion de texto y razonamiento en el camino de texto de mlx-lm (build con soporte Qwen4 MoE, PR #2140 lineage).
- Procesamiento de vision-lenguaje en oMLX 0.8.5+: peticiones de imagen via `/v1/chat/completions` con partes `image_url` al estilo OpenAI, gestionadas por el `Qwen4VLProcessor` incluido.
- Decodificacion especulativa con MTP de profundidad fija 1 (aceptacion de draft del 66,7% medida en 18/27 ciclos auditados).
- Carga con `trust_remote_code=True` para modelo y tokenizer, con codigo de procesador incluido en el repo (`encoding_qwen4.py`, `tokenization_qwen4.py`, `processing_qwen4.py`, `qwen4_detector.py`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales: vision (validada con sondas 224x224 de color solido rojo/azul, respondidas correctamente tanto en proceso via mlx-vlm como a traves de oMLX), MTP, y modo thinking: no disponible.

## Casos de uso

- Despliegue local en Apple Silicon: el artefacto de 30,3 GB cabe en Macs con memoria unificada de 32 GB o superior y se carga en oMLX 0.8.5+ o en un build de mlx-lm con soporte Qwen4 MoE, lo que permite ejecutar un MoE de 35B en hardware de consumo sin GPU dedicada.
- Servidor de inferencia multimodal ligero: con oMLX configurado como `model_type_override: vlm`, `trust_remote_code: true` y `mtp_enabled: true`, el modelo atiende peticiones de imagen y texto por API compatible con OpenAI, adecuado para prototipos de asistentes visuales.
- Procesamiento de imagenes con descripcion textual: las sondas de vision confirman que el modelo responde correctamente a preguntas sobre contenido visual simple (color, forma), lo que sirve para tareas de etiquetado, moderacion visual basica o generacion de alt-text en pipelines internos.
- Evaluacion de tecnicas de cuantizacion: el repo incluye `validation/` con numeros legibles por maquina (PPL WikiText-2, KL frente al profesor BF16, zero-shot, TPS/MTP), util para investigadores que comparan RCO frente a otras estrategias de cuantizacion mixta.
- Desarrollo y depuracion de pipelines MoE: al exponer la asignacion de bits por modulo (expertos uniformes 3-bit, no-expertos con sensibilidad aumentada), sirve como caso de estudio para ajustar presupuestos de bits en modelos con 256 expertos.
- Generacion de texto asistida en local con decodificacion especulativa: con MTP activado se miden medianas de 196,51 tok/s (infladas por copy emits en prompt repetitivo) frente a 102,44 tok/s con MTP desactivado, lo que permite elegir el modo segun la carga.
- Pruebas de integracion de runtimes: al requerir builds especificos (oMLX 0.8.5+, mlx-lm PR #2140 lineage) y carga por indices de shards, es util para validar compatibilidad de herramientas antes de migrar modelos mayores.

## Benchmarks y rendimiento

Fidelidad medida (pesos identicos al gemelo en layout de texto mlx-lm):

| Metrica | Este quant (RCO 3.5bpw) | oQ4e-mtp (mlx-community) |
|---|---|---|
| PPL WikiText-2 (corpus completo, ctx 2048) | 7,9131 | 7,3605 |
| KL frente a profesor BF16 | 0,3186 | 0,0827 |
| Top-1 agreement | 77,52% | 88,53% |
| ARC-Challenge (zero-shot, limite 400) | 0,5800 | 0,5800 |
| ARC-Easy | 0,8275 | 0,8275 |
| HellaSwag | 0,5175 | 0,5150 |
| WinoGrande | 0,5375 | 0,5625 |
| MMLU | 0,5400 | 0,5825 |

Notas: PPL del profesor BF16 en las filas de 8x510 tokens: 9,3727 (profesor) frente a 10,5026 (quant). McNemar emparejado sobre ejemplos discordantes: ninguna tarea difiere de forma significativa con alfa de Bonferroni 0,01 para cinco tareas; las deltas zero-shot a n=400 estan dentro del ruido, mientras que la ventaja de oQ4e en PPL/KL es sistematica por token. Estadisticas crudas en `validation/oq4e_compare.json`.

Rendimiento medido (servidor oMLX 0.8.5, prompt fijo de 213 tokens con prefix caching, greedy, 256 tokens de decodificacion, 3 ejecuciones, motor VLM, MTP profundidad fija 1):

| MTP | Mediana tok/s | Generacion tok/s (ejecuciones) |
|---|---|---|
| On | 196,51 (asistido por copy; ver nota) | 151,9 / 200,2 / 201,6 |
| Off | 102,44 | 101,7 / 103,8 / 104,1 |

Las ejecuciones 2-3 con MTP activado estan infladas por copy emits en este prompt repetitivo; las primeras ejecuciones son el analogo limpio. Aceptacion de draft: 66,7% a profundidad 1 (18/27 ciclos auditados; los copy emits dominan). Datos en `validation/tps_mtp.json`.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 30,3 GB; se recomienda al menos 32 GB de memoria unificada en Apple Silicon para cargar el modelo con margen para KV cache y contexto.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada de 32 GB o superior; el formato MLX packed affine no es compatible con CUDA de forma nativa.
- Cabe en GPU de consumo: si, en Macs con 32 GB o mas de memoria unificada; no aplica a GPUs NVIDIA de consumo por el formato MLX.
- Opciones de despliegue: oMLX 0.8.5+ (ruta VLM con MTP) y mlx-lm con build que soporte Qwen4 MoE (PR #2140 lineage) y carga por indices de shards, con `trust_remote_code=True`.
- Latencia y throughput: mediana de 102,44 tok/s con MTP off y 196,51 tok/s con MTP on (inflada por copy emits) en el setup descrito; aceptacion de draft del 66,7% a profundidad 1.
- vLLM, llama.cpp, Ollama, TGI: no disponibles para este formato; el artefacto esta empaquetado para MLX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL WikiText-2 | KL vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este quant (RCO 3.5bpw) | 35B totales / ~3B activos | no disponible | 7,9131 | 0,3186 | apache-2.0 | MLX (oMLX, mlx-lm) |
| mlx-community oQ4e-mtp | mismo base (Qwen4-35B-A3B) | no disponible | 7,3605 | 0,0827 | apache-2.0 (heredada) | MLX |
| hermitdave RCO 4.5bpw (variante por defecto) | mismo base | no disponible | no disponible | no disponible | apache-2.0 | MLX |

La comparativa se limita a variantes de cuantizacion del mismo modelo base, ya que la informacion proporcionada no incluye datos de modelos de otras familias. El quant oQ4e-mtp presenta mejor PPL y KL de forma sistematica, mientras que las metricas zero-shot no muestran diferencias significativas entre ambos a n=400.

## Limitaciones y advertencias

- Es una compresion con perdida, no un fine-tune: la fidelidad respecto al profesor BF16 es limitada (KL 0,3186, top-1 77,52%) y empeora de forma sistematica frente a oQ4e-mtp.
- La carga en mlx-lm requiere un build con soporte `qwen4_exp` (PR #2140 lineage), carga por indices de shards y `trust_remote_code=True` en tokenizer; sin ello el modelo no carga.
- El codigo de tokenizer y procesador se distribuye dentro del repo (`encoding_qwen4.py`, `tokenization_qwen4.py`, `processing_qwen4.py`, `qwen4_detector.py`), lo que implica ejecutar codigo remoto y revisarlo antes de usar en produccion.
- No se midieron baselines zero-shot en BF16, por lo que no se formula ninguna afirmacion de recuperacion ni de McNemar sobre la calidad relativa al profesor.
- Las metricas de tok/s con MTP activado estan infladas por copy emits en el prompt de prueba; no deben tomarse como throughput real en cargas no repetitivas.
- Las capacidades de tool calling, agentes, multilingues y modo thinking no estan documentadas en la informacion disponible.
- La licencia apache-2.0 del base se hereda, pero conviene verificar los terminos del modelo original Qwen/Qwen4-35B-A3B antes de uso comercial.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; aplican los del modelo base, no evaluados aqui.
- El formato MLX limita el despliegue a Apple Silicon; no hay soporte para CUDA, vLLM, llama.cpp, Ollama ni TGI en este artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hermitdave/Qwen4-35B-A3B-RCO-3.5bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante RCO 4.5bpw por defecto: https://huggingface.co/hermitdave/Qwen4-35B-A3B-MLX-RCO-4.5bpw
- Dataset de calibracion imatrix: https://huggingface.co/datasets/hermitdave/Qwen4-35B-A3B-imatrix
- Repositorio mlx-lm (PR #2140 lineage): no disponible como enlace directo en la informacion proporcionada
- Runtime oMLX 0.8.5+: no disponible como enlace directo en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
