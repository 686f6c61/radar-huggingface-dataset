# aj9o9/Nanbeige4.3-3B-Dflash2-GGUF

## Resumen

Nanbeige4.3-3B-Dflash2-GGUF es un conjunto de conversiones a formato GGUF del modelo borrador (draft model) oficial DFlash 2, desarrollado por Nanbeige LLM Lab como acelerador de decodificación especulativa para el modelo objetivo Nanbeige4.3-3B. Este repositorio, publicado por el usuario aj9o9, no contiene un modelo generativo autónomo, sino las versiones cuantizadas del borrador que se emparejan con los GGUF oficiales del modelo objetivo para acelerar la inferencia en llama.cpp.

El borrador emplea una arquitectura denominada `dflash` (DFlash 2), basada en difusión por bloques con decodificación especulativa: cinco capas de atención completa, convoluciones agrupadas y un selector de candidatos de bajo rango, con 872 millones de parámetros. En cada paso de verificación propone bloques de 8 tokens (1 token ancla más 7 tokens borrador), que el modelo objetivo valida en paralelo. El resultado son aceleraciones medidas de entre 1,8× y 2,5× en decodificación sobre una NVIDIA A100-SXM4-40GB.

La relevancia de este artefacto es práctica: permite obtener ganancias de throughput significativas en despliegues de llama.cpp sin cambiar el modelo objetivo ni reentrenar nada, simplemente añadiendo un fichero GGUF adicional de entre 0,51 GB y 1,75 GB según la cuantización. La versión recomendada, Q4_K_M, ofrece prácticamente la misma tasa de aceptación que BF16 con un tamaño de 490 MiB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `dflash` (DFlash 2: 5 capas de atención completa, convoluciones agrupadas, selector de bajo rango) |
| Parámetros totales | 872.445.184 (872M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 524.288 (512K) |
| Tipos de cuantización | BF16, Q8_0, Q4_K_M |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (81 tensores en BF16) |
| Tamaño de bloque | 8 (1 token ancla + 7 tokens borrador) |
| Capas objetivo extraídas | [2, 11, 23, 33, 41] |
| Token de máscara | ID 166143 |
| Selector | rank = 256, top_k = 16 |
| Modelo base | Nanbeige/Nanbeige4.3-3B-Dflash2, Nanbeige/Nanbeige4.3-3B |

## Arquitectura y entrenamiento

El borrador DFlash 2 es un modelo de decodificación especulativa por difusión de bloques. En lugar de predecir un único token siguiente, genera un bloque de 8 posiciones (un token ancla más 7 tokens candidatos) que el modelo objetivo verifica en una sola pasada. Para ello extrae las salidas de cinco capas concretas del objetivo (índices 0-based [1, 10, 22, 32, 40] sobre las 44 capas en bucle del Nanbeige4.3-3B) y las procesa mediante cinco capas de atención completa combinadas con convoluciones agrupadas y un selector de candidatos de bajo rango (rank 256, top_k 16). Esta combinación permite mantener un coste computacional bajo (872M parámetros) mientras se preserva la información contextual necesaria para proponer tokens con alta probabilidad de aceptación.

La información disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en el borrador. El repositorio se limita a documentar la conversión a GGUF mediante `convert_hf_to_gguf.py` de llama.cpp (commit `94c8dd3`) y la verificación end-to-end en una A100-SXM4-40GB. La innovación técnica principal es el propio mecanismo de difusión por bloques con selector de bajo rango, que sustituye a los borradores autoregresivos convencionales y eleva la longitud media de aceptación hasta 4,59 tokens en el mejor caso medido.

## Capacidades

- Aceleración de decodificación especulativa: propone bloques de 8 tokens que el modelo objetivo Nanbeige4.3-3B verifica en paralelo.
- Integración nativa con llama.cpp mediante `--spec-type draft-dflash2`.
- Soporte de contexto largo: el borrador declara hasta 524.288 tokens, alineado con el objetivo.
- Compatibilidad con modo thinking del objetivo (`enable_thinking=True/False`), con mayor tasa de aceptación cuando el pensamiento está desactivado.
- Funcionamiento con decodificación greedy (`temp=0.0`) y con muestreo (`temp=0.6, top_p=0.95, top_k=20`), aunque con menor aceptación en este último caso.
- Idiomas: inglés y chino, heredados del modelo objetivo.
- No es un modelo generativo autónomo: no debe usarse sin el modelo objetivo emparejado.

## Casos de uso

- Aceleración de servidores de inferencia en producción: desplegar `llama-server` con el objetivo Q8_0 o Q6_K y el borrador Q4_K_M para elevar el throughput de 101 a 218 tok/s (Q8_0) o de 110 a 272 tok/s (Q6_K) en una A100, reduciendo coste por token sin cambiar el modelo servido.
- Asistentes de código de baja latencia: en tareas de coding con `enable_thinking=True` se alcanzan 299,2 tok/s con longitud media de aceptación 5,21, lo que reduce el tiempo hasta el primer bloque completo en autocompletado y generación de parches.
- Razonamiento matemático interactivo: con `enable_thinking=False` el borrador logra 340,1 tok/s en matemáticas (longitud media 5,94), adecuado para tutores o verificadores que necesitan respuestas rápidas en pasos cortos.
- Despliegue en una sola GPU consumer o de gama media: el borrador Q4_K_M ocupa 490 MiB, por lo que puede convivir con el objetivo cuantizado en GPUs de 24 GB (RTX 4090) o incluso en configuraciones con offload parcial.
- Evaluación comparativa de técnicas de decodificación especulativa: sirve como referencia reproducible para medir tasas de aceptación y speedup frente a borradores autoregresivos en pipelines de investigación.
- Servicios de chat multi-turno con contexto largo: el soporte de 512K tokens del borrador permite mantener la aceleración en conversaciones extensas sin truncar el historial.
- Automatización de tareas SWE (bash, parches): el conjunto de 4 prompts del autor incluye SWE Bash, donde el borrador mantiene speedups de 1,77× a 1,91×, útil en agentes que ejecutan comandos y editan ficheros.

## Benchmarks y rendimiento

Medidos por el autor en una NVIDIA A100-SXM4-40GB con llama.cpp (commit `94c8dd3`, CUDA 13.0, `-ngl 99 -ngld 99 -fa on -c 8192 -np 1 --spec-draft-n-max 7`).

Completions completas (2048 tokens máx., `enable_thinking=True`, greedy `temp=0.0`, coding + math):

| Objetivo | Borrador | Decodificación (tok/s) | Speedup | Tasa de aceptación | Longitud media aceptada |
|---|---|---:|---:|---:|---:|
| BF16 | ninguno | 75,8 | 1,00× | — | 1,00 |
| BF16 | Dflash2-Q4_K_M | 191,6 | 2,53× | 47,5% | 4,33 |
| Q8_0 | ninguno | 101,1 | 1,00× | — | 1,00 |
| Q8_0 | Dflash2-Q8_0 | 216,3 | 2,14× | 39,4% | 3,76 |
| Q8_0 | Dflash2-Q4_K_M | 218,3 | 2,16× | 39,0% | 3,73 |
| Q6_K | ninguno | 110,3 | 1,00× | — | 1,00 |
| Q6_K | Dflash2-Q8_0 | 264,5 | 2,40× | 50,1% | 4,51 |
| Q6_K | Dflash2-Q4_K_M | 272,5 | 2,47× | 51,3% | 4,59 |

Suite de 4 prompts (512 tokens cada uno: coding, math, SWE bash, chat general):

| Configuración | Decodificación (tok/s) | Speedup | Tasa de aceptación | Longitud media aceptada |
|---|---:|---:|---:|---:|
| BF16 baseline | 75,8 | 1,00× | — | 1,00 |
| BF16 + Dflash2-BF16 | 140,0 | 1,85× | 31,1% | 3,16 |
| BF16 + Dflash2-Q8_0 | 143,9 | 1,90× | 31,4% | 3,18 |
| BF16 + Dflash2-Q4_K_M | 144,9 | 1,91× | 31,0% | 3,15 |
| Q8_0 baseline | 101,5 | 1,00× | — | 1,00 |
| Q8_0 + Dflash2-Q8_0 | 179,7 | 1,77× | 28,9% | 3,02 |
| Q8_0 + Dflash2-Q4_K_M | 180,0 | 1,77× | 28,3% | 2,98 |
| Q6_K baseline | 110,4 | 1,00× | — | 1,00 |
| Q6_K + Dflash2-Q8_0 | 196,2 | 1,78× | 31,5% | 3,20 |
| Q6_K + Dflash2-Q4_K_M | 202,3 | 1,83× | 32,2% | 3,24 |
| Q6_K + Dflash2-Q8_0 (temp=0.6, top_p=0.95, top_k=20) | 172,2 | 1,56× | 25,3% | 2,76 |
| Q6_K + Dflash2-Q8_0 (`enable_thinking=False`) | 220,3 | 2,00× | 38,0% | 3,65 (math: 340,1 tok/s, len 5,94; code: 299,2 tok/s, len 5,21) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) para el borrador en la información disponible, ya que su función es acelerar al objetivo, no generar de forma autónoma.

## Requisitos de hardware

- VRAM del borrador: 1,75 GB en BF16, 0,93 GB en Q8_0 y 0,51 GB en Q4_K_M. Debe sumarse a la VRAM del modelo objetivo Nanbeige4.3-3B (aproximadamente 6-7 GB en Q8_0).
- GPU recomendadas: A100-SXM4-40GB (configuración medida por el autor), H100 para mayor throughput, RTX 4090 (24 GB) para el par objetivo + borrador en Q4_K_M o Q8_0 con contexto moderado.
- Cabe en GPU consumer: sí, con el objetivo en Q4_K_M o Q8_0 y el borrador en Q4_K_M, en GPUs de 16-24 GB. Con contexto de 512K completo se requiere offload o GPUs de mayor memoria.
- Opciones de despliegue: exclusivamente llama.cpp (`llama-server`), con las flags `--spec-type draft-dflash2`, `--spec-draft-n-max 7`, `-ngl 99 -ngld 99 -fa on`. Requiere una versión de llama.cpp posterior al commit `94c8dd3`.
- Throughput estimado: 180-272 tok/s de decodificación agregada en A100 según cuantización del objetivo y del borrador; hasta 340 tok/s en matemáticas con thinking desactivado.
- Advertencia de configuración: `llama-server` fija por defecto `--spec-draft-n-max 3`, lo que limita la longitud media de aceptación a 4,0; es imprescindible pasar `--spec-draft-n-max 7`.

## Comparativa con modelos similares

No se dispone de datos de otros borradores de decodificación especulativa comparables en la información proporcionada (por ejemplo, borradores EAGLE, Medusa o borradores autoregresivos convencionales) con métricas medidas en el mismo hardware y configuración. La comparativa disponible es interna al propio repositorio: el borrador DFlash2 frente a la ejecución sin borrador del objetivo Nanbeige4.3-3B, cuyos resultados se recogen en la sección de benchmarks.

| Alternativa | Parámetros | Contexto | Speedup medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sin borrador (objetivo solo) | 3B (objetivo) | 512K | 1,00× | Apache-2.0 | Nanbeige/Nanbeige4.3-3B-GGUF |
| DFlash2 BF16 | 872M | 512K | 1,85-1,91× | Apache-2.0 | este repo |
| DFlash2 Q8_0 | 872M | 512K | 1,77-2,40× | Apache-2.0 | este repo |
| DFlash2 Q4_K_M | 872M | 512K | 1,77-2,53× | Apache-2.0 | este repo (recomendado) |

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo objetivo Nanbeige4.3-3B (y sus GGUF oficiales) para funcionar; por sí solo no genera texto útil.
- Dependencia de versión: necesita una build de llama.cpp con soporte `draft-dflash2` (posterior al commit `94c8dd3`); versiones anteriores no lo cargarán.
- Configuración frágil: si no se ajusta `--spec-draft-n-max 7`, la aceleración se degrada notablemente (longitud media de aceptación limitada a 4,0).
- Menor ganancia con muestreo: con `temp=0.6, top_p=0.95, top_k=20` el speedup cae a 1,56× y la aceptación al 25,3%, frente a greedy.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado y probablemente herede las limitaciones del objetivo.
- Riesgo de alucinación: el borrador no genera contenido final, pero una baja tasa de aceptación en dominios fuera de coding/math reduce la ventaja práctica.
- Sesgos: no documentados en la información disponible; se heredan los del modelo objetivo Nanbeige4.3-3B.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia del objetivo y de la build de llama.cpp utilizada.
- Repositorio con 0 descargas y creado en diciembre de 2026: no hay validación comunitaria independiente de los resultados reportados por el autor.
- El tamaño de contexto de 512K es una declaración del borrador; el contexto efectivo en producción dependerá de la VRAM y de la configuración del servidor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aj9o9/Nanbeige4.3-3B-Dflash2-GGUF
- Modelo borrador original: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-Dflash2
- Modelo objetivo: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- GGUF oficiales del objetivo: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-GGUF
- Blog de DFlash 2: https://inco.ai/blog/dflash2/
- llama.cpp (upstream): https://github.com/ggml-org/llama.cpp
