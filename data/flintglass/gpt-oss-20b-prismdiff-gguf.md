# flintglass/GPT-OSS-20B-PrismDiff-GGUF

## Resumen

GPT-OSS-20B-PrismDiff es un ajuste fino (LoRA fusionado) del modelo abierto `openai/gpt-oss-20b`, desarrollado por Flintglass Labs y especializado en revision de diffs de pull requests: deteccion de bugs, clasificacion de cambios y analisis de parches de codigo. El repositorio documentado aqui es la version cuantizada en GGUF del modelo fusionado en BF16, pensada para inferencia local con llama.cpp, Ollama, LM Studio y Jan.

El modelo parte de la arquitectura MoE de gpt-oss-20b (20.914.757.184 parametros totales segun los safetensors del modelo base, con aproximadamente 3.600 millones de parametros activos por token en la variante original de OpenAI) y ha sido afinado sobre el corpus `flintglass/PrismDiff-Hard-Corpus`, un conjunto de pares contrafactuales de diffs de PR. El resultado, segun la model card, es una mejora de 19,40 puntos en precision por pares y una reduccion del falso positivo en casos benignos dificiles del 33,80% al 2,40% respecto al modelo base sin ajustar.

Es relevante ahora porque cubre un nicho concreto (revision automatizada de codigo en local, sin enviar diffs a APIs externas) con licencia Apache-2.0 y pesos GGUF listos para consumir. El repo ocupa 55,0 GB e incluye tres niveles de cuantizacion. El idioma declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de `openai/gpt-oss-20b`); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 20.914.757.184 (20,9 B) |
| Parametros activos | no disponible en la informacion proporcionada (el modelo base gpt-oss-20b declara ~3,6 B activos) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base gpt-oss-20b soporta 131.072 tokens; no confirmado para este ajuste) |
| Tipos de cuantizacion | Q4_K_M (14,72 GB), Q5_K_M (15,73 GB), Q8_0 (20,73 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo); el modelo base se distribuye en safetensors BF16 |
| Modelo base | flintglass/GPT-OSS-20B-PrismDiff (a su vez derivado de openai/gpt-oss-20b) |
| Dataset de ajuste | flintglass/PrismDiff-Hard-Corpus |
| Tamano del repo | 55,0 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de `openai/gpt-oss-20b`: un transformer con mezcla de expertos (MoE) de 20,9 mil millones de parametros totales. El ajuste de Flintglass es un LoRA posterior fusionado en los pesos BF16, lo que da lugar a `flintglass/GPT-OSS-20B-PrismDiff`; el repo aqui descrito es la conversion de esos pesos a GGUF. La model card no detalla la configuracion del LoRA (rango, alpha, capas objetivo) ni el numero de tokens de entrenamiento.

El entrenamiento se realizo sobre `flintglass/PrismDiff-Hard-Corpus`, descrito en la evaluacion como 500 pares contrafactuales que generan 1.000 diffs de PR. La evaluacion se hizo en BF16 sobre el modelo fusionado, y las cuantizaciones GGUF solo se probaron con `llama-cli` (smoke test), no con la bateria completa. No se menciona RLHF, DPO ni ninguna innovacion de decodificacion especulativa especifica de este ajuste.

## Capacidades

- Revision de diffs de pull requests: deteccion de bugs introducidos en un parche y clasificacion del cambio en 8 categorias.
- Discriminacion de casos benignos dificiles: el ajuste reduce drasticamente los falsos positivos en diffs que parecen sospechosos pero son correctos (metrica Hard-Benign FPR).
- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Salida compacta: la model card reporta 118,8 tokens de media por respuesta frente a 130,9 del base, un 9,2% menos.
- Compatibilidad con endpoints: tag `endpoints_compatible`, lo que permite servirlo con backends tipo TGI o vLLM que acepten el formato.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada para este ajuste.
- Capacidades multimodales (vision, audio): no disponibles; el modelo es solo de texto.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Revision automatica de PRs en CI/CD: integrar el GGUF en un job que reciba el diff (`git diff`) y devuelva una etiqueta de bug/no bug y la categoria del cambio, bloqueando merges con riesgo alto. Adecuado por su entrenamiento especifico en diffs y su bajo FPR en casos benignos.
- Pre-filtrado de revisiones humanas: usar el modelo como primera pasada en un repositorio grande para priorizar que PRs revisa antes un ingeniero, reduciendo el ruido de falsos positivos al 2,40% en el conjunto de evaluacion.
- Despliegue local en estaciones de trabajo: con la cuantizacion Q4_K_M (14,72 GB) cabe en GPUs de consumo de 24 GB (RTX 3090/4090) y permite revisar codigo propietario sin salir de la maquina ni enviar diffs a terceros.
- Analisis de parches en pipelines de seguridad: detectar cambios que introducen regresiones o patrones de bug conocidos antes de desplegar, con la ventaja de la licencia Apache-2.0 para uso comercial interno.
- Asistente de code review en el IDE: conectarlo via Ollama o LM Studio a un plugin que explique el diff y senale lineas sospechosas, aprovechando la salida corta (118,8 tokens medios) para respuestas rapidas.
- Auditoria de historicos de commits: procesar lotes de diffs antiguos para clasificar en 8 categorias y construir metricas de calidad del codigo por equipo o por modulo.
- Evaluacion comparativa de modelos de revision: usar el corpus PrismDiff-Hard como banco de pruebas para medir candidatos alternativos con las mismas metricas (Pairwise Acc, Bug F1, FPR).

## Benchmarks y rendimiento

Resultados declarados en la model card sobre `PrismDiff-Hard` (n = 500 pares contrafactuales / 1.000 diffs de PR, evaluacion en BF16):

| Modelo | Pairwise Acc | Bug F1 | Hard-Benign FPR | Bug Recall | 8-Class Cat Acc | Avg Tokens |
|---|---:|---:|---:|---:|---:|---:|
| GPT-OSS-20B-PrismDiff (BF16) | 70,60% (+19,40 pts) | 82,84% | 2,40% | 72,40% | 65,20% | 118,8 (-9,2%) |
| openai/gpt-oss-20b (base sin ajustar) | 51,20% | 76,57% | 33,80% | 83,00% | 61,20% | 130,9 |

Nota: las cifras corresponden al modelo fusionado en BF16; las cuantizaciones GGUF solo se probaron con `llama-cli` y no se evaluaron con la bateria completa. El ajuste mejora precision, F1 y FPR, pero empeora el recall de bugs (72,40% frente a 83,00% del base), un trade-off relevante para produccion.

## Requisitos de hardware

- VRAM estimada para inferencia: ~15-16 GB con Q4_K_M, ~16-17 GB con Q5_K_M, ~21-22 GB con Q8_0 (mas overhead de contexto KV cache).
- GPU de consumo: Q4_K_M y Q5_K_M caben en RTX 3090, RTX 4090 y GPUs de 24 GB; Q8_0 requiere 24 GB con margen ajustado o GPU de 32 GB.
- GPU profesional: A100 40/80 GB, H100, L40S y A6000 sin problema para cualquier cuantizacion.
- Despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama, LM Studio, Jan; tag `endpoints_compatible` sugiere compatibilidad con servidores de endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada; no se han publicado mediciones de tokens/s para estas cuantizaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| GPT-OSS-20B-PrismDiff (este) | 20,9 B (MoE) | no disponible | Revision de diffs de PR | Apache-2.0 | GGUF, safetensors |
| openai/gpt-oss-20b (base) | 20,9 B (MoE) | 131.072 tokens (segun OpenAI) | Proposito general | Apache-2.0 | safetensors, GGUF |
| Qwen2.5-Coder-32B-Instruct | 32,5 B (denso) | 131.072 tokens | Codigo general | Apache-2.0 | safetensors, GGUF |

El modelo base sin ajustar obtiene 51,20% de Pairwise Acc y 33,80% de FPR en el mismo banco, por lo que el ajuste de Flintglass es claramente superior en la tarea especifica pero no se ha comparado con modelos de codigo de proposito general en ese corpus. No hay datos publicados que permitan comparar directamente con Qwen2.5-Coder u otros revisores de codigo.

## Limitaciones y advertencias

- Solo ingles: la model card declara unicamente `en`; los diffs con comentarios o documentacion en otros idiomas pueden degradar el rendimiento.
- Menor recall de bugs que el base (72,40% frente a 83,00%): el ajuste prioriza precision y reduce falsos positivos, pero puede dejar pasar bugs reales; no usar como unico gate de calidad.
- Evaluacion limitada: las metricas provienen de un unico corpus de 1.000 diffs; no hay validacion externa ni resultados en benchmarks estandar (MMLU, HumanEval, etc.).
- Cuantizaciones no evaluadas: los GGUF solo se probaron con `llama-cli`; el rendimiento real de Q4_K_M/Q5_K_M/Q8_0 en la tarea no esta medido.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar lineas o contexto del diff; conviene validar sus salidas contra el parche real.
- Repo sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin comunidad que reporte problemas.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base gpt-oss-20b tiene sus propias condiciones que conviene revisar antes de redistribuir.
- Sin datos sobre sesgos especificos ni sobre el contexto maximo efectivo tras el ajuste.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/GPT-OSS-20B-PrismDiff-GGUF
- Modelo base fusionado: https://huggingface.co/flintglass/GPT-OSS-20B-PrismDiff
- Dataset de ajuste: https://huggingface.co/datasets/flintglass/PrismDiff-Hard-Corpus
- Modelo original de OpenAI: https://huggingface.co/openai/gpt-oss-20b
