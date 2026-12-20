# eidonix/DeepSeek-V4.1-Flash-1214-BVT22-2.42bpw-TP2-FLARE

## Resumen

DeepSeek-V4.1-Flash-1214-BVT22-2.42bpw-TP2-FLARE es una conversión cuantizada de investigación publicada por el usuario eidonix sobre el checkpoint base `deepseek-ai/DeepSeek-V4.1-Flash-1214` (MIT). Se trata de un empaquetado «Flare core» preconstruido con pesos de expertos enrutados cuantizados a 2,42 bits por peso (bpw) mediante BVT v2.2 con asignación convexa `Split(w13,w2)` y `H128=True` en las 40 capas MoE enrutadas del modelo base. El objetivo es ejecutar el modelo sin modificaciones en dos NVIDIA RTX PRO 6000 Blackwell (`sm_120` / `gb202`) unidas por PCIe P2P, con tensor parallelism TP2 y decodificación especulativa MTP-7.

El paquete incluye kernels SM120a compilados sin derrames de registros (293/293 kernels, 0 spills), grafos de ejecución CUDA capturados (151 grafos, con y sin MTP), soporte completo de texto y visión, `mtp_layers.0` en MXFP4 nativo y tablas Engram en RAM de host de 188,8 GiB. El repositorio ocupa 391,6 GB y la revisión `gb202` pesa 364,74 GiB. Es relevante ahora porque demuestra una vía de despliegue de un modelo MoE de gran escala en hardware de estación de trabajo Blackwell de 96 GB por GPU, aunque con requisitos de host muy exigentes.

Se trata de un research preview de la comunidad, no una conversión sin pérdida: el propio autor advierte de que el rendimiento varía según driver, topología de interconexión y carga de trabajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con expertos enrutados (40 capas MoE enrutadas), capas MTP y tablas Engram; soporte multimodal texto-imagen |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible como valor nominal; la piscina KV usable medida en 2× RTX PRO 6000 es de 5.674.624 tokens (9,5 GiB, 44.333 páginas) |
| Tipos de cuantizacion | BVT v2.2 fraccional post-entrenamiento a 2,42 bpw (`Split(w13,w2)`, `H128=True`); `mtp_layers.0` en MXFP4 nativo; etiqueta `fp8` en metadatos |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors dentro de un «Flare core» precompilado (no cargable por Transformers, vLLM, SGLang ni llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de DeepSeek con 40 capas de expertos enrutados, acompañado de capas MTP (multi-token prediction) para decodificación especulativa y de tablas de embeddings Engram almacenadas en RAM de host (188,8 GiB). La conversión de eidonix aplica cuantización fraccional BVT v2.2 post-entrenamiento con asignación convexa `Split(w13,w2)` y `H128=True`, logrando un `LP_gap` de 0,0% en las 40 capas enrutadas. No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO.

La innovación técnica del paquete es el formato Flare: kernels SM120a compilados específicamente para `gb202` (293 kernels, 0 register spills), grafos CUDA capturados para MTP-7 y modo sin MTP (151 grafos), y un motor de servicio propio (`flare run`) con tensor parallelism TP2, verificación de pesos en arranque y decodificación especulativa configurable (`--mtp-draft-tokens`). El autor reporta integridad de pesos en etapa 2 con `o1_state_diffs = 0`, `max_reload_diff = 0.0` y un `wNSE` máximo por capa de 0,0779.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana KV efectiva de más de 5,6 millones de tokens en la configuración de referencia.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con soporte de visión incluido en el paquete.
- Decodificación especulativa mediante MTP-7, desactivable en tiempo de ejecución con `--include-no-mtp`.
- Servicio concurrente con planificador orientado a throughput (`--scheduler-policy throughput`) y concurrencia máxima configurable (16 en el ejemplo del autor).
- Soporte de tool calling y agentes: no confirmado explícitamente en la model card; los benchmarks de actividad incluyen categorías `tools` y `grounding`, lo que sugiere capacidad evaluada, pero no se documenta la interfaz.
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.

## Casos de uso

- Servicio de inferencia multimodal en estación de trabajo: desplegar el modelo con `flare run` en 2× RTX PRO 6000 Blackwell para tareas de imagen-texto con contexto muy largo, aprovechando la piscina KV de 5,67 millones de tokens.
- Análisis de documentos extensos con visión: procesar contratos, informes o expedientes escaneados junto a texto largo en una sola ventana, gracias a la combinación de soporte visual y KV de gran capacidad.
- Evaluación de cuantización fraccional en investigación: usar el paquete como referencia reproducible de BVT v2.2 a 2,42 bpw, con métricas KL publicadas por actividad (`math`, `legal`, `structured`, `prose`, `code`, `grounding`, `tools`, `chat`) para comparar recetas.
- Generación de código asistida en entornos aislados: la actividad `code` muestra un Top-1 de 85,94% y KL de 0,0566 nats; adecuado para prototipos internos con verificación humana, no para producción sin validación.
- Razonamiento matemático y legal de alta fidelidad: las actividades `math` (KL 0,0116, Top-1 95,31%) y `legal` (KL 0,0247, Top-1 96,88%) son las de menor degradación, lo que las hace candidatas para asistentes especializados con revisión.
- Benchmarking de kernels SM120a y grafos CUDA: el paquete incluye 151 grafos capturados y métricas de prefill (18.323 tok/s a 8K) y decode (101,88 tok/s con C=1), útil para validar rendimiento de hardware Blackwell.
- Investigación sobre decodificación especulativa MTP: comparar MTP-7 frente a modo sin MTP con las métricas de throughput publicadas (251,17 tok/s sumados con C=4).

## Benchmarks y rendimiento

Métricas de cualificación en vivo reportadas por el autor (2× RTX PRO 6000, Flare sin modificar, `--verify-weights`):

| Metrica | Valor medido |
|---|---|
| Integridad de pesos etapa 2 (40L × 2 ranks) | `o1_state_diffs = 0`, `max_reload_diff = 0.0`, `wNSE` máximo 0,0779 |
| `flare inspect` | `signatures_verified = true`, 0 asignaciones fantasma `external-*`, 89,13 GiB/rank de VRAM estática |
| Arranque en vivo | 91,9 s (175,8 GiB de pesos en 16,4 s, 188,8 GiB de Engram en RAM) |
| KV usable en vivo (MTP-7) | 9,5 GiB, 5.674.624 tokens, 44.333 páginas |
| KL del modelo (EidoCat v2.2.0 ctrl32, 512 filas) | 0,043357 nats (mediana 0,001631, Top-1 92,58%) |
| Prefill en frío 8K (C=1, 0 tokens en caché) | 18.323,0 tok/s (TTFT 0,447 s) |
| Decode MTP-7 (2K→128, C=1) | 101,88 tok/s |
| Decode MTP-7 (2K→128, C=4) | 251,17 tok/s sumados (185,51 tok/s tramo común, 62,79 tok/s por petición) |

Desglose por actividad (EidoCat v2.2.0 ctrl32, n=64 pos):

| Actividad | KL media (nats) | Top-1 |
|---|---:|---:|
| math | 0,011604 | 95,31% |
| legal | 0,024742 | 96,88% |
| structured | 0,024928 | 95,31% |
| prose | 0,048098 | 92,19% |
| code | 0,056615 | 85,94% |
| grounding | 0,058878 | 93,75% |
| tools | 0,058912 | 90,63% |
| chat | 0,063083 | 90,63% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- GPU: 2× NVIDIA RTX PRO 6000 Blackwell de 96 GB (`sm_120` / `gb202`) con PCIe P2P; no cabe en una sola GPU ni en GPUs de consumo.
- VRAM estática: 89,13 GiB por rank (89,60 GiB con MTP-7 activo); 9,5 GiB adicionales de piscina KV.
- RAM de host: mínimo 256 GiB, recomendado 320+ GiB; las tablas Engram consumen 188,8 GiB.
- Almacenamiento: 364,74 GiB en SSD NVMe local rápido.
- Driver: NVIDIA 595+ con CUDA 13.2.
- Despliegue: exclusivamente mediante el motor Flare (`flare run`). Transformers, vLLM, SGLang y llama.cpp no pueden cargar este formato.
- Latencia y throughput: TTFT de 0,447 s en prefill 8K en frío; 101,88 tok/s en decode C=1 y 251,17 tok/s sumados en C=4 con MTP-7.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-BVT22-2.42bpw-TP2-FLARE (este) | no disponible | no disponible (KV de 5,67M tokens en 2× RTX PRO 6000) | MIT | Hugging Face, solo motor Flare en `gb202` |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | MIT | Hugging Face, ecosistema estándar |
| Otras conversiones cuantizadas del mismo base | no disponible | no disponible | MIT | no disponible |

No se dispone en la información proporcionada de datos de parámetros ni benchmarks de modelos alternativos de la misma categoría para una comparación cuantitativa.

## Limitaciones y advertencias

- Conversión cuantizada a 2,42 bpw: no es sin pérdida; el autor reporta KL medio de 0,0434 nats y degradación notable en `code` (Top-1 85,94%) y `chat` (90,63%).
- Formato propietario Flare: incompatible con Transformers, vLLM, SGLang y llama.cpp; solo se ejecuta con el motor Flare y la revisión `gb202`.
- Dependencia estricta de hardware: requiere 2× RTX PRO 6000 Blackwell con PCIe P2P, driver 595+ y CUDA 13.2; no hay alternativa en GPUs de consumo.
- Requisitos de host muy elevados: 256 GiB de RAM mínimo y 364,74 GiB de NVMe.
- Research preview de la comunidad: 0 descargas y 0 likes en el momento de la consulta; sin validación externa independiente.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingüe.
- Riesgo de alucinación y sesgos: no evaluados en la model card; las métricas KL y Top-1 no sustituyen una evaluación de seguridad o factualidad.
- Licencia MIT del base y del paquete, pero el uso comercial en producción queda condicionado por la madurez del formato y del motor Flare.
- El rendimiento varía con driver, topología de interconexión y carga de trabajo, según advierte el propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eidonix/DeepSeek-V4.1-Flash-1214-BVT22-2.42bpw-TP2-FLARE
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Revisión del base citada: `1589ebaad349c28fa53ee02584ff0b48c1728522`
- SHA-256 del `model.safetensors` de desarrollo: `3f986c49a68ffca9c34534221a57dd39578f2ceef55577da7eff8c144302eff4`
