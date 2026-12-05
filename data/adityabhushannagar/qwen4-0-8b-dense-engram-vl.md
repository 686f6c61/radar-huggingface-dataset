# adityabhushannagar/Qwen4-0.8B-Dense-Engram-VL

## Resumen

Qwen4-0.8B-Dense-Engram-VL es un checkpoint derivado por poda estructural del modelo multimodal Qwen/Qwen4-35B-A3B-FP8, publicado por el usuario adityabhushannagar en Hugging Face. El autor lo describe como un backbone denso multimodal de 0,803B de parametros, complementado con una memoria Engram (PLE) de capa 2 de 512M, hasta un total de 1314,69M de parametros en bf16. No es un modelo entrenado desde cero, sino un ejercicio de compresion que intenta conservar la profundidad de 40 capas del modelo original (30 GDN + 10 QSA + residuales con puerta de 4 flujos) y el torre de vision con su proyector espacial.

El modelo se distribuye como checkpoint base tras la poda, es decir, antes de la fase de destilacion de recuperacion (Stage 2 Forward-KL). El propio autor advierte que es necesario ejecutar el notebook de destilacion incluido para recuperar perplejidad y rendimiento en benchmarks, lo que implica que el checkpoint tal cual no esta pensado para uso directo en produccion. La relevancia actual es principalmente metodologica: documenta una cadena de tecnicas de poda (HOPE, KRAFTON Raon-1-Nano DO-ACP, SlimQwen, poda de cabezas GDN/QSA, replegado de hash Engram y poda de ViT) aplicadas sobre un modelo MoE multimodal.

La licencia declarada es Apache 2.0 y el pipeline es image-text-to-text, con pesos en safetensors y bf16. El repositorio ocupa 2,6 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con 40 capas (30 GatedDeltaNet + 10 QSA) y residuales con puerta de 4 flujos; backbone de texto denso con SwiGLU fusionado (intermediate_size=2560) y memoria Engram/PLE de capa 2 |
| Parametros totales | 1.314.693.779 (1314,69M) |
| Parametros activos | No aplica: el modelo es denso tras la fusion de expertos (el original era MoE con top-8) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), con codigo personalizado (`trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B-FP8, un MoE multimodal con 35,46B de parametros en el backbone, y lo reduce mediante poda estructural a un backbone denso de 802,68M mas 512,02M de memoria Engram. La profundidad de texto se mantiene integra en 40 capas: 30 capas de GatedDeltaNet con cabezas QK/V reducidas de 16/32 a 6/12 (head_dim=128) y 10 capas de atencion QSA con cabezas reducidas de 16/2 a 8/2 (head_dim=256), conservando el indexer completo y el mRoPE 3D con reparto [11, 11, 10]. La dimension oculta baja de 2048 a 768, el vocabulario se mantiene en 248.320 tokens y los embeddings de entrada y la cabeza de salida pasan a estar atados. Los 256 expertos enrutados mas el experto compartido se fusionan en un unico MLP SwiGLU de 2560 dimensiones intermedias, eliminando routers y gating.

La torre de vision se poda de 27 a 16 capas (bloques conservados [0-14, 26]), con d=864 y 12 cabezas de dimension 72 para preservar el RoPE axial 2D, y el proyector merger se reajusta de 4x1152->4608->2048 a 4x864->3456->768 para alinear con el espacio residual de texto podado. La calibracion se realizo sobre 25.600 tokens estratificados, 1,5M de tokens de corpus y 64 imagenes multirresolucion, aplicando HOPE para seleccion de expertos cooperativos, KRAFTON Raon-1-Nano DO-ACP para seleccion D-optima, SlimQwen para seleccion global de activaciones post-RMSNorm y replegado de hash Engram con SVD rango 48. El checkpoint es el resultado de la poda sin la destilacion de recuperacion posterior.

## Capacidades

- Generacion de texto y razonamiento sobre un backbone denso de 40 capas derivado de un modelo mayor.
- Procesamiento multimodal image-text-to-text: torre de vision de 16 capas y proyector espacial alineado con el espacio de texto.
- Memoria Engram/PLE de capa 2 con 10.667.008 x 48 entradas, orientada a memorizacion de patrones y recuperacion de conocimiento.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, audio, etc.): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en compresion de modelos: el checkpoint sirve como caso de estudio reproducible de una cadena de poda sobre un MoE multimodal, con scripts de conversion y notebook de destilacion incluidos.
- Recuperacion de perplejidad mediante destilacion: ejecutar `distill_qwen4_0.8b_raon_kd.ipynb` en Colab o Kaggle permite obtener un modelo destilado a partir del checkpoint podado, util para experimentos de knowledge distillation.
- Despliegue en entornos con VRAM limitada tras destilacion: con 1314,69M de parametros en bf16, el modelo cabe en GPUs de consumo una vez validado, lo que permite prototipar asistentes multimodales ligeros.
- Conversion y verificacion de pesos: `convert_dense_compat.py` permite convertir sin perdidas entre este checkpoint y el Compat (max_abs_diff = 0,000011 en FP32), util para pipelines de validacion numerica.
- Experimentos de vision-lenguaje de bajo coste: la torre de vision podada y el proyector alineado permiten probar tareas image-text-to-text en hardware modesto, siempre tras la fase de recuperacion.
- Base para fine-tuning especifico de dominio: al ser un checkpoint base con licencia Apache 2.0, puede servir de punto de partida para ajuste supervisado en tareas concretas una vez recuperado el rendimiento.
- Analisis de arquitecturas hibridas GDN/QSA: util para estudiar el comportamiento de capas GatedDeltaNet frente a atencion QSA en un modelo de 40 capas con dimensiones reducidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el checkpoint es zero-shot tras la poda estructural y que el rendimiento en tareas downstream debe recuperarse con la destilacion de recuperacion Forward-KL del Stage 2.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 2,6 GB solo para pesos, mas overhead de activaciones y cache KV; el repo ocupa 2,6 GB.
- VRAM estimada en cuantizacion de 8 bits: no disponible (no se publican pesos cuantizados).
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cabria en GPUs de consumo con al menos 8 GB de VRAM en bf16, aunque no se confirma.
- Cabe en GPU de consumo: probablemente si, dado el tamano de 1314,69M de parametros, pero no hay validacion publicada.
- Opciones de despliegue: transformers con `trust_remote_code=True` y `AutoModelForMultimodalLM`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-0.8B-Dense-Engram-VL | 1314,69M (802,68M backbone + 512,02M Engram) | No disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B-FP8 (modelo base) | 35,46B backbone, 55,94B totales | No disponible | No disponible en la informacion | Hugging Face |
| Qwen4-0.8B-Dense-Engram-VL-Compat (checkpoint hermano) | Equivalente, conversion sin perdidas | No disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint es el resultado de la poda estructural sin destilacion de recuperacion; el autor advierte que hay que ejecutar el notebook de Stage 2 para recuperar perplejidad y rendimiento.
- La calibracion de la poda reporta metricas bajas: R² medio de 0,0667 y coseno medio de 0,2373 en el escalado de `down_proj`, y KL de 3,0188 en el blend de embeddings, lo que sugiere degradacion notable.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero esperable en un modelo podado sin recuperacion.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto e idioma: no disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B-FP8 puede tener condiciones adicionales que no se detallan en la informacion.
- Requiere `trust_remote_code=True` y codigo personalizado (`qwen4_dense_ple`), lo que anade superficie de riesgo en produccion.
- Sin descargas ni validacion de la comunidad en el momento de la consulta; no hay evidencia externa de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adityabhushannagar/Qwen4-0.8B-Dense-Engram-VL
- Checkpoint hermano Compat: https://huggingface.co/adityabhushannagar/Qwen4-0.8B-Dense-Engram-VL-Compat
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Notebook de destilacion: distill_qwen4_0.8b_raon_kd.ipynb (incluido en el repositorio)
- Script de conversion: convert_dense_compat.py (incluido en el repositorio)
- Paper HOPE: arXiv:2609.18916
- Paper KRAFTON Raon-1-Nano DO-ACP: arXiv:2605.28207
- Paper SlimQwen: arXiv:2605.08738
- Paper Encode-Address Hybrids: arXiv:2611.01909
- Paper Gate-Weighted Engram Hash Re-Folding: arXiv:2601.07372
- Paper complementario Engram: arXiv:2610.35985
- Paper complementario Engram: arXiv:2610.31646
- Paper Heterogeneity-Aware ViT Pruning: arXiv:2607.03784
