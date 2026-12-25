# JoaoZaokk/NVIDIA-Nemotron-Labs-Dory2.0-4B-LoopSafe-GGUF

## Resumen

Dory 2.0 4B LoopSafe GGUF es un paquete de cuantizaciones GGUF del modelo base NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, desarrollado por NVIDIA Labs y cuantizado y optimizado por el usuario JoaoZaokk. El modelo base es un transformer recurrente de 4.116.202.816 parámetros, diseñado para iterar sobre bloques recurrentes y mejorar la calidad con múltiples pasadas de cómputo, una arquitectura también conocida como "loop" o "per_loop".

El repositorio publica 7 variantes GGUF cuantizadas de precisión mixta calibradas específicamente para la arquitectura recurrente de Dory 2.0, con recetas propias llamadas LoopSafe y LoopSafe-v3. El trabajo se ejecutó en tres rondas experimentales que evaluaron 20 modelos en una RTX PRO 6000 Blackwell con CUDA `sm_120` y `llama.cpp`. La propuesta central es que la recurrencia del modelo actúa como mecanismo de corrección de errores de cuantización: en todas las variantes cuantizadas, la relación KLD entre 4 pasadas y 1 pasada (`LAR`) se mantiene por debajo de 1,0, lo que significa que más pasadas recurrentes reducen el error de cuantización en lugar de amplificarlo.

El repositorio incluye además dos matrices de importancia, un parche para un fallo SIGSEGV de `llama-imatrix`, recetas reproducibles, corpus de calibración, evaluaciones JSON de los 20 modelos y un archivo `SHA256SUMS.txt` con los hashes de todos los ficheros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer recurrente (recurrent-transformer), con bloques iterados y capas recurrentes `blk.14..50`, adaptadores recurrentes y parámetros `ssm_alpha/beta/out` |
| Parámetros totales | 4.116.202.816 |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la información proporcionada; las evaluaciones usan `n_ctx=512` |
| Tipos de cuantización | GGUF: Q8_0, mezcla LoopSafe con RecQ8, LoopSafe-v3 en precisión mixta (~3,1 GiB, ~2,8 GiB, ~2,4 GiB, ~2,0 GiB), IQ4_XS con RecQ6K |
| Idiomas soportados | Inglés (`en`), portugués (`pt`) |
| Licencia | OpenMDW-1.1 (incluida en la licencia `other` de Hugging Face) |
| Formato de pesos | GGUF (base en BF16: `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16`) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia NVIDIA Nemotron Labs Dory 2.0 y emplea una arquitectura de transformer recurrente: un conjunto de bloques se ejecuta de forma iterada (K pasadas o "loops") en lugar de una sola vez. El repositorio quantizado distribuye la precisión de forma distinta en cada bloque, protegiendo de manera explícita los adaptadores recurrentes, los parámetros `ssm_alpha/beta/out` y las capas `gdp_attn_v`, y sacrificando precisión en `token_embd` y en las capas FFN no recurrentes tempranas (`blk.1..13`). Esta asignación se documenta en `recipes/build_loopsafe_v3_specs.py` y se validó en tres rondas experimentales con 20 modelos.

Un hallazgo técnico destacado es la divergencia entre GGUF y NVFP4: replicar la asignación oficial NVFP4 de NVIDIA en GGUF, que rebaja la precisión de las 23/23 capas `gdp_attn_v`, resultó 7,0 veces peor en KLD con K=4 (`0,012077` frente a `0,001717`). Al revertir esa decisión y proteger `gdp_attn_v`, la variante LoopSafeV3-2p8GB redujo el KLD(K=4) un 42,4% (`0,008391` a `0,004836`). El repositorio no documenta el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO del modelo base.

## Capacidades

- Generación de texto conversacional y completitud de texto (`pipeline_tag: text-generation`, etiqueta `conversational`).
- Razonamiento iterativo mediante pasadas recurrentes configurables (K=1, K=4, etc.), con una amplificación de error decreciente al aumentar K.
- Modo de razonamiento con etiquetas think: el autor documenta un bucle de un carácter en las etiquetas think en el caso `ptbr_02` con la variante Q8_0, corregido en las variantes LoopSafe y LoopSafe-v3.
- Capacidades matemáticas, de código y de generación de JSON: las variantes LoopSafeV3-3p1GB y LoopSafeV3-2p4GB obtienen `math+code+json=36/36`.
- Capacidades multilingües: inglés y portugués.
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible`).
- No se documentan capacidades de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- Inferencia local en GPU de consumo: las variantes de 2,0 a 3,6 GiB caben en GPUs con 4-8 GB de VRAM usando `llama.cpp`, lo que permite ejecutar un modelo de 4B con razonamiento iterativo en estaciones de trabajo modestas.
- Razonamiento matemático y generación de código en producción: las variantes LoopSafeV3 de 3,1 GiB y 2,4 GiB obtienen 36/36 en la suite `math+code+json`, por lo que son adecuadas para tareas de cálculo y autocompletado de código con formato JSON garantizado.
- Servicios conversacionales en portugués e inglés: el modelo soporta ambos idiomas y un modo conversacional; el caso `ptbr_02` del audit `v4` sugiere uso específico en portugués de Brasil.
- Despliegue con presupuesto de VRAM muy reducido: la variante de ~2,0 GiB (2,035 GiB) reduce el KLD un 11,8% frente a `Q3_K_M` manteniendo 58/60 en `v4_clean`, útil para entornos en los que el peso del modelo debe ocupar menos de 2,5 GiB.
- Investigación sobre cuantización de transformers recurrentes: el repositorio incluye recetas, matrices de importancia, corpus de calibración y JSON de evaluación, lo que permite reproducir y extender el estudio a otras arquitecturas recurrentes.
- Generación reproducida con verificación de integridad: `SHA256SUMS.txt` cubre todos los ficheros, lo que permite verificar la integridad de los pesos en entornos regulados o de auditoría.
- Ajuste de rendimiento bajo demanda: las variantes permiten elegir entre fidelidad máxima (Q8_0, `KLD(K=4)=0,000628`, `Top-1=99,10%`), equilibrio (~3,1 GiB, `LAR=0,7894`) o velocidad (2,8 GiB, 343,69 tok/s con `p=12`).

## Benchmarks y rendimiento

| Variante | Tamano (GiB) | KLD(K=4) | Top-1(K=4) | LAR | last_loop KLD4 | v4_strict | v4_clean | Loops reales | tok/s (p=12) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 4,085 | 0,000628 | 99,10% | 0,8241 | 0,000712 | 49/60 | 53/60 | 1 | 288,7 |
| LoopSafe-Q5_K_M-RecQ8 | 3,604 | 0,001717 | 98,58% | 0,8417 | 0,001747 | 52/60 | 54/60 | 0 | 315,7 |
| LoopSafeV3-3p1GB | 3,131 | 0,002137 | 98,33% | 0,7894 | 0,002249 | 54/60 | 57/60 | 0 | 293,3 |
| LoopSafeV3-2p8GB | 2,802 | 0,004836 | 97,85% | 0,7635 | 0,004833 | 53/60 | 56/60 | 0 | 343,7 |
| LoopSafe-IQ4_XS-RecQ6K | 2,824 | 0,006786 | 97,49% | 0,8048 | no disponible | 52/60 | 58/60 | 0 | 294,7 |
| LoopSafeV3-2p4GB | 2,495 | 0,012440 | 96,63% | 0,8174 | 0,012361 | 50/60 | 53/60 | 0 | 308,5 |
| LoopSafeV3-2p0GB | 2,035 | 0,054975 | 92,59% | 0,8399 | 0,054666 | 53/60 | 58/60 | 0 | 334,4 |

Las métricas se midieron frente al BF16 con K=4 y `per_loop` sobre 40 chunks con `n_ctx=512` y `flash_attn=on`. `LAR` es la ratio KLD(K=4)/KLD(K=1): valores por debajo de 1,0 indican que la recurrencia contrae el error de cuantización. Las puntuaciones de comportamiento (`v4_strict`, `v4_clean`) proceden de la suite de 60 prompts `dory2_error_hunt_suite.json` con K=4, `per_loop`, `p=12`, `max_tokens=6144`, `temp=1.0` y `top_p=0.95`, reevaluadas con `eval/rescore_dory2_behavioral_v4.py`. En el modelo base BF16, pasar de K=1 a K=4 redujo la perplejidad de 4,1434 a 3,7738 (-8,9%). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2,0 y 4,1 GiB de pesos según la variante, más overhead de contexto; cabe en GPUs de 4-8 GB de VRAM para las variantes de 2,0 a 3,6 GiB.
- GPU recomendadas: el autor validó en una RTX PRO 6000 Blackwell (CUDA `sm_120`); cualquier GPU compatible con `llama.cpp` CUDA debería funcionar, incluidas RTX 4090 y series RTX 30/40 de gama media.
- Cabe en GPU de consumo: sí, en las variantes LoopSafeV3 (2,0 a 3,1 GiB) y LoopSafe-Q5_K_M-RecQ8 (3,6 GiB).
- Opciones de despliegue: `llama.cpp` (con soporte CUDA, `flash_attn=on`), `llama-imatrix` para calibración y plataformas compatibles con GGUF; también es compatible con endpoints de Hugging Face.
- Throughput estimado: entre 288,7 y 343,7 tok/s con `p=12` en la RTX PRO 6000 Blackwell; la variante más rápida es LoopSafeV3-2p8GB (343,69 tok/s).
- Latencia: no disponible de forma separada; el throughput anterior se midió con 12 pasadas (`p=12`) por token generado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento comparado |
|---|---:|---|---|---|---|
| NVIDIA-Nemotron-Labs-Dory2.0-4B-LoopSafe (este repo) | 4,116B | No disponible | OpenMDW-1.1 | GGUF en HF | KLD(K=4) de 0,000628 (Q8_0) a 0,054975 (2,0 GiB) |
| NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 (base) | 4,116B | No disponible | OpenMDW-1.1 | BF16 en HF | Referencia; PPL 3,7738 con K=4 |
| LoopSafeV2-NVFP4Mirror-3p5GB (ronda 2, descartado) | 4,116B | No disponible | OpenMDW-1.1 | No disponible en este repo | KLD(K=4)=0,012077, 7,0x peor que LoopSafe-Q5_K_M-RecQ8 |

No se dispone de datos de modelos externos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a inglés y portugués; el resto de idiomas no están cubiertos.
- La cuantización a 3 bits o menos degrada significativamente la fidelidad: `KLD(K=4)=0,054975` y `Top-1=92,59%` en la variante de 2,0 GiB, frente a `0,000628` y `99,10%` en Q8_0.
- En cuantizaciones uniformes de 3 bits (`Q3_K_M`, `IQ3_M`), la contracción de error recurrente casi desaparece (`LAR` de 0,941 y 0,974), por lo que no se recomienda su uso en tareas sensibles al error.
- La variante Q8_0 conserva un bucle de un carácter en las etiquetas think en el caso `ptbr_02` del audit `v4`; las variantes LoopSafe y LoopSafe-v3 lo corrigen con 0 loops reales.
- El modelo no está validado en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas publicadas son de fidelidad de cuantización y comportamiento específicas del autor.
- La licencia OpenMDW-1.1 debe revisarse antes de uso comercial: las condiciones no se detallan en la información proporcionada.
- El repositorio tiene 0 descargas y 0 likes; no existe evidencia de validación por terceros.
- Las evaluaciones de comportamiento se hicieron con 60 prompts y no sustituyen una evaluación de alucinación o sesgos a gran escala.

## Enlaces

- Repositorio GGUF: https://huggingface.co/JoaoZaokk/NVIDIA-Nemotron-Labs-Dory2.0-4B-LoopSafe-GGUF
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Referencia arXiv: https://arxiv.org/abs/2610.12582
