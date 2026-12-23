# gridlinegpu/sec-8k-item-classifier-9b

## Resumen

`gridlinegpu/sec-8k-item-classifier-9b` es un adaptador LoRA (rango 8, alpha 16, aproximadamente 29 MB en safetensors) montado sobre el modelo base Qwen/Qwen3.5-9B, desarrollado por GridlineGPU. Su tarea es concreta: recibe el texto limpio de un formulario SEC EDGAR Form 8-K y devuelve en JSON la lista completa de codigos de item aplicables (por ejemplo, `{"items":["2.02","7.01"]}`), restringida a un conjunto cerrado de 21 items sustantivos.

El modelo no se distribuye como pesos fusionados, sino como adaptador PEFT que debe cargarse sobre el base. Resuelve un problema de clasificacion multi-etiqueta en el dominio financiero regulatorio, donde el etiquetado manual de filings es costoso y propenso a errores. Su relevancia radica en que un modelo de 9B ajustado con LoRA iguala en Micro-F1 (88,34 %) a un modelo frontera como Claude Sonnet 5.5 en modo zero-shot (84,01 %) y supera ampliamente al base sin ajustar (25,00 %), con un 100 % de salida JSON valida.

La evaluacion se realizo sobre un test congelado de 1.000 filings presentados entre el 1 de octubre y el 30 de noviembre de 2026, con entradas recortadas a unos 2.300 tokens. El pipeline declarado es `text-generation`, aunque la tarea real es `text-classification` multi-etiqueta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen/Qwen3.5-9B |
| Parametros totales | No disponible (adaptador de ~29 MB; depende del base Qwen3.5-9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; las entradas de evaluacion se recortan a ~2.300 tokens |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA, rango 8, alpha 16) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre la parte text-only del modelo base Qwen3.5-9B. El ajuste fue supervisado (SFT) con LoRA en dos rondas: una primera version 9B v1 y un entrenamiento continuado hasta la v2 que se publica. El fichero de entrenamiento continuado contenia 1.840 filas.

Los datos provienen de filings publicos Form 8-K de SEC EDGAR, divididos por fecha de presentacion: entrenamiento de enero a agosto de 2026, validacion en septiembre de 2026 (400 filings) y test de octubre a noviembre de 2026 (1.000 filings). El preprocesado elimina portada, casillas de verificacion, encabezados de item y texto boilerplate de firmas y exhibitos; una auditoria confirmo que no quedaban marcadores de numero de item en las entradas limpias. Las etiquetas son los codigos que el propio emisor declaro, sin re-etiquetado. El conjunto cerrado de 21 items es: 1.01, 1.02, 1.03, 1.05, 2.01, 2.02, 2.03, 2.04, 2.05, 2.06, 3.01, 3.02, 3.03, 4.01, 4.02, 5.01, 5.02, 5.03, 5.07, 7.01 y 8.01.

No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. La inferencia recomendada es decodificacion greedy con el modo thinking desactivado y un system prompt especifico incluido en el repositorio (`prompt_system.txt`).

## Capacidades

- Clasificacion multi-etiqueta de filings Form 8-K en el conjunto cerrado de 21 codigos de item, con salida JSON estructurada.
- Generacion de texto condicionada por system prompt y chat template del base Qwen3.5-9B.
- Salida JSON valida en el 100 % de los casos del test congelado.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible como capacidad entrenada especifica; hereda lo que ofrezca el base, pero el adaptador esta orientado a una unica tarea de etiquetado.
- Capacidades multilingues: solo ingles.
- Modo thinking: debe desactivarse (`enable_thinking=False`) para el uso previsto.
- Vision y audio: no disponibles; el adaptador se entreno sobre el modelo de lenguaje text-only del base.

## Casos de uso

- Clasificacion automatica de filings en pipelines regulatorios: el modelo recibe el texto limpio de un 8-K y devuelve los codigos de item en JSON, integrable en un ETL que alimente bases de datos de eventos corporativos sin intervencion manual.
- Deteccion de eventos materiales para alertas: al identificar items como 2.02 (resultados) o 1.01 (acuerdos materiales), se pueden disparar notificaciones o flujos de revision a analistas con latencia baja y coste inferior a un modelo frontera.
- Enriquecimiento de datasets financieros: etiquetar retroactivamente grandes volumenes de filings historicos para construir indices de eventos corporativos o features para modelos predictivos.
- Filtrado previo en busquedas y sistemas de recuperacion: usar los codigos de item como metadatos para acotar consultas sobre EDGAR antes de pasar a un modelo de resumen o a un sistema RAG.
- Control de calidad y auditoria: comparar las etiquetas declaradas por el emisor con las inferidas por el modelo para detectar presentaciones posiblemente incompletas o mal etiquetadas.
- Evaluacion comparativa interna: servir como linea base ajustada de 9B frente a modelos frontera zero-shot en tareas de clasificacion regulatoria, con scorer y splits publicos para reproducibilidad.
- Despliegue en infraestructura propia: al ser un adaptador LoRA de ~29 MB sobre un base Apache 2.0, permite servir la tarea en hardware propio con vLLM y multiples adaptadores sobre el mismo base.

## Benchmarks y rendimiento

Test congelado de 1.000 filings Form 8-K (octubre-noviembre de 2026), mismas entradas, system prompt y scorer para todos los modelos. SHA-256 de `test.jsonl`: `0103a6f3f1d8e524a22f0f8e7900a5c2d0776b840bbacf9bfbe0a72470e2ad8e`. SHA-256 de `score.py`: `9f251e8558d1605e27f4dc63874d9a478f13fdc4baca0626083b240499670430`.

| Modelo | Micro-F1 | Macro-F1 | Exact set match | Rare-item F1 | JSON valido |
|---|---:|---:|---:|---:|---:|
| Este modelo (9B v2) | 88,34 % | 73,88 % | 80,30 % (803/1.000) | 78,43 % | 100,00 % |
| Qwen3.5-4B ajustado (v3) | 88,26 % | 73,51 % | 80,60 % (806/1.000) | 78,68 % | 100,00 % |
| Claude Sonnet 5.5, zero-shot | 84,01 % | 77,61 % | 67,20 % (672/1.000) | 82,62 % | 98,40 % |
| Qwen3.5-9B base, zero-shot | 25,00 % | 14,11 % | 14,60 % (146/1.000) | 13,65 % | 100,00 % |

Intervalos de confianza al 95 % para este modelo: Micro-F1 [86,79 %, 89,81 %], Macro-F1 [62,78 %, 77,00 %], exact match [77,72 %, 82,65 %]. Rare-item F1 es la media no ponderada del F1 por item sobre 1.02, 2.01, 2.03, 3.01, 3.02, 3.03, 5.01, 5.03 y 5.07.

Claude Sonnet 5.5 sigue siendo mejor en Macro-F1, rare-item F1 y algunos items raros como 5.01 (85,71 % frente a 40,00 %) y 1.02 (81,63 % frente a 71,43 %). El 4B ajustado y este 9B estan dentro del ruido en este test.

Experimentos posteriores reportados por el autor: un modelo entrenado con RL a partir de este adaptador alcanzo 80,60 % de exact match, 88,70 % de Micro-F1 y 70,81 % de Macro-F1, sin mejorar el SFT. Una ronda supervisada adicional (9B v4) entrenada con filings completos sin recortar obtuvo 821/1.000 exact match frente a 816/1.000 de este modelo sobre las mismas entradas completas (p = 0,64, diferencia no significativa).

## Requisitos de hardware

- VRAM para inferencia: no disponible en la model card. Como referencia orientativa, el base Qwen3.5-9B en bfloat16 requiere del orden de 18-20 GB de VRAM para pesos, mas overhead de KV cache; el adaptador LoRA anade ~29 MB.
- GPU recomendadas: no especificadas por el autor. Para el base de 9B en bfloat16 son adecuadas A100, H100, L40S o similares con 24 GB o mas.
- Consumer GPU: cabe en GPUs de 24 GB (RTX 4090, RTX 3090) con el base en bfloat16 o cuantizado; en GPUs de 16 GB seria necesario cuantizar el base.
- Despliegue: vLLM con `--enable-lora --max-lora-rank 16` y el adaptador registrado como modulo LoRA (`sec-8k`); tambien Transformers 5.x con PEFT. No se documentan instrucciones para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota de reproducibilidad: los snippets de la model card no se han re-ejecutado contra los ficheros publicados; se recomienda fijar la revision del base `c202236235762e1c871ad0ccb60c8ee5ba337b9a`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Micro-F1 (test congelado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (9B v2) | Base 9B + LoRA rango 8 | ~2.300 tokens en evaluacion | 88,34 % | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Qwen3.5-4B ajustado (v3) | Base 4B + LoRA | No disponible | 88,26 % | No disponible en la informacion | No disponible |
| Claude Sonnet 5.5 zero-shot | No disponible | No disponible | 84,01 % | Propietaria | API comercial |
| Qwen3.5-9B base zero-shot | 9B | No disponible | 25,00 % | Apache 2.0 | Hugging Face |

El adaptador de 9B ofrece un rendimiento practicamente identico al 4B ajustado en este test; la eleccion entre ambos depende de coste de inferencia y de disponibilidad de hardware. Frente a Claude Sonnet 5.5, gana en Micro-F1 y exact match, pero pierde en Macro-F1 y en items raros.

## Limitaciones y advertencias

- Solo etiqueta codigos de item: no resume filings, no juzga materialidad ni ofrece asesoramiento legal o de inversion.
- La exactitud se mide como acuerdo con los items declarados por el emisor; algunos filings admiten mas de una eleccion defendible, especialmente entre 7.01 y 8.01.
- Los items 1.05 y 2.05 no tienen ejemplos en el test, y 1.03 y 2.06 tienen uno cada uno, por lo que sus puntuaciones por item no son significativas.
- Las entradas de evaluacion se recortaron a unos 2.300 tokens; el comportamiento con filings completos no esta validado en el test congelado (la ronda v4 sugiere que no hay diferencia significativa, pero es un experimento posterior).
- Solo ingles: filings en otros idiomas no estan soportados.
- Riesgo de alucinacion en la lista de items: la salida es JSON estructurado, pero el modelo podria incluir codigos no aplicables o omitir alguno en casos ambiguos.
- Requiere usar el system prompt y el preprocesado exactos del repositorio de benchmark; desviarse de ellos puede degradar el rendimiento.
- El adaptador no esta fusionado: hay que cargarlo sobre el base con la revision fijada; los snippets publicados no se han re-ejecutado.
- Sesgos: no se documentan sesgos especificos, pero el modelo hereda los del base Qwen3.5-9B y los del corpus EDGAR (predominio de emisores estadounidenses cotizados).
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de los datos EDGAR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gridlinegpu/sec-8k-item-classifier-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de benchmark (splits, scorer y predicciones): https://github.com/GridlineGPU/sec-8k-benchmark
- Resultados y metodologia: https://gridlinegpu.com/benchmarks/sec-8k
- Web de Gridline: https://gridlinegpu.com
