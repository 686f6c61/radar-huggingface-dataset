# aiUserJoshi/qwen3.5-2b-contractnli-verdict-only

## Resumen

Verdict-2B es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por Joshi Sankarsh (aiUserJoshi) para el reto Adaption x HackCulture Adaptive Intelligence Challenge. Su tarea es el razonamiento de inferencia en lenguaje natural sobre contratos (ContractNLI): dado un contrato de confidencialidad (NDA) y una hipotesis, el modelo debe emitir un veredicto de tres clases (Entailment, Contradiction o NotMentioned) y citar evidencia textual del contrato.

La particularidad del entrenamiento es que se realizo unicamente con las etiquetas de veredicto (label-only fine-tuning), sin supervisar fragmentos de evidencia ni racionalizaciones. Aun asi, el adaptador aprende a citar evidencia del contrato y mejora la precision de veredicto de 55,57% a 85,51% sobre el conjunto de test canonico de ContractNLI (2.091 filas, 123 contratos), con un intervalo de confianza del 95% de [+27,02, +32,90] puntos.

El modelo es relevante porque demuestra que un modelo de 2.000 millones de parametros con un ajuste LoRA ligero puede superar en la tarea de veredicto a modelos mucho mayores sin ajustar (Qwen3.5-9B, Claude Sonnet 4.6, Gemma-4-31B, gpt-5.2, segun las cifras reportadas por PwC en un setup distinto), y todo el experimento es reproducible en una unica GPU Tesla T4 de 15 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-2B) con adaptador LoRA (PEFT) |
| Parametros totales | 2B en el modelo base; el adaptador LoRA se distribuye como pesos PEFT |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (max_model_len usado en evaluacion); entrada renderizada limitada a 7.260 tokens |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | ingles (en) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el checkpoint base Qwen/Qwen3.5-2B |
| Tamano del repo | 0,7 GB |
| Libreria | peft |
| Modelo base | Qwen/Qwen3.5-2B |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-2B, un transformer decoder-only de 2.000 millones de parametros. El ajuste se realizo mediante LoRA (Low-Rank Adaptation) con la libreria PEFT, entrenado con SFT (supervised fine-tuning) sobre el conjunto ContractNLI en su formulacion de veredicto unicamente: las etiquetas de supervision son Entailment, Contradiction y NotMentioned, sin spans de evidencia ni racionalizaciones.

El protocolo de evaluacion, denominado `faithful-kaggle-parallel-v2`, transcribe el prompt fiel de PwC (no es una reproduccion verificada byte a byte), usa decodificacion greedy (temperatura 0,0, semilla 42), `max_model_len=8192`, `max_tokens=900` y un tope de 7.260 tokens para la entrada renderizada completa, recortando solo el prefijo del contrato cuando es necesario. No se emplea decodificacion con restricciones gramaticales ni reparacion posterior de respuestas. El entrenamiento se realizo durante 1 epoca, y el modelo mejoro la precision en las 17 hipotesis de clausula NDA evaluadas.

## Capacidades

- Clasificacion de inferencia en lenguaje natural sobre contratos: emite veredictos Entailment / Contradiction / NotMentioned para una hipotesis dada un NDA.
- Extraccion de evidencia textual: cita fragmentos del contrato que respaldan el veredicto, pese a no haber recibido supervision de evidencia.
- Salida estructurada en JSON con cumplimiento estricto de esquema en el 87,04% de las filas del test (frente al 49,35% del base).
- Razonamiento de tipo multi-clausula sobre documentos legales de hasta ~7.260 tokens de entrada.
- Capacidad multilingue limitada al ingles (unico idioma declarado en la model card).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito; el prompt usa `enable_thinking=False` en el ejemplo de uso.

## Casos de uso

- Revision automatizada de NDAs en un flujo de contratacion: el modelo recibe el contrato y una bateria de hipotesis estandar (confidencialidad, no competencia, cesion de derechos, etc.) y devuelve veredicto y cita textual por cada una, reduciendo el tiempo de revision inicial de un analista legal.
- Triage de contratos en un pipeline de legal tech: como clasificador previo que marca clausulas potencialmente problematicas o ausentes antes de que un abogado revise el documento completo.
- Auditoria de cumplimiento de clausulas en carteras de contratos: procesar lotes de NDAs y generar un informe estructurado en JSON con el estado de cada hipotesis, aprovechando la ventana de 8.192 tokens para contratos de longitud media.
- Extraccion de evidencia para sistemas de recuperacion: las citas textuales generadas pueden alimentar un indice de fragmentos relevantes por clausula, con una tasa de coincidencia normalizada de citas del 73,48%.
- Asistente de revision para equipos legales internos: integrado en una interfaz que presenta al revisor el veredicto y la cita, con el humano validando los casos marcados como Contradiction (recall del 68,18%).
- Investigacion academica reproducible: el repositorio incluye predicciones crudas, prompts renderizados, codigo del evaluador, revisiones fijadas y hash del dataset, lo que permite replicar el experimento en una T4 de 15 GB.
- Prototipado de bajo coste en entornos con GPU consumer: al ser un adaptador LoRA sobre un modelo de 2B, puede ejecutarse en tarjetas de gama media para validar la viabilidad de un caso de uso legal antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Conjunto de test: split canonico de ContractNLI, 123 contratos, 2.091 filas (1.188 con evidencia). Mismo prompt, decodificacion y scorer para ambos modelos.

| Metrica | Qwen3.5-2B (base) | Qwen3.5-2B (adaptador) | Mejora pareada | IC 95% (bootstrap agrupado por contrato) |
|---|---|---|---|---|
| Precision de veredicto (n=2.091) | 55,57% | 85,51% | +29,94 pts | [+27,02, +32,90] pts |
| Macro F1 (n=2.091) | 0,4593 | 0,8217 | +0,3624 | [+0,3299, +0,3953] |
| Cumplimiento estricto de esquema (n=2.091) | 49,35% | 87,04% | +37,69 pts | n/a |
| Tasa de extraccion de veredicto JSON valido (n=2.091) | 97,47% | 96,51% | -0,96 pts | n/a |
| Tasa de citas verbatim estrictas (n=1.188) | 35,35% | 52,02% | +16,67 pts | n/a |
| Tasa de coincidencia de citas normalizadas (n=1.188) | 50,67% | 73,48% | +22,81 pts | n/a |
| F1 de solapamiento de tokens unicos (n=1.188) | 0,3787 | 0,6436 | +0,2649 | n/a |

Notas de scoring: las salidas no parseables cuentan como incorrectas; los falsos NotMentioned en filas con evidencia permanecen en el denominador de 1.188 con cero evidencia recuperada. Los veredictos correctos pasaron de 1.162 a 1.788 de 2.091; el modelo ajustado corrigio 734 errores del base e introdujo 108 errores nuevos. El recall de Contradiction subio de 31/220 (14,09%) a 150/220 (68,18%). Los intervalos de confianza remuestrean contratos completos con 2.000 replicas bootstrap pareadas.

Comparativa con referencias reportadas por PwC (setup distinto, no reejecutadas; la mayoria son modelos sin ajustar):

| Sistema | Precision de veredicto | Macro F1 | Citas verbatim |
|---|---|---|---|
| Qwen3.5-9B (sin ajustar) | 0,747 | 0,701 | 59,7% |
| Claude Sonnet 4.6 | 0,771 | 0,718 | 70,9% |
| Gemma-4-31B | 0,786 | 0,748 | 77,5% |
| Qwen3.5-9B (RSFT) | 0,797 | 0,758 | 70,1% |
| gpt-5.2 | 0,808 | 0,771 | 48,7% |
| Qwen3.5-9B (label-only SFT) | 0,896 | 0,860 | 72,1% (dato truncado en la informacion disponible) |

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 0,7 GB y se suma al modelo base Qwen3.5-2B. En precision completa (fp16/bf16) el base ocupa aproximadamente 4-5 GB de VRAM; en cuantizacion de 4 bits puede bajar a ~1,5-2 GB. La evaluacion del autor se ejecuto en una unica Tesla T4 de 15 GB.
- GPU recomendadas: Tesla T4 (15 GB) es suficiente para el protocolo de evaluacion con `max_model_len=8192`. Cualquier GPU con 8 GB o mas deberia poder ejecutar el modelo base en bf16 o cuantizado.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090 (24 GB); en configuraciones de 8 GB sera necesario cuantizar el modelo base.
- Opciones de despliegue: transformers + peft (flujo documentado en la model card), vLLM o TGI para servir el modelo base con el adaptador fusionado, llama.cpp/Ollama si se fusiona y cuantiza el adaptador en el base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision de veredicto (ContractNLI) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Verdict-2B (este adaptador) | 2B (LoRA sobre Qwen3.5-2B) | 8.192 tokens | 85,51% (test propio) | other | Hugging Face (adaptador) |
| Qwen3.5-9B (label-only SFT, PwC) | 9B | no disponible | 0,896 (setup PwC) | no disponible | no disponible en la informacion |
| Qwen3.5-9B (sin ajustar) | 9B | no disponible | 0,747 (setup PwC) | no disponible | no disponible en la informacion |
| gpt-5.2 | no disponible | no disponible | 0,808 (setup PwC) | propietaria | API |
| Claude Sonnet 4.6 | no disponible | no disponible | 0,771 (setup PwC) | propietaria | API |
| Gemma-4-31B | 31B | no disponible | 0,786 (setup PwC) | no disponible | no disponible en la informacion |

Advertencia: las cifras de PwC provienen de un setup distinto (ventana de contexto mayor, harness propio) y no se reejecutaron; la comparacion enfrenta un modelo de 2B ajustado en la tarea contra modelos sin ajustar en su mayoria.

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente sobre NDAs; no es asesoramiento legal y no debe usarse como tal en produccion sin revision humana.
- Solo soporta ingles; no hay datos de rendimiento en otros idiomas.
- Riesgo de alucinacion en las citas: la tasa de citas verbatim estrictas es del 52,02% y la de coincidencia normalizada del 73,48%, por lo que una parte de las citas generadas no coincide exactamente con el contrato.
- El recall de Contradiction es del 68,18%, lo que implica que aproximadamente un tercio de las contradicciones reales se pasan por alto o se clasifican como NotMentioned.
- El 12,96% de las salidas del modelo ajustado no cumplen estrictamente el esquema JSON, y un 3,49% no producen un veredicto valido extraible.
- La tasa de extraccion de veredicto JSON valido es ligeramente inferior a la del modelo base (96,51% frente a 97,47%), por lo que parte de la mejora en cumplimiento de esquema es aprendizaje de formato.
- Los intervalos de confianza miden incertidumbre de muestreo, no variacion entre ejecuciones de entrenamiento.
- Licencia "other": es necesario revisar los terminos exactos antes de uso comercial; la licencia del modelo base Qwen/Qwen3.5-2B tambien aplica.
- El adaptador no es un modelo autonomo: requiere cargar el checkpoint base Qwen/Qwen3.5-2B.
- El prompt de evaluacion es una transcripcion del prompt de PwC, no una reproduccion verificada byte a byte.
- La comparacion con modelos mayores sin ajustar no es homogenea y debe interpretarse con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/aiUserJoshi/qwen3.5-2b-contractnli-verdict-only
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Estudio de PwC citado en la model card: https://arxiv.org/abs/2610.06962
- Repositorio con predicciones, prompts y codigo del evaluador: no disponible como URL en la informacion proporcionada
- Demo: no disponible
