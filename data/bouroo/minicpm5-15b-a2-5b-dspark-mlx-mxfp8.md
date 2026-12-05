# bouroo/MiniCPM5-15B-A2.5B-DSpark-mlx-mxfp8

## Resumen

MiniCPM5-15B-A2.5B-DSpark-mlx-mxfp8 es la conversión a MLX y cuantización MXFP8 del drafter DSpark publicado por OpenBMB para los modelos objetivo (target) MiniCPM5-15B-A2.5B, una familia MoE de MiniCPM5. No es un modelo de generación autónomo: es un modelo auxiliar de decodificación especulativa que propone bloques de tokens que el modelo objetivo verifica en paralelo. Su función es acelerar la inferencia del target sin cambiar su arquitectura ni sus pesos, únicamente el dtype.

El drafter tiene 5 capas, dimensión oculta 2048, tamaño de bloque 8, rango de Markov 256 y una cabeza de confianza. Ocupa 422 MB en un único archivo (frente a 818 MB en BF16), con cuantización MXFP8 de grupo 32 (8,25 bits por peso). El repo declara 428.633.601 parámetros en los safetensors.

Es relevante porque permite ganancias medidas de 1,37× a 1,44× en throughput sobre hardware Apple Silicon (M4 Pro 48 GB), especialmente en prompts de código. La licencia es Apache-2.0, heredada del modelo base de OpenBMB. Requiere `mlx-vlm>=0.8.3`, versión en la que aterrizó el runtime del drafter `dspark`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificación especulativa DSpark (5 capas, hidden 2048, block size 8, Markov rank 256, cabeza de confianza) sobre runtime MLX |
| Parametros totales | 428.633.601 |
| Parametros activos | no aplica (el drafter no es MoE; el target MiniCPM5-15B-A2.5B sí lo es) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP8, group size 32 (8,25 bpw); el original en BF16 ocupa 818 MB |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), un único archivo de 422 MB |

## Arquitectura y entrenamiento

El drafter es un modelo auxiliar de propuesta de bloques para decodificación especulativa. Propone bloques de hasta 8 tokens que el target verifica en paralelo; la cabeza de confianza y el componente de Markov (rango 256) modelan la aceptación de las propuestas. La arquitectura es distinta de la del target: 5 capas con dimensión oculta 2048, frente al MoE MiniCPM5-15B-A2.5B que sirve de modelo objetivo.

Los pesos provienen de `openbmb/MiniCPM5-15B-A2.5B-DSpark`; esta conversión solo cambia el dtype (de BF16 a MXFP8) y el runtime (MLX). No se detallan en la información disponible los datos de entrenamiento del drafter, el número de tokens, la composición del dataset ni si hubo RLHF o DPO. Tampoco se documenta ninguna innovación de entrenamiento más allá del propio esquema DSpark de propuesta-verificación.

## Capacidades

- Aceleración de decodificación especulativa: propone bloques de tokens para que el target MiniCPM5-15B-A2.5B los verifique, con ganancias medidas de 1,37× (target MXFP4) y 1,44× (target MXFP8) en M4 Pro.
- Independencia de la cuantización del target: funciona tanto con `bouroo/MiniCPM5-15B-A2.5B-mlx-mxfp4` como con `bouroo/MiniCPM5-15B-A2.5B-mlx-mxfp8`.
- Especialización en código: los prompts de código son los que más se benefician (hasta 1,78× en un prompt individual).
- Integración con `mlx-vlm` mediante `load_drafter` y el parámetro `draft_model` de `generate`.
- No es un modelo de generación autónomo: no produce respuestas por sí mismo, solo propuestas para el target.
- Soporte de thinking mode heredado del target: el ejemplo de la model card usa `enable_thinking=False` y advierte que con thinking activado la salida greedy divaga en paráfrasis del prompt en lugar de código.
- Tool calling, agentes, visión o audio: no disponibles en el drafter (dependen del target, no de este repo).

## Casos de uso

- Aceleración de asistentes de código en local: emparejar el drafter con el target MXFP4 o MXFP8 en un Mac con Apple Silicon para reducir latencia en autocompletado y generación de funciones, donde se midieron ganancias de hasta 1,78×.
- Pipelines de CI/CD con generación de código: usar el par target+drafter en `mlx-vlm` para tareas de generación de tests o parches, aprovechando que los prompts de código son los que más se benefician.
- Prototipado de agentes de codificación en portátil: desplegar el target cuantizado MXFP4 (7,7 GB) más el drafter (422 MB) en un M4 Pro 48 GB para iterar sin GPU dedicada.
- Evaluación de decodificación especulativa: usar este repo como referencia reproducible para medir ratios de aceptación y throughput en MLX con el runtime `dspark`.
- Servicio de generación de texto con requisitos de latencia: integrar en una aplicación que ya usa `mlx-vlm` y acepte pequeñas divergencias no deterministas a cambio de mayor throughput.
- Investigación sobre verificadores especulativos: estudiar el comportamiento de la cabeza de confianza y el componente de Markov en la aceptación de bloques, dado que la model card documenta divergencias no explicadas.

## Benchmarks y rendimiento

Mediciones de la model card en M4 Pro 48 GB, greedy, `mlx-vlm` 0.8.2 (git `3c1d839`), en proceso, 8 prompts fijos (6 de código, 2 de prosa), tope de 350 tokens, A/B emparejado en un mismo proceso, mediana de 3 ejecuciones:

| Target | Sin drafter | Con drafter | Ratio |
|---|---|---|---|
| MXFP4 (7,7 GB) | 104,1 tok/s | 137,4 tok/s | 1,37× |
| MXFP8 (15,5 GB) | 65,2 tok/s | 77,0 tok/s | 1,44× |

Ratios por prompt para MXFP4: `1,47 1,17 1,37 1,78 1,30 1,73 0,84 1,38`. Para MXFP8: `1,42 1,14 1,63 1,68 1,46 1,74 0,93 0,96`. En MXFP4 un prompt de ocho fue más lento (0,84×); en MXFP8 dos (0,93× y 0,96×), ambos de prosa/explicación, donde las propuestas se rechazan y el trabajo de verificación se desperdicia. La model card advierte que las cifras fueron inestables entre ejecuciones separadas (el baseline MXFP8 osciló entre 43,9 y 76,6 tok/s según la presión de memoria), por lo que se usan ratios emparejados.

## Requisitos de hardware

- VRAM/RAM para el drafter: 422 MB en MXFP8; 818 MB en BF16.
- VRAM/RAM del target: 7,7 GB para MXFP4 y 15,5 GB para MXFP8.
- Hardware de referencia: Apple Silicon M4 Pro con 48 GB de memoria unificada.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el runtime es MLX, exclusivo de Apple Silicon.
- Cabe en consumer: sí, en Macs con memoria unificada suficiente para el par target+drafter (el ejemplo usa 48 GB).
- Despliegue: `mlx-vlm>=0.8.3` con `load_drafter` y `generate(..., draft_model=..., draft_kind=...)`; el `kind` devuelto es `"dflash"`.
- Incompatibilidad conocida: LM Studio (`omlx@0.8.0`) no acepta este drafter para `minicpm5_moe` porque la decodificación especulativa está restringida por una lista blanca de tipos de modelo.
- Latencia y throughput: ver tabla de benchmarks (104,1 → 137,4 tok/s en MXFP4; 65,2 → 77,0 tok/s en MXFP8).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Runtime | Rendimiento medido |
|---|---|---|---|---|---|---|
| bouroo/MiniCPM5-15B-A2.5B-DSpark-mlx-mxfp8 (este) | Drafter especulativo MLX MXFP8 | 428,6 M | no disponible | Apache-2.0 | mlx-vlm >= 0.8.3 | 1,37×–1,44× sobre target |
| openbmb/MiniCPM5-15B-A2.5B-DSpark | Drafter original BF16 | no disponible (818 MB) | no disponible | Apache-2.0 | runtime original (no MLX) | no disponible |
| bouroo/MiniCPM5-15B-A2.5B-mlx-mxfp4 | Target MoE cuantizado MXFP4 | no disponible | no disponible | Apache-2.0 | mlx-vlm | 104,1 tok/s sin drafter |
| bouroo/MiniCPM5-15B-A2.5B-mlx-mxfp8 | Target MoE cuantizado MXFP8 | no disponible | no disponible | Apache-2.0 | mlx-vlm | 65,2 tok/s sin drafter |

No se dispone de otros drafters MLX comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere siempre un target MiniCPM5-15B-A2.5B compatible y el runtime `mlx-vlm>=0.8.3`.
- Salida no bit-idéntica: en 5 prompts de código sobre el target MXFP4, 4 de 5 coincidieron exactamente; el quinto difirió solo en un nombre de parámetro (`lst` frente a `nested_list`) con código correcto. El mecanismo de divergencia no está establecido; en un punto de divergencia el hueco top-2 de logits era 1,69 y una reproducción completa del prefijo coincidió con la continuación especulativa. Para reproducibilidad byte a byte, ejecutar sin drafter.
- Ganancia no uniforme: en prosa algunos prompts son más lentos (0,84× en MXFP4; 0,93× y 0,96× en MXFP8). Tratarlo como drafter para agentes de código, no como acelerador universal.
- Inestabilidad de mediciones: el baseline puede variar mucho entre ejecuciones separadas por presión de memoria.
- Thinking mode: con thinking activado la salida greedy divaga en paráfrasis del prompt en lugar de código; usar `enable_thinking=False` para tareas de código.
- Incompatibilidad con LM Studio: el motor actual no acepta este drafter para `minicpm5_moe`.
- Idiomas y contexto: no disponibles en la información proporcionada.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia; los pesos del drafter provienen de OpenBMB y la conversión MLX se atribuye a bouroo.

## Enlaces

- Repo Hugging Face: https://huggingface.co/bouroo/MiniCPM5-15B-A2.5B-DSpark-mlx-mxfp8
- Modelo base (drafter original): https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-DSpark
- Target MLX MXFP4: https://huggingface.co/bouroo/MiniCPM5-15B-A2.5B-mlx-mxfp4
- Target MLX MXFP8: https://huggingface.co/bouroo/MiniCPM5-15B-A2.5B-mlx-mxfp8
- Runtime requerido: `mlx-vlm>=0.8.3` (no se proporciona URL en la información disponible)
