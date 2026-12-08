# Coldstack/coldvoice-rewrite-v3-9b

## Resumen

ColdVoice Rewrite v3 (9B) es un adaptador LoRA publicado por Coldstack para el modelo base Qwen/Qwen3.5-9B, orientado a reescritura de texto: convierte borradores generados por IA, rígidos y repetitivos, en prosa humana más natural, preservando hechos y cifras exactas. Se distribuye en formato GGUF para su uso con llama.cpp y está publicado bajo licencia Apache 2.0.

El adaptador es deliberadamente pequeño (64,5 MB según la model card; el repositorio ocupa 0,1 GB y los safetensors declarados suman 32.243.712 parámetros, un desajuste que conviene verificar antes de usarlo en producción). Se entrena exclusivamente con prosa humana de licencia abierta anterior a 2022, sin solapamiento con los escenarios de evaluación ni con datos privados.

Su relevancia actual radica en la evaluación que el autor presenta contra The Slop Index, un conjunto de 112 escenarios que mide "slop" o marcas de texto generado por IA, y contra un benchmark propio de reescritura con cinco detectores de IA. El modelo está pensado para inglés y para flujos de edición de texto, no como modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer Qwen/Qwen3.5-9B |
| Parametros totales | 32.243.712 (safetensors declarados); adaptador de 64,5 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-9B) |
| Tipos de cuantizacion | GGUF, requiere base en Q4_K_M o superior |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (adaptador para llama.cpp); safetensors declarados en el repo |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA que se aplica sobre Qwen/Qwen3.5-9B, un transformer denso. No se especifican en la información disponible el rango del LoRA, los módulos objetivo ni los hiperparámetros de entrenamiento. El adaptador se carga en tiempo de inferencia mediante `llama-server` con el flag `--lora`, sobre una cuantización GGUF Q4_K_M o superior del modelo base.

El entrenamiento se realizó estrictamente con prosa humana escrita de licencia abierta y anterior a 2022: ensayos de formato largo, periodismo, libros, escritura técnica y textos breves concisos. El autor declara cero solapamiento con los escenarios de The Slop Index, cero solapamiento con el benchmark de 33 textos de diciembre de 2026, cero recompensa por detectores de IA ("AI-detector reward hacking") y cero datos privados de usuarios. No se indica el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

La innovación técnica destacable es el modo "Fact-Lock" en dos pasadas (2-pass), que según la model card mejora la preservación de hechos y cifras exactas durante la reescritura. También se reporta el uso de `--reasoning off` para desactivar el modo de razonamiento del modelo base durante la inferencia.

## Capacidades

- Reescritura de texto: transforma borradores rígidos o repetitivos en prosa más natural preservando hechos y números exactos.
- Edición orientada a eliminar marcas de IA: reduce concisión excesiva, plantillas repetitivas y "tells" medibles por The Slop Index.
- Modo de dos pasadas con Fact-Lock para mejorar la fidelidad factual en la reescritura.
- Adaptación por registro: la evaluación cubre correo electrónico, ensayo, Slack y redes sociales.
- Funcionamiento en inglés exclusivamente.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni matemáticas; el adaptador está especializado en escritura.
- No se documenta un modo de razonamiento propio; de hecho, la guía de uso recomienda desactivarlo en el modelo base.

## Casos de uso

- Reescritura de correos corporativos: el adaptador convierte borradores generados por IA en correos más naturales, con un score de 13,8 en el eje de email de The Slop Index frente a 56,1 del modelo base sin LoRA.
- Edición de artículos y ensayos: para publicaciones que reciben textos generados por IA y necesitan un tono humano; el eje de ensayo obtiene 3,0, el mejor de la tabla presentada.
- Limpieza de mensajes de Slack y comunicación interna: reduce plantillas y repeticiones en mensajes cortos, con 13,4 en el eje Slack.
- Publicación en redes sociales: adapta textos promocionales o automáticos a un registro más humano, con 11,7 en el eje social.
- Preprocesado en pipelines de contenido: integrado vía `llama-server` con `--lora`, puede colocarse delante de un publicador o CMS para normalizar texto antes de su revisión humana.
- Reescritura con preservación de datos sensibles a cifras: el modo 2-pass + Fact-Lock reporta un 100% de "Clean End" en el benchmark del autor, útil en informes financieros o técnicos donde los números no deben alterarse.
- Evaluación de calidad de texto generado: el adaptador puede servir como referencia para calibrar detectores o medir "slop" en herramientas internas.

## Benchmarks y rendimiento

The Slop Index (harness oficial sin modificar, 112 escenarios x 5 = 560 salidas, zero-shot; menor es mejor, 0 = línea base humana pre-IA). Mide la capa mecánica determinista del 60% publicada en `harness/score.py`.

| Modelo | Email | Essay | Slack | Social | Overall |
|---|---:|---:|---:|---:|---:|
| ColdVoice Rewrite v3 (9B, LoRA) | 13,8 | 3,0 | 13,4 | 11,7 | 10,5 |
| Prose (nº 1 de 87 en el board) | 18,6 | 14,5 | 16,5 | 16,2 | 16,4 |
| ColdVoice Rewrite v2 (9B, LoRA) | 26,5 | 8,5 | 17,9 | 22,7 | 18,3 |
| Qwen3.5-9B base (Q4_K_M, sin LoRA) | 56,1 | 51,0 | 45,2 | 37,9 | 47,6 |

Desglose por eje de ColdVoice Rewrite v3: concisión 5,5; ritmo 8,7; anti-plantilla 14,0; tells 18,2; guiones largos en las 560 salidas: 0.

Benchmark de reescritura de 33 textos de diciembre de 2026 (5 detectores de IA independientes; menor tasa de detección es mejor):

| Arm | MeanCos | Clean End | 0-Slop | Em/1k | CV-Large | CV-Browser | RAID-8K | VOI-380M | Rasbt | Media 5 detectores |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| StealthGPT (Super) | 0,9318 | 81,8% | 87,9% | 0,00 | 57,6% | 27,3% | 39,4% | 90,9% | 69,7% | 57,0% |
| ColdVoice Rewrite v2 (2-pass + Fact-Lock) | 0,9319 | 97,0% | 97,0% | 0,00 | 84,8% | 48,5% | 45,5% | 93,9% | 90,9% | 72,7% |
| ColdVoice Rewrite v3 (2-pass k=1) | 0,9265 | 97,0% | 93,9% | 0,00 | 90,9% | 66,7% | 51,5% | 100,0% | 84,8% | 78,8% |
| ColdVoice Rewrite v3 (2-pass + Fact-Lock) | 0,9290 | 100,0% | 97,0% | 0,00 | 90,9% | 63,6% | 42,4% | 100,0% | 87,9% | 77,0% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 64,5 MB; el coste real de VRAM lo determina el modelo base Qwen3.5-9B en Q4_K_M o superior.
- VRAM estimada: no disponible de forma exacta; un transformer de 9B en Q4_K_M requiere del orden de 6-7 GB solo para pesos, más overhead de contexto y caché KV. Se recomienda verificar con la documentación del modelo base.
- GPU recomendadas: no especificadas en la información disponible; por tamaño, una RTX 4090 (24 GB) o superiores (A100, H100) permiten holgura con contexto largo.
- Cabe en GPU de consumo: probablemente en GPUs con 12 GB o más en Q4_K_M, aunque el dato no está confirmado en la model card.
- Despliegue: llama.cpp mediante `llama-server -m Qwen3.5-9B-Q4_K_M.gguf --lora coldvoice-rewrite-v3-9b.adapter.gguf --reasoning off --port 8080`. No se documentan opciones para vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles. El modo 2-pass duplica las pasadas de inferencia respecto a una reescritura simple.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Slop Index (overall) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ColdVoice Rewrite v3 (9B) | 9B base + LoRA de 64,5 MB | no disponible | 10,5 | Apache 2.0 | Hugging Face (GGUF) |
| ColdVoice Rewrite v2 (9B) | 9B base + LoRA de 64,5 MB | no disponible | 18,3 | no disponible en la ficha | Hugging Face |
| Prose (nº 1 de 87 en el board) | no disponible | no disponible | 16,4 | no disponible | listado en The Slop Index |
| Qwen3.5-9B base | 9B | no disponible | 47,6 | no disponible | Hugging Face |

La comparación se limita a los datos publicados por el autor; no se dispone de comparativas independientes con otros adaptadores de reescritura.

## Limitaciones y advertencias

- Solo inglés: no se ha entrenado ni evaluado en otros idiomas, por lo que su uso en castellano no está respaldado.
- Especializado en reescritura: no es un modelo generalista; su uso fuera de tareas de edición de prosa no está validado.
- Dependencia del modelo base: requiere Qwen3.5-9B en Q4_K_M o superior y llama.cpp; no hay soporte documentado para otros runtimes.
- Riesgo de alucinación: aunque el modo Fact-Lock reporta un 100% de "Clean End", la preservación de hechos no está garantizada en todos los casos y requiere revisión humana.
- Desajuste de datos declarados: la model card indica 64,5 MB de adaptador, pero el repositorio ocupa 0,1 GB y los safetensors suman 32,2 M de parámetros; conviene verificar el contenido real antes de producción.
- Evaluación autoinformada: todos los benchmarks proceden del autor, con un harness de terceros pero sin validación independiente; los resultados de detectores de IA no son una garantía de calidad editorial.
- Sesgos: el entrenamiento con prosa anterior a 2022 puede arrastrar sesgos de estilo y de contenido de ese corpus; no se documenta mitigación.
- Licencia Apache 2.0 permite uso comercial, pero debe revisarse el fichero NOTICE para los términos de atribución y marca de ColdStack.
- Fecha de creación declarada (2026-12-08) y cero descargas/likes: modelo muy reciente y sin validación de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Coldstack/coldvoice-rewrite-v3-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Harness de evaluación The Slop Index: https://github.com/hgaddipati1118/slop-index
- llama.cpp: https://github.com/ggml-org/llama.cpp
