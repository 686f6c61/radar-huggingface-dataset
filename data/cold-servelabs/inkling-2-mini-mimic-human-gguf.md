# Cold-ServeLabs/Inkling-2-Mini-Mimic-Human-GGUF

## Resumen

Inkling-2-Mini-Mimic-Human es un ajuste fino (finetune) del modelo thinkingmachines/Inkling-2-Mini, un transformer de tipo Mixture of Experts con 26.070 millones de parametros totales y una arquitectura descrita por el autor como "looped MoE" (bloques L06–17 repetidos tres veces). Lo desarrolla Cold-Serve Labs, un laboratorio independiente de una sola persona, y se distribuye bajo licencia Apache 2.0. El objetivo concreto del ajuste es reducir el llamado "AI slop": la tendencia de los modelos generativos a producir prosa formulaica, repetitiva y reconocible como generada por maquina, especialmente en escritura creativa y textos largos.

La innovacion principal es un adaptador quirurgico aplicado unicamente sobre la capa de salida (`lm_head`), con rango 64 y alpha 32, entrenado con una tecnica propia denominada Final-Token Preference Optimization (FTPO) que cancela exactamente el termino `log Z` y usa Adam con epsilon 1e-4. El backbone (atencion, expertos enrutados y torre de vision) permanece completamente congelado, de modo que el ajuste no degrada las capacidades base del modelo. El repositorio publica cuantizaciones GGUF lossless con la matriz `lm_head` fusionada en FP32 y verificacion SHA-256 tensor a tensor.

Es relevante ahora porque ofrece una via de bajo coste (el autor afirma haberlo entrenado por 0,00 USD) para mejorar la naturalidad de la prosa sin reentrenar el modelo completo, y porque publica una metodologia de evaluacion detallada y conjuntos de prueba internos orientados especificamente a medir repeticion, diversidad lexica y tasa de paso humano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts "looped" (bloques L06–17 repetidos x3); etiqueta 26B-A5B |
| Parametros totales | 26.070.390.272 (26,07 B) |
| Parametros activos | 5 B (aproximado, segun etiqueta A5B; no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: UD-Q3_K_XL, UD-IQ4_XS, UD-Q4_K_M, UD-Q4_K_XL, UD-Q8_K_XL |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); LoRA PEFT separada de 52 MB; pesos base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con atencion y expertos enrutados distribuidos en bloques que se repiten en bucle (L06–17 x3), con una torre de vision nativa. El finetune Mimic-Human no modifica esa estructura: aplica un adaptador LoRA de rango 64 y alpha 32 exclusivamente sobre `lm_head`, fusionado como `W_merged = W_bf16 + 0.5 * (B @ A)` en FP32. La atencion, los expertos enrutados y la torre de vision quedan 100% congelados, lo que el autor presenta como garantia de "zero backbone or vision damage".

El entrenamiento utiliza Final-Token Preference Optimization (FTPO), una variante de optimizacion de preferencias que cancela de forma exacta el termino `log Z` de la normalizacion, combinada con Adam configurado con epsilon 1e-4 para eliminar el ruido de redondeo BF16 en el vocabulario de 201.000 filas. El conjunto de datos son 167 "pivotes" de AI slop ultra puros distribuidos en 35 palabras, con una tasa de acierto del 0,0319% en prosa humana pre-IA. El autor reporta un 99,90% de actualizacion on-target y solo un 0,10% de spillover fuera de objetivo (rel_delta_fro = 0,00275). No se especifica el numero de tokens de entrenamiento ni la composicion completa del dataset mas alla de esa descripcion.

## Capacidades

- Generacion de texto y escritura creativa de forma larga (hasta 8.192 tokens en las pruebas internas del autor), con reduccion medible de repeticion de 6-gramas y mejora de diversidad lexica (distinct-4).
- Razonamiento matematico: GSM8K-1319 evaluado con esfuerzo bajo y temperatura 0,0.
- Seguimiento de instrucciones: IFEval-541 evaluado con temperatura 0,6.
- Vision: el modelo base incorpora una torre de vision nativa que permanece intacta tras el finetune.
- Capacidades conversacionales multi-turno (etiqueta "conversational").
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible; solo se confirma documentacion de la metodologia en ingles y japones, no idiomas del modelo.
- Modo de razonamiento extendido (thinking): no confirmado en la informacion disponible.

## Casos de uso

- Escritura creativa y narrativa larga: el ajuste reduce la repeticion de frases de seis palabras y aumenta la diversidad lexica, lo que lo hace adecuado para generar relatos, ensayos y escenas multiples sin caer en formulas repetitivas.
- Generacion de correos y comunicacion profesional: las pruebas internas "Everyday12" miden correos formales; el modelo mejora el slop score un 16% frente a la base, por lo que sirve para redactar emails y comunicaciones internas.
- Redaccion de contenido editorial y marketing: al elevar la tasa de paso humano en Fakespot del 46,9% al 71,9% en escritura creativa, es util para producir borradores que no se detecten como generados por maquina.
- Aplicaciones de escritura asistida en local: las cuantizaciones GGUF de 13,63 GB a 22,87 GB permiten desplegarlo con llama.cpp u Ollama en equipos de gama alta sin depender de la nube.
- Generacion de documentacion tecnica y postmortems: el conjunto de stress incluye informes de incidentes y actas de reuniones vecinales, por lo que el modelo mantiene coherencia en textos estructurados de varias secciones.
- Evaluacion y comparacion de tecnicas antislop: al publicar la LoRA exacta de 52 MB y la metodologia FTPO, sirve como referencia reproducible para investigadores que quieran medir spillover de vocabulario y calidad de prosa.
- Prototipado de asistentes conversacionales con vision: la torre de vision congelada permite construir demos que combinen descripcion de imagenes y generacion de texto sin reentrenar el backbone.

## Benchmarks y rendimiento

Resultados publicados por el autor (v2 `mimic-human-v21-eps1e4-s30`, sin system prompt):

| Benchmark | Base Inkling-2-Mini | Mimic-Human v2 | Delta |
|---|---:|---:|---:|
| EQ-Bench Creative Writing v3 (n=32, juez ciego) | 54,34 | 52,54 (96,9% valido) | -1,80 |
| EQ-Bench CW v3, Fakespot human pass no visto | 46,9% | 71,9% | +25,0 pp |
| EQ-Bench CW v3, AI Slop Composite | 9,98 | 8,23 | -17,5% |
| GSM8K-1319 (T=0,0, effort=low) | 71,49% (943/1319) | 72,86% (961/1319) | +1,37 pp |
| IFEval-541 (T=0,6, effort=low) | 91,50% (495/541) | 90,20% (488/541) | -1,30 pp |

Suites internas de Cold-Serve:

| Suite | Base | Mimic-Human v2 | Delta |
|---|---:|---:|---:|
| SVD off-target vocab spillover | 0,00% | 0,10% (99,90% on-target) | 940x mas limpio que v1 |
| Stress de forma larga 2.000 palabras (n=8) | 1/8 cortes, 6/8 6g, d4=0,852, slop 0,43 | 1/8 cortes, 3/8 6g, d4=0,873, slop 0,25 | Mejora en las 4 metricas (-42% slop) |
| OOD-80 prosa cotidiana (n=80, T=0,80) | 100% valido, Fakespot 23,8% | 100% valido, Fakespot 30,0%, slop 5,76 | +6,2 pp |
| Everyday12 correos formales (n=12) | slop 9,51 | slop 7,99 | -16,0% |

El autor reconoce que los modelos frontera en la nube siguen por delante en rango formal. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q3_K_XL 13,63 GB, IQ4_XS 15,73 GB, Q4_K_M 16,61 GB, Q4_K_XL 17,63 GB, Q8_K_XL 22,87 GB (tamanos de archivo; la VRAM real debe sumar overhead de contexto y cache KV).
- GPU recomendadas: no especificadas por el autor; por tamano, las cuantizaciones Q3 y Q4 son compatibles con GPUs de 24 GB (RTX 3090, RTX 4090) y la Q8 requiere 24-32 GB o particionado. Para despliegue en servidor se necesitarian A100 o H100 por el tamano del modelo completo.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con cuantizaciones Q3 y Q4; la Q8_K_XL queda al limite de 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. El tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados. vLLM y TGI no estan confirmados para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Mimic-Human | 26,07 B (5 B activos) | no disponible | Antislop sobre lm_head, escritura | Apache 2.0 | GGUF y LoRA en HF |
| Inkling-2-Mini (base) | 26,07 B (5 B activos) | no disponible | Modelo generalista con vision | Apache 2.0 | HF |
| Alternativas de escritura creativa de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste solo modifica `lm_head`; no corrige sesgos ni conocimientos del backbone, que permanecen intactos.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el foco del entrenamiento es el estilo, no la factualidad.
- EQ-Bench Creative Writing v3 baja 1,80 puntos respecto al base, lo que indica una ligera perdida de calidad medida por el juez ciego a cambio de mayor naturalidad humana.
- IFEval baja 1,30 pp (de 91,50% a 90,20%), por lo que el seguimiento estricto de instrucciones puede degradarse levemente.
- El autor admite que los modelos frontera en la nube siguen siendo superiores en registro formal (correos formales).
- Idiomas soportados no documentados; el entrenamiento se describe sobre prosa en ingles, por lo que el comportamiento en castellano no esta verificado.
- Longitud de contexto no documentada; las pruebas de forma larga usan max_tokens=8192, lo que no implica que el contexto de entrada sea ese.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y las dependencias de terceros deben verificarse por separado.
- El modelo tiene 26 B de parametros: el despliegue en produccion requiere GPUs de 24 GB o mas incluso en cuantizacion Q3.
- La evaluacion la realiza el propio autor con suites internas no auditadas externamente; los resultados deben tratarse como indicativos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Cold-ServeLabs/Inkling-2-Mini-Mimic-Human-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- LoRA exacta: https://huggingface.co/Cold-ServeLabs/Inkling-2-Mini-Mimic-Human-LoRA
- Metodologia y benchmarks (EN): https://coldservelabs.com/research/mimic-human
- Metodologia y benchmarks (JA): https://coldservelabs.com/ja/research/mimic-human
- Cuantizaciones upstream de referencia: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Apoyo al autor: https://ko-fi.com/coldservelabs
