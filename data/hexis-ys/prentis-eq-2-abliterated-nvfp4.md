# HeXis-YS/Prentis-EQ-2-abliterated-NVFP4

## Resumen

Prentis-EQ-2-abliterated-NVFP4 es una cuantizacion mixta de precision nativa en formato NVFP4 del modelo HeXis-YS/Prentis-EQ-2-abliterated, desarrollada por el usuario HeXis-YS y publicada bajo licencia Apache 2.0. Se trata de un checkpoint de aproximadamente 19.870 millones de parametros (19,87 B) construido con las herramientas llm-compressor y compressed-tensors, orientado a la inferencia eficiente en GPUs con soporte de aritmetica FP4 de NVIDIA (arquitectura Blackwell, sm_120).

El modelo base pertenece a la familia qwen3_5 y ha sido sometido a un proceso de abliteration, es decir, la eliminacion de la direccion de rechazo en el espacio de activaciones para reducir las negativas del modelo ante ciertas peticiones. La variante NVFP4 aplica una receta de cuantizacion por capas que combina pesos y activaciones en 4 bits (W4A4) para la mayor parte del MLP, FP8 para las proyecciones de atencion y el lm_head, y mantiene en BF16 los modulos visuales, ciertas proyecciones de la atencion lineal y el modulo MTP.

La relevancia de esta publicacion reside en su estrategia de proteccion por capas: reduce el checkpoint de 50,96 GiB a 21,02 GiB (un 58,8 % menos) manteniendo una perplejidad bilingue de 12,60 frente a 12,29 del modelo BF16, con una tasa de acuerdo Top-1 del 91,26 % respecto a la linea base. Es, por tanto, un ejemplo de cuantizacion agresiva con perdida controlada, pensado para servir el modelo en vLLM sobre hardware Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion completa y Gated DeltaNet (familia qwen3_5), con modulo MTP |
| Parametros totales | 19.869.895.920 (19,87 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A4 (group_size=16, escalas de grupo float8_e4m3fn) en MLP de capas 0-55; FP8 W8A8 dinamico en atencion completa, proyecciones principales de Gated DeltaNet, MLP de capas 56-63 y lm_head; BF16 en visual.*, linear_attn.{in_proj_a,in_proj_b,norm} y mtp.* |
| Idiomas soportados | no disponible (calibracion bilingue ZH/EN) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors (NVFP4/FP8), compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida qwen3_5 que combina 16 capas de atencion completa (self_attn con proyecciones q, k, v, o) con 48 capas de atencion lineal basadas en Gated DeltaNet (linear_attn con in_proj_qkv, in_proj_z, in_proj_a, in_proj_b, out_proj y norm). Incluye ademas un modulo MTP (multi-token prediction) y componentes visuales (visual.*), lo que sugiere capacidades multimodales en el modelo original.

Esta ficha corresponde a una cuantizacion, no a un entrenamiento desde cero. La receta de cuantizacion, definida en la model card, aplica NVFP4 W4A4 con group_size=16 y escalas de grupo en float8_e4m3fn a las proyecciones gate_proj, up_proj y down_proj de las capas 0 a 55, usando un observador de pesos imatrix_mse y una escala global de activacion static_minmax. Las 16 capas de atencion completa, las 48 proyecciones principales de Gated DeltaNet, el MLP de las capas 56 a 63 y el lm_head se mantienen en FP8 W8A8 dinamico con cuantizacion por canal en pesos y por token en activaciones. Los modulos visuales, las proyecciones in_proj_a, in_proj_b y norm de la atencion lineal, y el modulo MTP se conservan en BF16. La cache KV se mantiene en BF16, omitiendo deliberadamente el esquema estatico FP8. La calibracion se realizo con 512 muestras bilingues intercaladas (256 en chino con razonamiento on-policy y 256 en ingles), con max_seq_len=2048 y pipeline secuencial.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base qwen3_5, incluyendo modo de razonamiento con etiquetas think segun la nomenclatura de la familia.
- Codigo y matematicas: no se documentan evaluaciones especificas en la informacion disponible, pero la familia base las cubre de forma habitual.
- Vision: el checkpoint preserva los modulos visual.* en BF16, lo que indica soporte de entrada de imagenes si el modelo base lo ofrece.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Agentes y razonamiento multi-paso: el modulo MTP se conserva en BF16, lo que sugiere soporte de decodificacion especulativa o prediccion multi-token.
- Multilingue: la calibracion es bilingue chino/ingles; no se detalla la lista completa de idiomas.
- Modo de razonamiento: la calibracion incluye muestras on-policy thinking, lo que indica que el modelo base soporta modo thinking.
- Abliteration: el modelo base ha sido modificado para reducir rechazos, lo que afecta al comportamiento en dominios sensibles.

## Casos de uso

- Despliegue de inferencia de alto rendimiento en GPUs Blackwell: el formato NVFP4 con kernels CutlassNvFp4LinearKernel permite servir el modelo en vLLM 0.34.0 o superior con un consumo de VRAM de pesos de aproximadamente 20,5 GiB, frente a los 50,3 GiB del BF16, lo que facilita ejecutar un modelo de 19,87 B en una sola GPU de 24-32 GB.
- Servicio de chat multilingue chino/ingles: la calibracion bilingue y la preservacion de la cache KV en BF16 mantienen una perplejidad de 12,60, adecuada para conversaciones multi-turno en produccion.
- Investigacion sobre cuantizacion: la receta mixta por capas sirve como referencia reproducible para estudiar el impacto de NVFP4 en modelos hibridos con atencion lineal y completa.
- Evaluacion de abliteration: util para estudiar como se comporta un modelo abliterated tras una cuantizacion agresiva, comparando tasas de rechazo y calidad respecto al BF16.
- Prototipado de asistentes con vision: al conservar los modulos visuales en BF16, se puede usar el checkpoint para tareas de descripcion de imagenes o VQA en entornos con VRAM limitada.
- Pipelines de generacion de codigo y razonamiento: el modo thinking y el modulo MTP permiten integrar el modelo en flujos de razonamiento multi-paso con decodificacion especulativa, siempre que el framework lo soporte.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son la verificacion en vLLM 0.34.0 sobre NVIDIA RTX 6000D (sm_120) con cache KV en BF16:

| Metrica | BF16 (C01_d35w15_Mbig_gs0.15) | NVFP4 nativo (KV BF16) |
|---|---:|---:|
| Tamano del checkpoint (safetensors) | 50,96 GiB | 21,02 GiB (-58,8 %) |
| VRAM de pesos (--language-model-only) | 50,322 GiB | 20,532 GiB (-59,2 %) |
| Perplejidad en evaluacion bilingue | 12,2924 | 12,6040 (+2,53 %) |
| KL Top-20 medio vs BF16 (309 tokens) | — | 0,03355 |
| KL Top-20 P95 vs BF16 | — | 0,11366 |
| Acuerdo Top-1 vs BF16 | — | 91,26 % |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20,5 GiB solo para pesos en el checkpoint NVFP4; con cache KV en BF16 y contexto adicional, se recomienda al menos 24 GiB.
- GPU recomendadas: NVIDIA RTX 6000D (sm_120, verificada por el autor), asi como GPUs Blackwell con soporte de kernels NVFP4 (CutlassNvFp4LinearKernel y CutlassFP8ScaledMMLinearKernel). En GPUs sin soporte nativo de FP4 (Ampere, Hopper) el checkpoint no es directamente utilizable con estos kernels.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas y arquitectura Blackwell (por ejemplo, RTX 5090), siempre que el runtime soporte NVFP4.
- Opciones de despliegue: vLLM 0.34.0 o superior con --kv-cache-dtype auto y CUDA graphs completos; llama.cpp, Ollama y TGI no estan documentados para este formato.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prentis-EQ-2-abliterated-NVFP4 | 19,87 B | no disponible | NVFP4/FP8 safetensors | Apache 2.0 | Hugging Face |
| HeXis-YS/Prentis-EQ-2-abliterated (BF16) | 19,87 B | no disponible | BF16 safetensors | Apache 2.0 | Hugging Face |
| Qwen3.6-27B-NVFP4 / Qwen3.8-27B-NVFP4 (referencia de receta) | no disponible | no disponible | NVFP4 | no disponible | no disponible |

La comparativa se limita al modelo base BF16 y a las recetas de referencia citadas en la model card; no se dispone de datos de rendimiento de terceros para una comparacion cuantitativa.

## Limitaciones y advertencias

- Perdida de calidad por cuantizacion: la perplejidad aumenta un 2,53 % y el acuerdo Top-1 respecto a BF16 es del 91,26 %, lo que implica divergencias en aproximadamente 1 de cada 11 tokens.
- Abliteration: el modelo base ha sido modificado para reducir rechazos, lo que puede aumentar la probabilidad de respuestas inapropiadas en dominios sensibles y requiere filtros externos en produccion.
- Dependencia de hardware: los kernels NVFP4 requieren GPUs Blackwell (sm_120); en arquitecturas anteriores el checkpoint no es funcional con los kernels verificados.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; la calibracion bilingue ZH/EN puede sesgar el comportamiento hacia esos idiomas.
- Alucinacion: no se han publicado mediciones de tasa de alucinacion; al tratarse de un modelo cuantizado, el riesgo puede aumentar respecto al BF16.
- Contexto e idiomas: la longitud de contexto y la lista de idiomas no estan disponibles en la informacion proporcionada.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterated en entornos regulados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HeXis-YS/Prentis-EQ-2-abliterated-NVFP4
- Modelo base: https://huggingface.co/HeXis-YS/Prentis-EQ-2-abliterated
- Herramienta de cuantizacion llm-compressor: no disponible en la informacion proporcionada
- Repositorio compressed-tensors: no disponible en la informacion proporcionada
- Documentacion de vLLM: no disponible en la informacion proporcionada
