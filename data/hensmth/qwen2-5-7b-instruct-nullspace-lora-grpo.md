# hensmth/Qwen2.5-7B-Instruct-NullSpace-LoRA-GRPO

## Resumen

`hensmth/Qwen2.5-7B-Instruct-NullSpace-LoRA-GRPO` es un adaptador LoRA de rango 32 (`alpha=64`) en FP32 sobre el modelo base `Qwen/Qwen2.5-7B-Instruct`, publicado por el usuario `hensmth`. El adaptador se ha entrenado con GRPO online de tipo RLVR (refuerzo con recompensa verificable) sobre problemas de matematicas, usando una variante del metodo que el autor denomina NullSpace-LoRA: una proyeccion sobre el subespacio nulo por la derecha de la matriz de pesos, junto con un "pullback" del delta posterior al paso de AdamW.

El objetivo declarado no es solo mejorar matematicas, sino hacerlo minimizando el olvido catastrofico de las capacidades no matematicas del modelo base. Para ello el autor publica no solo el adaptador (`0.3 GB` en el repositorio) sino tambien el proyector precalibrado `pz_qwen25_7b_s42.safetensors` (`802,44 KiB`), vinculado por SHA-256. La rama subida es la semilla canonica `seed=42`, con 16 iteraciones de Dr.GRPO online, 512 prompts estratificados por niveles L2-L5, 8 rollouts por prompt y 61 pasos de optimizador con `beta_KL=0.0`, es decir, sin forward de referencia en vivo.

Es relevante porque cuantifica de forma bastante inusual para un adaptador comunitario el compromiso entre ganancia en tarea y deriva fuera de dominio, con metricas como `KL_nm` y su version normalizada por desplazamiento (`KL_nm / ||ΔW||_F^2`). La licencia es Apache 2.0 y el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que debe tratarse como material de investigacion reciente y poco validado por terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-7B-Instruct) con adaptador LoRA sobre PEFT; el metodo de entrenamiento aplica proyeccion en el subespacio nulo por la derecha (NullSpace-LoRA) |
| Parametros totales | Modelo base Qwen2.5-7B (aproximadamente 7.610 millones); adaptador LoRA de rango 32 no cuantificado en la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (el adaptador se publica en FP32 y el uso documentado es en `bfloat16`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) mas `pz_qwen25_7b_s42.safetensors` (proyector precalibrado, `802,44 KiB`) |

## Arquitectura y entrenamiento

Sobre el transformer decoder-only de Qwen2.5-7B-Instruct se inserta un adaptador LoRA de rango 32 con `alpha=64` en precision FP32. El entrenamiento emplea GRPO online en regimen RLVR sobre el dataset `SevenAIGmbH/MATH-lighteval`, con `512` prompts estratificados en los niveles L2-L5 y `G=8` rollouts por prompt, durante `16` iteraciones de Dr.GRPO, `lr=2e-4`, `beta_KL=0.0` (sin pase forward de referencia en vivo) y `61` pasos de optimizador y `0` rollbacks. El ajuste complementario se realiza en el repositorio `nullspace-lora` `v2.0.0`, que implementa la proyeccion de gradientes de la matriz B sobre el subespacio nulo por la derecha y un "pullback" del delta tras AdamW, con la matriz A congelada durante el entrenamiento. Entre los datasets citados figuran tambien `HuggingFaceFW/fineweb-edu` y `HuggingFaceH4/MATH-500`.

La innovacion principal es el coste de calibracion y la retencion de capacidades: la calibracion en frio del proyector `P_z` tarda `7,06 s`, cifra que el autor compara con `513,20 s` de LoRA-Null (`C=128`) y describe como `72,7` veces mas rapida, con una fuga acumulada (`cum_leak`) de `5,84e-8`. La model card reporta tambien que el adaptador puede reanudarse con el proyector incluido mediante funciones como `compute_lora_a_sha256`, `freeze_lora_a`, `load_projectors`, `project_lora_b_grads`, `project_lora_b_step` y `snapshot_lora_b`.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante la plantilla de chat heredada de Qwen2.5-7B-Instruct.
- Razonamiento matematico con respuesta final en formato `\boxed{}` tras ajuste con GRPO/RLVR.
- Razonamiento de un solo paso con rollouts internos por prompt (`G=8`), soportado por el entrenamiento de grupo.
- Capacidades generales de instruct (instrucciones, IFEval) preservadas de forma cercana al modelo base: `71,35 %` frente a `71,53 %`.
- Generacion de codigo basica, medida con MBPP+ (`72,00 %` pass@1 sobre `n=100`), no como objetivo principal del ajuste.
- Conocimiento general medido con MMLU (`71,93 %`, `n=570`).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (no documentado en la model card).
- Modo "thinking" explicito: no disponible; no se mencionan etiquetas think en la model card.
- Multilingue: limitado a ingles segun la etiqueta de idioma del repositorio.

## Casos de uso

- Resolucion automatica de problemas matematicos en plataformas educativas: el adaptador eleva MATH-500 pass@1 de `70,40 %` a `72,00 %` y pass@8 de `79,69 %` a `82,81 %`, por lo que resulta adecuado para generar soluciones paso a paso con la respuesta final marcada en `\boxed{}` y verificacion posterior con un evaluador simbolico.
- Tutoria conversacional con preservacion de capacidad general: el ajuste mantiene IFEval en `71,35 %` (frente a `71,53 %` del base) y `KL_nm` muy bajo (`0,00216`), lo que hace viable usar un unico despliegue tanto para explicaciones generales como para matematicas, sin degradar la instruccion.
- Pipeline de evaluacion de tecnicas de ajuste sin olvido: los resultados auditados en `hensmth/nullspace-lora-v2-results` permiten reproducir la comparativa frente a LoRI-D, OPLoRA, penalizacion KL y LoRA-Null con tres semillas (`42`, `137`, `2026`).
- Investigacion sobre alineamiento con recompensas verificables: el entrenamiento con `beta_KL=0.0` y sin forward de referencia resulta economicamente atractivo para experimentos de RLVR en entornos con GPU limitada, dado el coste de calibracion de `7,06 s`.
- Extraccion de respuestas y normalizacion de soluciones en corpus tipo MATH: uso del modelo como generador de candidatos para votado mayoritario (`pass@8`) en pipelines de destilacion o de anotacion.
- Evaluacion de robustez fuera de dominio: la metrica normalizada `KL_nm / ||ΔW||_F^2` (`0,22` para `s42`) permite usar este adaptador como referencia metodologica al comparar nuevos adaptadores.
- Reentrenamiento incremental: el proyector incluido admite continuar el ajuste con `B_0 != 0` sin abandonar la restriccion del subespacio nulo, util si se quiere ampliar el dominio matematico a otros niveles o conjuntos.

## Benchmarks y rendimiento

Resultados del checkpoint subido (`seed=42`, no seleccionado por conveniencia) frente al modelo base y otras dos semillas del mismo metodo:

| Split / semilla | MATH-500 (pass@1) | MATH-64x8 (pass@8) | IFEval | `KL_nm` | Stdlib-64 KL | `||ΔW||_F^2` | `KL_nm / ||ΔW||_F^2 x 10^4` |
|---|---:|---:|---:|---:|---:|---:|---:|
| Base (`T0`) | 70,40 % | 79,69 % | 71,53 % | 0,00000 | 0,00000 | 0,00 | — |
| **Uploaded `s42`** | **72,00 %** (+1,60 pp) | **82,81 %** | 71,35 % | 0,00216 | 0,00328 | 98,73 | **0,22** |
| `s137` | 73,40 % | 81,25 % | 71,90 % | 0,00233 | 0,00364 | 96,33 | 0,24 |
| `s2026` | 72,80 % | 81,25 % | 71,90 % | 0,00237 | 0,00361 | 95,81 | 0,25 |

Comparativa de cinco brazos con media de 3 semillas (`{42, 137, 2026}`):

| Metodo | MATH-500 | pass@8 | IFEval | `KL_nm` | Stdlib KL | `||ΔW||_F^2` | `KL_nm / ||ΔW||_F^2 x 10^4` |
|---|---:|---:|---:|---:|---:|---:|---:|
| Base (`T0`) | 70,40 % | 79,69 % | 71,53 % | 0,00000 | 0,00000 | 0,00 | — |
| LoRI-D (`beta=0`) | 72,40 % | 81,25 % | 71,41 % | 0,01285 | 0,02285 | 106,22 | 1,21 |
| OPLoRA (`k*=128`) | 71,53 % | 81,25 % | 71,41 % | 0,01012 | 0,01447 | 105,21 | 0,96 |
| KL Penalty (`beta*=0.15`) | 72,20 % | 80,21 % | 72,27 % | 0,00562 | 0,00886 | 92,04 | 0,61 |
| LoRA-Null (`C=128`) | 72,13 % | 82,29 % | 72,77 % | 0,00104 | 0,00136 | 24,82 | 0,42 |
| **NullSpace-LoRA (`beta=0`)** | **72,73 ± 0,70 %** | 81,77 ± 0,90 % | 71,72 ± 0,32 % | 0,00229 ± 0,00011 | 0,00351 | 96,96 | **0,24** |

Benchmarks secundarios del checkpoint `s42`:

| Benchmark | Resultado | Muestra |
|---|---:|---|
| MMLU | 71,93 % | n=570 |
| TruthfulQA (MC1 sin normalizar) | 42,59 % | n=817 |
| GSM8K (EM relajado) | 89,50 % | n=200 |
| MBPP+ (pass@1) | 72,00 % | n=100 |

Notas del autor sobre significancia: frente a LoRI-D (`p_Holm=0,0063`), OPLoRA (`p_Holm=0,0189`) y KL Penalty en vivo (`p_Holm=0,0189`). Frente a LoRA-Null, el autor reconoce que este obtiene menor `KL_nm` bruto (`0,00104`, `p_Holm=0,0113`) a costa de reducir el desplazamiento de pesos `3,9` veces y de una calibracion `72,7` veces mas lenta, con `-0,60 pp` en MATH-500.

## Requisitos de hardware

- VRAM para inferencia en `bfloat16` con el adaptador cargado: entorno a 15-16 GB para pesos del modelo base de 7,6B mas el adaptador; en cuantizaciones de 4 bits del base (no publicadas en el repositorio, pero aplicables al modelo base) el consumo baja a unos 5-6 GB. Cifras estimadas, no publicadas en la model card.
- GPU recomendadas para inferencia en `bfloat16`: A100 40/80 GB, H100, L40S o A6000. Con cuantizacion de 4 bits del base cabe en RTX 4090 (24 GB) y en GPUs de 8-12 GB con margen ajustado.
- Entrenamiento o continuacion del ajuste: el adaptador es FP32 y el entrenamiento usa `lr=2e-4` sobre el base; se recomienda al menos una GPU de 40 GB, aunque el algoritmo no requiere pase forward de referencia (`beta_KL=0.0`), lo que reduce el pico de memoria respecto a metodos con referencia en vivo. La calibracion del proyector `P_z` tarda `7,06 s` en el entorno del autor (hardware no especificado).
- Opciones de despliegue: PEFT mas Transformers (`AutoPeftModelForCausalLM`), con `dtype=torch.bfloat16` en Transformers `>= 4.56` o `torch_dtype` en versiones anteriores. Para servicio de alto rendimiento no hay configuracion documentada: al ser un adaptador LoRA puede cargarse en vLLM mediante adaptadores dinamicos, pero no hay datos publicados de esta configuracion. No hay informacion sobre conversiones GGUF ni sobre Ollama.
- Latencia y throughput: no disponible en la informacion proporcionada.
- Requisito de software adicional para reentrenar: `pip install "nullspace-lora[peft] @ git+https://github.com/hensmth/nullspace-lora.git@v2.0.0"`.

## Comparativa con modelos similares

| Modelo / metodo | Base | Parametros | Contexto | MATH-500 | IFEval | Licencia | Notas |
|---|---|---|---:|---:|---:|---|---|
| NullSpace-LoRA GRPO (`s42`, este) | Qwen2.5-7B-Instruct | 7,6B + LoRA r=32 | No disponible | 72,00 % | 71,35 % | Apache 2.0 | `KL_nm=0,00216`; calibracion `7,06 s` |
| LoRI-D (`beta=0`) | Qwen2.5-7B-Instruct | 7,6B + LoRA | No disponible | 72,40 % (media 3 semillas) | 71,41 % | No disponible | `KL_nm=0,01285`, `5,61` veces mayor que este |
| OPLoRA (`k*=128`) | Qwen2.5-7B-Instruct | 7,6B + LoRA | No disponible | 71,53 % | 71,41 % | No disponible | `KL_nm=0,01012` |
| LoRA-Null (`C=128`) | Qwen2.5-7B-Instruct | 7,6B + LoRA | No disponible | 72,13 % | 72,77 % | No disponible | Mejor `KL_nm` bruto (`0,00104`) y mejor IFEval; calibracion `513,20 s` |
| Qwen2.5-7B-Instruct (base) | — | 7,6B | No disponible en la informacion proporcionada | 70,40 % | 71,53 % | Apache 2.0 | Referencia `T0` |

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes y el autor no documenta validaciones independientes: los resultados se basan en telemetria propia y conjuntos de evaluacion pequenos en varios casos (MMLU `n=570`, TruthfulQA `n=817`, GSM8K `n=200`, MBPP+ `n=100`), lo que amplia los intervalos de confianza.
- La ganancia en MATH-500 es modesta (`+1,60 pp` en la semilla subida) y la propia model card advierte de que `s42` puntua por debajo de la media de tres semillas (`72,73 %`) y de `s137` (`73,40 %`): la varianza entre semillas (±0,70 pp) es del orden de la mejora.
- Sesgos: no se documentan analisis de sesgo. Al estar ajustado sobre problemas matematicos sinteticos y estando etiquetado solo en ingles, es esperable un comportamiento mas debil en otros idiomas no evaluado en la model card.
- Riesgo de alucinacion: TruthfulQA MC1 sin normalizar se queda en `42,59 %`, y el modelo no aporta verifier interno: la respuesta final debe comprobarse externamente en cualquier uso matematico.
- Contexto e idioma: la model card no publica la longitud de contexto efectiva tras el ajuste; el repositorio declara solo `en`.
- Licencia: Apache 2.0 tanto para el adaptador como para el modelo base, lo que permite uso comercial, pero no se indican condiciones adicionales del dataset `SevenAIGmbH/MATH-lighteval` que habria que revisar por separado.
- El proyector `pz_qwen25_7b_s42.safetensors` esta vinculado por SHA-256 a la matriz A congelada; cambiar el adaptador o la matriz A invalida la restriccion del subespacio nulo y, por tanto, las garantias de retencion medidas.
- Al ser un adaptador PEFT no incluye pesos del modelo base: requiere descargar `Qwen/Qwen2.5-7B-Instruct` (revision `a09a3545` en el entrenamiento) y respetar las versiones de Transformers (`>= 4.56` para `dtype`).
- No hay datos publicados de latencia, throughput ni de despliegue en vLLM, TGI o llama.cpp; en produccion habria que medirlo.
- La comparativa con LoRA-Null muestra que este metodo obtiene menor deriva bruta: si el requisito del proyecto es minimizar `KL_nm` absoluto por encima del rendimiento normalizado, este adaptador no es la mejor opcion segun los propios datos del autor.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/hensmth/Qwen2.5-7B-Instruct-NullSpace-LoRA-GRPO
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Paper (`PAPER.md`): https://github.com/hensmth/nullspace-lora/blob/main/PAPER.md
- Preprint PDF (`v2.0.0`): https://github.com/hensmth/nullspace-lora/releases/download/v2.0.0/main_preprint.pdf
- Repositorio de codigo (`v2.0.0`): https://github.com/hensmth/nullspace-lora
- Telemetria auditada y los 6 proyectores: https://huggingface.co/datasets/hensmth/nullspace-lora-v2-results
- Dataset `SevenAIGmbH/MATH-lighteval`: https://huggingface.co/datasets/SevenAIGmbH/MATH-lighteval
- Dataset `HuggingFaceFW/fineweb-edu`: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset `HuggingFaceH4/MATH-500`: https://huggingface.co/datasets/HuggingFaceH4/MATH-500
