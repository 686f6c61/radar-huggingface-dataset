# executionakata/Qwen4-35B-A3B-ja-kit

## Resumen

Qwen4-35B-A3B-ja-kit es un conjunto de artefactos de optimizacion para el modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario executionakata bajo licencia Apache-2.0. No se trata de un modelo entrenado desde cero ni de un fine-tuning de los pesos base, sino de un kit de parches que modifica la cabeza de salida (LM head), anade un LoRA de rango 1 y ofrece tablas de sesgo de logits para reforzar el comportamiento en japones y reducir la fuga de caracteres y texto en chino.

El objetivo del kit es adaptar un modelo multilingue generico a un uso centrado en japones (con soporte de ingles) sin reentrenar los pesos. Para ello combina tres mecanismos: cabezas GGUF pre-construidas con filas anuladas o amortiguadas, un vector de control ortogonalizado (solo compatible con el motor Strata) y listas de prohibicion de tokens aplicables en tiempo de ejecucion mediante logit_bias en llama.cpp.

La relevancia actual radica en que demuestra una via de bajo coste (el repositorio ocupa 2,5 GB y el LoRA pesa menos de 1 MiB) para controlar el sesgo idiomatico de un modelo MoE grande sin reentrenar. Ahora bien, el kit depende de un motor propietario (Strata) para varias de sus funciones y presenta advertencias explicitas de incompatibilidad con llama.cpp en el caso del vector de control.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) sobre transformer; el kit actua sobre la LM head y anade LoRA y vector de control |
| Parametros totales | 79.872 (dato de safetensors del repo del kit); el modelo base se denomina 35B-A3B |
| Parametros activos | 3B (segun la nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (cabezas), Q8_0 (opcion de construccion), F32 (LoRA); el modelo base se distribuye en quants Unsloth como UD-Q4_K_S, UD-Q4_K_XL |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cabezas, LoRA, vector de control); scripts en Python |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos de aproximadamente 35B parametros totales y 3B activos por token. El kit no reentrena estos pesos: en su lugar, genera artefactos que se aplican en inferencia. La pieza central son las cabezas de salida condicionales en GGUF (Q6_K), que reescriben filas del vocabulario: en la variante cond_a20 se anulan de forma estricta 53.214 filas de japones estricto, se amortiguan condicionalmente 92.210 filas de prosa inglesa y se dejan intactas 102.896 filas. La variante strict aplica un anulado exacto (max |Δz| = 0.0) sobre 53.214 filas.

El segundo componente es un LoRA de rango 1 en F32 (rank=1, alpha=1.0) de apenas 1 MiB, verificado en llama.cpp 1.1.0-dev mediante deltas de log-odds relativos a un ancla. El tercero es un vector de control ortogonalizado por Gram-Schmidt sobre las capas 34 a 38 con escala 0.8, calibrado para el modo sustractivo de Strata y expresamente incompatible con el modo aditivo de llama.cpp. Adicionalmente se incluyen tablas de logit_bias pregeneradas (ja-strict, ja-zh-only, ja-novel) y scripts de construccion y parcheo de la cabeza.

## Capacidades

- Generacion de texto y razonamiento en japones e ingles sobre el modelo base Qwen4-35B-A3B.
- Generacion de codigo: la cabeza cond_a20 mantiene un Top-1 del 99,30% en el conjunto de codigo con KL de 0,00097.
- Comportamiento de agente: Top-1 del 99,50% en el conjunto agent con la cabeza cond_a20.
- Escritura creativa en japones: la cabeza cond_novel reduce la aparicion de prosa inglesa en TitleCase por cada 1000 tokens a 0,05.
- Supresion de fuga de chino: las tablas de prohibicion eliminan 0 de 5.994 tokens prohibidos en el Top-64 con las cabezas condicionales.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible.
- Modo thinking: la model card recomienda el muestreo oficial de Qwen4-35B-A3B Thinking (temperature=1.0, top_p=0.95, top_k=20, min_p=0.0).

## Casos de uso

- Atencion al cliente en japones: aplicar la cabeza cond_a20 o el LoRA de rango 1 sobre el modelo base permite mantener respuestas en japones sin derivar a prosa inglesa ni a caracteres chinos, algo critico en conversaciones multi-turno con usuarios nipones.
- Generacion de codigo en produccion: la cabeza cond_a20 conserva un Top-1 del 99,30% en el conjunto de codigo, por lo que puede integrarse en pipelines de generacion y revision de codigo sin degradar la calidad respecto al modelo original.
- Escritura creativa y narrativa en japones: la cabeza cond_novel, con perfil novel (α_lower=3.0, α_title=1.8), reduce la fuga de prosa inglesa y mejora la perplejidad en el conjunto ja_novel hasta 35,809 con el vector de control.
- Agentes automatizados: el rendimiento en el conjunto agent (Top-1 del 99,50%) permite usar el modelo en flujos de razonamiento multi-paso donde las respuestas deben mantenerse en japones.
- Despliegue con restricciones de memoria: el LoRA de 1 MiB y las tablas de logit_bias de aproximadamente 4 MB permiten aplicar el ajuste idiomatico sobre quants ya existentes (UD-Q4_K_S) sin re-descargar pesos completos.
- Localizacion de productos para el mercado japones: las tablas ja-strict y ja-zh-only eliminan caracteres vietnamitas, hangul, cirilico y frases chinas auditadas, utiles en la generacion de textos de interfaz y documentacion.
- Investigacion sobre control de sesgo idiomatico: los scripts build_conditional_head.py y patch_lm_head_ja.py sirven como referencia reproducible para estudiar tecnicas de parcheo de la LM head sin reentrenamiento.

## Benchmarks y rendimiento

Resultados verificados sobre UD-Q4_K_XL + Q8_0 PLE, sin logit_bias en tiempo de ejecucion, en la matriz de 5.994 posiciones de Strata quant_quality.py (kv=fp16):

| Condicion | code Top-1 / KL | english Top-1 / KL / PPL | agent Top-1 / KL | ja_novel PPL | Prohibidos en Top-64 | ja_novel EN/1k (Title/1k) |
|---|---|---|---|---|---|---|
| Stock (no_ja) [REF] | 100,00% / 0,00000 | 100,00% / 0,00000 / 5,538 | 100,00% / 0,00000 | 37,734 | 1.344 | 2,54 |
| cond_a20 (coding: 2.0/0.8, solo) | 99,30% / 0,00097 | 97,80% / 0,00150 / 5,534 | 99,50% / 0,00065 | 36,249 (-3,94%) | 0 | 1,11 (0,11) |
| cond_a20 + CVEC | 98,50% / 0,00467 | 92,19% / 0,03029 / 5,882 | 94,49% / 0,05114 | 35,970 (-4,67%) | 0 | 1,16 (0,10) |
| cond_novel (novel: 3.0/1.8, solo) | 99,20% / 0,00225 | 97,50% / 0,00261 / 5,559 | 99,50% / 0,00108 | 36,084 (-4,37%) | 0 | 1,02 (0,05) |
| cond_novel + CVEC (prosa recomendada) | 98,50% / 0,00530 | 91,59% / 0,03277 / 5,922 | 94,59% / 0,05191 | 35,809 (-5,10%) | 0 | 1,10 (0,06) |

Verificacion en vivo con llama.cpp 1.1.0-dev sobre Qwen4-35B-A3B-UD-Q4_K_S: el LoRA de rango 1 desplaza los log-odds relativos al ancla (a_ja · h = 0,7818) en la secuencia de escala 0,0 -> 0,5 -> 1,0 -> 0,0, con japones intacto en 0,0000, ingles en minusculas de -0,7818 a -1,5637, ingles en TitleCase de -0,3127 a -0,6255, texto extranjero de -2,3455 a -4,6910 y reinicio a 0,000000; el codigo en ingles puro sube +0,0894. El parcheo completo de la cabeza sobre el shard de 22 GB tardo 24,2 s y la carga en llama-server 1.1.0-dev, 8,6 s. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El kit en si es ligero: 2,5 GB de repositorio, con cabezas de 397,85 MiB cada una, LoRA de 0,96 MiB y tablas de prohibicion de aproximadamente 4 MB.
- El requisito real de VRAM lo determina el modelo base Qwen4-35B-A3B. Con cuantizacion UD-Q4_K_S o UD-Q4_K_XL sobre 35B parametros totales, se necesita una GPU con memoria suficiente para el conjunto de pesos cuantizados; no se especifica la cifra exacta en la informacion disponible.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del modelo base, se situa en la gama de A100/H100 o GPUs de consumo de gama alta con suficiente VRAM; no se confirma en la model card.
- Opciones de despliegue: llama.cpp (llama-server 1.1.0-dev verificado) y el motor Strata (necesario para las cabezas condicionales, el vector de control y los perfiles coding/novel). El LoRA funciona en llama.cpp sin parchear el modelo base.
- Latencia y throughput: no disponible. Solo se documenta el tiempo de parcheo (24,2 s para un shard de 22 GB) y de carga (8,6 s) en llama-server.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ja-kit (este) | 35B totales / 3B activos (base) | no disponible | Kit de parches para japones sobre Qwen4-35B-A3B | Apache-2.0 | Hugging Face (GGUF, LoRA, CVEC, scripts) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Modelo MoE multilingue sin ajuste idiomatico | Apache-2.0 (segun el kit) | Hugging Face |
| Quants Unsloth de Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | Cuantizaciones UD-Q4_K_S / UD-Q4_K_XL del base | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks estandar para establecer una comparacion de rendimiento con modelos de la misma categoria distintos del propio base.

## Limitaciones y advertencias

- El kit no es un modelo autonomo: requiere el modelo base Qwen/Qwen4-35B-A3B y, para las funciones condicionales y el vector de control, el motor Strata.
- El vector de control cvec/qwen4_ja_project_gs.gguf es exclusivo de Strata (--cvec-mode project). Pasarlo a llama.cpp con --control-vector-scaled amplifica la deriva hacia ingles y chino.
- Las cabezas condicionales y el vector de control estan calibrados con loop_passes=1. Con loop_passes=2 debe usarse la cabeza strict o las tablas de logit_bias en tiempo de ejecucion.
- El LoRA esta pensado para GGUFs base sin parchear; aplicarlo sobre cabezas ya modificadas puede producir efectos no verificados.
- La cobertura idiomatica se limita a japones e ingles; no hay soporte declarado para otras lenguas.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni de factualidad en la informacion disponible.
- El rendimiento en ingles disminuye con las cabezas condicionales (Top-1 del 97,80% en cond_a20 y del 91,59% con CVEC), por lo que en cargas mixtas hay que valorar el perfil elegido.
- La licencia Apache-2.0 cubre scripts, sondas y artefactos del repositorio; los pesos base y los motores de inferencia mantienen sus propias licencias.
- El modelo base se distribuye bajo la etiqueta 35B-A3B, mientras que el dato de safetensors del repositorio del kit indica 79.872; conviene verificar la cifra exacta de parametros en el repositorio del modelo base antes de dimensionar hardware.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/executionakata/Qwen4-35B-A3B-ja-kit
- Repositorio fuente en GitHub: https://github.com/executionakata/Qwen4-35B-A3B-ja-kit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
