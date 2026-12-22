# INSAIT-Institute/BgGPT-4-G4-31B-GGUF

## Resumen

BgGPT-4-G4-31B-GGUF es la version cuantizada en formato GGUF de BgGPT-4-G4-31B, el modelo de 31.000 millones de parametros de la familia BgGPT 4 del INSAIT Institute (Sofia, Bulgaria), orientada a la generacion de texto en bulgaro e ingles. El modelo base deriva de la arquitectura Gemma 4 de 31B de Google, adaptada por INSAIT para reforzar el rendimiento en bulgaro, y esta pensado para ejecutarse en llama.cpp con soporte de decodificacion especulativa mediante un drafter MTP (multi-token prediction) de 0,35 GB incluido en el mismo repositorio.

El repositorio ofrece cinco cuantizaciones (de IQ3_XXS a Q4_K_XL) con sus metricas de divergencia KL y acuerdo top-1 frente al modelo BF16, lo que permite elegir el equilibrio entre calidad y memoria. Es relevante porque cubre un hueco poco atendido: modelos abiertos de gran tamano con calidad solida en una lengua de bajos recursos como el bulgaro, manteniendo licencia Apache 2.0 y despliegue local via llama-server con API compatible con OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 31B (modelo base: INSAIT-Institute/BgGPT-4-G4-31B) |
| Parametros totales | 31B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (el ejemplo de uso emplea 8192 tokens; 32K de contexto anaden ~1,6 GiB con cache q8) |
| Tipos de cuantizacion | IQ3_XXS, IQ3_S, IQ4_XS, Q4_K_M, Q4_K_XL (mas drafter MTP en Q4_K) |
| Idiomas soportados | bulgaro (bg), ingles (en) |
| Licencia | Apache 2.0 (con referencia a la licencia Gemma 4) |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es una variante de Gemma 4 31B (arquitectura transformer, segun la model card) adaptada por INSAIT a partir de `gemma-4-31B-it`. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La innovacion tecnica destacada en esta distribucion es el soporte de decodificacion especulativa mediante un drafter MTP (`BgGPT-4-G4-31B-assistant-Q4_K.gguf`, 0,35 GB), que acelera la generacion aproximadamente 2 veces. El repositorio incluye tambien un modo "thinking" opcional, desactivado por defecto, activable por peticion con `enable_thinking` en el chat template; el razonamiento se devuelve en el campo `reasoning_content`. Los archivos son solo de texto y no incluyen el proyector de vision.

## Capacidades

- Generacion de texto en bulgaro e ingles, con calidad especialmente cuidada en bulgaro (menor divergencia KL y mayor acuerdo top-1 que en ingles en todas las cuantizaciones).
- Modo de razonamiento ("thinking") activable por peticion o a nivel de servidor; las etiquetas think se gestionan via chat template.
- Decodificacion especulativa con drafter MTP que duplica la velocidad de generacion.
- Servidor OpenAI-compatible via `llama-server` (puerto 8080) con endpoints de chat completions.
- Soporte de contexto largo (ejemplo oficial con 8192 tokens; el autor indica que 32K anaden ~1,6 GiB con cache q8).
- Capacidades de vision: no incluidas en esta distribucion GGUF (los archivos son solo texto).
- Tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en bulgaro: el modelo gestiona conversaciones multi-turno con un contexto de 8K-32K tokens y una calidad en bulgaro muy cercana al BF16 (96,7% de acuerdo top-1 con Q4_K_M), lo que lo hace adecuado para soporte local sin depender de APIs externas.
- Generacion de contenido editorial en bulgaro: redaccion y resumen de articulos con un modelo de 31B ejecutable en una sola GPU consumer de gama alta o en servidor, manteniendo licencia Apache 2.0 para uso comercial.
- Asistentes de codigo y matematicas en entornos bilingues: el modo thinking permite resolver problemas de razonamiento paso a paso (por ejemplo, aritmetica como 17 x 23) con sampling recomendado de temperature 0,6 y top_p 0,95.
- Despliegue local en estaciones de trabajo: con cuantizaciones IQ3_XXS (11,84 GB) o IQ4_XS (16,37 GB) el modelo cabe en GPUs de 16-24 GB, util para prototipado y desarrollo sin infraestructura cloud.
- Traduccion y adaptacion bulgaro-ingles: el modelo esta entrenado en ambos idiomas y puede usarse para tareas de traduccion y reescritura cruzada en pipelines de documentacion.
- Servicio de inferencia con API OpenAI-compatible: `llama-server` expone un endpoint compatible que permite sustituir llamadas a APIs comerciales en aplicaciones existentes sin cambiar el codigo cliente.
- Aceleracion de inferencia en produccion: el drafter MTP incluido reduce a la mitad el tiempo de generacion, relevante para aplicaciones interactivas con requisitos de latencia estrictos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas de fidelidad de cuantizacion frente al modelo BF16, medidas sobre 36.210 tokens por idioma con contexto de 512 tokens en formato chat:

| Archivo | Tamano | KL (bulgaro) | KL (ingles) | Top-1 (bulgaro) | Top-1 (ingles) |
|---|---|---|---|---|---|
| IQ3_XXS | 11,84 GB | 0,0713 | 0,1637 | 91,7% | 84,2% |
| IQ3_S | 13,77 GB | 0,0329 | 0,0809 | 94,3% | 88,9% |
| IQ4_XS | 16,37 GB | 0,0141 | 0,0364 | 96,4% | 92,5% |
| Q4_K_M | 18,32 GB | 0,0112 | 0,0279 | 96,7% | 93,6% |
| Q4_K_XL | 18,82 GB | 0,0095 | 0,0228 | 96,9% | 94,2% |

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~12 GB (IQ3_XXS) hasta ~19 GB (Q4_K_XL) solo para pesos; anadir ~1,6 GiB por cada 32K de contexto con cache q8, mas el drafter MTP de 0,35 GB si se usa decodificacion especulativa.
- GPU recomendadas: el autor sugiere tomar el archivo mas grande que quepa en la VRAM junto con el contexto. Con Q4_K_M (18,32 GB) se necesita una GPU de 24 GB (RTX 3090/4090) o superior; IQ4_XS (16,37 GB) cabe en GPUs de 16-24 GB; IQ3_XXS (11,84 GB) permite GPUs de 12-16 GB. Para despliegue en servidor, A100/H100 ofrecen margen para contexto largo y concurrencia.
- Cabe en GPU consumer: si, en RTX 3090/4090 (24 GB) con cuantizaciones IQ4_XS o Q4_K_M y contexto moderado; en GPUs de 16 GB con IQ4_XS o IQ3_S.
- Opciones de despliegue: llama.cpp / llama-server (soporte oficial con `-ngl 99 -ngld 99`, `--jinja`, cache KV en q8_0 y `--spec-type draft-mtp`). El modelo base BF16 esta pensado para vLLM y Transformers. No se mencionan Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no se publican cifras absolutas; el autor indica que el drafter MTP acelera la generacion aproximadamente 2 veces. Valores sugeridos de `--spec-draft-n-max`: 5 con IQ3_XXS, IQ3_S e IQ4_XS; 6 con Q4_K_M y Q4_K_XL.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| BgGPT-4-G4-31B-GGUF | 31B | no disponible (ejemplo 8K; 32K factible) | bg, en | Apache 2.0 | GGUF | Cuantizaciones con metricas KL/top-1 publicadas y drafter MTP |
| BgGPT-4-Q3.8-27B-GGUF | 27B | no disponible | bg, en (segun familia) | no disponible | GGUF | Variante Qwen3.8-27B de la misma familia BgGPT 4 |
| gemma-4-31B-it | 31B | no disponible | multilingue (segun Gemma 4) | Gemma 4 license | BF16 (Transformers/vLLM) | Modelo original de Google del que deriva esta variante |

## Limitaciones y advertencias

- El modelo esta optimizado para bulgaro e ingles; el rendimiento en otros idiomas no esta documentado y probablemente sea inferior.
- Las cuantizaciones de baja precision (IQ3_XXS, IQ3_S) degradan notablemente el ingles: acuerdo top-1 del 84,2% y 88,9% frente al 91,7% y 94,3% en bulgaro, con divergencia KL mas del doble en ingles.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni benchmarks de alucinacion en la informacion disponible.
- El modo thinking no debe ejecutarse con temperaturas muy bajas, ya que el modelo entra en bucles de repeticion con mayor frecuencia; sampling recomendado: temperature 0,6, top_p 0,95, top_k 64 cuando thinking esta activo.
- Esta distribucion GGUF es solo texto: no incluye el proyector de vision, por lo que no puede usarse para tareas multimodales.
- Aunque la licencia declarada es Apache 2.0, la model card enlaza la licencia Gemma 4 de Google; conviene revisar los terminos de esa licencia antes de un uso comercial en produccion.
- El recuento de parametros de 31B proviene del nombre del modelo y no ha sido verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de ese dato.
- El repositorio ocupa 79,5 GB en total (todas las cuantizaciones); descargar solo el archivo necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/INSAIT-Institute/BgGPT-4-G4-31B-GGUF
- Modelo base BF16: https://huggingface.co/INSAIT-Institute/BgGPT-4-G4-31B
- Drafter MTP: https://huggingface.co/INSAIT-Institute/BgGPT-4-G4-31B-assistant
- Variante Qwen3.8-27B: https://huggingface.co/INSAIT-Institute/BgGPT-4-Q3.8-27B
- Variante Qwen3.8-27B GGUF: https://huggingface.co/INSAIT-Institute/BgGPT-4-Q3.8-27B-GGUF
- Modelo original Gemma 4 31B: https://huggingface.co/google/gemma-4-31B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- INSAIT Institute: https://insait.ai
