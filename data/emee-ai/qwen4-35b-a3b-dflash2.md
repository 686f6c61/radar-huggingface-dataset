# emee-ai/Qwen4-35B-A3B-Dflash2

## Resumen

Qwen4-35B-A3B-Dflash2 es un modelo borrador (draft model) de decodificacion especulativa desarrollado por emee-ai para acelerar la inferencia del modelo objetivo Qwen4-35B-A3B. No es un modelo generativo autonomo: se trata de un checkpoint auxiliar que propone tokens en paralelo para que el modelo objetivo los verifique en SGLang, reduciendo el numero de pasos de decodificacion necesarios. Su relevancia radica en que permite aumentar la longitud de aceptacion (acceptance length, AL) durante el servicio, lo que se traduce en menor latencia sin alterar la calidad de las respuestas del modelo objetivo.

Tecnicamente implementa la arquitectura `DFlash2DraftModel` con 5 capas causales GQA, un tamano oculto de 2.048, 16 cabezas de consulta y 2 cabezas KV, con atencion de ventana deslizante de 2.048 tokens. El checkpoint contiene 395.158.784 parametros en BF16 distribuidos en 81 tensores, y se sirve junto al modelo objetivo (en la evaluacion del autor, la build NVFP4 `RadixArk/Qwen4-35B-A3B-NVFP4`). Su ventana de verificacion es de 8 tokens: un ancla mas 7 propuestas.

El modelo se publico el 4 de diciembre de 2026 y esta pensado exclusivamente para despliegues con SGLang que soporten los taps DFlash de Qwen4. No dispone de model card con informacion sobre licencia, idiomas ni uso comercial, y no cuenta con descargas ni interacciones en Hugging Face en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel (5 capas causales GQA, ventana deslizante de 2.048 tokens) |
| Parametros totales | 395.158.784 |
| Parametros activos | no disponible (no es un modelo MoE; es un draft para un objetivo MoE) |
| Longitud de contexto | 1.048.576 posiciones configuradas (evaluado a 40.960 tokens de contexto de servicio) |
| Tipos de cuantizacion | BF16 (checkpoint publicado); el objetivo se sirve en NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (un unico archivo BF16) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa de tipo DFlash2, compuesto por 5 capas causales con atencion GQA (16 cabezas de consulta, 2 cabezas KV) y un tamano oculto de 2.048. Emplea atencion de ventana deslizante de 2.048 tokens y un selector de rango 256 con top-k 16. La anchura de verificacion es de 8 tokens (un ancla y 7 propuestas), y utiliza capas auxiliares del objetivo en los indices [19, 23, 27, 31, 35]. La cache KV del borrador consume 5.120 bytes por token en BF16.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens utilizados ni si se aplicaron tecnicas de RLHF o DPO. El checkpoint se distribuye en BF16 y requiere, para su servicio, el modelo objetivo Qwen4-35B-A3B, que aporta el embedding, la cabeza de salida, el tokenizador y la plantilla de chat. La innovacion principal es la propuesta paralela de tokens con verificacion por bloques en SGLang, que reduce el numero de pasos de decodificacion del modelo objetivo.

## Capacidades

- Aceleracion de decodificacion especulativa: propone hasta 7 tokens por paso para verificacion por el modelo objetivo.
- Verificacion por bloques (`--speculative-use-block-verification`) en SGLang.
- Integracion con el modelo objetivo Qwen4-35B-A3B para heredar tokenizador, plantilla de chat y cabeza de salida.
- No genera respuestas de forma autonoma: su funcion es exclusivamente proponer tokens candidatos.
- No dispone de tool calling, agentes, vision ni audio propios; esas capacidades pertenecen al modelo objetivo.
- Soporte multilingue: no disponible (depende del objetivo y no se documenta).

## Casos de uso

- Servicio de inferencia de baja latencia: desplegar Qwen4-35B-A3B con este borrador en SGLang para reducir el numero de pasos de decodificacion por respuesta, manteniendo la calidad del objetivo.
- Chat interactivo de alto throughput: con concurrencia 64 y contexto de 40.960 tokens, el borrador eleva la longitud de aceptacion a 4,354 en modo sampling (T=1.0), lo que se traduce en menos pasos de verificacion por turno.
- Generacion de codigo en produccion: en HumanEval y MBPP alcanza AL de 4,519 y 4,521 respectivamente (T=1.0), adecuado para pipelines que sirven generacion de codigo con el objetivo Qwen4.
- Razonamiento matematico: en GSM8K y MATH-500 logra AL de 5,535 y 5,017 (T=1.0), util en servicios de resolucion de problemas donde el modo thinking esta activo.
- Despliegue en una sola GPU: el checkpoint BF16 ocupa 0,8 GB y la evaluacion se realizo con TP1 en GB300, lo que permite integrarlo en nodos con una sola GPU junto al objetivo NVFP4.
- Evaluacion y benchmarking de decodificacion especulativa: sirve como referencia para medir AL con el harness de SpecForge en distintos datasets.

## Benchmarks y rendimiento

Los resultados publicados miden longitud de aceptacion (AL), no calidad de respuesta. Se obtuvieron con thinking activo, plantilla de chat por defecto, TP1 en GB300, objetivo NVFP4 `RadixArk/Qwen4-35B-A3B-NVFP4` (revision `7d83fac3`), contexto de servicio de 40.960 tokens, concurrencia 64 y verificacion por bloques.

| Dataset | Llamadas | AL, T=1.0 | AL, greedy |
|---|---:|---:|---:|
| GSM8K | 1.319 | 5,535 | 5,800 |
| MATH-500 | 500 | 5,017 | 5,385 |
| AIME 2026 | 30 | 3,982 | 4,329 |
| HumanEval | 164 | 4,519 | 4,933 |
| MBPP | 257 | 4,521 | 4,817 |
| MT-Bench | 160 turnos (80 conversaciones) | 2,785 | 3,008 |
| Conjunto agregado (6) | 2.430 | 4,354 | 4,664 |

Adicionalmente, en 80 prompts de codigo de SPEED-Bench (temperature=1.0, top_p=0.95, limite de salida de 4.096 tokens, concurrencia 64) la AL media fue de 3,91 en 5 ejecuciones, con rango de 3,88 a 3,94. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval pass@1, GSM8K accuracy) en la informacion disponible.

## Requisitos de hardware

- VRAM del borrador: aproximadamente 0,8 GB para el checkpoint BF16; la cache KV del borrador consume 5.120 bytes por token en BF16.
- VRAM total: debe sumarse la del modelo objetivo Qwen4-35B-A3B (en la evaluacion, build NVFP4).
- GPU recomendadas: la evaluacion se realizo en GB300 con TP1; no se documentan otras GPU.
- GPU de consumo: no se especifica compatibilidad con RTX 4090 u otras GPU consumer; el requisito depende del objetivo y del soporte de SGLang para los taps DFlash de Qwen4.
- Despliegue: exclusivamente SGLang, con `--speculative-algorithm DFLASH`, `--speculative-dflash-block-size 8`, `--speculative-draft-kv-cache-dtype bf16` y `--speculative-use-block-verification`. La build de SGLang debe capturar los taps DFlash de Qwen4 (`radixark/sglang-day0-qwen4` en `e5465283`).
- Latencia y throughput: no se publican cifras de latencia o throughput; solo se reporta la longitud de aceptacion.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos borradores comparables (otros drafts DFlash2, EAGLE o Medusa para Qwen4) en la documentacion proporcionada. La comparativa se limita al propio modelo objetivo y sus builds:

| Modelo | Rol | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Qwen4-35B-A3B-Dflash2 (este) | Borrador especulativo | 395.158.784 | 1.048.576 configurado / 40.960 evaluado | no disponible | Hugging Face (emee-ai) |
| RadixArk/Qwen4-35B-A3B-NVFP4 | Objetivo en NVFP4 | no disponible | no disponible | no disponible | Hugging Face (RadixArk) |
| Qwen/Qwen4-35B-A3B | Objetivo base | no disponible | no disponible | no disponible | Hugging Face (Qwen) |

## Limitaciones y advertencias

- No es un modelo autonomo: sin el objetivo Qwen4-35B-A3B no puede generar respuestas.
- La licencia no esta declarada, lo que impide confirmar el uso comercial.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinacion propios; dependen del modelo objetivo.
- Las evaluaciones se realizaron a 40.960 tokens de contexto, aunque el modelo configura 1.048.576 posiciones; la calidad de aceptacion a la longitud maxima no esta establecida.
- La metrica AL mide comportamiento de decodificacion, no calidad de respuesta ni throughput.
- Requiere una build especifica de SGLang (`radixark/sglang-day0-qwen4` en `e5465283`) que capture los taps DFlash de Qwen4.
- Es obligatorio usar `--speculative-draft-kv-cache-dtype bf16`; con la cache KV FP4 por defecto del objetivo, el borrador falla durante la captura de CUDA graph.
- El modelo se publico con 0 descargas y 0 likes, sin validacion externa de la comunidad.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/emee-ai/Qwen4-35B-A3B-Dflash2
- Modelo objetivo NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- SGLang: https://github.com/sgl-project/sglang
- SpecForge: https://github.com/sgl-project/SpecForge
- Build de SGLang con taps DFlash de Qwen4: https://github.com/radixark/sglang-day0-qwen4
- Dataset AIME 2026: https://huggingface.co/datasets/math-ai/aime26
