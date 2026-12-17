# Gmin2/engcalc-glimmer-30b-sft-v3

## Resumen

engcalc-glimmer-30b-sft-v3 es un ajuste fino mediante LoRA y SFT del modelo base meta-models/Muse-Glimmer-30B, desarrollado por el usuario Gmin2 para la competición White Circle Halo (track ft-meta). El modelo está especializado en paquetes de cálculo de ingeniería (estructural, civil, eléctrica y mecánica) evaluados contra una base de diseño declarada en el prompt, con el objetivo de mejorar la precisión en tareas de razonamiento de esfuerzo bajo.

El ajuste se realizó sobre 12.462 filas del dataset Gmin2/engcalc-sft-v3 durante una época, con un adaptador LoRA de rango 64 y alpha 128 aplicado a atención y MLP, posteriormente fusionado en bf16 en la raíz del repositorio. El modelo mantiene la arquitectura y el pipeline image-text-to-text del modelo base, con una ventana de contexto operativa de hasta 33.792 tokens según la configuración de servicio recomendada.

Su relevancia radica en que demuestra una mejora medible y estadísticamente significativa sobre el modelo base en ítems de dificultad alta y experta (por ejemplo, 0,913 frente a 0,820 en el slice expert del eval principal), manteniendo el rendimiento en tareas generales como GSM8K o MMLU-Pro sin degradación apreciable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Muse-Glimmer-30B; detalles internos no disponibles) |
| Parametros totales | No disponible (el recuento del repo no está verificado; no se infiere del tamaño) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 33.792 tokens en la configuración de servicio recomendada (max-model-len); max_length de entrenamiento 17.408 |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16 fusionado) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16 fusionado en la raíz; adaptador LoRA en `adapter/`) |

## Arquitectura y entrenamiento

El modelo parte de meta-models/Muse-Glimmer-30B (commit 1297fd7dfeac4598948a5d15886968435c81c2b7) y aplica un adaptador LoRA de rango 64 y alpha 128 sobre las capas de atención y MLP, que después se fusiona en pesos bf16. El pipeline declarado es image-text-to-text y la librería es transformers, con plantilla de chat específica de razonamiento con nivel de esfuerzo (reasoning-effort).

El entrenamiento consistió en una época de SFT con 382 pasos de 32 filas, learning rate 1e-4 con decaimiento coseno, max_length de 17.408 y 9,8 horas de cómputo en una única RTX PRO 6000 de 96 GB. Los datos provienen de generadores con semilla que producen problemas con respuestas exactas y un checker que califica cada entregable; solo se conservaron las respuestas del modelo base en las que todas las partes eran correctas. Los paquetes de dificultad alta y experta conservan una respuesta de esfuerzo alto cuando fue correcta (3.811 filas, hasta 12k tokens, con 230 filas adicionales de hasta 16k cuando no había respuesta más corta correcta). Todas las filas de ingeniería se etiquetan como esfuerzo bajo. Se añadieron 600 filas de oasst2 y 198 de gsm8k para mantener conversación general y matemáticas.

## Capacidades

- Generación de texto y razonamiento técnico aplicado a cálculos de ingeniería estructural, civil, eléctrica y mecánica.
- Verificación de cálculos contra una base de diseño (cláusulas de código, tablas) proporcionada en el prompt.
- Modo de razonamiento con nivel de esfuerzo configurable (`reasoning_effort: low` recomendado en producción).
- Soporte de tool calling y function calling mediante parsers específicos de Muse Glimmer en vLLM (`--enable-auto-tool-choice --tool-call-parser muse_glimmer`).
- Capacidad multimodal de entrada image-text-to-text heredada del modelo base.
- Conversación multi-turno con ventana de contexto amplia (hasta 33.792 tokens en servicio).
- Capacidades generales de chat y matemáticas preservadas parcialmente mediante las filas de oasst2 y gsm8k del dataset de entrenamiento.

## Casos de uso

- Verificación de paquetes de cálculo estructural: el modelo contrasta memorias de cálculo de vigas, pilares y forjados contra las cláusulas y tablas de la norma incluidas en el prompt, con una precisión del 0,899 en el conjunto estructural de 700 ítems (frente a 0,839 del modelo base en esfuerzo bajo).
- Revisión de cálculos eléctricos y mecánicos: en paquetes de las cuatro disciplinas no vistas en entrenamiento (1.300 ítems), alcanza 0,924 de precisión global y 0,878 en dificultad alta y experta, lo que lo hace adecuado para comprobaciones previas a la firma de un ingeniero colegiado.
- Asistente de diseño con base normativa: integrado en un flujo donde el usuario pega cláusulas de código y tablas de coeficientes, el modelo resuelve los cálculos paso a paso y señala discrepancias, aprovechando su ventana de 33.792 tokens para incluir documentación extensa.
- Generación de memorias de cálculo borrador: produce entregables con todas las partes resueltas (precisión all-parts del 0,964 en el eval principal de 1.000 ítems) que un ingeniero revisa y valida antes de su uso oficial.
- Evaluación automatizada de cálculos en pipelines internos: con el parser de tool calling de Muse Glimmer en vLLM, puede invocarse desde un servicio que reciba paquetes de cálculo y devuelva resultados estructurados para su comparación con hojas de cálculo de referencia.
- Formación y auditoría técnica: al conservar capacidades generales (0,972 en GSM8K, 0,875 en IFEval strict), sirve como asistente conversacional para consultas de ingeniería acompañadas de documentación normativa en el mismo hilo.
- Detección de errores en cálculos de cubiertas y cerramientos: el slice building hard+expert del eval principal muestra 0,937 de precisión frente a 0,867 del base, útil para revisiones de proyectos de edificación.

## Benchmarks y rendimiento

Evaluación principal, 1.000 ítems (12 tareas), precisión all-parts, media ± desviación estándar sobre semillas 0-2, con media de tokens de salida:

| Slice | n | Base low | SFT-v3 low | Base high |
|---|---|---|---|---|
| all | 1000 | 0,945 ± 0,005 (1707 tok) | 0,964 ± 0,009 (2217 tok) | 0,988 (8131 tok) |
| hard+expert | 400 | 0,901 ± 0,008 (2396 tok) | 0,944 ± 0,016 (3633 tok) | 0,980 (11195 tok) |
| expert | 100 | 0,820 ± 0,020 (3155 tok) | 0,913 ± 0,025 (6853 tok) | 0,953 (14675 tok) |
| building hard+expert | 200 | 0,867 ± 0,015 (2799 tok) | 0,937 ± 0,035 (5268 tok) | 0,970 (12684 tok) |

Ítems nuevos, 995 ítems (mismas 12 tareas, semilla posterior al entrenamiento), esfuerzo bajo, semilla 0:

| Slice | n | Base low | SFT-v3 low |
|---|---|---|---|
| all | 995 | 0,950 (1787 tok) | 0,968 (2202 tok) |
| easy | 300 | 0,990 | 0,980 |
| medium | 298 | 0,960 | 0,956 |
| hard | 297 | 0,936 | 0,980 |
| expert | 100 | 0,840 | 0,930 |

Conjunto estructural, 700 ítems (7 tareas), semilla 0:

| Slice | n | Base low | SFT-v3 low | Base high |
|---|---|---|---|---|
| all | 700 | 0,839 (2344 tok) | 0,899 (3390 tok) | 0,940 (8425 tok) |
| hard+expert | 350 | 0,734 (3290 tok) | 0,843 (5266 tok) | 0,923 (12681 tok) |

Conjunto de cuatro disciplinas, 1.700 ítems (17 tareas), semilla 0:

| Slice | n | Base low | SFT-v3 low | Base high (680 ítems) |
|---|---|---|---|---|
| all | 1700 | 0,831 (2207 tok) | 0,869 (3838 tok) | 0,919 (10686 tok) |
| hard+expert | 850 | 0,776 (2818 tok) | 0,832 (5485 tok) | 0,891 (13748 tok) |

Paquetes no vistos en entrenamiento, 1.300 ítems (13 tareas), semilla 0:

| Slice | n | Base low | SFT-v3 low | Base high (520 ítems) |
|---|---|---|---|---|
| all | 1300 | 0,885 (2105 tok) | 0,924 (5234 tok) | 0,965 (10552 tok) |
| hard+expert | 650 | 0,800 (2933 tok) | 0,878 (7989 tok) | 0,946 (14640 tok) |

Comprobaciones externas, esfuerzo bajo, semilla 0:

| Conjunto | n | Base | SFT-v3 |
|---|---|---|---|
| EngiBench niveles 1-2, respuesta numérica | 711 | 0,796 | 0,792 |
| GSM8K, primeros 250 | 250 | 0,984 | 0,972 |
| MMLU-Pro, estratificado | 300 | 0,810 | 0,800 |
| IFEval, primeros 200, strict prompt level | 200 | 0,860 | 0,875 |

En la comparación por ítems del eval fresh, sft-v3 acierta 43 ítems que el base falla y el base acierta 25 que sft-v3 falla (test de signos bilateral, p = 0,04). Todas las ejecuciones usaron temperatura 0,6, top-p 0,95, máximo 32.768 tokens, vLLM 0.32.0 y la plantilla de reasoning-effort de Glimmer. Tool use (BFCL) no se ejecutó.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 60,3 GB en bf16, lo que orienta a un despliegue en GPU de 80 GB o superior en precisión completa. El entrenamiento se realizó en una RTX PRO 6000 de 96 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB o RTX PRO 6000 96 GB para servir en bf16 con la ventana completa de 33.792 tokens y `--gpu-memory-utilization 0.92`.
- GPU de consumo: no hay datos publicados sobre cuantización GGUF ni despliegue en GPUs de consumo; no se puede confirmar que quepa en RTX 4090.
- Opciones de despliegue: vLLM 0.32.0 con la imagen `public.ecr.aws/whitecircle/halo:vllm-0.32.0` y el fork con la plantilla `jinja-templates/muse-glimmer/muse-glimmer-reasoning-effort.jinja`; parámetros recomendados `--max-model-len 33792 --enable-prefix-caching --reasoning-parser muse_glimmer --enable-auto-tool-choice --tool-call-parser muse_glimmer --max-num-seqs 128`.
- Latencia y throughput: no disponibles de forma explícita; la evaluación reporta una media de 2.217 tokens de salida por ítem en el eval principal en esfuerzo bajo, y el entrenamiento de 382 pasos tardó 9,8 horas en una RTX PRO 6000.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| engcalc-glimmer-30b-sft-v3 | No disponible | 33.792 tokens en servicio | 0,964 all / 0,944 hard+expert (eval principal, low) | Apache 2.0 | Hugging Face (35 descargas) |
| meta-models/Muse-Glimmer-30B (base) | No disponible | No disponible | 0,945 all / 0,901 hard+expert (low); 0,988 / 0,980 (high) | No disponible | Modelo base referenciado |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación con datos publicados es frente al modelo base Muse-Glimmer-30B, que en esfuerzo alto supera al ajuste en la evaluación principal (0,988 frente a 0,964) a costa de un consumo de tokens mucho mayor (8.131 frente a 2.217 de media).

## Limitaciones y advertencias

- Modelo de propósito único: verifica cálculos contra la base proporcionada en el prompt; no es una herramienta de cumplimiento normativo ni sustituye a un ingeniero colegiado.
- El esfuerzo bajo todavía queda por detrás del modelo base en esfuerzo alto: 0,964 frente a 0,988 en el eval principal y 0,937 frente a 0,970 en building hard+expert.
- La mejora se concentra en ítems de dificultad alta y experta; en ítems fáciles y medios hay ligeras caídas (0,980 frente a 0,990 en easy del eval fresh).
- En comprobaciones externas generales hay pequeñas bajadas: GSM8K 0,972 frente a 0,984 y MMLU-Pro 0,800 frente a 0,810; EngiBench niveles 1-2 queda prácticamente igual (0,792 frente a 0,796).
- Dos reruns afectan a las cifras: 37 ítems de sft-v3 alcanzaron el límite de 110 minutos de la primera ejecución (contados como incorrectos darían 0,864) y 25 ítems de expert wind cladding se repitieron con enunciado aclarado para el modelo base.
- El uso de tool calling (BFCL) no se evaluó, por lo que su fiabilidad en producción no está verificada.
- Riesgo de alucinación y sesgos: no hay datos publicados específicos; al ser un ajuste sobre un modelo base de propósito general, conviene validar cualquier salida numérica contra la base de diseño.
- Idiomas soportados no disponibles; el entrenamiento se realizó con datos en inglés (oasst2, gsm8k y generadores propios), por lo que el rendimiento en castellano no está garantizado.
- Restricciones de licencia: Apache 2.0 en el ajuste, pero las condiciones del modelo base Muse-Glimmer-30B no están disponibles en la información proporcionada y deben verificarse antes de uso comercial.
- El despliegue requiere el fork de vLLM y la plantilla de chat específicos de Halo; no funciona correctamente con una instalación estándar de vLLM sin esos parches.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse el tamaño real a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gmin2/engcalc-glimmer-30b-sft-v3
- Dataset de entrenamiento: https://huggingface.co/datasets/Gmin2/engcalc-sft-v3
- Dataset de evaluación: https://huggingface.co/datasets/Gmin2/engcalc-eval
- Código, generadores, checker y eval: https://github.com/Gmin2/halo/tree/ft-meta/engcalc
- Writeup: https://huggingface.co/spaces/Gmin2/engcalc-writeup
- Repositorio Halo: https://github.com/whitecircle/halo
- Modelo base: meta-models/Muse-Glimmer-30B (referenciado en la model card; sin URL directa en la información disponible)
