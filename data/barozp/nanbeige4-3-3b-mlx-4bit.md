# barozp/Nanbeige4.3-3B-MLX-4bit

## Resumen

Nanbeige4.3-3B-MLX-4bit es una conversión a formato MLX de 4 bits con precisión mixta del checkpoint oficial INT4 de Nanbeige4.3-3B, un modelo de lenguaje de 3.000 millones de parámetros desarrollado por Nanbeige. La conversión la firma el usuario barozp y está pensada para ejecutarse en Apple Silicon (Mac con chip M). El modelo base es un transformer con mecanismo de "looped transformer" (`num_loops=2`), según indica la model card.

El punto diferencial de esta conversión es que las capas lineales del transformer no se recuantizan desde BF16: se reutilizan los códigos enteros y escalas del checkpoint INT4 entrenado con QAT (quantization-aware training) de Nanbeige, reescritos en el layout afín de MLX. El resultado es un fichero de 2,965 GiB con una divergencia KL frente al modelo BF16 de 0,086482 en WikiText-2, frente a 0,299643 de una cuantización post-entrenamiento comparable (oQ4 de Kagandi).

Es relevante porque demuestra que una conversión de formato bien hecha (preservando los códigos QAT en lugar de recuantizar) mantiene la fidelidad al modelo original en un tamaño apto para memoria unificada de portátiles Apple, con decodificación especulativa opcional mediante un modelo draft DFlash2 que eleva el throughput de ~50 a ~85 tok/s en M5 Pro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con looped transformer (`num_loops=2`) |
| Parametros totales | 3B (según nombre del modelo base; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit afín (group_size=32) en 121 capas lineales; 8-bit afín (g=128) en 33 proyecciones sensibles; 8-bit afín (g=64) en `embed_tokens` y `lm_head`; norms en BF16 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (biblioteca `mlx`), 2,965 GiB |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura de transformer con "looped transformer" (reutilización de bloques con `num_loops=2`), lo que permite profundidad efectiva mayor con menos parámetros únicos. El checkpoint fuente es `Nanbeige/Nanbeige4.3-3B-INT4`, entrenado con quantization-aware training (QAT) en formato `compressed-tensors`, con capas lineales en INT4 asimétrico (g=32) y un conjunto de 33 proyecciones sensibles en INT8 simétrico (g=128): `q/k/v/o_proj` de las capas 0–1, `mlp.down_proj` de la capa 1 y `q/k/v_proj` de las capas 2, 3, 4, 6, 7, 8, 9 y 11.

La conversión a MLX desempaca los códigos INT4/INT8, escalas y zero points del checkpoint QAT y los reescribe como pesos afines MLX (códigos 4-bit desplazados a unsigned con el zero point movido al bias; códigos INT8 desplazados +128). Las escalas y biases se almacenan en BF16. `embed_tokens` y `lm_head` se cuantizaron desde BF16 a 8-bit afín (g=64), reduciendo el fichero de 3,857 GiB a 2,965 GiB. No se usó datos de calibración. La verificación de dequantización frente a la fuente se hizo en 12 tensores con error absoluto medio < 2e-3 y error relativo máximo < 2e-2. No se dispone de información sobre el dataset de entrenamiento del modelo base, número de tokens, ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento matemático (evaluado en la model card con prompts de math reasoning).
- Generación de código Python.
- Redacción de prosa técnica.
- Decodificación especulativa compatible mediante modelo draft DFlash2 (`block_size=8`), con aceleración de 1,3x a 2,3x según tipo de prompt.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistente conversacional local en Mac: el modelo cabe en 3,32 GiB de memoria Metal (sin draft) o 3,99 GiB (con draft), por lo que puede ejecutarse en portátiles Apple Silicon de 16 GB o más con margen para el sistema y otras aplicaciones. Adecuado para chat en inglés y chino sin conexión.
- Generación de código en editor local: con ~50 tok/s en decodificación greedy en M5 Pro y ~86 tok/s con DFlash2 en prompts de código Python, es viable como autocompletado o generación de funciones en entornos de desarrollo integrados que consuman modelos MLX.
- Razonamiento matemático asistido: la model card reporta el mayor tokens/step con draft (4,10) precisamente en prompts de math reasoning, lo que indica que la decodificación especulativa es más efectiva en este dominio; útil para resolución paso a paso de problemas.
- Redacción de documentación técnica: con 66,63 tok/s con draft en prosa técnica y TTFT de ~82 ms, es adecuado para generar borradores de documentación o resúmenes en local.
- Despliegue en aplicaciones macOS nativas: al usar el formato MLX y la librería `mlx-lm`, se integra directamente en apps Swift/Python para macOS sin necesidad de servidores GPU.
- Evaluación comparativa de cuantizaciones: sirve como referencia para estudiar el impacto de preservar códigos QAT frente a recuantizar desde BF16 (KLD 0,086 frente a 0,300 de oQ4), útil en investigación sobre cuantización.
- Prototipado de decodificación especulativa: el par con DFlash2 permite experimentar con speculative decoding en Apple Silicon con métricas publicadas (tokens/step, TTFT, throughput).

## Benchmarks y rendimiento

Calidad (teacher forcing, WikiText-2 raw test, 32 bloques de 512 tokens, 16.352 tokens puntuados; medido en Colab A100 con backend MLX CUDA, 9 de diciembre de 2026):

| Modelo | Tamaño (GiB) | KLD vs BF16 (↓) | WikiText-2 PPL (↓) |
|---|---:|---:|---:|
| Nanbeige/Nanbeige4.3-3B (BF16) | 7,767 | 0 | 45,0083 |
| **este repo** | 2,965 | 0,086482 | 43,1866 |
| Kagandi/Nanbeige4.3-3B-oQ4 (4,80 bpw) | 2,330 | 0,299643 | 51,8823 |

Velocidad (M5 Pro, 24 GB memoria unificada, macOS 27.2.1, oMLX 0.8.6rc1 con parche local para DFlash2, greedy, 512 tokens nuevos):

| Prompt | Tokens prompt | Decode tok/s sin draft | Decode tok/s con DFlash2 | Tokens/step | TTFT ms sin draft → DFlash2 |
|---|---:|---:|---:|---:|---:|
| Math reasoning | 105 | 49,36 | 115,39 | 4,10 | 99,2 → 93,3 |
| Python coding | 62 | 50,55 | 86,05 | 2,94 | 75,0 → 69,2 |
| Technical prose | 66 | 50,96 | 66,63 | 2,24 | 89,5 → 82,3 |
| **Media** | 233 | 50,28 | 85,00 | 2,91 | 87,9 → 81,6 |

Pico de memoria Metal: 3,320 GiB sin draft, 3,989 GiB con draft. Los hashes de salida con draft difieren del decode plano en los tres prompts (el orden de acumulación en coma flotante cambia con la verificación paralela); el efecto en calidad no se midió.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 3,32 GiB en inferencia sin draft; 3,99 GiB con modelo draft DFlash2 (pico de memoria Metal medido).
- GPU recomendadas: Apple Silicon (medido en M5 Pro con 24 GB de memoria unificada). Para la medición de calidad se usó una A100 con backend MLX CUDA, pero no se reportan cifras de rendimiento en GPU NVIDIA.
- Cabe en GPU de consumo: sí, en Mac con memoria unificada de 16 GB o superior; no hay datos para GPUs NVIDIA de consumo.
- Opciones de despliegue: `mlx-lm` (desde git main para soporte del modelo `nanbeige`), oMLX (0.8.6rc1 con parche local para DFlash2; no está en upstream v0.8.6rc2 ni main a 14 de diciembre de 2026). vLLM, llama.cpp, Ollama y TGI no son aplicables al formato MLX.
- Latencia y throughput: TTFT ~75–99 ms sin draft, ~69–93 ms con draft; throughput ~50 tok/s sin draft y ~85 tok/s con draft (media de tres prompts en M5 Pro).

## Comparativa con modelos similares

| Modelo | Tamaño (GiB) | Cuantización | KLD vs BF16 | WikiText-2 PPL | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| **este repo** (barozp, MLX 4-bit) | 2,965 | QAT INT4 preservado + 8-bit selectivo | 0,086482 | 43,1866 | Apache 2.0 | Hugging Face, formato MLX |
| Kagandi/Nanbeige4.3-3B-oQ4 | 2,330 | 4,80 bpw post-entrenamiento | 0,299643 | 51,8823 | Apache 2.0 (heredada) | Hugging Face |
| Xylolabs/Nanbeige4.3-3B-MLX-4bit | No disponible | MLX 4-bit | No comparado | No comparado | No disponible | Hugging Face |
| barozp/Nanbeige4.3-3B-MLX-8bit | No disponible | MLX 8-bit (desde INT8 oficial) | No disponible | No disponible | Apache 2.0 | Hugging Face |

La comparativa directa con otros modelos de 3B no está en la información proporcionada; solo se dispone de la comparación entre cuantizaciones del mismo modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado en la model card; el modelo es de 3B parámetros, por lo que cabe esperar mayor tasa de error que modelos de mayor tamaño, aunque no hay datos.
- Limitaciones de contexto o idioma: solo inglés y chino; la longitud de contexto no está documentada. El rendimiento en castellano no está evaluado.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribución; el modelo base es de Nanbeige y la conversión de barozp hereda la licencia.
- La decodificación especulativa con DFlash2 requiere un parche local no incluido en oMLX upstream (a 14 de diciembre de 2026), lo que limita su uso en producción sin modificar el código.
- Los resultados de velocidad se midieron en un M5 Pro; el rendimiento en otros chips Apple (M1–M4) no está reportado.
- La calidad se midió en A100 con backend MLX CUDA, no en Mac; la model card advierte que la calidad no se midió en Mac.
- El PPL de esta cuantización es menor que el del BF16 (43,19 frente a 45,01), pero la model card aclara que esto es una propiedad del checkpoint QAT y no implica mayor fidelidad al BF16; la distancia real la mide el KLD.
- La revisión exacta del checkpoint fuente INT4 no quedó registrada, lo que afecta a la reproducibilidad de la conversión.
- El recuento de parámetros (3B) proviene del nombre del modelo y no está verificado.

## Enlaces

- Repositorio principal: https://huggingface.co/barozp/Nanbeige4.3-3B-MLX-4bit
- Modelo base BF16: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Checkpoint INT4 oficial (fuente de la conversión): https://huggingface.co/Nanbeige/Nanbeige4.3-3B-INT4
- Hermano MLX 8-bit: https://huggingface.co/barozp/Nanbeige4.3-3B-MLX-8bit
- Draft DFlash2 MLX 4-bit: https://huggingface.co/barozp/Nanbeige4.3-3B-Dflash2-MLX-4bit
- Draft DFlash2 MLX 8-bit: https://huggingface.co/barozp/Nanbeige4.3-3B-Dflash2-MLX-8bit
- Alternativa oQ4 comparada: https://huggingface.co/Kagandi/Nanbeige4.3-3B-oQ4
- Alternativa MLX 4-bit de Xylolabs (no comparada): https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-4bit
