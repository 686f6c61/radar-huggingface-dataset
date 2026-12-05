# carlid/Sparkles

## Resumen

Sparkles es un conjunto de checkpoints cuantizados del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario carlid en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una distribución de pesos pre-cuantizados en formato propietario `Q4GB10` (v1), diseñada específicamente para el motor de inferencia Blackwell CUDA 13.5 y servidor OpenAI `devteapot/Sparkles`, orientado a ejecutarse en hardware NVIDIA DGX Spark (GB10, arquitectura sm_121a, 128 GB de memoria unificada LPDDR5X). El modelo base es un transformer MoE de Qwen con 35B parámetros totales y 3B activos.

La relevancia de esta ficha radica en que Sparkles propone una receta de cuantización mixta (NVFP4 + FP8_ROW + BF16) que reduce el tráfico de DRAM por token a 2,41 GB, frente a los 5,27–5,71 GB de otros checkpoints externos que solo cuantizan los expertos MoE enrutados. Incluye tres recetas (B+, B y C) con distintos equilibrios entre calidad, velocidad y consumo de memoria, y una tabla PLE (n-gram) de 20,48B parámetros que se carga de forma externa.

El modelo está pensado para despliegues de un solo nodo con contexto muy largo (hasta 1M tokens verificados), decodificación especulativa con MTP y DFlash2, y serving concurrente (c1 a c32). La licencia es Apache 2.0 y el repositorio ocupa 42,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4) con GDN, QSA, Hyper-Connections y capa MTP integrada |
| Parametros totales | 35B (modelo base); 20,48B adicionales en tabla PLE externa |
| Parametros activos | 3B (modelo base, segun nombre A3B); 1,01B en expertos enrutados |
| Longitud de contexto | Hasta 1M tokens (verificado con needle real); serving paginado a 1,44M |
| Tipos de cuantizacion | NVFP4, FP8_ROW, BF16, F32; formato propietario Q4GB10 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Q4GB10 (single-file); pesos base en safetensors; PLE en binario FP8 opcional |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos. La arquitectura incorpora GDN (probablemente Gated Delta Network o similar) con estado recurrente de 30 capas, módulos QSA (atención con proyecciones q/k/v/o), Hyper-Connections con enrutamiento residual de 4 flujos, expertos compartidos siempre activos y una capa MTP (Multi-Token Prediction) integrada de 858,6M parámetros para decodificación especulativa. Los pesos originales están en safetensors; Sparkles los reempaqueta en un único archivo Q4GB10.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en el modelo base, ya que la model card de Sparkles no lo detalla. La innovación técnica principal de esta distribución es la receta de cuantización mixta: los expertos enrutados (32,21B) se cuantizan en NVFP4 con escalas UE4M3 por bloques de 16; las proyecciones críticas para la calidad (GDN in_proj_qkv, QSA k_proj/v_proj, expertos compartidos, Hyper-Connections y lm_head) se mantienen en FP8_ROW; y los controles, routers, normas y embeddings de tokens permanecen en BF16/F32. Además, el motor incorpora decodificación especulativa DFlash2 con latencia de draft de 1,56 ms, indexer FP8 en línea y KV cache en NVFP4 o FP8.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto de hasta 1M tokens.
- Razonamiento matemático y generación de código (verificado en benchmarks internos con prompts de math y code).
- Decodificación especulativa mediante capa MTP integrada (mtp=0 / mtp=1) y DFlash2.
- Serving concurrente por lotes (c1 hasta c32) con paridad verificada 12/12 en serving.
- Soporte de KV cache en NVFP4 (`--kv-nvfp4`) y FP8 (`--kv-fp8`), con reducción de KL del 21,1% frente a FP8.
- Carga externa de tabla PLE n-gram de 20,48B parámetros vía `--ple-dir` o `--ple-fp8-file` (carga en caliente de ~2,8 s).
- Compatibilidad con servidor OpenAI (`devteapot/Sparkles`), lo que habilita integración con clientes compatibles con la API de OpenAI.
- No se documentan capacidades de visión, audio ni tool calling explícito en la información disponible.

## Casos de uso

- Serving de contexto largo en un solo nodo DGX Spark: el modelo permite atender peticiones con hasta 1M tokens reales verificados, adecuado para análisis de documentos extensos, auditoría de código o resumen de corpus completos sin fragmentación.
- Inferencia concurrente en producción: con soporte de c1 a c32 y un pico de 56,23 GB en serving paginado a 1,44M, se puede desplegar un endpoint OpenAI-compatible para múltiples usuarios simultáneos en hardware GB10.
- Generación de código asistida: los benchmarks internos reportan 142,6 tok/s en prompts de código con DFlash2, lo que lo hace viable para autocompletado y revisión de código en entornos de desarrollo.
- Razonamiento matemático interactivo: con 163,3 tok/s en prompts de math y decodificación especulativa, puede emplearse en tutores o asistentes de resolución de problemas paso a paso.
- Prototipado de agentes con contexto masivo: la ventana de 1M tokens y el serving paginado permiten mantener historiales de agente largos y memorias de trabajo extensas sin truncamiento.
- Evaluación de recetas de cuantización: las tres recetas (B+, B, C) con métricas de KL y ΔNLL permiten a investigadores comparar el impacto de distintas estrategias de cuantización mixta sobre la calidad del modelo base.
- Despliegue en entornos con memoria unificada limitada: la carga de PLE en FP8 ahorra 20 GiB de RAM unificada con paridad 0.000e+00, útil en nodos GB10 con cargas concurrentes.

## Benchmarks y rendimiento

Los datos disponibles son mediciones internas del autor en DGX Spark (GB10, CUDA 13.5), no benchmarks estándar de la comunidad. Se presentan a continuación.

| Metrica | Recipe B+ | Recipe B | Recipe C |
|---|---:|---:|---:|
| Decode c1 mtp=0 (tok/s) | 78,4 | 86,7 | 70,0 |
| Decode c1 NVFP4+BF16 (tok/s) | 79,4 | — | — |
| Decode c1 mtp=1 DFlash2 (tok/s) | 97,3 | 108,8 | 97,2 |
| Decode c1 DFlash2 media (tok/s) | 147,9–150,0 | — | — |
| Decode JSON (tok/s) | 291,8 | — | — |
| Decode c32 (tok/s) | 585,1 | 585,1 | — |
| Prefill 32K (tok/s) | 6.771 | — | — |
| Prefill 1M (tok/s) | 5.850 | — | — |
| Pico GPU c1 (GB) | 43,6 | 43,3 | 66,4 |
| Pico GPU 1M CLI (GB) | 52,1 | — | — |
| Pico GPU 1,44M paged (GB) | 56,23 | — | — |
| Pico GPU c32 (GB) | 48,45 | 47,24 | — |
| KL divergencia | no disponible | no disponible | 0,121 |
| ΔNLL | no disponible | no disponible | +0,0088 |

Verificaciones reportadas: 11/11 paridad de motor, 12/12 paridad de serving, 14/14 paridad de tokenizer, 14/14 E2E en servidor en vivo, needles exactos 7/7 + 128K + 256K + 512K + 1M real, 0/6 diffs SWITCH vs eager, y 100% PASS en gate de estrés opencode v2.4.5 (burst c32, 128K c8, 256K c4, 1M c1). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 43,3–43,6 GB en c1 para recetas B y B+; 66,4 GB para receta C (PLE en BF16). En serving paginado a 1,44M se alcanzan 56,23 GB.
- GPU recomendada: NVIDIA DGX Spark (GB10, sm_121a, 128 GB memoria unificada LPDDR5X). El motor requiere CUDA 13.5 y arquitectura Blackwell.
- No cabe en GPU de consumo convencional (RTX 4090 con 24 GB) por el tamaño del checkpoint y el pico de memoria; requiere hardware Blackwell con memoria unificada.
- Opciones de despliegue: motor propietario `devteapot/Sparkles` con servidor OpenAI-compatible; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 6.771 tok/s a 32K y 5.850 tok/s a 1M; decode de 78,4–150 tok/s en c1 según configuración; 585,1 tok/s en c32; draft DFlash2 de 1,56 ms.
- Carga de PLE en FP8: ~2,8 s en caliente, ahorro de 20 GiB de RAM unificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sparkles (Recipe B+) | 35B (3B activos) + 20,48B PLE | 1M | NVFP4 + FP8_ROW + BF16 | Apache 2.0 | Hugging Face (carlid/Sparkles) |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B (3B activos) | no disponible | Solo expertos MoE en NVFP4, resto BF16 | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | 35B (3B activos) | no disponible | FP8 | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B (3B activos) | no disponible | BF16 | no disponible | Hugging Face |

La ventaja declarada de Sparkles frente a RadixArk y Qwen FP8 es la reducción del tráfico de DRAM por token (2,41 GB frente a 5,27–5,71 GB) gracias a la cuantización de todas las proyecciones intensivas en ancho de banda, manteniendo FP8_ROW en las tres rutas críticas para la calidad. No se dispone de comparativas de benchmarks estándar entre estos modelos.

## Limitaciones y advertencias

- El modelo está atado a hardware específico (NVIDIA DGX Spark GB10, sm_121a) y a un motor propietario (`devteapot/Sparkles`); no es portable a otras GPU o runtimes sin reempaquetado.
- El formato Q4GB10 es propietario y no estándar; no es compatible con vLLM, llama.cpp, Ollama ni TGI según la información disponible.
- No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K), por lo que la calidad relativa frente al modelo base no está validada de forma independiente.
- La receta C reporta KL=0,121 y ΔNLL=+0,0088, lo que indica una degradación medible aunque pequeña; las recetas B y B+ no reportan métricas de divergencia.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay validación de la comunidad ni informes independientes.
- No se documentan sesgos conocidos, riesgos de alucinación específicos ni limitaciones idiomáticas del modelo base en la información proporcionada.
- La tabla PLE externa de 20,48B parámetros debe gestionarse por separado (`--ple-dir` o `--ple-fp8-file`); una configuración incorrecta puede consumir 20 GiB adicionales de RAM unificada.
- Aunque la licencia es Apache 2.0, el uso comercial está sujeto a las condiciones del modelo base Qwen4-35B-A3B, cuya licencia específica no se detalla en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/carlid/Sparkles
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del motor: https://github.com/devteapot/Sparkles
- Checkpoint alternativo NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Checkpoint alternativo FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
