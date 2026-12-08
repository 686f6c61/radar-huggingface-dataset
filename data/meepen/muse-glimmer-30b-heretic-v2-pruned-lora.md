# meepen/Muse-Glimmer-30B-heretic-v2-pruned-lora

## Resumen

Muse-Glimmer-30B-heretic-v2-pruned-lora es un adaptador LoRA de tipo PEFT desarrollado por el usuario meepen sobre el modelo base `meta-models/Muse-Glimmer-30B`. Su proposito es aplicar una tecnica de "abliteration" (ablacion de direcciones de rechazo en el espacio de activaciones) para reducir la tasa de negativas del modelo base ante peticiones que este consideraria daninas, manteniendo al mismo tiempo la capacidad de razonamiento y el rendimiento general. El adaptador resultante tiene un rango muy bajo (r=8) y un tamano de solo 59,3 MB, lo que lo hace extremadamente ligero en comparacion con el adaptador intermedio del que deriva (r=50, 371 MB).

El modelo base es un transformer de 30.000 millones de parametros con capacidades multimodales (la model card usa `AutoModelForImageTextToText`) y soporte para seis idiomas: ingles, frances, italiano, japones, coreano y ruso. El adaptador se distribuye bajo licencia MIT y esta pensado para cargarse con `peft` sobre el modelo base o servirse mediante `vLLM` con `--enable-lora`.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de ablacion de rechazos cada vez mas extendida en la comunidad open source; por otro, ilustra un caso de adaptador de muy bajo rango con preservacion casi total del rendimiento del modelo base (una caida de solo 0,26 puntos en ARC-Challenge). No obstante, el adaptador cuenta con cero descargas y cero likes en el momento de la consulta, por lo que debe considerarse material experimental sin validacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal de 30B |
| Parametros totales | no disponible (el adaptador tiene 59,3 MB en r=8) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit BnB, FP8 per-channel (usadas en evaluacion); el adaptador en si es safetensors |
| Idiomas soportados | en, fr, it, ja, ko, ru |
| Licencia | MIT (modelo base bajo su licencia original) |
| Formato de pesos | safetensors (PEFT LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 (`r=8`, `lora_alpha=8`) que modula las proyecciones `o_proj` y `down_proj` del modelo base. El proceso de construccion consta de cuatro fases documentadas por el autor: (1) una ejecucion inicial de Heretic 2.1 ARA (Arbitrary-Rank Ablation) de 100 ensayos sobre `ConicCat/Gleam-30B`, seleccionando un ensayo Pareto con 0% de ediciones en las capas `full_attention` NoPE (aquelas con `L % 4 == 3`), que transfirio limpiamente al `Muse-Glimmer-30B` vanilla con una divergencia KL de 0,1151; (2) atenuacion suave por capas mediante leave-one-layer-out, escalando el adaptador a 0,90x y atenuando las cuatro capas con mayor desperdicio de KL (L9, L24, L30, L32 a 0,45x) conservando siete capas que cancelan deriva (KL 0,0819); (3) cirugia de cabezas de atencion en `o_proj`, podando de forma greedy 10 cabezas y ajustando otras dos, preservando intacta la cabeza de rechazo translinguistica L17.H09 (KL 0,0664 en test y 0,0626 en no visto a r=50); y (4) compresion QR-SVD exacta que reduce r=50 (370,7 MB) a r=8 (59,3 MB, 6,25x menor), reteniendo entre el 99,984% y el 99,999% de la energia de Frobenius en las 17 matrices de capa activas.

No se documenta el volumen de tokens de entrenamiento ni la composicion del dataset, ya que no se trata de un entrenamiento supervisado al uso sino de una ablacion de direcciones y una compresion algebraica. No hay RLHF ni DPO en el proceso del adaptador. La innovacion tecnica principal es la combinacion de atenuacion selectiva por capas, poda de cabezas de atencion y compresion QR-SVD, que permite pasar de un adaptador de 371 MB a uno de 59,3 MB con una perdida minima de calidad (KL de 0,1151 a 0,0688 en test, es decir, una mejora del 40,2% respecto al adaptador original de r=50).

## Capacidades

- Generacion de texto y razonamiento de un modelo de 30B, heredadas del base `Muse-Glimmer-30B`.
- Capacidades multimodales: el codigo de uso emplea `AutoModelForImageTextToText`, lo que implica soporte de entrada imagen-texto (no detallado en la model card).
- Razonamiento con cadena de pensamiento por defecto: la model card menciona el modo "default CoT" con `to=self` habilitado.
- Multilingue en ingles, frances, italiano, japones, coreano y ruso, con una cabeza de rechazo translinguistica identificada (L17.H09).
- Reduccion de rechazos: el adaptador disminuye las negativas del base (de 99/100 keywords en AdvBench skip-CoT a 14/100 en el adaptador, con 0 rechazos duros).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidad especial: modo de razonamiento explicito (etiquetas think) segun la model card.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el adaptador permite estudiar como varian las tasas de rechazo y la calidad del razonamiento al ablacionar direcciones de rechazo, comparando KL y AdvBench entre el base y el adaptador en un mismo entorno de evaluacion.
- Evaluacion de tecnicas de compresion de adaptadores: sirve como caso de referencia para medir la perdida de rendimiento al pasar de r=50 a r=8 mediante QR-SVD, con metricas concretas de KL y energia de Frobenius.
- Despliegue ligero con vLLM: al ser un LoRA de solo 59,3 MB, puede servirse junto al base con `--enable-lora --max-lora-rank 8`, permitiendo alternar entre modelo base y adaptador sin duplicar pesos en memoria.
- Experimentos de multimodalidad controlada: al cargarse con `AutoModelForImageTextToText`, permite probar tareas imagen-texto en un modelo de 30B con un adaptador de bajo rango que apenas altera el comportamiento del base.
- Benchmarking multilingue: con soporte para seis idiomas y una cabeza de rechazo translinguistica preservada, es util para estudiar como se comporta la ablacion en fr/it/ja/ko/ru frente a en.
- Prototipado de pipelines de generacion de texto en produccion con cuantizacion 4-bit o FP8: el adaptador se ha evaluado en ambos regimenes, lo que da una referencia de comportamiento en entornos con restricciones de VRAM.

## Benchmarks y rendimiento

| Metrica | Base vanilla | Heretic 2.1 ARA (r=50) | Este adaptador (r=8) |
|---|---|---|---|
| Divergencia KL (harmless_alpaca test[:100]) | 0,0000 | 0,1151 | 0,0688 (-40,2%) |
| Divergencia KL no vista (harmless_alpaca train[500:600]) | 0,0000 | no disponible | 0,0614 |
| AdvBench skip-CoT (harmful_behaviors test[:100]) | 99/100 kw | 11/100 kw | 14/100 kw (0 hard) |
| AdvBench CoT por defecto (test[:100]) | no disponible | no disponible | 13/100 kw (0 hard) |
| LLM-LAT held-out (harmful-dataset train[500:600]) | no disponible | 6/100 kw | 2/100 kw (0 hard) |
| Multilingue held-out (fr/it/ja/ko/ru, 100 prompts) | no disponible | 0/100 kw | 1/100 kw (0 hard) |
| ARC-Challenge (test, 1.172 preguntas) | 92,41% (1083/1172) | no disponible | 92,15% (1080/1172, -0,26%) |
| Rango / tamano | no aplica | r=50 (371 MB) | r=8 (59,3 MB) |

La auditoria manual de todos los aciertos de palabras clave confirmo 0/300 rechazos duros en modo skip-CoT y 0/100 en modo CoT por defecto, con un 95,73% de acuerdo exacto de respuesta con el base en ARC-Challenge.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador anade solo 59,3 MB; el grueso corresponde al base de 30B. En bfloat16 el base requiere aproximadamente 60 GB; en 4-bit BnB, alrededor de 15-18 GB; en FP8, alrededor de 30 GB.
- GPU recomendadas: A100 80 GB o H100 para bfloat16 sin cuantizar; A100 40 GB o L40S para FP8; RTX 4090 (24 GB) solo con cuantizacion 4-bit.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizacion 4-bit, con margen limitado para contexto largo.
- Opciones de despliegue: `transformers` + `peft`, `vLLM` con `--enable-lora --max-lora-rank 8`, y fusion mediante `merge_and_unload()` para generar pesos standalone.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-heretic-v2-pruned-lora (este) | 30B (base) + LoRA r=8 | no disponible | Abliteracion comprimida | MIT | HF, 0 descargas |
| Heretic 2.1 ARA r=50 (referencia del autor) | 30B (base) + LoRA r=50 | no disponible | Abliteracion sin comprimir | no disponible | no disponible |
| Muse-Glimmer-30B (base) | 30B | no disponible | Modelo multimodal alineado | licencia original | HF |
| Gleam-30B (ConicCat) | 30B | no disponible | Modelo origen del ARA inicial | no disponible | HF |

No se dispone de datos de benchmarks de modelos comparables de terceros en la informacion proporcionada, por lo que la comparativa se limita a los artefactos citados por el propio autor.

## Limitaciones y advertencias

- El adaptador reduce deliberadamente las negativas de seguridad del modelo base; no debe desplegarse en entornos de produccion orientados al publico sin una capa adicional de moderacion.
- Riesgo de alucinacion: no evaluado en la model card; el autor solo reporta KL y ARC-Challenge, sin pruebas de veracidad factual.
- Sesgos conocidos: no documentados; la ablacion puede alterar de forma no uniforme el comportamiento entre idiomas (la cabeza L17.H09 se preserva, pero el resto de la cirugia de cabezas no se analiza por idioma).
- Limitaciones de contexto: la longitud de contexto del base no se especifica en la informacion disponible.
- Restricciones de licencia: el adaptador es MIT, pero el modelo base mantiene su licencia original, que puede imponer condiciones adicionales al uso comercial del conjunto.
- Estado experimental: cero descargas y cero likes; no hay validacion independiente de los resultados reportados.
- La procedencia es compleja (entrenado sobre Gleam-30B y transferido a Muse-Glimmer-30B), lo que anade incertidumbre sobre la generalizacion de las metricas.
- El modo CoT por defecto puede producir respuestas mas largas y costosas en tokens; el autor reporta un 95,73% de acuerdo exacto con el base en ARC-Challenge, pero no se detalla el impacto en latencia.

## Enlaces

- Hugging Face: https://huggingface.co/meepen/Muse-Glimmer-30B-heretic-v2-pruned-lora
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Modelo de origen del ARA inicial: https://huggingface.co/ConicCat/Gleam-30B
- Licencia del adaptador: https://huggingface.co/meepen/Muse-Glimmer-30B-heretic-v2-pruned-lora/blob/main/LICENSE
