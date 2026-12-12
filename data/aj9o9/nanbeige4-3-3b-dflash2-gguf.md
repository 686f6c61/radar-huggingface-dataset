# aj9o9/Nanbeige4.3-3B-Dflash2-GGUF

## Resumen

Nanbeige4.3-3B-Dflash2-GGUF es la conversión a formato GGUF del modelo borrador (draft model) oficial DFlash 2, diseñado para decodificación especulativa por difusión de bloques sobre el modelo objetivo Nanbeige4.3-3B. Lo publica el usuario aj9o9 en Hugging Face a partir del modelo original de Nanbeige, y su función es acelerar la inferencia del modelo grande sin degradar la calidad de la salida. No es un modelo conversacional autónomo, sino un componente auxiliar que propone bloques de tokens que el modelo objetivo verifica.

El modelo borrador tiene 872 millones de parámetros y una arquitectura denominada `dflash`, con 5 capas de atención completa, convoluciones agrupadas y un selector de candidatos de bajo rango. Trabaja con un tamaño de bloque de 8 (1 token ancla más 7 tokens borrador por paso de verificación) y extrae activaciones de las capas 2, 11, 23, 33 y 41 del modelo objetivo. Su contexto declarado llega hasta 524.288 tokens, aunque el uso práctico está ligado al del modelo objetivo.

La relevancia de esta ficha está en que Nanbeige4.3-3B es un transformer con bucles (`num_loops = 2`), lo que implica 44 capas de atención efectivas y una caché KV muy pesada por token generado. Verificar bloques de 8 tokens con DFlash 2 amortiza esas lecturas y produce aceleraciones reales de entre 2,5 y 3,4 veces en decodificación, especialmente en contextos largos. El paquete incluye cuantizaciones BF16, Q8_0 y Q4_K_M, y se ha validado en una A100 de 40 GB y en una RTX 3090 de 24 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `dflash` (DFlash 2): 5 capas de atencion completa, convoluciones agrupadas y selector de candidatos de bajo rango |
| Parametros totales | 872.445.184 (872M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 524.288 tokens (512K) declarados en el borrador |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (81 tensores en BF16) |
| Tamano de bloque | 8 (1 token ancla + 7 tokens borrador) |
| Capas objetivo extraidas | [2, 11, 23, 33, 41] |
| Token de mascara | 166143 |
| Selector | rank = 256, top_k = 16 |
| Modelo base | Nanbeige/Nanbeige4.3-3B-Dflash2 |
| Modelo objetivo | Nanbeige/Nanbeige4.3-3B (GGUF en Nanbeige/Nanbeige4.3-3B-GGUF) |
| Tamano del repo | 3,2 GB |
| Herramienta de conversion | `convert_hf_to_gguf.py` de ggml-org/llama.cpp (commit 94c8dd3) |

## Arquitectura y entrenamiento

DFlash 2 es un modelo borrador de decodificación especulativa basado en difusión de bloques. En lugar de predecir un único token siguiente, propone un bloque completo de 8 tokens (uno ancla y siete borrador) que el modelo objetivo verifica en paralelo. La arquitectura combina 5 capas de atención completa con convoluciones agrupadas y un selector de candidatos de bajo rango (rank 256, top_k 16) que elige entre las propuestas. El modelo consume activaciones extraídas de cinco capas concretas del objetivo (2, 11, 23, 33 y 41), lo que le permite condicionar sus propuestas al estado interno del modelo grande.

El interés técnico del emparejamiento está en que Nanbeige4.3-3B es un Looped Transformer con `num_loops = 2`: ejecuta sus 22 capas dos veces por token, lo que resulta en 44 capas de atención efectivas, una `lm_head` de 166K de vocabulario y unos 6,5B de parámetros activos efectivos por token, con 44 capas separadas de caché KV. La verificación de bloques de 8 tokens con DFlash 2 amortiza tanto las lecturas de pesos del bucle como las lecturas de la caché KV de 44 capas. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el material proporcionado.

## Capacidades

- Generación de tokens borrador para decodificación especulativa: propone bloques de hasta 8 tokens que el modelo objetivo verifica.
- Integración con llama.cpp mediante el tipo de especulación `draft-dflash2`.
- Aceleración de decodificación en el rango de 2,5 a 3,4 veces según configuración y longitud de contexto.
- Funciona con contextos largos (validado hasta 128K en GPU de 24 GB; declarado hasta 512K).
- Soporte de modo thinking en el modelo objetivo, con impacto medible en la tasa de aceptación.
- Idiomas: inglés y chino (los del modelo objetivo).
- No es un modelo conversacional autónomo: no genera respuestas por sí mismo, sino propuestas para verificación.
- No dispone de tool calling, function calling ni capacidades de agente propias.

## Casos de uso

- Aceleración de inferencia en producción: desplegar Nanbeige4.3-3B con este borrador en llama-server reduce la latencia de decodificación entre 2,1 y 2,5 veces en GPU A100, lo que abarata el coste por token en servicios de generación de texto.
- Servicio de chat con contexto largo: con una RTX 3090 de 24 GB y caché KV en Q8_0, el par objetivo-borrador cabe en unos 20,3 GiB y permite servir conversaciones de hasta 128K tokens con aceleración sostenida.
- Generación de código en pipelines: en pruebas con prompts de coding y math, el borrador alcanza 218 tok/s agregados sobre objetivo Q8_0, adecuado para autocompletado y generación de parches en herramientas de desarrollo.
- Razonamiento matemático con thinking desactivado: la configuración `enable_thinking=False` alcanza 340,1 tok/s en matemáticas con longitud media de aceptación de 5,94, útil en tareas de cálculo donde no se requiere cadena de pensamiento.
- Despliegue en estaciones de trabajo con GPU consumer: el borrador Q4_K_M ocupa 490 MiB y la versión Q8_0 888 MiB, por lo que se puede añadir a un servidor llama.cpp existente sin reemplazar el modelo objetivo.
- Evaluación de técnicas de decodificación especulativa: investigadores pueden reproducir los benchmarks de aceptación y latencia con los comandos documentados y comparar variantes de cuantización del borrador.
- Optimización de tareas SWE y bash: la suite de 4 prompts (coding, math, SWE bash, chat general) muestra aceleraciones de 1,77 a 2,0 veces, útil para agentes de terminal y automatización de tareas de sistema.

## Benchmarks y rendimiento

Resultados medidos en una NVIDIA A100-SXM4-40GB con llama-server (commit 94c8dd3, CUDA 13.0, `-c 8192`, `--spec-draft-n-max 7`):

| Objetivo | Borrador | Decodificacion agregada | Aceleracion | Tasa de aceptacion | Longitud media aceptada |
|---|---|---:|---:|---:|---:|
| BF16 | ninguno | 75,8 tok/s | 1,00x | — | 1,00 |
| BF16 | Dflash2-Q4_K_M | 191,6 tok/s | 2,53x | 47,5% | 4,33 |
| Q8_0 | ninguno | 101,1 tok/s | 1,00x | — | 1,00 |
| Q8_0 | Dflash2-Q8_0 | 216,3 tok/s | 2,14x | 39,4% | 3,76 |
| Q8_0 | Dflash2-Q4_K_M | 218,3 tok/s | 2,16x | 39,0% | 3,73 |
| Q6_K | ninguno | 110,3 tok/s | 1,00x | — | 1,00 |
| Q6_K | Dflash2-Q8_0 | 264,5 tok/s | 2,40x | 50,1% | 4,51 |
| Q6_K | Dflash2-Q4_K_M | 272,5 tok/s | 2,47x | 51,3% | 4,59 |

Suite de 4 prompts (512 tokens maximos: coding, math, SWE bash, chat general) en A100:

| Configuracion | Decodificacion agregada | Aceleracion | Tasa de aceptacion | Longitud media aceptada |
|---|---:|---:|---:|---:|
| BF16 baseline | 75,8 tok/s | 1,00x | — | 1,00 |
| BF16 + Dflash2-Q4_K_M | 144,9 tok/s | 1,91x | 31,0% | 3,15 |
| Q8_0 baseline | 101,5 tok/s | 1,00x | — | 1,00 |
| Q8_0 + Dflash2-Q4_K_M | 180,0 tok/s | 1,77x | 28,3% | 2,98 |
| Q6_K baseline | 110,4 tok/s | 1,00x | — | 1,00 |
| Q6_K + Dflash2-Q4_K_M | 202,3 tok/s | 1,83x | 32,2% | 3,24 |
| Q6_K + Dflash2-Q8_0 (temp=0.6, top_p=0.95, top_k=20) | 172,2 tok/s | 1,56x | 25,3% | 2,76 |
| Q6_K + Dflash2-Q8_0 (thinking desactivado) | 220,3 tok/s | 2,00x | 38,0% | 3,65 |

En la suite de 4 prompts con thinking desactivado, los desgloses por tarea alcanzan 340,1 tok/s en matemáticas (longitud media 5,94) y 299,2 tok/s en código (longitud media 5,21). No se han publicado en la información disponible resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K para este borrador; los datos disponibles son exclusivamente de latencia y aceptación.

## Requisitos de hardware

- VRAM del borrador: BF16 1,75 GB, Q8_0 0,93 GB, Q4_K_M 0,51 GB. Se suma a la VRAM del modelo objetivo.
- Configuración validada de 128K de contexto en 24 GB: objetivo Q8_0 más borrador Q8_0 con caché KV en Q8_0 ocupa aproximadamente 20,3 GiB.
- GPU recomendadas: NVIDIA A100-SXM4-40GB (validada), NVIDIA RTX 3090 de 24 GB (validada). Cualquier GPU con al menos 24 GB y soporte CUDA debería poder ejecutar la configuración documentada.
- Cabe en GPU consumer de gama alta: RTX 3090 y, por capacidad de memoria, modelos con 24 GB o más.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-bench`) con el tipo de especulación `draft-dflash2`. No se documenta soporte en vLLM, TGI ni Ollama en la información disponible.
- Parámetros críticos: usar `--spec-draft-n-max 7` (el valor por defecto de llama-server es 3 y limita la longitud media de aceptación a 4,0); activar `-fa on`, `-ngl 99` y `-ngld 99`.
- Throughput medido: entre 140 y 272 tok/s en A100 según configuración; la documentación menciona aceleraciones de 2,5 a 3,4 veces en decodificación real, especialmente en contextos de 32K a 128K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Dflash2 (este) | 872M | 512K declarados | Borrador de decodificacion especulativa | apache-2.0 | GGUF en Hugging Face |
| Nanbeige4.3-3B | no disponible | no disponible | Modelo objetivo (Looped Transformer, 22 capas x 2 bucles) | no disponible en esta ficha | GGUF en Nanbeige/Nanbeige4.3-3B-GGUF |
| Otros borradores de decodificacion especulativa | no disponible | no disponible | Borrador | no disponible | no disponible |

No se dispone en la información proporcionada de datos sobre otros modelos borrador comparables (por ejemplo, variantes EAGLE o Medusa) que permitan una comparación cuantitativa de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el modelo objetivo Nanbeige4.3-3B no produce respuestas utilizables. No debe desplegarse como generador de texto independiente.
- Dependencia estricta de la versión de llama.cpp: requiere el tipo de especulación `draft-dflash2`, disponible en el commit 94c8dd3 o posterior. Versiones anteriores no lo soportarán.
- El valor por defecto de `--spec-draft-n-max` en llama-server (3) degrada la longitud media de aceptación a 4,0; hay que ajustarlo a 7 manualmente.
- Idiomas limitados a inglés y chino según la model card; el rendimiento en castellano no está documentado y dependerá del modelo objetivo.
- La tasa de aceptación cae con sampling no greedy: con `temp=0.6, top_p=0.95, top_k=20` baja al 25,3% y la aceleración al 1,56x.
- El modo thinking del objetivo reduce la tasa de aceptación; desactivarlo mejora el rendimiento en bruto pero cambia la calidad de las respuestas.
- Riesgo de alucinación: heredado del modelo objetivo, ya que el borrador solo propone tokens que el objetivo verifica; no obstante, una verificación incorrecta podría dejar pasar propuestas de baja calidad.
- Sesgos: no documentados en la información disponible; al depender del objetivo, hereda los sesgos de este.
- Licencia apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo objetivo Nanbeige4.3-3B antes de desplegar en producción.
- El contexto declarado de 512K no se ha validado en la documentación más allá de 128K en GPU de 24 GB.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aj9o9/Nanbeige4.3-3B-Dflash2-GGUF
- Modelo base (borrador original): https://huggingface.co/Nanbeige/Nanbeige4.3-3B-Dflash2
- Modelo objetivo: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- GGUF del modelo objetivo: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-GGUF
- Blog de DFlash 2: https://inco.ai/blog/dflash2/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
