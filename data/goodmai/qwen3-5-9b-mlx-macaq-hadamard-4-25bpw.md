# goodmai/Qwen3.5-9B-MLX-MACaQ-Hadamard-4.25bpw

## Resumen

Este repositorio es un espejo no modificado del checkpoint `hermitdave/Qwen3.5-9B-MLX-MACaQ-Hadamard-4.25bpw`, una cuantizacion W4A16 en formato MXFP4 del modelo base Qwen/Qwen3.5-9B, empaquetada especificamente para MLX y Apple Silicon. El autor original del metodo de cuantizacion es el equipo de Huawei CSL (paper MACaQ, arXiv:2611.10649), y el artefacto aqui publicado lo distribuye el usuario `goodmai` bajo licencia Apache 2.0. El checkpoint es solo texto: no incluye la torre de vision, la cabeza MTP ni el `lm_head` cuantizado.

La relevancia de esta ficha es doble. Por un lado, documenta una tecnica de cuantizacion de 4 bits (W4A16) que aplica una rotacion Walsh-Hadamard ortonormal de 32 bloques sobre los pesos antes de codificarlos en MXFP4, con escalas D1 por canal de entrada calculadas online. Por otro lado, sirve como ejemplo de artefacto que requiere `trust_remote_code=True` de forma obligatoria: los pesos estan transformados y sin el cargador `macaq_model.py` la inferencia produce salida incoherente.

El modelo base Qwen3.5-9B es un transformer denso de la familia Qwen3.5, con 32 capas, hidden size 4096 e intermediate 12288. Este checkpoint concreto ocupa 7.75 GB en disco (7.22 GiB) y declara 3.117.591.552 parametros reales en safetensors, aunque la model card habla de 8.96B parametros logicos (la discrepancia se explica porque el `lm_head`, embeddings, normas y la torre de vision no estan cuantizados y algunos no se incluyen). La longitud de contexto no se especifica en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer denso, solo texto) |
| Parametros totales | 3.117.591.552 (safetensors); 8.96B logicos segun model card |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 W4A16, 4 bits con escalas E8M0 por bloque de 32 pesos, group_size=32; 4.25 bpw medidos en las capas MXFP4; 6.92 bpw global sobre 8.96B parametros logicos |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), requiere `macaq_model.py` y `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 32 capas con hidden size 4096 e intermediate 12288, etiquetado como `qwen3_5`. Este checkpoint no reentrena el modelo: aplica una cuantizacion post-entrenamiento sobre 248 proyecciones lineales del decoder. Para cada lineal `y = x Wᵀ`, se almacenan codigos de `W' = (W / t) B`, donde `t` es una escala D1 por canal de entrada (alpha = 1.0, en bf16) y `B` es la transformada Walsh-Hadamard ortonormal de 32 bloques. En inferencia se calcula `y = ((x * t) B) W'ᵀ`, con escalado y rotacion de activaciones en linea en bf16 (W4A16, no W4A4).

El objetivo de cuantizacion es el error de salida ponderado por la Hessiana con ridge de 1.0. Los exponentes se criban sobre offsets (-1, 0, 1) y los codigos E2M1 se refinan con 256 barridos greedy de flip. La calibracion usa 65.536 tokens de entrenamiento de WikiText-2 (secuencia 512, batch 8) y la construccion completa tardo aproximadamente 75 minutos en un M3 Max. El `lm_head`, los embeddings, las normas y la torre de vision no se cuantizan; la torre de vision directamente no se incluye. No hay datos de RLHF, DPO ni composicion del dataset de preentrenamiento en la informacion proporcionada.

## Capacidades

- Generacion de texto autoregresiva en modo solo texto (la torre de vision no se distribuye en este checkpoint).
- Razonamiento y conversacion multi-turno, heredados del modelo base Qwen3.5-9B.
- Generacion de codigo y matematicas: capacidad esperable del modelo base, aunque no se aportan benchmarks especificos en la informacion disponible.
- No se documenta soporte de tool calling ni function calling en la model card de esta cuantizacion.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No incluye cabeza MTP (multi-token prediction): la model card indica explicitamente dejar `mtp_enabled: false`. Se probo una cabeza MTP de 4 bits injertada desde RCO 4.63 y se rechazo (aceptacion en profundidad 1 de 17/237 = 7.2%, 0/17 en profundidad 2, y caida de TPS de 47.9 a 38.3).
- No incluye modo thinking documentado ni capacidades de audio.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint esta empaquetado para MLX y ocupa 7.75 GB en disco, por lo que encaja en Macs con 16 GB o mas de memoria unificada. Se usaria con `mlx_lm.generate` o `basalt run` para prototipado offline sin GPU dedicada.
- Evaluacion de tecnicas de cuantizacion: util para investigadores que quieran reproducir o comparar el metodo MACaQ con rotacion Hadamard frente a cuantizaciones MXFP4 sin rotar, usando el harness `eval_quality_table.py` descrito en la model card.
- Generacion de texto en aplicaciones de escritorio: al ser un artefacto de 7.75 GB con decodificacion de ~50 tok/s en M3 Max, es adecuado para asistentes de escritura, resumen o chat integrados en apps nativas de macOS.
- Servicio de chat ligero con oMLX: la model card documenta el despliegue mediante `BatchedEngine` de oMLX con 7.44 GB reales de memoria y chat completions coherentes, lo que permite montar un endpoint local para equipos pequenos.
- Fine-tuning o experimentacion sobre el modelo base: al estar bajo Apache 2.0 y derivar de Qwen3.5-9B, se puede usar como punto de partida para tareas de texto, aunque la cuantizacion complica el reentrenamiento directo.
- Docencia y formacion: sirve para ilustrar en clase como una rotacion ortonormal y escalas por canal afectan a la fidelidad de una cuantizacion de 4 bits, con metricas concretas de PPL, KL y top-1.
- Comparativa de fidelidad frente a velocidad: util para decidir entre este checkpoint (opcion de fidelidad) y RCO 4.63 (opcion de velocidad) segun el requisito de calidad por token.

## Benchmarks y rendimiento

Fidelidad medida en Apple M3 Max (64 GB), MLX 0.32.3, mlx-lm 0.32.2, harness `eval_quality_table.py` con 8 filas identicas de WikiText-2 de 256 tokens y profesor BF16 de solo texto:

| Modelo | PPL | dPPL | KL ↓ | top-1 ↑ |
|---|---:|---:|---:|---:|
| BF16 | 10.2617 | — | — | — |
| Este quant | 10.4865 | +0.2247 | 0.0284 | 91.37% |
| RCO 4.63 (mtp4) | 10.6043 | +0.3426 | 0.0397 | 89.46% |
| MACaQ 4.25 sin rotar (sesion anterior) | 10.5345 | +0.2728 | 0.0388 | 88.82% |

Una ejecucion separada con `eval_ppl.py` (32 x 512 tokens contiguos de WikiText-2) dio 8.7089 ± 0.1829 para este quant frente a 8.5607 ± 0.1799 para BF16. La model card advierte que las PPL absolutas no son comparables entre harnesses y que la fila de RCO no tiene la misma cobertura de parametros (RCO cuantiza `lm_head`, embeddings y vision; este artefacto los mantiene en BF16).

Throughput con prosa natural de WikiText-2, prompt de 988 tokens, 256 tokens generados, greedy, una sola ejecucion por celda (±10% de variacion entre sesiones):

| Runtime | Modelo | Prompt tok/s | Decode tok/s | Memoria pico |
|---|---|---:|---:|---:|
| mlx-lm | Este quant | 665.2 | 50.0 | 9.04 GB |
| mlx-lm | RCO 4.63 (mtp4) | 738.9 | 64.2 | 6.38 GB |
| oMLX | Este quant | — | 41–49 | 7.44 GB reales |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 9.04 GB de pico en mlx-lm y 7.44 GB reales en oMLX para el checkpoint cargado; el repo pesa 7.75 GB en disco.
- GPU recomendadas: Apple Silicon exclusivamente (MLX). Validado en Apple M3 Max de 64 GB. No hay soporte documentado para CUDA, ROCm ni otras plataformas en la informacion disponible.
- Cabe en GPU de consumo: si, en cualquier Mac con memoria unificada de 16 GB o mas; encaja con holgura en configuraciones de 32 GB y 64 GB.
- Opciones de despliegue: mlx-lm (`mlx_lm.load` con `trust_remote_code=True`, `mlx_lm.generate`), oMLX con el motor LLM (no el VLM, que ignora `model_file`), y Basalt (`basalt run`, `basalt serve`).
- Latencia y throughput: 665.2 tok/s de prefill y 50.0 tok/s de decodificacion en mlx-lm sobre M3 Max; 41–49 tok/s en oMLX. El prefill esta saturado por ancho de banda; la decodificacion es donde se nota el coste de la rotacion online y la ausencia de tensor cores FP4 en GPUs de Apple.
- Carga estandar: `mlx_lm.load(path, trust_remote_code=True)` dio salida greedy coherente a 55.6 tok/s con 7.88 GB de pico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL (WikiText-2, harness propio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este quant (MACaQ Hadamard 4.25 bpw) | 3.117.591.552 reales / 8.96B logicos | no disponible | 10.4865 | apache-2.0 | MLX, requiere `trust_remote_code` |
| RCO 4.63 (mtp4) | no disponible | no disponible | 10.6043 | no disponible | MLX |
| MACaQ 4.25 sin rotar | no disponible | no disponible | 10.5345 | no disponible | MLX |
| Qwen3.5-9B BF16 (profesor) | 8.96B logicos | no disponible | 10.2617 | apache-2.0 (modelo base) | safetensors BF16 |

Las tres alternativas comparten el mismo modelo base y solo se diferencian en el esquema de cuantizacion y el empaquetado. La comparativa con RCO no es de igual cobertura de parametros, segun advierte la propia model card.

## Limitaciones y advertencias

- Requiere `trust_remote_code=True` de forma obligatoria: los pesos estan transformados y sin `macaq_model.py` la carga estandar produce basura. El marcador de config hace que los cargadores estandar rechacen el checkpoint en lugar de devolver salida silenciosamente incorrecta.
- Solo texto: la torre de vision no se distribuye y el modelo no procesa imagenes.
- Sin cabeza MTP: dejar `mtp_enabled: false`. El injerto probado desde RCO 4.63 fue rechazado por baja aceptacion (7.2% en profundidad 1) y caida de throughput.
- Es la opcion de fidelidad, no de velocidad: la rotacion online y el escalado anaden trabajo por lineal y no hay tensor cores FP4 en GPUs de Apple, con decodificacion de ~50 tok/s frente a 64.2 tok/s de RCO 4.63.
- La comparativa de calidad con RCO no es de igual cobertura de parametros; la fila de MACaQ sin rotar proviene de una sesion anterior con otro checkpoint profesor y solo sirve como orientacion.
- Las metricas de throughput son de una sola ejecucion por celda, con ±10% de variacion esperada entre sesiones.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; se heredan del modelo base Qwen3.5-9B.
- Idiomas soportados y longitud de contexto: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el artefacto depende de codigo remoto (`macaq_model.py`) que conviene auditar antes de desplegar en produccion.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y es un espejo no modificado de otro autor; conviene verificar la integridad de los pesos frente al repositorio original.

## Enlaces

- Hugging Face (este espejo): https://huggingface.co/goodmai/Qwen3.5-9B-MLX-MACaQ-Hadamard-4.25bpw
- Repositorio original: https://huggingface.co/hermitdave/Qwen3.5-9B-MLX-MACaQ-Hadamard-4.25bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper MACaQ: https://arxiv.org/abs/2611.10649
- Repositorio MACaQ (Huawei CSL): https://github.com/huawei-csl/MACaQ
- Implementacion MLX de MACaQ (rama `feat/hadamard`): https://github.com/hermitdave/macaq-mlx
