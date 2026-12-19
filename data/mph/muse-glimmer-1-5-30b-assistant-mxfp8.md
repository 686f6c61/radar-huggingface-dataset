# mph/Muse-Glimmer-1.5-30B-assistant-MXFP8

## Resumen

Muse-Glimmer-1.5-30B-assistant-MXFP8 es la cuantizacion MXFP8 del modelo borrador (drafter) especulativo Muse-Glimmer-1.5-30B-assistant, publicado por el usuario mph y derivado del modelo base de meta-models. No es un modelo generativo autonomo: es un `DFlash2DraftModel` disenado para acelerar la decodificacion especulativa del modelo objetivo Muse-Glimmer-1.5-30B, proponiendo bloques de 16 tokens que el modelo objetivo verifica en paralelo.

El checkpoint ocupa unos 2,9 GiB en disco (frente a los 5,2 GiB del padre en BF16) y contiene aproximadamente 2,77 mil millones de parametros. La cuantizacion se genero con NVIDIA TensorRT Model Optimizer (ModelOpt) v0.48.0, almacenando los pesos como FP8 E4M3 con una escala compartida E8M0 por cada bloque de 32 elementos, sin calibracion de activaciones.

Su relevancia es practica: permite desplegar el drafter en vLLM junto al objetivo cuantizado MXFP8 con un consumo combinado de unos 36,28 GiB de VRAM, lo que reduce el coste de la decodificacion especulativa frente a la version BF16. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel: 5 capas no causales de ventana deslizante, GQA (32 cabezas de consulta, 8 de KV), SwiGLU, proyeccion de caracteristicas desde las capas 1, 13, 25, 37 y 49 del objetivo, convoluciones dinamicas agrupadas y selector de candidatos de bajo rango |
| Parametros totales | 2.772.159.744 (~2,77B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP8 (FP8 E4M3 con escala E8M0 compartida por bloque de 32 elementos); capas excluidas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint unificado de Hugging Face con `hf_quant_config.json`) |

## Arquitectura y entrenamiento

El modelo es un borrador especulativo de tipo DFlash con cinco capas no causales de ventana deslizante. Usa atencion con query grouping (GQA) de 32 cabezas de consulta y 8 de KV, bloques SwiGLU, una proyeccion de caracteristicas que toma activaciones de las capas 1, 13, 25, 37 y 49 del modelo objetivo, convoluciones dinamicas agrupadas alrededor de la atencion y del MLP, y un selector de candidatos de bajo rango. El tamano de bloque de borrador entrenado es de 16 tokens y el tamano oculto es de 6.656. No incluye embeddings de tokens, `lm_head`, tokenizador ni torre de vision: todos esos componentes provienen del modelo objetivo.

La cuantizacion cubre la proyeccion de caracteristicas `fc` y las 36 capas lineales de atencion y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). Permanecen en BF16 el selector de candidatos (proyeccion oculta y codebooks de predecesor y sucesor), las convoluciones agrupadas y las RMSNorm (`hidden_norm`, `norm`, `input_layernorm`, `post_attention_layernorm`, `q_norm`, `k_norm`). La cuantizacion de la cache KV no esta configurada (`kv_cache_quant_algo: null`). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion especulativa de borradores para decodificacion especulativa: propone bloques de hasta 16 tokens que el modelo objetivo Muse-Glimmer-1.5-30B verifica.
- Integracion con vLLM mediante `--speculative-config` con metodo `dflash` y `num_speculative_tokens` 15.
- Soporte de tool calling y parser de razonamiento a traves de los flags `--enable-auto-tool-choice`, `--tool-call-parser muse_glimmer` y `--reasoning-parser muse_glimmer` en el servidor vLLM.
- No tiene capacidades autonomas de generacion de texto, codigo, matematicas, vision ni audio: depende en su totalidad del modelo objetivo para embeddings, tokenizador, `lm_head` y torre de vision.
- Capacidades multilingues: no disponibles (heredadas del objetivo, no documentadas en esta ficha).

## Casos de uso

- Aceleracion de inferencia en produccion con vLLM: desplegar el drafter junto al objetivo Muse-Glimmer-1.5-30B-MXFP8 con `num_speculative_tokens` 15 para reducir la latencia por token generado en tareas de chat y generacion de texto.
- Servicio de agentes con tool calling: al ejecutar vLLM con `--enable-auto-tool-choice` y los parsers `muse_glimmer`, el drafter acelera las respuestas multi-paso del objetivo en flujos de llamadas a herramientas.
- Razonamiento multi-paso: el parser de razonamiento de vLLM permite servir el objetivo con modo de razonamiento mientras el drafter reduce el coste de la decodificacion en cadenas largas.
- Despliegue con restricciones de VRAM: el checkpoint ocupa unos 2,9 GiB en disco y, junto al objetivo MXFP8, unos 36,28 GiB en vLLM, lo que permite servir la pareja en una GPU de 48 GiB o superior dejando margen para la cache KV.
- Evaluacion de tecnicas de decodificacion especulativa: util como caso de estudio reproducible de cuantizacion MXFP8 de un drafter con ModelOpt y su integracion en vLLM.
- Entornos de investigacion sobre inferencia eficiente: permite medir tasas de aceptacion del borrador y comparar el rendimiento frente al drafter en BF16 en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se ha medido la tasa de aceptacion del borrador ni ningun benchmark publico de tareas sobre este checkpoint. La divergencia KL del objetivo MXFP8 respecto a BF16 se reporta en la ficha del objetivo, no en esta.

## Requisitos de hardware

- VRAM estimada para el drafter: unos 2,9 GiB en disco en MXFP8; junto al objetivo Muse-Glimmer-1.5-30B-MXFP8, vLLM reporto 36,28 GiB para los dos checkpoints.
- GPU recomendadas: el checkpoint se creo y probo en una NVIDIA RTX PRO 6000 Blackwell (SM 12.0, 96 GiB). Se recomienda una GPU con al menos 48 GiB para la pareja drafter + objetivo dejando margen para la cache KV.
- Cabe en GPU de consumo: no disponible; la pareja completa no cabe en GPUs de consumo tipicas por el tamano del objetivo.
- Opciones de despliegue: vLLM con `--quantization modelopt_mxfp8`, `--attention-backend FLASHINFER` y `--speculative-config '{"method":"dflash","model":"mph/Muse-Glimmer-1.5-30B-assistant-MXFP8","num_speculative_tokens":15}'`. El soporte nativo de Muse Glimmer 1.5 en motores upstream esta en proceso de integracion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-assistant-MXFP8 (este) | ~2,77B | no disponible | MXFP8 (ModelOpt) | Apache 2.0 | Hugging Face, ~2,9 GiB |
| Muse-Glimmer-1.5-30B-assistant (BF16) | ~2,77B | no disponible | BF16 | Apache 2.0 | Hugging Face, ~5,2 GiB |
| Muse-Glimmer-1.5-30B-MXFP8 (objetivo) | no disponible | no disponible | MXFP8 (ModelOpt) | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo y su objetivo, ya que no se dispone de informacion sobre otros drafters especulativos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo objetivo Muse-Glimmer-1.5-30B no puede generar texto, ya que carece de embeddings, `lm_head`, tokenizador y torre de vision.
- No se ha medido la tasa de aceptacion del borrador ni benchmarks de tareas sobre este checkpoint; el rendimiento real de la decodificacion especulativa no esta cuantificado.
- El soporte nativo de Muse Glimmer 1.5 en motores upstream (vLLM y otros) esta en proceso de integracion, lo que puede requerir versiones concretas o `--trust-remote-code`.
- La cuantizacion de la cache KV no esta configurada (`kv_cache_quant_algo: null`), por lo que la cache debe presupuestarse aparte en VRAM.
- Las capas excluidas de la cuantizacion (selector de candidatos, convoluciones agrupadas y RMSNorm) permanecen en BF16, lo que implica un consumo de memoria ligeramente superior al esperado solo por el numero de parametros.
- Sesgos conocidos, riesgos de alucinacion y restricciones de idioma: no disponibles en la informacion proporcionada; dependen del modelo objetivo.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo objetivo y de ModelOpt.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/mph/Muse-Glimmer-1.5-30B-assistant-MXFP8
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Modelo objetivo: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Objetivo cuantizado MXFP8: https://huggingface.co/mph/Muse-Glimmer-1.5-30B-MXFP8
- Guia de inicio de Muse Glimmer 1.5: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- NVIDIA TensorRT Model Optimizer (ModelOpt): https://github.com/NVIDIA/TensorRT-Model-Optimizer
