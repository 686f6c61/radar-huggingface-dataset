# naghs/DeepSeek-V4.1-Flash-1214-IQ2_XXS-rad

## Resumen

DeepSeek-V4.1-Flash-1214-IQ2_XXS-rad es una cuantización de 2 bits en formato `.rad` para el motor de inferencia Radiance del modelo `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario naghs el 23 de diciembre de 2026. El objetivo es reducir el peso en disco del modelo original hasta 345,30 GiB (370.756.820.992 bytes, repartidos en 8 ficheros de menos de 50 GB) para poder servirlo en configuraciones de consumo mixto: el propio autor lo ejecuta en 3 GPU de 32 GB con 256 GB de RAM de sistema.

La publicación conserva componentes críticos del modelo original sin cuantizar o con precisión reducida controlada: la torre de visión se incluye tal cual la distribuye DeepSeek (con la patch embedding rellenada con ceros de 588 a 592 columnas), la tabla Engram (`per_layer_token_embd`) se mantiene en FP8 E4M3 con escalas e8m0, y los expertos enrutados de las capas 0-39 pasan de MXFP4 a `iq2_xxs` con matriz de importancia. Se incluye también el drafter DSpark (bloques 40-42 en `iq4_nl`), aunque el autor indica que no lo emplea porque la decodificación especulativa resultó más lenta en su configuración.

La relevancia de esta ficha es doble: por un lado, demuestra que un modelo de la familia DeepSeek V4.1 Flash puede reducirse a 2 bits manteniendo una divergencia KL medida frente a la API oficial de DeepSeek (0,293 nats de media, 85,49% de acuerdo top-1); por otro, documenta una metodología de evaluación reproducible contra el endpoint del proveedor. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y la model card está truncada en la sección de velocidad medida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con expertos enrutados (MoE), torre de vision y drafter DSpark; los pesos se empaquetan en formato Radiance |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `iq2_xxs` (expertos enrutados capas 0-39, derivados de MXFP4), `iq4_nl` (drafter DSpark, bloques 40-42), `q6_K` y `q5_K` (atencion), `q6_K` y `q8_0` (expertos compartidos), `q6_K` (engram_kv, token_embd, output), FP8 E4M3 con escalas e8m0 (tabla Engram, sin tocar), f32/bf16 (norms, routers, compresores, indexers, pesos de hyper-connection, linears del drafter) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.rad` (Radiance, libreria `radiance`) |

## Arquitectura y entrenamiento

El modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` es un transformer con mezcla de expertos (MoE) y capacidad multimodal de imagen y texto (`pipeline_tag: image-text-to-text`). Esta publicación no entrena un modelo nuevo: es una cuantización con relación `base_model_relation: quantized` que reempaqueta los pesos del release oficial de DeepSeek. La receta sigue la de Radiance `deepseek41-ud-iq1s` para las capas de atención y expertos compartidos.

Los detalles técnicos concretos de esta cuantización son los siguientes. Los expertos enrutados de las capas 0 a 39 (`gate_up` y `down`) se cuantizan a `iq2_xxs` a partir de los tensores MXFP4 del release oficial y con una matriz de importancia. Las capas de atención usan `q6_K` o `q5_K` según la capa; los expertos compartidos, `q6_K` o `q8_0` según la capa. `engram_kv`, `token_embd` y `output` se almacenan en `q6_K`. La tabla Engram (`per_layer_token_embd`) se mantiene exactamente como la entregó DeepSeek en FP8 E4M3 con escalas e8m0. Norms, routers, compresores, indexers, pesos de hyper-connection y linears del drafter no se cuantizan y permanecen en f32 o bf16. La torre de visión se incluye con sus linears tal cual y sus norms en f32, con la patch embedding rellena con ceros de 588 a 592 columnas. El drafter DSpark (bloques 40-42, `iq4_nl`) también se incluye.

No se indica en la información disponible si el modelo base empleó RLHF o DPO, ni el número de tokens de entrenamiento, ni la composición del dataset. Tampoco se describe si el modelo base es híbrido entre atención y SSM.

## Capacidades

- Generación de texto y conversación multirronda con la plantilla de chat de la versión 1214.
- Comprensión de imágenes y texto multimodal (`pipeline_tag: image-text-to-text`), gracias a la torre de visión incluida sin cuantizar en sus linears.
- Modo de razonamiento con etiquetas think: el autor indica explícitamente que las pruebas de calidad se hicieron con "thinking off" y "reasoning off", lo que implica que el modelo dispone de un modo de razonamiento activable.
- Decodificación especulativa mediante el drafter DSpark (bloques 40-42), aunque el autor no lo usa y reporta que fue más lento en su equipo.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, function calling y uso agéntico: no disponible en la información proporcionada.
- Razonamiento matemático: no disponible en la información proporcionada.

## Casos de uso

- Servicio de modelo V4.1 Flash en hardware de gama alta con memoria heterogénea: el autor lo ejecuta en producción en 3 GPU de 32 GB (AMD Radeon AI PRO R9700) con 256 GB de RAM de sistema, sirviendo el modelo a partir de los 8 ficheros del repositorio. Es el escenario validado directamente por el autor.
- Inferencia multimodal en local con presupuesto ajustado de VRAM: la torre de visión se conserva con precisión nativa y patch embedding en 592 columnas, de modo que la cuantización a 2 bits recae sobre los expertos y no sobre el encoder visual. Es adecuado para tareas de descripción de imágenes, extracción de información de capturas y OCR asistido.
- Despliegue en clúster con cuantización agresiva y evaluación contra API de referencia: la model card documenta el procedimiento KL frente al endpoint oficial de DeepSeek (`deepseek/deepseek-v4.1-flash-1214` vía OpenRouter) y un cross-check en Parasail con etiqueta fp8. Sirve como plantilla para equipos que quieran verificar fidelidad de una cuantización frente al servicio de pago.
- Investigación en compresión a 2 bits de MoE: la mezcla de recetas (`iq2_xxs` con matriz de importancia en expertos, `q4_nl` en drafter, `q6_K`/`q8_0` en compartidos, FP8 intacto en Engram) permite estudiar el impacto de la precisión en cada componente con métricas publicadas de divergencia.
- Evaluación de decodificación especulativa: el drafter DSpark se entrega incluido y el autor reporta que fue más lento en su equipo (3 x R9700). Es un caso de estudio para medir el punto de equilibrio de la especulación en esta cuantización.
- Canal de servicio privado con licencia permisiva: el repo está bajo MIT, por lo que se puede integrar en productos propietarios sin obligación de publicar derivados, siempre que se respete la licencia del modelo base (ver limitaciones).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí reporta métricas de fidelidad de cuantización frente a la API oficial de DeepSeek, que se resumen a continuación.

Referencia: DeepSeek-V4.1-Flash-1214 servido por el endpoint propio de DeepSeek (vía OpenRouter, ruteo `provider.only: ["deepseek"]`, `allow_fallbacks: false`, `require_parameters: true`), con razonamiento desactivado, temperatura 1, top_p 1, sin top-k ni min-p. Las peticiones son pasajes de WikiText-2 test (CC BY-SA 3.0) tras "Continue this text:", hasta 1.024 tokens generados por petición, con top-20 de log-probabilidades por posición. El fichero `.rad` se evalúa en Radiance 2.11.0 con la plantilla de chat 1214 y thinking off, sobre 28.194 posiciones de los 96 prompts (95 de 96 respuestas completas; 1,0% descartado por desajuste de tokenizer o prompt).

| Métrica frente a la referencia | Valor |
|---|---|
| KL media (referencia ‖ este fichero) | 0,292669 nats |
| KL mediana | 0,010363 nats |
| Percentil 99 | 3,62202 nats |
| Percentil 99,9 | 6,2740 nats |
| Acuerdo top-1 | 85,49% |
| Perplejidad de la referencia | 1,2448 |
| Perplejidad de este fichero | 1,6793 |
| Ratio de perplejidad (este / referencia) | 1,34903 |

Cross-check en el primer token generado de los 96 prompts:

| Par | KL media (nats) | Acuerdo top-1 |
|---|---|---|
| DeepSeek vs DeepSeek (dos ejecuciones, ruido) | 0,075 | no disponible |
| Parasail vs Parasail (dos ejecuciones, ruido) | 0,092 | no disponible |
| DeepSeek frente a Parasail / CoreWeave / StepFun | 0,126 / 0,096 / 0,118 | no disponible |
| Mayor entre Parasail, CoreWeave y StepFun | 0,160 | no disponible |
| Cota fijada a priori | 0,184 | no disponible |
| Parasail ‖ este fichero (primer token) | 0,0576 | 92,7% |
| DeepSeek ‖ este fichero (primer token) | 0,589 (media), 0,249 (mediana) | 69,8% |
| Parasail ‖ este fichero (primer token) | 0,552 (media), 0,275 (mediana) | 68,8% |

El autor advierte de que un modelo alojado no es exacto a nivel de bits (batching, kernels y precisión propios del proveedor) y de que distintos stacks de inferencia sobre los mismos pesos difieren en torno a 0,003-0,05 bits (0,002-0,035 nats) por token (referencia citada: kendell.dev/blog/verifiableinference). También hace notar que eligir host de referencia desplaza la KL del primer token en aproximadamente 0,04 nats.

Sección de velocidad medida: la model card se corta en "On 3 x AMD Radeon AI PRO R9700 (32 GB ea…" y no contiene cifras completas de latencia o throughput.

## Requisitos de hardware

- Estado del repositorio: 370.756.820.992 bytes (345,30 GiB) distribuidos en 8 ficheros de menos de 50 GB cada uno.
- Configuración validada por el autor: 3 GPU AMD Radeon AI PRO R9700 de 32 GB cada una (96 GB de VRAM total) más 256 GB de RAM de sistema. Es el único despliegue confirmado en la información disponible.
- VRAM estimada por cuantización: no disponible. El repositorio solo publica la variante `IQ2_XXS`. El autor enlaza variantes `IQ3_XXS` e `IQ4_NL` para el lanzamiento 1017, pero no para el 1214.
- GPU recomendadas: no especificadas aparte de las 3 x R9700 mencionadas. No hay datos en la fuente sobre NVIDIA A100, H100, RTX 4090 ni sobre si cabe en GPU de consumo individual.
- Opciones de despliegue: el fichero `.rad` está destinado al motor Radiance (versión 2.11.0 mencionada en la evaluación). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles; la sección de velocidad medida está cortada en la model card.
- Decodificación especulativa: el drafter DSpark se incluye, pero el autor indica que no lo usa porque la especulación fue más lenta en su configuración, descartando su uso en ese hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base, release oficial) | no disponible | no disponible | no disponible en la fuente | no disponible en la fuente (la cuantización declara MIT) | Hugging Face `deepseek-ai/DeepSeek-V4.1-Flash-1214` |
| DeepSeek-V4.1-Flash-1214 IQ2_XXS `.rad` (esta ficha) | no disponible | no disponible | `.rad` (Radiance) | MIT | Hugging Face `naghs/DeepSeek-V4.1-Flash-1214-IQ2_XXS-rad`, 345,30 GiB, 0 descargas |
| DeepSeek-V4.1-Flash-1017 IQ2_XXS `.rad` | no disponible | no disponible | `.rad` | MIT (según la model card del autor) | Hugging Face `naghs/DeepSeek-V4.1-Flash-1017-IQ2_XXS-rad` |
| DeepSeek-V4.1-Flash-1017 IQ3_XXS `.rad` | no disponible | no disponible | `.rad` | MIT (según la model card del autor) | Hugging Face `naghs/DeepSeek-V4.1-Flash-1017-IQ3_XXS-rad` |
| DeepSeek-V4.1-Flash-1017 IQ4_NL `.rad` | no disponible | no disponible | `.rad` | MIT (según la model card del autor) | Hugging Face `naghs/DeepSeek-V4.1-Flash-1017-IQ4_NL-rad` |

No se dispone en la información proporcionada de parámetros, ventana de contexto ni resultados de benchmark de los modelos anteriores que permitan una comparación cuantitativa más allá del formato, el tamaño del repo y la licencia.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, con fecha de creación 2026-12-23 y última actualización 2026-12-23. La validación externa es mínima.
- La model card no especifica los parámetros totales, los parámetros activos ni la longitud de contexto del modelo base. Tampoco especifica idiomas soportados.
- La model card se trunca en la sección "Measured speed" ("On 3 x AMD Radeon AI PRO R9700 (32 GB ea…"), por lo que no se dispone de latencia, throughput ni curva de rendimiento completa.
- La licencia declarada en el repo es MIT, pero la fuente no indica la licencia del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`. Antes de uso comercial, conviene verificar la licencia y, si la hubiera, la política de uso del modelo base, porque los términos de la cuantización no anulan las condiciones aguas arriba.
- El modelo base es de tercero y el autor no es DeepSeek. La calidad es la de una compresión a 2 bits: la perplejidad del fichero es 1,349 veces la de la referencia y la KL media por posición es 0,292669 nats, con un percentil 99 de 3,62202 nats. Las colas de la distribución son sensibles a esta cuantización.
- El acuerdo top-1 en el primer token frente a DeepSeek es del 69,8%, y frente a Parasail del 68,8%. Esto implica una divergencia apreciable en los primeros tokens generados frente al proveedor oficial.
- La evaluación se hizo con razonamiento desactivado (thinking off). No hay métricas publicadas para el modo de razonamiento ni para tareas multimodales, pese a que la torre de visión está incluida.
- El ruido propio de los proveedores de referencia es significativo: DeepSeek frente a Sí mismo en dos ejecuciones arroja 0,075 nats de KL, Parasail frente a sí mismo 0,092 nats, y entre terceros hasta 0,160 nats. La cota de referencia se fijó en 0,184 nats. Las cifras de calidad están dentro de ese margen de ruido solo en algunas métricas; el primer token claramente lo excede.
- El autor advierte de que DeepSeek pudo haber mapeado la temperatura enviada a un valor menor históricamente (1,0 a 0,3 en V3). Si ocurrió en este caso, las log-probabilidades de referencia serían más picudas que las del modelo. El cross-check en Parasail (etiqueta fp8) se usa para descartar un escalado de log-probabilidades; su valor de 0,0576 nats de KL media en el primer token frente a este fichero es por tanto la cifra más directamente comparable.
- Los expertos enrutados del 1214 son originalmente MXFP4, así que un host "fp8" no representa una versión "más completa" del modelo.
- El autor indica que el drafter DSpark está incluido pero no lo usa en producción por ser más lento en su equipo. Los usuarios que confíen en la decodificación especulativa deben medirlo en su propio hardware.
- La sección de cuantización indica que algunos componentes permanecen sin cuantizar (norms, routers, compresores, indexers, pesos de hyper-connection, linears del drafter y la tabla Engram en FP8). Eso reduce la agresividad efectiva de la compresión y explica que, aun con `iq2_xxs` en los expertos, el repo ocupe 345,30 GiB.
- No se han publicado sesgos conocidos, riesgos de alucinación ni otros caveats específicos del modelo en la información disponible.
- No hay confirmación de soporte para stacks distintos de Radiance 2.11.0.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/naghs/DeepSeek-V4.1-Flash-1214-IQ2_XXS-rad
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Motor de inferencia Radiance: https://codeberg.org/StillDeadcode/radiance
- Variante 1017 IQ2_XXS `.rad`: https://huggingface.co/naghs/DeepSeek-V4.1-Flash-1017-IQ2_XXS-rad
- Variante 1017 IQ3_XXS `.rad`: https://huggingface.co/naghs/DeepSeek-V4.1-Flash-1017-IQ3_XXS-rad
- Variante 1017 IQ4_NL `.rad`: https://huggingface.co/naghs/DeepSeek-V4.1-Flash-1017-IQ4_NL-rad
- Referencia sobre variabilidad entre stacks de inferencia: https://kendell.dev/blog/verifiableinference
- Dataset WikiText-2 (CC BY-SA 3.0, usado en la evaluación de KL): https://huggingface.co/datasets/Salesforce/wikitext
