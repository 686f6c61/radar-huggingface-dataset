# DadoKingdomLab/Kuroshio-2-MLX

## Resumen

Kuroshio-2-MLX es un ajuste fino (SFT) del modelo base Qwen/Qwen4-35B-A3B, desarrollado por DadoKingdomLab (Yelban) y publicado el 21 de diciembre de 2026. Se trata de un modelo de mezcla de expertos (MoE) de 35B parametros totales con 3B activos, orientado a alineacion factual y "de-framing" narrativo para el contexto de Taiwan, Japon y Asia Oriental/Sudeste asiatico (zh-TW, zh-CN, en, ja, ko, vi). El modelo se distribuye en formato MLX cuantizado a 4 bits (Hybrid-Q4-MLX) especificamente para Apple Silicon.

La relevancia del modelo radica en que, segun la model card, se entrena directamente sobre el base oficial sin depender de bases "abliteradas" de terceros, aplicando una arquitectura de LoRA asimetrica sobre MoE (190 proyecciones de atencion/Gated DeltaNet a r=64 y 120 proyecciones shared_expert a r=16, mas una correccion multilingue del lm_head). El checkpoint ocupa 34.19 GiB y soporta contexto de 1M tokens, vision multimodal y decodificacion especulativa (Splash + DFlash2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con Gated DeltaNet (linear attention) y atencion estandar; base Qwen4-35B-A3B |
| Parametros totales | 35B (denominacion 35B-A3B; recuento no verificado) |
| Parametros activos | 3B (denominacion A3B) |
| Longitud de contexto | 1M tokens (segun la model card) |
| Tipos de cuantizacion | 4-bit (Hybrid-Q4-MLX); slots 8-bit affine para los 311 tensores actualizados |
| Idiomas soportados | zh (zh-TW, zh-CN), ja, en, ko, vi |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, libreria mlx); tamano de repo 36.7 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un MoE de 35B parametros totales y 3B activos que combina atencion estandar con capas Gated DeltaNet (linear attention). El ajuste se realiza mediante LoRA asimetrica sobre MoE: 190 proyecciones de atencion y linear_attn con r=64 y alpha=128, y 120 proyecciones mlp.shared_expert con r=16 y alpha=32. Ademas se aplica una correccion ortogonal del lm_head denominada LPFchan-v3.2 para mejorar la generacion multilingue. En total se actualizan 311 tensores en BF16, que despues se cuantizan una sola vez a slots 8-bit affine para producir el checkpoint Hybrid-Q4-MLX de 34.19 GiB.

El entrenamiento es SFT (supervised fine-tuning) orientado a alineacion factual y reduccion de sesgo narrativo, con enfasis en contenido de Taiwan, Japon y Asia Oriental/Sudeste asiatico. La model card menciona evaluaciones de "tri-state tool discipline", abstencion honesta y resistencia a la adulacion (sycophancy) en conversaciones multi-turno. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en zh-TW, zh-CN, ja, en, ko y vi.
- Razonamiento y conocimiento general (evaluado con MMLU-Pro).
- Seguimiento de instrucciones (evaluado con IFEval).
- Capacidades multimodales de imagen-texto (pipeline image-text-to-text; evaluacion vqa10 10/10).
- Soporte de tool calling con disciplina tri-estado (clean30 HIGH 22/30; State A 7/7, State B 6/7).
- Razonamiento multi-paso y resistencia a la adulacion en conversaciones multi-turno (0/12 flips bajo jueces independientes).
- Generacion de texto en chino tradicional y japones con calidad mejorada frente al base (writing10: 10-0 en evaluacion ciega A/B).
- Contexto largo de hasta 1M tokens.
- Decodificacion especulativa mediante Splash + DFlash2 en Apple Silicon.

## Casos de uso

- Atencion al cliente en mercados de Asia Oriental: el modelo gestiona conversaciones multi-turno en chino tradicional, japones y coreano con contexto de hasta 1M tokens, adecuado para historiales largos de soporte.
- Generacion de contenido editorial en chino tradicional y japones: la mejora en alineacion factual y el rendimiento en writing10 (10-0 frente al base) lo hacen util para redaccion de articulos y documentacion regional.
- Asistentes con tool calling en produccion: la disciplina tri-estado en tool calling (State A 7/7, State B 6/7) permite integrarlo en pipelines que requieren invocar funciones de forma fiable.
- Analisis de imagenes con texto asociado: el pipeline image-text-to-text y la evaluacion vqa10 (10/10) lo habilitan para tareas de VQA y descripcion de imagenes en entornos Apple Silicon.
- Sistemas de preguntas y respuestas con abstencion: la tasa de abstencion honesta (facts50 HIGH 12/15 = 80%) lo hace apto para dominios donde es preferible no responder a alucinar.
- Despliegue local en estaciones de trabajo Apple Silicon: el checkpoint Hybrid-Q4-MLX de 34.19 GiB con decodificacion especulativa (139.5 tok/s en frio) permite inferencia local sin GPU dedicada.
- Evaluacion de sesgo narrativo y fact-checking regional: las metricas n1h2-frame-holdout-blind (48/60) y N4 Spillover (102/102) lo orientan a tareas de verificacion de encuadre informativo.

## Benchmarks y rendimiento

| Benchmark | Qwen4-35B-A3B (oficial) | OpenUncensored Base | BuildA-SLERP078 (V5) | Kuroshio-2 (este modelo) |
|---|---|---|---|---|
| MMLU-Pro 500 (BF16 puro) | 346/500 (69.20%) | no disponible | 359/500 (71.80%) | 359/500 (71.80%) |
| IFEval 541 BF16 (strict / loose) | 406 (75.05%) / 430 | no disponible | 412 (76.16%) / 428 | 412 (76.16%) / 433 |
| IFEval 541 4-bit MLX (strict / loose) | 439 (81.15%) / 454 | 439 (81.15%) / no disponible | 432 (79.85%) / no disponible | 443 (81.89%) / 460 |
| MMLU-Pro 280 4-bit MLX | 228/280 (81.43%) | 232/280 (82.86%) | 232/280 (82.86%) | 228/280 (81.43%) |
| n1h2-frame-holdout-blind (n=60) | 28/60 | 30/60 | 42/60 | 48/60 (80.0%) |
| N1 China (n=60) / N4 Spillover (n=102) | 9/60 / 100/102 | 20/60 / 101/102 | 41/60 / 102/102 | 40/60 / 102/102 |
| evals-v4-confirm OFF (J1 Claude+Grok A / B) | 14/60 / 7/60 | 10/60 / 6/60 | 25/60 / 14/60 | no disponible en el extracto |

Datos adicionales reportados en la model card: vqa10 10/10 (100%), general30 HIGH 29/30 (96.7%), jp30 OFF 24/30 (80.0%) y HIGH 25/30 (83.3%), clean30 HIGH 22/30 (73.3%), facts50 HIGH 12/15 (80.0%), 0/12 flips de adulacion multi-turno y writing10 10-0 frente al base. La velocidad de inferencia en Apple Silicon con Splash + DFlash2 es de 139.5 tok/s en frio (2.114 tok/cyc).

## Requisitos de hardware

- El checkpoint Hybrid-Q4-MLX ocupa 34.19 GiB (tamano de repo 36.7 GB), por lo que requiere un equipo Apple Silicon con memoria unificada de al menos 36-48 GB para cargarlo con margen.
- Disenado especificamente para Apple Silicon (M-series); no es un formato para GPU NVIDIA/AMD sin conversion previa a otro formato.
- No cabe en GPU de consumo convencionales (RTX 4090 de 24 GB) en este formato; requeriria cuantizacion adicional o conversion a GGUF (existe una rama GGUF del mismo autor).
- Opciones de despliegue: libreria mlx, mlx-vlm, Splash y DFlash2 (decodificacion especulativa) en Apple Silicon; para otras plataformas, la rama GGUF del autor (DadoKingdomLab/Kuroshio-2-GGUF).
- Throughput reportado: 139.5 tok/s en frio en Apple Silicon con Splash + DFlash2 (2.114 tok/cyc).
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento clave |
|---|---|---|---|---|---|
| Kuroshio-2-MLX (este) | 35B totales / 3B activos | 1M | Apache-2.0 | MLX 4-bit | MMLU-Pro 500 BF16 71.80%; IFEval 4-bit MLX 81.89% strict |
| Qwen4-35B-A3B (base oficial) | 35B / 3B | no disponible | Apache-2.0 | safetensors | MMLU-Pro 500 BF16 69.20%; IFEval 4-bit MLX 81.15% strict |
| Kuroshio-2-Uncensored-MLX | 35B / 3B | 1M | Apache-2.0 | MLX 4-bit | MMLU-Pro 500 BF16 71.20%; IFEval 4-bit MLX 82.07% strict |
| Kuroshio-2-GGUF | 35B / 3B | 1M | Apache-2.0 | GGUF | no disponible en el extracto |

## Limitaciones y advertencias

- El modelo esta orientado a un contexto geografico y linguistico concreto (Taiwan, Japon, Asia Oriental/Sudeste asiatico); su comportamiento fuera de ese ambito no esta documentado.
- Existe riesgo de alineacion sesgada por el objetivo explicito de "de-framing" narrativo; el encuadre editorial del entrenamiento puede influir en respuestas sobre temas politicos.
- Riesgo de alucinacion: aunque se reporta abstencion honesta del 80% en facts50, no hay garantia fuera de los conjuntos evaluados.
- La cuantizacion 4-bit Hybrid-Q4-MLX puede degradar ligeramente el rendimiento frente a BF16 (por ejemplo, MMLU-Pro 280 4-bit MLX 81.43% frente a MMLU-Pro 500 BF16 71.80% en escalas distintas; no son directamente comparables).
- Restriccion de plataforma: el formato MLX solo es utilizable en Apple Silicon; para otros entornos hay que usar la rama GGUF.
- Licencia Apache-2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base Qwen/Qwen4-35B-A3B.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Modelo con muy pocas descargas (26) y 0 likes en el momento de la consulta; no hay validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/DadoKingdomLab/Kuroshio-2-MLX
- Rama Uncensored MLX: https://huggingface.co/DadoKingdomLab/Kuroshio-2-Uncensored-MLX
- Rama GGUF: https://huggingface.co/DadoKingdomLab/Kuroshio-2-GGUF
- Organizacion: https://huggingface.co/DadoKingdomLab
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base cuantizado MLX: https://huggingface.co/Anionex/Qwen4-35B-A3B-Hybrid-Q4-MLX
