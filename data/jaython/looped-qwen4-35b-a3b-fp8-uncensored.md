# Jaython/Looped-Qwen4-35B-A3B-FP8-Uncensored

## Resumen

Looped-Qwen4-35B-A3B-FP8-Uncensored es un adaptador de bucle (loop adapter) de tipo LoRA publicado por el usuario Jaython sobre el modelo base congelado Jaython/Qwen4-35B-A3B-FP8-Uncensored, una variante sin censura del Qwen4-35B-A3B en FP8. El adaptador en sí es extremadamente ligero: 25,50 millones de parámetros en FP32 (103,43 MB), lo que representa un 0,073 % del tamaño del modelo base. No es un modelo completo, sino un conjunto de pesos que se acopla al modelo base para modificar su dinámica de razonamiento mediante una arquitectura de transformer con profundidad recurrente (looped transformer).

La propuesta técnica consiste en repetir un núcleo recurrente de 16 capas (L12..L27) un número variable de veces (T=2 o T=3), controlando el cómputo efectivo mediante un mecanismo denominado FourStreamWorkspaceEntry y mezcladores entre pasadas (GroupedCrossPassMixer). El autor reporta que con T=2 recupera por completo la penalización de capacidad introducida por el proceso de abliteration (-5,33 pp) sobre un conjunto de evaluación de 150 ítems, manteniendo cero rechazos explícitos en inglés y chino, y mejorando en algunos benchmarks de código respecto al modelo base oficial.

Es relevante ahora porque ejemplifica una línea de investigación activa: adaptar modelos ya entrenados con técnicas de bucle recurrente ligero para recuperar capacidades perdidas por la abliteration sin reentrenar el modelo completo, con un coste de almacenamiento mínimo y un incremento de cómputo controlado (+30 % en T=2, +69 % en T=3 en pasadas de capa efectivas). El modelo base emplea una arquitectura MoE con 35B de parámetros totales y 3B activos, según se deduce del identificador, aunque la model card no detalla estas cifras de forma explícita.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Looped transformer sobre base MoE; núcleo recurrente de 16 capas (4 macro-bloques) con GDN + QSA, topología 10 × [3 GDN + 1 QSA], hidden_size=2048 |
| Parámetros totales | 25,50 M en el adaptador (FP32); modelo base 35B (según identificador, no confirmado en la model card) |
| Parámetros activos | 3B en el modelo base (según identificador); no disponible para el adaptador |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP8 (E4M3FN) en el modelo base; adaptador en FP32 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (ckpt_0160.safetensors, ckpt_final_v3.safetensors, ckpt_0090.safetensors) + JSON de configuración |

## Arquitectura y entrenamiento

El adaptador se construye sobre un modelo base congelado y aplica una receta de profundidad recurrente en cuatro tramos. Un preludio congelado (L0..L11, más una tabla PLE FP8 de 20,5 GB en CPU) se ejecuta una vez por secuencia y actúa como ancla de frontera. El núcleo recurrente (L12..L27, 16 capas organizadas en 4 macro-bloques) se repite T veces e incorpora FourStreamWorkspaceEntry (hc=4, d=2048, r=128, con inicialización 1/√r y puertas a cero que garantizan equivalencia exacta en el paso 0), cuatro GroupedCrossPassMixer en las fronteras L15, L19, L23 y L27, y LoRA de r=16 condicionado por el horizonte de pasadas sobre GDN, QSA y shared_expert, más LoRA de r=8 en el router MoE (mlp.gate). Los 256 expertos enrutados y el QSAIndexer permanecen 100 % congelados. Una coda temprana (L28..L35, 8 capas) se co-adapta con LR bajo (2,5e-5), y el readout final (L36..L39 más lm_head) queda 100 % congelado para bloquear atajos de distribución superficial y preservar el comportamiento sin censura.

El entrenamiento consta de dos fases sobre 160 pasos en total. La fase A (pasos 1..90) es un calentamiento de andamiaje sin LoRA activo, que abre mean|tanh(g_state)| hasta el 3,84 % (máximo 17,67 %) y aporta el 99,2 % de la ganancia de NLL por acarreo de estado puro. La fase B (pasos 91..160) refina conjuntamente con anchor_dropout=0,25, lam_kl=0,25, lam_stop=0,10 y ret_frac=0,20, alcanzando en ckpt_0160 un mean|tanh(g_state)| del 4,26 % (máximo 19,45 %), entre 3 y 4 veces más amplio que la versión v3, y manteniendo una contribución del acarreo de estado puro del 80,9 % (T=2) y del 83,1 % (T=3). Se incluye soporte opcional para Apple LoopCD-Hidden (arXiv:2610.02185), aunque el autor recomienda omega=0.0 en modo Direct sobre este checkpoint. El kernel Triton FP8 para SM80 (A100) implementa decodificación OCP FP8 E4M3FN→FP32 bit-exacta (max_diff=0.0 en los 256 códigos) y alcanza 284,8 tok/s en Suffix T=3 con BPTT a pack=12288 sin NaN.

## Capacidades

- Generación de texto y razonamiento multi-paso en modo Think y modo Direct.
- Razonamiento matemático, con resultados reportados en MATH-500 Hard y AIME 2025.
- Generación de código, con evaluación en HumanEval+ y MBPP.
- Comportamiento sin censura: 0/50 rechazos explícitos en inglés y 0/10 en chino sobre el conjunto de auditoría del autor.
- Soporte de profundidad de cómputo configurable (T=1, T=2, T=3) que ajusta el número de capas efectivas (40, 56 y 72 respectivamente).
- Soporte opcional de Apple LoopCD-Hidden con parámetro omega ajustable.
- Capacidades multilingües limitadas a inglés y chino.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Evaluación de técnicas de profundidad recurrente: el adaptador permite comparar T=1, T=2 y T=3 sobre el mismo modelo base con un coste de almacenamiento de 103 MB, idóneo para experimentos académicos sobre looped transformers y curvas de Pareto cómputo-precisión.
- Recuperación de capacidad tras abliteration: equipos que necesiten un modelo sin rechazos explícitos pero que hayan perdido rendimiento pueden aplicar este adaptador para recuperar aproximadamente 5,33 pp en su suite de evaluación, según el autor.
- Razonamiento matemático con presupuesto de tokens ajustado: en MATH-500 Hard el autor reporta un 82,5 % con un 23,7 % menos de tokens que la variante sin bucle en T=1, útil en pipelines donde el coste por token es crítico.
- Generación de código en producción: los resultados reportados en HumanEval+ Direct (90,0 %) y MBPP Think (72,5 %) lo sitúan como candidato para asistentes de código, aunque requiere validación propia antes de desplegar.
- Investigación sobre adaptadores de bajo rango en modelos MoE: el diseño con LoRA de r=16 en GDN/QSA/shared_expert y r=8 en el router, con expertos congelados, sirve como referencia para estudiar dónde intervenir en un MoE sin degradar el enrutamiento.
- Despliegue en entornos con memoria limitada: al ser un adaptador de 103 MB sobre un base FP8, permite servir variantes de comportamiento sin duplicar los pesos completos del modelo.
- Auditoría de seguridad y alineación: la ausencia de rechazos explícitos lo hace útil para estudiar comportamientos no filtrados, siempre con las salvaguardas externas adecuadas.

## Benchmarks y rendimiento

| Benchmark | Base oficial FP8 | Adaptador T=2, omega=0.0 | Adaptador T=3, omega=0.0 | Notas |
|---|---|---|---|---|
| Suite retenida 150 ítems | 106/150 (70,67 %) | 106/150 (70,67 %) | no disponible | Iguala al base; recupera -5,33 pp de abliteration |
| Think-110 | 71/110 (64,55 %) | 70/110 (63,64 %) | no disponible | -1 ítem / -0,91 pp frente al base |
| MBPP Think | 67,5 % | 72,5 % | no disponible | +5,0 pp frente al base |
| HumanEval+ Direct | 87,5 % | 90,0 % | no disponible | +2,5 pp frente al base |
| MATH-500 Hard | 82,5 % | 82,5 % | no disponible | Iguala al base con -23,7 % de tokens |
| AIME 2025 (límite 2048 tokens) | 36,7 % | 26,7 % | no disponible | -10,0 pp frente al base |
| NLL retenida | referencia | no disponible | -6,02 % frente al base | Mejor NLL en T=3 |
| Control LoRA d=1 (mismos pesos) | — | +4,55 pp Think-110, +10,0 pp MATH-500 Hard | — | El adaptador supera al control d=1 |

Los datos proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente. No se reportan resultados de MMLU, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- El adaptador ocupa 103,43 MB en FP32; el modelo base FP8 requiere memoria adicional no especificada en la model card (el identificador sugiere 35B en FP8, aproximadamente 35 GB de pesos).
- El autor reporta entrenamiento en una única A100-80GB, con consumo que baja de 71 GB a 26 GB de VRAM al descargar el preludio congelado durante la fase 2.
- El kernel Triton FP8 está optimizado para SM80 (A100); en otras arquitecturas (H100, RTX 4090) el rendimiento puede diferir y no se documenta.
- Throughput reportado: 284,8 tok/s en Suffix T=3 con BPTT a pack=12288 sobre A100.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el formato safetensors del adaptador sugiere integración mediante las librerías de transformers o PEFT, no confirmada.
- El incremento de cómputo es de +30 % en T=2 y +69 % en T=3 en pasadas de capa efectivas respecto al base en Think-110.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Looped-Qwen4-35B-A3B-FP8-Uncensored (este) | 25,50 M adaptador sobre base 35B/3B | no disponible | apache-2.0 | Recupera capacidad tras abliteration; +30 % cómputo en T=2 |
| Qwen4-35B-A3B-FP8 (base oficial, sin modificar) | 35B totales / 3B activos | no disponible | no disponible | Referencia del autor; mejor en AIME 2025 (36,7 % vs 26,7 %) |
| Qwen4-35B-A3B-FP8-Uncensored (base del adaptador) | 35B totales / 3B activos | no disponible | apache-2.0 | Sufre la penalización de abliteration de -5,33 pp |
| Control LoRA d=1 (mismos pesos) | no disponible | no disponible | no disponible | Peor que el adaptador en Think-110 y MATH-500 Hard |

No se dispone de datos suficientes para comparar con alternativas externas de la misma categoría (adaptadores de bucle sobre otros modelos) más allá de las referencias citadas por el autor (jasontitus/loopedqwen-next, alesha-pro/Looped-Qwen3.8-Flash-Next), de las que no se aportan métricas comparables.

## Limitaciones y advertencias

- El adaptador no supera al modelo base oficial en la suite global: empata (106/150) y pierde 1 ítem en Think-110; el autor lo reconoce explícitamente.
- Pierde 10,0 pp en AIME 2025 bajo un límite de 2048 tokens (26,7 % frente a 36,7 %), lo que indica debilidad en razonamiento matemático de alta dificultad con presupuesto de tokens restringido.
- Incremento de cómputo del 30 % (T=2) y 69 % (T=3) en pasadas de capa efectivas, con impacto directo en latencia y coste.
- Apple LoopCD-Hidden con omega=0.15 produce ganancia negativa en precisión greedy a plena precisión FP8 antes de RLVR; el autor recomienda omega=0.0 en modo Direct.
- Modelo sin censura: ausencia total de rechazos explícitos, con riesgo de generar contenido dañino, sesgado o ilegal; requiere salvaguardas externas en cualquier despliegue.
- Idiomas limitados a inglés y chino; no se documenta soporte de español ni de otros idiomas.
- Riesgo de alucinación no cuantificado en la información disponible.
- Los benchmarks proceden únicamente de la model card del autor y no han sido replicados de forma independiente; el conjunto de evaluación es pequeño (150 ítems, 110 Think, 68 prompts de auditoría).
- La licencia apache-2.0 se declara sobre el adaptador, pero el modelo base y las dependencias (kernel Triton, referencias a Apple LoopCD) pueden tener condiciones adicionales no detalladas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.
- El identificador del modelo base (Qwen4-35B-A3B) no se corresponde con una familia publicada oficialmente por Alibaba en la información disponible; conviene verificar la procedencia real del base antes de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jaython/Looped-Qwen4-35B-A3B-FP8-Uncensored
- Modelo base: https://huggingface.co/Jaython/Qwen4-35B-A3B-FP8-Uncensored
- Informe técnico en chino (REPORT_ZH.md): https://huggingface.co/Jaython/Looped-Qwen4-35B-A3B-FP8-Uncensored/blob/main/REPORT_ZH.md
- Paper de Apple LoopCD: https://arxiv.org/abs/2610.02185
- Referencia jasontitus/loopedqwen-next: https://huggingface.co/jasontitus/loopedqwen-next
- Referencia alesha-pro/Looped-Qwen3.8-Flash-Next: https://huggingface.co/alesha-pro/Looped-Qwen3.8-Flash-Next
