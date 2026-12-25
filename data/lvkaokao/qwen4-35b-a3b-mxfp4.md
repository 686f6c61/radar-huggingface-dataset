# lvkaokao/Qwen4-35B-A3B-MXFP4

## Resumen

Qwen4-35B-A3B-MXFP4 es un checkpoint cuantizado del modelo multimodal Qwen4-35B-A3B de Qwen (Alibaba), publicado por el usuario lvkaokao. Se trata de un modelo de arquitectura MoE (mixture-of-experts) con atención híbrida lineal/completa, orientado a generación de texto y tareas image-text-to-text, aunque esta variante se ha evaluado únicamente en tareas de texto.

El checkpoint se ha generado mediante cuantización RTN model-free con Intel neural-compressor (AutoRound) en formato compressed-tensors de precisión mixta: los expertos enrutados del MoE se almacenan en MXFP4 con escalas E8M0 por grupo de 32 pesos y la tabla de embeddings n-grama PLE en MXFP8, mientras que el resto de módulos permanecen en BF16. El objetivo declarado es replicar la asignación de precisión del checkpoint de referencia nvidia/Qwen4-35B-A3B-NVFP4 (NVFP4 para expertos y FP8 para PLE), adaptándola al formato MXFP.

Es relevante porque muestra el primer pipeline reproducible de cuantización ON-PAR MXFP4/MXFP8 sobre la arquitectura Qwen4 MoE y porque los artefactos publicados (auditoría de módulos, parches para vLLM) permiten reproducir el despliegue en GPUs Blackwell sm120. Conviene señalar que el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y que el propio autor advierte de que vLLM 0.36.0 estándar no carga correctamente los pesos PLE MXFP8 sin parches.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (MoE multimodal con atención híbrida lineal/completa y embedding PLE de n-gramas) |
| Parametros totales | 40.717.134.483 (según metadatos del Hub) |
| Parametros activos | aproximadamente 3B (según el nombre del modelo; no disponible dato exacto) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (W4A4 declarado; W4A16 en la práctica con Marlin) para expertos enrutados; MXFP8 para PLE n-gram embedding; BF16 para módulos protegidos |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (33 shards, 46,5 GB en disco, 63.720 tensores) |

Detalle de la cobertura de cuantización (formato de exportación compressed-tensors, `mixed-precision`, `quantization_status=compressed`):

| Grupo | Formato | Especificación | Módulos objetivo | Recuento |
|---|---|---|---|---|
| group_0 | mxfp8-quantized | pesos float 8 bits simétricos, group_size=32, escalas E8M0 uint8; activaciones 8 bits dinámicas (group_size=32) | `model.language_model.layers.1.ple.ple_embedding.ngram_embedding.shard_{0..127}` | 128 shards `float8_e4m3fn` + 128 `weight_scale` |
| group_1 | mxfp4-pack-quantized | pesos float 4 bits simétricos, group_size=32, escalas E8M0 uint8; activaciones 4 bits dinámicas (group_size=32) | `Linear`, `RoutedExperts` (con la lista de ignore BF16) | 30.720 `weight_packed` (U8) + 30.720 `weight_scale` (U8) en los 40 bloques de expertos `mlp.experts.{i}.{gate,up,down}_proj` |
| ignore (BF16) | BF16 | sin cuantizar | 1.577 entradas: `lm_head`, `embed_tokens`, `hyper_connection`, `linear_attn`, `self_attn`, `indexer`, `mlp.gate$`, `shared_expert`, `ple.conv1d`, `ple.key_proj`, `ple.value_proj`, `visual`, `mtp` | verificados `all_bf16=true` |

## Arquitectura y entrenamiento

La arquitectura del modelo base es `Qwen4MoeForConditionalGeneration`, un transformer multimodal con mezcla de expertos, atención híbrida lineal/completa y una tabla de embeddings PLE de n-gramas. Esta ficha corresponde a un checkpoint cuantizado, no a un entrenamiento nuevo: los pesos provienen de `Qwen/Qwen4-35B-A3B` (revisión `main`, snapshot local `c93e56b88723044caa5fb44d752795e41f7a0cc8`) y se procesan con Intel `inc-quant` mediante AutoRound en modo RTN model-free, sin calibración basada en datos de activación.

El proceso de cuantización mapea la asignación de precisión del checkpoint de referencia `nvidia/Qwen4-35B-A3B-NVFP4`: NVFP4 → MXFP4 para los expertos enrutados, FP8 → MXFP8 para la tabla n-grama PLE y BF16 → BF16 para los módulos protegidos. La auditoría independiente contra la referencia dio `missing_count=0` y `extra_count=0` para ambos grupos, y la auditoría `inc-quant audit` devolvió `status="passed"`, `issues=[]`. El mejor candidato registrado es `onpar-mxfp4-experts-mxfp8-ple--92f8284e39c7`, con huella de checkpoint `9633976b254a9593dade55d7fc29dbd1b7774198f9cfefbfe01ccc4d5c6fd57f`. No se dispone de datos sobre composición del dataset de entrenamiento del modelo base, RLHF, DPO ni número de tokens vistos.

Desviaciones conocidas frente a la referencia: el PLE `ngram_embedding` usa MXFP8 con escalas E8M0 por grupo (group_size=32), mientras que NVIDIA usa FP8 E4M3 con una única escala global compartida entre los 128 shards; los expertos usan MXFP4 con group_size=32 en lugar de NVFP4 con group_size=16. Aunque `group_1` declara activaciones 4 bits dinámicas en papel, en la GPU de evaluación vLLM cayó a ejecución Marlin solo de pesos (`MarlinExperts [w=mxfp4, a=none]`, W4A16 con activaciones BF16).

## Capacidades

- Generación de texto en modo decoder-only, con soporte de pipeline `text-generation`.
- Capacidades multimodales declaradas en el modelo base (`image-text-to-text`, módulo `visual` presente y protegido en BF16), aunque la evaluación publicada se limita a tareas de texto.
- Razonamiento y matemáticas: no disponible información específica sobre soporte de modo «thinking» ni etiquetas think.
- Generación de código y tool calling: no disponible información explícita.
- Soporte de agentes y razonamiento multi-paso: no disponible información explícita.
- Capacidades multilingües: no disponible; la lista de idiomas no se ha declarado en el repositorio.
- Capacidad especial de arquitectura: tabla de embeddings PLE de n-gramas (128 shards) cuantizada en MXFP8 y ejecutada mediante silicio de dequantización en runtime.
- Carga con `trust_remote_code=False`: el tokenizador carga sin código remoto, verificado en los logs del job y en la auditoría del checkpoint.

## Casos de uso

- Evaluación experimental de cuantización MXFP4/MXFP8: útil como caso de estudio reproducible para investigar la pérdida de precisión de MXFP4 group_size=32 frente a NVFP4 group_size=16 en modelos MoE, con artefactos de auditoría y recetas incluidas.
- Despliegue en GPUs Blackwell sm120: el checkpoint se validó en 2 × NVIDIA RTX PRO 6000 Blackwell Server Edition y es adecuado para entornos que quieran explotar ejecución Marlin MXFP4 sobre esa generación de hardware.
- Servicio de generación de texto con vLLM: sirve como checkpoint de texto en servidores vLLM 0.36.0 tras aplicar los parches de `patches/`, con el objetivo de reducir el tamaño en Memoria frente al BF16 (46,5 GB en disco frente a los pesos completos).
- Investigación sobre embeddings dispersos PLE: al mantener la tabla n-grama PLE cuantizada en MXFP8, es un punto de partida para estudiar el impacto de la cuantización de embeddings de n-gramas en modelos con contexto extendido.
- Reproducción de pipelines de cuantización con Intel neural-compressor: los comandos de instalación (`auto-round==0.17.0`, `compressed-tensors==0.20.1`, `vllm==0.36.0`) y las versiones del entorno permiten replicar el flujo de trabajo en otros modelos MoE.
- Integración como modelo base multimodal experimental: el módulo `visual` conservado en BF16 permite evaluar tareas image-text-to-text en pipelines que requieran cargar la arquitectura completa, siempre que el servidor soporte el formato compressed-tensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio cita una evaluación con `lm-eval==0.4.13` en tareas solo de texto, pero no incluye cifras concretas de MMLU, HumanEval, GSM8K ni otros conjuntos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint ocupa 46.503.304.856 bytes (unos 43,3 GiB) en disco repartidos en 33 shards safetensors, más overhead de ejecución en runtime (dequantización de PLE a BF16).
- Hardware de referencia empleado en la generación y evaluación: 2 × NVIDIA RTX PRO 6000 Blackwell Server Edition (compute capability 12.0 / sm120), con un contenedor basado en `runpod/pytorch:3.1.1-cu1320-torch2150-ubuntu2404` y Python 3.12.3.
- GPUs recomendadas: GPU Blackwell sm120 para ejecución Marlin MXFP4 con 48 GB o más por dispositivo; no se ha validado en A100, H100 ni RTX 4090 en la información disponible.
- Cabe en GPU de consumo: no disponible; no hay datos de pruebas en GPUs de consumo y el tamaño de pesos cuantizados excede la VRAM típica de 24 GB sin cuantización adicional.
- Opciones de despliegue: vLLM 0.36.0 con los parches de `patches/` aplicados obligatoriamente; llama.cpp, Ollama, TGI y otras opciones no disponibles o no verificadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lvkaokao/Qwen4-35B-A3B-MXFP4 | 40,7B (MoE, ~3B activos) | no disponible | sin benchmarks; audita ON-PAR frente a NVFP4 | apache-2.0 | Hugging Face, 0 descargas |
| nvidia/Qwen4-35B-A3B-NVFP4 | 40,7B (mismo base) | no disponible | referencia de precisión usada en el mapeo ON-PAR | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B | 40,7B (mismo base) | no disponible | modelo base sin cuantizar | apache-2.0 (según metadatos del repo) | Hugging Face |

Diferencias clave frente a la referencia NVIDIA: la cuantización NVFP4 usa group_size=16 y FP8 con lista global para PLE, mientras que este checkpoint usa MXFP4 con group_size=32 y MXFP8 con escalas por grupo. Los dos checkpoints cubren los mismos módulos cuantizados (40 módulos NVFP4 + 1 módulo FP8 = 41 módulos) según la auditoría.

## Limitaciones y advertencias

- vLLM 0.36.0 estándar no soporta la carga de pesos `mxfp8-quantized` de la tabla PLE `ngram_embedding`: cae a BF16 sin cuantizar y descarta los tensores `weight_scale` de shard. Es obligatorio aplicar los parches de `patches/` para un despliegue correcto.
- La ejecución observada en GPU es W4A16 (Marlin), no W4A4 como declara el grupo `group_1`; las activaciones se mantienen en BF16, por lo que no se obtiene la ventaja de throughput esperada de MXFP4 con activaciones de 4 bits.
- El modelo base es multimodal, pero este checkpoint solo se ha evaluado en tareas de texto; el comportamiento en visión no está verificado.
- Licencia apache-2.0: uso comercial permitido bajo las condiciones de la Apache License 2.0, aunque conviene revisar si el modelo base añade restricciones adicionales no recogidas en la model card.
- No se han publicado cifras de determinación de rendimiento ni listas de idiomas; el riesgo de alucinación y sesgos del modelo base no está caracterizado en este checkpoint.
- Repositorio sin adopción (0 descargas, 0 likes) y creado el 2026-12-25, por lo que no existe evidencia comunitaria de estabilidad en producción.
- La lista de ignore BF16 tiene 1.577 entradas: si un pipeline de inferencia no reconoce alguno de esos nombres de módulo, el modelo no cargará o ejecutará en BF16 las partes cuantizadas.

## Enlaces

- Hugging Face: https://huggingface.co/lvkaokao/Qwen4-35B-A3B-MXFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint de referencia: https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4
- Repositorio de neural-compressor: https://github.com/intel/neural-compressor.git (rama `feat/inc-auto-quant`, commit base `978d90f`)
- Paper o blog del modelo base: no disponible
- Demos: no disponibles
