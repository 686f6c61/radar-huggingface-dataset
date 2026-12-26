# asoba/nehanda-v4.2-GGUF

## Resumen

Nehanda-v4.2-GGUF es la distribucion cuantizada en formato GGUF del modelo Nehanda-v4.3-27B, publicada por el desarrollador asoba. Se trata de un modelo de lenguaje causal de 27.000 millones de parametros orientado a la sintesis de informacion con base en evidencia (RAG), disenado para leer registros de fuentes ordenados por credibilidad y redactar una tesis factual que corrija premisas falsas, pese las fuentes segun su fiabilidad, conserve los conflictos no resueltos y admita explicitamente cuando las fuentes no contienen la respuesta.

El modelo deriva de `huihui-ai/Huihui-Qwen3.8-27B-abliterated` y se ha refinado mediante un curriculum QLoRA de cinco etapas (SFT + DPO) con adaptador fusionado. Esta version GGUF es solo de texto, cuantizada en Q4_K_M (4 bits K-quant), pensada para despliegue local en una unica GPU de estacion de trabajo o en una maquina con memoria unificada, servida mediante el servidor compatible con OpenAI de llama.cpp. La relevancia actual radica en que ofrece disciplina epistemica y sintesis RAG ponderada por credibilidad en un formato ejecutable en local, con licencia Apache 2.0 y control pleno del operador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal de generacion de texto (linea base Qwen3.8-27B abliterated) |
| Parametros totales | 27.320.697.856 (~27B) |
| Parametros activos | no disponible |
| Longitud de contexto | Entrenamiento: 2.048 tokens (etapas 1, 2 y 5) y 4.096 tokens (etapas 3 y 4); en inferencia se recomienda `-c 8192` |
| Tipos de cuantizacion | Q4_K_M (4 bits K-quant); el repositorio de tags menciona tambien Q3_K_L |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no incluido en esta release; usar el modelo base para 16 bits) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal de 27B parametros. El modelo base `asoba/nehanda-v4.3-27B` parte de `huihui-ai/Huihui-Qwen3.8-27B-abliterated` y se entrena mediante un curriculum QLoRA de cinco etapas que combina SFT y DPO, tras lo cual el adaptador se fusiona en pesos de 16 bits. Las etapas de entrenamiento emplearon longitudes de secuencia de 2.048 y 4.096 tokens.

La exportacion GGUF se genero desde el checkpoint fusionado en 16 bits con `save_pretrained_gguf(..., "q4_k_m")` de Unsloth. El ajuste se realizo sobre un formato de texto plano `### Task / ### Response`, sin plantilla de chat y sin token BOS, lo cual condiciona el modo de invocacion mas fiel al entrenamiento (endpoint de completions). El modelo no incluye proyector de vision en esta exportacion.

## Capacidades

- Generacion de texto y sintesis factual a partir de registros de fuentes ordenados por credibilidad.
- Disciplina epistemica: correccion de premisas falsas o no sustentadas antes de responder, separacion explicita entre lo conocido, lo inferido y lo desconocido.
- Sintesis RAG ponderada por credibilidad: prioriza evidencia mas solida sobre priors debiles y conserva los conflictos entre fuentes.
- Citas en linea de titulos de fuente entre corchetes.
- Ablacion de base: la herencia de conductas de rechazo del modelo original se elimina para no restringir la investigacion.
- Modo de razonamiento controlable en servidor (parametro `enable_thinking` en la plantilla de chat).
- Compatibilidad con el servidor OpenAI de llama.cpp y con aplicaciones GGUF (LM Studio, Jan, Ollama).
- Capacidades multilingues: no disponible.
- Vision y audio: no disponibles en esta exportacion (solo texto).

## Casos de uso

- Sintesis de inteligencia de noticias: el modelo recibe un bloque de articulos ordenados por fecha, extracto, credibilidad y fuente, y redacta una tesis factual con citas en linea entre corchetes, corrigiendo afirmaciones erroneas del usuario antes de responder.
- Investigacion economica asistida: para consolidar resumenes de datos economicos y registros de fuentes en un informe que pesa cada evidencia y conserva las contradicciones sin forzar una unica conclusion.
- Verificacion de premisas en soporte a analistas: si el usuario introduce un dato o interpretacion incorrecta, el modelo debe corregirlo explicitamente antes de continuar, lo que lo hace util en revision de borradores factuales.
- Despliegue local soberano: investigacion con datos sensibles que no pueden salir a la nube; la cuantizacion Q4_K_M cabe en una sola GPU de estacion de trabajo o en una maquina de memoria unificada, con API compatible con OpenAI via `llama-server`.
- Bases de conocimiento con citas auditables: integracion en pipelines RAG donde se exige mostrar fuente y titulo de cada afirmacion, con priorizacion por credibilidad de la fuente.
- Analisis de conflictos documentales: escenarios en los que dos fuentes discrepan en cifras o conclusiones; el modelo presenta ambas posiciones con su peso de credibilidad en lugar de elegir una sola.
- Integracion en aplicaciones de escritorio GGUF: uso con LM Studio, Jan u Ollama (`ollama run hf.co/asoba/nehanda-v4.3-GGUF:Q4_K_M`) para prototipado de asistentes de investigacion sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

| Benchmark | Nehanda v4.3-27B (16 bits) | Nehanda v3.1 | Delta |
|---|---|---|---|
| `google/FACTS-grounding-public` (voto mayoritario de 3 jueces) | 87,21 % (750/860) | 82,21 % | +5,00 pp |

Detalle de la evaluacion de FACTS Grounding sobre el base fusionado de 16 bits: `gemini-3.5-flash-lite` 95,93 %, `gpt-4o-mini` 73,60 % y `claude-sonnet-5` 63,72 %; acuerdo unanime 48,49 %. No se ha evaluado FACTS Grounding por separado sobre las cuantizaciones Q4_K_M ni Q3_K_L. No hay otros resultados de benchmarks publicados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para Q4_K_M: aproximadamente 16-18 GB de pesos (4 bits sobre 27,3B parametros) mas la cache KV segun contexto; con `-c 8192` hay que presupuestar varios GB adicionales.
- GPU recomendadas: RTX 4090 (24 GB), RTX 5090, A6000, L40S o A100 40 GB para mayor holgura de contexto; una workstation con memoria unificada (por ejemplo, Apple Silicon de 32 GB o superior) es una alternativa viable.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), LM Studio, Jan y Ollama via `ollama run hf.co/asoba/nehanda-v4.3-GGUF:Q4_K_M`. Para vLLM o Transformers se recomienda el modelo base fusionado en 16 bits.
- Ajuste de capas: `-ngl 99` descarga todas las capas a GPU; reducir si se agota la VRAM.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nehanda-v4.2-GGUF (este) | ~27B | Entrenamiento 2k-4k; inferencia recomendada 8k | FACTS Grounding 87,21 % (base 16 bits) | Apache 2.0 | GGUF en HF; base en HF |
| Nehanda v3.1 | no disponible | no disponible | FACTS Grounding 82,21 % | no disponible | no disponible |
| `huihui-ai/Huihui-Qwen3.8-27B-abliterated` | ~27B (linea base) | no disponible | no disponible | no disponible | no disponible |
| Modelos RAG genericos de ~27B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento para modelos alternativos de la misma categoria en la informacion suministrada.

## Limitaciones y advertencias

- La evaluacion de FACTS Grounding corresponde al checkpoint fusionado de 16 bits; las cuantizaciones Q4_K_M y Q3_K_L no se han evaluado por separado, por lo que puede haber degradacion de precision.
- El modelo se entreno con secuencias de hasta 4.096 tokens, por lo que contextos notablemente mayores pueden degradar la calidad aunque el servidor acepte `-c 8192` o mas.
- El formato de entrenamiento es texto plano `### Task / ### Response`, sin plantilla de chat ni BOS; usar el endpoint de chat sin respetar esta estructura puede alejarse del regimen ideal y aumentar el riesgo de alucinacion.
- Base abliterada: la eliminacion de conductas de rechazo implica mayor riesgo de producir contenido sensible o inapropiado, y una menor adherencia a salvaguardas; conviene auditar la salida en produccion.
- Riesgo de alucinacion: aunque el modelo esta disenado para no inventar hechos, fechas ni cifras, la cuantizacion de 4 bits incrementa la probabilidad de errores si el contexto de fuentes no esta bien estructurado o es escaso.
- Idiomas soportados no especificados; el prompt de ejemplo y la documentacion estan en ingles.
- Sin soporte de vision en esta exportacion; las tareas multimodales no estan cubiertas.
- Licencia Apache 2.0 permisiva para uso comercial, pero al derivar de un modelo abliterado conviene revisar las condiciones de la linea base original antes de distribuirlo en productos finales.

## Enlaces

- Repositorio GGUF: https://huggingface.co/asoba/nehanda-v4.2-GGUF
- Modelo base 16 bits: https://huggingface.co/asoba/nehanda-v4.3-27B
- Seccion Design Choice (base abliterated): https://huggingface.co/asoba/nehanda-v4.3-27B#design-choice-abliterated-base
- Linea base: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- llama.cpp: https://github.com/ggml-org/llama.cpp
