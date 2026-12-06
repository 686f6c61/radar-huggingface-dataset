# CanadaApollo6/Qwen3.8-Flash-Next-DFlash2

## Resumen

Qwen3.8-Flash-Next-DFlash2 es un modelo borrador (draft model) para decodificación especulativa, no un modelo de lenguaje autónomo. Lo desarrolla Inco AI y esta pensado para acelerar la inferencia del modelo objetivo Qwen/Qwen3.8-Flash-Next. Con 603 millones de parámetros, se ejecuta dentro de un servidor de decodificación especulativa (SGLang) y propone bloques de tokens que el modelo objetivo verifica después. La copia alojada en CanadaApollo6 es un espejo sin modificaciones del repositorio original incoai/Qwen3.8-Flash-Next-DFlash2.

La innovación principal es DFlash 2, un borrador de difusión por bloques que predice un bloque completo de tokens en una sola pasada y conserva los mejores candidatos en cada posición; un selector ligero traza después una ruta coherente entre ellos. Las convoluciones dinámicas de dos tomas en el backbone evitan que la calidad del borrador se degrade hacia el final del bloque. La decodificación es sin pérdida: la salida greedy coincide exactamente con la del modelo objetivo y el muestreo preserva su distribución.

Es relevante porque ofrece aceleraciones medibles sobre el MTP integrado de Flash-Next sin alterar la calidad de la generación. En un NVIDIA GB300 con TP1 alcanza hasta 1.82× de speedup frente a decodificación autorregresiva en MATH-500 a concurrencia 1, y hasta 1.73× en GSM8K a concurrencia 32. Su licencia Apache-2.0 facilita la integración en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de difusión por bloques (block-diffusion drafter) con convoluciones dinámicas de dos tomas y selector de ruta de candidatos; se ejecuta junto a un transformer objetivo (Qwen3.8-Flash-Next) |
| Parametros totales | 603.065.600 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el tamaño de bloque de especulación es 4, limitado por la implementación QSA) |
| Tipos de cuantizacion | El repositorio se sirve con `--speculative-draft-model-quantization unquant` (sin cuantizar); no se documentan otras opciones |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers); tamaño del repo 1.2 GB |

## Arquitectura y entrenamiento

DFlash 2 es un borrador de difusión por bloques para decodificación especulativa. A diferencia de un borrador autorregresivo token a token, predice un bloque completo de tokens en una sola pasada y mantiene los mejores candidatos en cada posición del bloque; un selector ligero traza después una única ruta coherente a través de esos candidatos. El backbone incorpora convoluciones dinámicas de dos tomas que mantienen la calidad del borrador estable hacia el final del bloque, un problema habitual en los borradores paralelos. El modelo se entrena sobre el modelo objetivo Qwen/Qwen3.8-Flash-Next, del que hereda la distribución que debe reproducir.

La decodificación resultante es sin pérdida: la salida greedy coincide exactamente con la del modelo objetivo y el muestreo preserva su distribución, de modo que el borrador solo aporta velocidad, no cambios en la calidad. El tamaño de bloque de especulación es 4 (3 tokens borrador por paso de verificación), limitado por la implementación actual de Qwen Sparse Attention (QSA). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de tokens borrador para decodificación especulativa: predice bloques de tokens que el modelo objetivo verifica, acelerando la inferencia sin alterar la salida.
- Decodificación sin pérdida: la salida greedy es idéntica a la del modelo objetivo y el muestreo conserva su distribución.
- Aceleración sobre MTP: supera al MTP integrado de Flash-Next en longitud de aceptación y throughput en todas las tareas evaluadas.
- Compatibilidad con SGLang mediante el algoritmo especulativo DFLASH y un parche de captura de características del objetivo incluido en el repositorio.
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües por sí mismo: esas capacidades dependen del modelo objetivo Qwen3.8-Flash-Next.
- No es un modelo autónomo: no puede usarse para generación de texto directa sin el servidor de decodificación especulativa y el modelo objetivo.

## Casos de uso

- Servicio de inferencia de alto throughput: desplegar Qwen3.8-Flash-Next con DFlash 2 en SGLang para atender cargas concurrentes; a concurrencia 32 alcanza 2.907 tok/s en GSM8K frente a 1.680 tok/s autorregresivos (1.73×).
- Reducción de latencia en asistentes interactivos: a concurrencia 1, el speedup de 1.63× en MT-Bench reduce el tiempo de respuesta percibido en conversaciones multi-turno.
- Generación de código en producción: en HumanEval y MBPP logra 1.72× y 1.80× de speedup a concurrencia 1, adecuado para pipelines de CI/CD que generan o completan código.
- Razonamiento matemático a gran escala: en MATH-500 y GSM8K ofrece 1.82× y 1.79× a concurrencia 1, útil en servicios de resolución de problemas matemáticos.
- Sustitución del MTP integrado: equipos que ya sirven Flash-Next con su MTP pueden cambiar a DFlash 2 para ganar entre 1.31× y 1.73× adicionales según tarea y concurrencia.
- Evaluación de técnicas de decodificación especulativa: sirve como referencia reproducible para comparar borradores de difusión por bloques frente a borradores autorregresivos en entornos de investigación.

## Benchmarks y rendimiento

Evaluación sobre el checkpoint oficial Qwen/Qwen3.8-Flash-Next-FP8 con SGLang en un NVIDIA GB300 (TP1), bloque de especulación 4, temperatura 1.0, top-p 0.95, top-k 20, esfuerzo de razonamiento xhigh y máximo de 4096 tokens nuevos.

Longitud de aceptación (mayor es mejor):

| Tarea | MTP | DFlash 2 |
|---|---:|---:|
| GSM8K | 3.08 | 3.26 |
| MATH-500 | 2.93 | 3.17 |
| HumanEval | 2.52 | 2.94 |
| MBPP | 2.65 | 3.06 |
| MT-Bench | 2.50 | 2.83 |

Throughput a concurrencia 1 (tok/s de salida y speedup frente a autorregresivo):

| Tarea | Autorregresivo | MTP | DFlash 2 |
|---|---:|---:|---:|
| GSM8K | 205.4 | 326.0 (1.59×) | 368.2 (1.79×) |
| MATH-500 | 210.5 | 325.9 (1.55×) | 383.6 (1.82×) |
| HumanEval | 211.3 | 296.9 (1.40×) | 363.8 (1.72×) |
| MBPP | 210.5 | 304.7 (1.45×) | 378.3 (1.80×) |
| MT-Bench | 211.2 | 285.1 (1.35×) | 343.8 (1.63×) |

Throughput a concurrencia 8:

| Tarea | Autorregresivo | MTP | DFlash 2 |
|---|---:|---:|---:|
| GSM8K | 924.8 | 1.122,5 (1.21×) | 1.312,6 (1.42×) |
| MATH-500 | 998.1 | 1.248,4 (1.25×) | 1.473,1 (1.48×) |
| HumanEval | 999.5 | 1.138,2 (1.14×) | 1.397,5 (1.40×) |
| MBPP | 987.7 | 1.156,9 (1.17×) | 1.420,0 (1.44×) |
| MT-Bench | 966.7 | 1.075,6 (1.11×) | 1.261,8 (1.31×) |

Throughput a concurrencia 32:

| Tarea | Autorregresivo | MTP | DFlash 2 |
|---|---:|---:|---:|
| GSM8K | 1.680,9 | 2.027,5 (1.21×) | 2.907,3 (1.73×) |
| MATH-500 | 2.075,9 | 2.566,6 (1.24×) | 3.173,3 (1.53×) |
| HumanEval | 2.072,2 | 2.321,2 (1.12×) | 3.039,6 (1.47×) |
| MBPP | 2.044,0 | 2.390,8 (1.17×) | 3.131,0 (1.53×) |
| MT-Bench | 1.884,1 | 2.201,8 (1.17×) | 2.695,5 (1.43×) |

## Requisitos de hardware

- VRAM estimada para el borrador: unos 1,2 GB en bfloat16 (603 M parámetros); se sirve sin cuantizar (`unquant`).
- El borrador no funciona solo: requiere el modelo objetivo Qwen3.8-Flash-Next-FP8, cuyos requisitos de VRAM dominan el despliegue.
- GPU validada: NVIDIA GB300 con TP1. No se documentan pruebas en otras GPU.
- GPU de consumo: no hay datos publicados sobre funcionamiento en RTX 4090 u otras GPU de consumo; el borrador cabe en memoria, pero el modelo objetivo condiciona la viabilidad.
- Despliegue: SGLang (commit 3c560089e1818a5217a73f2168273485a5350341) con `--speculative-algorithm DFLASH`, `--speculative-num-draft-tokens 4` y el parche `patches/qwen38-dflash2-capture.patch` aplicado hasta que el soporte llegue upstream. También se menciona text-generation-inference en los tags, pero no se documenta su uso con este borrador.
- Latencia y throughput: ver tabla de benchmarks; el speedup frente a autorregresivo oscila entre 1.31× y 1.82× según tarea y concurrencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-DFlash2 | Borrador de difusión por bloques | 603 M | no disponible | Hasta 1.82× de speedup frente a autorregresivo; aceptación 2.83-3.26 | Apache-2.0 | Hugging Face (espejo del original de Inco AI) |
| MTP integrado de Flash-Next | Borrador autorregresivo nativo | no disponible | no disponible | Hasta 1.59× de speedup; aceptación 2.50-3.08 | La del modelo objetivo | Integrado en Qwen3.8-Flash-Next |
| DFlash (versión original) | Borrador de difusión por bloques | no disponible | no disponible | Referencia académica (ICML 2026); sin cifras comparativas en esta ficha | no disponible | GitHub z-lab/dflash |

## Limitaciones y advertencias

- No es un modelo de lenguaje autónomo: no genera texto por sí mismo ni puede usarse sin el servidor de decodificación especulativa y el modelo objetivo.
- Dependencia de un parche no upstream: requiere aplicar `patches/qwen38-dflash2-capture.patch` sobre un commit concreto de SGLang, validado solo en TP1; la compatibilidad futura no está garantizada.
- Tamaño de bloque limitado a 4 por la implementación actual de QSA; bloques mayores podrían alterar el rendimiento observado.
- Solo se han publicado evaluaciones en un NVIDIA GB300; el comportamiento en otras GPU (incluidas de consumo) es desconocido.
- No se documentan sesgos, tasas de alucinación ni cobertura de idiomas del borrador; esas propiedades dependen del modelo objetivo, que conserva su distribución exacta.
- El repositorio es un espejo sin modificaciones; la autoría y el mantenimiento corresponden a Inco AI, no al titular de esta copia.
- Licencia Apache-2.0 permite uso comercial, pero debe citarse el trabajo original (DFlash 2 y el paper DFlash de ICML 2026) según la model card.

## Enlaces

- Hugging Face (este espejo): https://huggingface.co/CanadaApollo6/Qwen3.8-Flash-Next-DFlash2
- Repositorio original: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Modelo objetivo: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Checkpoint objetivo FP8: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- Blog de DFlash 2: https://inco.ai/blog/dflash2/
- GitHub de DFlash: https://github.com/z-lab/dflash
- SGLang: https://github.com/sgl-project/sglang
