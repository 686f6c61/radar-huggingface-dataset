# local-inference-lab/DeepSeek-V4.1-Flash-1017-TrellisMX-2.35bpw-FLARE

## Resumen

DeepSeek-V4.1-Flash-1017-TrellisMX-2.35bpw-FLARE es un paquete de inferencia cuantizado, publicado por local-inference-lab, que comprime el modelo multimodal DeepSeek-V4.1-Flash-1017 de deepseek-ai a 2,350 bits por peso (2,389 bpw con escalas CSF sin pérdida) mediante el formato Hybrid TrellisMX y cuantización con destilación consciente de cuantización de rango completo (QAD-v5). El modelo base es un sistema MoE con 384 expertos por capa y capacidades de visión nativas, sin poda de expertos.

El repositorio no publica checkpoints crudos ni scripts de cuantización: es un paquete runtime firmado en formato Flare, el runtime de inferencia nativo de NVIDIA escrito en Rust (sin Python ni compilación en runtime). Esto implica que Transformers, vLLM, SGLang y llama.cpp no pueden cargar este formato; solo Flare (v0.6.0 de hyperflare-inference) lo sirve. Está diseñado para ejecutarse en dos GPUs NVIDIA Blackwell SM120 de 96 GB (2× RTX PRO 6000) con paralelismo tensorial TP=2 y visión multimodal completamente habilitada.

Su relevancia radica en lograr servir el modelo completo con contexto de 1.048.576 tokens y encoder de visión en solo 2 GPUs de 96 GB, con métricas de divergencia Kullback-Leibler (KLD) verificadas en FP64 frente a los logits del profesor publicados en B200, mejorando los resultados de configuraciones previas de 2,25 bpw.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (384 expertos por capa, sin poda), encoder de visión DeepSeek-V4.1 con alineador espacial |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (límite de contexto); pool de KV de 11,2 GiB (6.670.080 tokens KV) en 2× 96 GB |
| Tipos de cuantizacion | Hybrid TrellisMX 2,350 bpw (2,389 bpw con escalas CSF inline sin pérdida); formatos relacionados: E2M1, E4M3, MXFP8, NVFP4, FP8; QAD-v5 de rango completo |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (paquete runtime Flare firmado; sin checkpoints crudos publicados) |

## Arquitectura y entrenamiento

El modelo base, DeepSeek-V4.1-Flash-1017, es un sistema de mezcla de expertos (MoE) con 384 expertos por capa, al que este repositorio añade un encoder de visión nativo con alineador espacial para capacidades image-text-to-text. La versión cuantizada emplea Hybrid TrellisMX a 2,350 bpw con escalas de cuantización sin pérdida (CSF) inline, y una destilación consciente de cuantización de rango completo (QAD-v5) que reduce la divergencia KL respecto a los logits del profesor originales. La configuración se despliega con paralelismo tensorial TP=2 sobre GPUs Blackwell SM120.

No hay información disponible sobre el proceso de entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO). La innovación técnica destacable de este release es la combinación de cuantización extrema a ~2,35 bpw con QAD-v5, decodificación MTP (multi-token prediction) con verificación adaptativa, y soporte de visión con grafos de parches de 576 a 9.216, todo sobre el runtime Flare de NVIDIA sin binarios personalizados.

## Capacidades

- Generación de texto sobre el modelo base DeepSeek-V4.1-Flash-1017 con vocabulario de 129.280 tokens.
- Comprensión multimodal imagen-texto: encoder de visión nativo con alineador espacial, verificado end-to-end sobre el endpoint `/v1/chat/completions` de OpenAI con entradas de imagen (reconocimiento de formas, colores, OCR y razonamiento sobre gráficos de barras en 0,18 s).
- Grafos de parches de visión de 576 / 1.152 / 2.304 / 4.608 / 9.216 parches.
- Contexto extremadamente largo: hasta 1.048.576 tokens con pool de KV en GPU de 6,67 millones de tokens.
- Decodificación MTP con hasta 7 tokens borrador, verificación adaptativa y presupuesto de verificación de 64 tokens.
- Servido con API compatible con OpenAI (`/v1/chat/completions`).
- No hay información disponible sobre tool calling, agentes, ni soporte de razonamiento tipo etiquetas think.

## Casos de uso

- **Análisis de documentos con OCR y gráficos**: el encoder de visión nativo permite enviar imágenes a `/v1/chat/completions` y extraer texto (OCR), interpretar gráficos de barras y responder preguntas sobre contenido visual, con latencias de verificación de imagen en torno a 0,18 s.
- **Procesamiento de contextos muy largos**: con 1.048.576 tokens de ventana y un pool de KV de 6,67 millones de tokens en GPU, es adecuado para analizar libros completos, repositorios de código extensos o transcripts largos en una sola pasada.
- **Chat multiusuario de alto throughput**: con concurrencia máxima de 16 y 971,6 tok/s agregados en decodificación, puede servir a un equipo o a un servicio interno con varios usuarios simultáneos.
- **Prefill masivo de prompts largos**: hasta 29.241 tok/s de prefill en chunks de 5.120 tokens (modo RAM Engram), útil para RAG sobre corpora grandes donde el coste dominante es el prefill del contexto.
- **Inferencia local privada en estación de trabajo dual-GPU**: el paquete está diseñado exactamente para 2× RTX PRO 6000 Blackwell de 96 GB, permitiendo servir un modelo multimodal de gama alta sin depender de nube, con Docker y API local en el puerto 8000.
- **Caché de prefijos para plantillas de prompt repetidas**: con 32 GiB de memoria de caché de prefijos, escenarios con system prompts largos compartidos (agentes, asistentes corporativos) reducen el TTFT de forma significativa.
- **Comparación de calidad de cuantización en investigación**: las métricas KLD selladas en FP64 por dominio (código, matemáticas, multilingüe, ciencia, seguridad, contexto largo) lo hacen útil como referencia reproducible para estudios de cuantización extrema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se publican métricas de calidad de cuantización (KLD en FP64 contra los logits del profesor sellados en B200, vocabulario de 129.280):

| Configuración | KLD windows-8192 (128×8K) | Top-1 | KLD cuts-2048 (512×2K) | Top-1 | KV en GPU |
|---|---:|---:|---:|---:|---:|
| Este release (2,350 bpw + QAD-v5, TP=2 + visión) | 0,106979 | 90,34% | 0,067734 | 91,10% | 11,2 GiB · 6,67M tokens |
| Brandon Music tr3-qec-flare (2,25 bpw E2M1 puro, LoRA rank-32, TP=2) | 0,1264 | 89,51% | 0,0790 | 90,68% | 12,0 GiB · 6,77M tokens |
| Delta vs 2,25 bpw TP=2 | -15,4% | +0,83 pp | -14,3% | +0,42 pp | — |
| Referencia 3 GPUs K3 (pre-QAD) | 0,1300 | — | 0,0664 | — | 3× 96 GB |
| Referencia 4 GPUs K4 (pre-QAD) | 0,1097 | — | 0,0498 | — | 4× 96 GB |

Rendimiento de servido (2× RTX PRO 6000 Blackwell, TP=2): prefill pico de 29.241 tok/s (RAM Engram) o 27.762 tok/s (Disk Engram) con chunks de 5.120 tokens; decodificación de 341,8 tok/s por usuario con C=1 (RAM) y 971,6 tok/s agregados con C=16 (Disk).

KLD por dominio (windows-8192 / cuts-2048): longctx 0,008323 / 0,015386; chat_if 0,025032 / 0,040798; code 0,026076 / 0,035530; math 0,027297 / 0,028452; multilingual 0,028596 / 0,043045; science 0,032462 / 0,039548; safety 0,049371 / 0,05697 (tabla del autor truncada; dominios restantes no disponibles).

## Requisitos de hardware

- **Objetivo exacto del release**: 2× NVIDIA RTX PRO 6000 Blackwell de 96 GB (arquitectura SM120), con paralelismo tensorial TP=2. Uso de GPU fijo de 88,18–88,20 GiB por rank (88,85–88,87 GiB por GPU cargado).
- **RAM del host**: 70–150 GiB con modo Disk Engram; 320 GiB o más para el modo RAM Engram (prefill máximo de 29,2k tok/s).
- **Consumo de GPU para KV**: 11,2 GiB de pool de KV (6.670.080 tokens KV, 52.110 páginas, 1.577 slots de snapshot compartidos).
- **No cabe en GPUs de consumo estándar**: requiere GPUs Blackwell de 96 GB; no es viable en RTX 4090 o similares.
- **Despliegue**: exclusivamente mediante el runtime Flare (hyperflare-inference v0.6.0 de NVIDIA, Rust nativo). Contenedor público `ghcr.io/local-inference-lab/flare:release` con Docker; comando `flare run` nativo también soportado. Transformers, vLLM, SGLang, TGI y llama.cpp no pueden cargar este formato.
- **Latencia**: verificación de imagen end-to-end en 0,18 s; TTFT mejorado con RAM Engram y 32 GiB de caché de prefijos. No hay datos de latencia TTFT absoluta disponibles.

## Comparativa con modelos similares

| Modelo | Cuantización | Hardware | KLD windows-8192 | Top-1 | Visión | Licencia |
|---|---|---|---:|---:|---|---|
| Este release (TrellisMX 2,35 bpw + QAD-v5) | 2,350 bpw Hybrid TrellisMX | 2× 96 GB (TP=2) | 0,106979 | 90,34% | Sí | MIT |
| Brandon Music tr3-qec-flare | 2,25 bpw E2M1 puro + LoRA rank-32 | 2× 96 GB (TP=2) | 0,1264 | 89,51% | no disponible | no disponible |
| Referencia K3 (pre-QAD) | no disponible | 3× 96 GB | 0,1300 | — | no disponible | MIT (derivado) |
| Referencia K4 (pre-QAD) | no disponible | 4× 96 GB | 0,1097 | — | no disponible | MIT (derivado) |

Este release ofrece la mejor calidad por GPU del conjunto: supera en KLD a la referencia de 4 GPUs pre-QAD usando solo 2 GPUs, y a la baseline de 2,25 bpw en un 15,4% con visión habilitada.

## Limitaciones y advertencias

- **Formato cerrado a un runtime**: solo Flare (Rust, NVIDIA) puede cargar el paquete; no es compatible con el ecosistema habitual (Transformers, vLLM, SGLang, llama.cpp), lo que limita la portabilidad y la integración con herramientas existentes.
- **Requisito de hardware muy específico**: diseñado y verificado para 2× RTX PRO 6000 Blackwell de 96 GB (SM120); no hay garantías para otras configuraciones de GPU.
- **Checkpoints crudos no publicados**: solo se distribuye el runtime firmado en la revisión `gb202`; no se pueden re-cuantizar ni auditar los pesos directamente.
- **Cuantización extrema**: a 2,35 bpw, aunque las métricas KLD sean bajas, puede haber degradación en tareas sensibles a errores numéricos; el propio autor publica intervalos de confianza (por ejemplo, KLD windows-8192 en [0,0826, 0,1333]) que indican variabilidad.
- **Riesgo de alucinación y sesgos**: heredados del modelo base; no hay información en la model card sobre evaluaciones de seguridad o sesgos específicas.
- **Idiomas**: no disponible en la model card; el dominio `multilingual` en la evaluación KLD sugiere soporte multilingüe del modelo base, pero sin detalle.
- **Licencia**: MIT, por lo que el uso comercial del paquete cuantizado está permitido; la licencia del modelo base DeepSeek-V4.1-Flash-1017 debe verificarse por separado.
- **Visión con concurrencia limitada**: `--image-concurrency 1`, lo que restringe el procesamiento paralelo de imágenes.

## Enlaces

- Repositorio del modelo: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1017-TrellisMX-2.35bpw-FLARE
- Revisión `gb202` (rama con el runtime): https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1017-TrellisMX-2.35bpw-FLARE/tree/gb202
- README de la revisión `gb202`: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1017-TrellisMX-2.35bpw-FLARE/blob/gb202/README.md
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Logits del profesor usados en la evaluación: https://huggingface.co/brandonmusic/DeepSeek-V4.1-Flash-1017-Teacher-Logits
- Runtime upstream: https://huggingface.co/NVIDIA/hyperflare-inference
- Contenedor de inferencia: ghcr.io/local-inference-lab/flare:release
