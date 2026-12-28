# lieberlee/annotune-qwen3.5-4b-gguf

## Resumen

AnnoTune Qwen3.5-4B GGUF es un ajuste fino (SFT) de Qwen/Qwen3.5-4B orientado a una tarea muy concreta: ayudar a la anotacion de tipos celulares a partir de evidencia agregada por clusters en datos de scRNA-seq. Dado un conjunto de evidencias a nivel de cluster, el modelo propone una etiqueta de tipo celular, o bien se abstiene y escala la decision cuando la evidencia es insuficiente. El autor lo plantea explicitamente como una ayuda complementaria a comprobaciones basadas en reglas, no como un evaluador autonomo.

El modelo lo publica el usuario lieberlee y se distribuye en formato GGUF (Q6_K) para su uso con llama.cpp, con 4.326.350.848 parametros en los pesos completos del modelo base y una ventana de contexto practica de 4096 tokens segun el ejemplo de despliegue. La version actual es la V15 (`v15_clean`, checkpoint `ckpt_1113`), entrenada con LoRA bf16 sobre el modelo base y publicada bajo licencia Apache-2.0.

Su relevancia practica radica en que incorpora un comportamiento selectivo calibrado: alrededor del 29 % de las filas del conjunto de entrenamiento corresponden a escalado o abstención, de modo que el modelo puede rechazar anotaciones cuando no hay evidencia suficiente. No es un modelo multimodal ni de proposito general: es texto unicamente y su uso recomendado es como asistente dentro de un flujo de anotacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-4B, ajustado con LoRA y fusionado; 393 tensores coincidentes con el layout completo del base) |
| Parametros totales | 4.326.350.848 |
| Parametros activos | No aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 4096 tokens (valor usado en el ejemplo de llama-server de la model card; no se indica la longitud maxima nativa) |
| Tipos de cuantizacion | GGUF Q6_K (unico archivo publicado); KV-cache opcional en q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de 4.326.350.848 parametros, y se ajusta mediante LoRA en bf16 con rango 32 y alfa 32 sobre las proyecciones `q/k/v/o/gate/up/down`, con dropout 0.0. El entrenamiento es un SFT de 2 epocas sobre el conjunto `dataset_v15_clean` (10.171 filas) con evidencia de tipo `high_neg`, una proporcion de escalado del 28,95 %, tasa de aprendizaje 1e-4, warmup coseno de 0,05, tamano de batch efectivo de 16 y semilla 42. El checkpoint final es `ckpt_1113`, seleccionado tras 1,75 epocas segun el equilibrio entre errores y rechazos sobre `val.jsonl`.

El procedimiento de publicacion fusiona el adaptador en los pesos del modelo base y convierte el resultado a GGUF Q6_K. La model card menciona una version anterior (V11) entrenada con DPO que se conserva en el historial de git del repositorio en el commit `2667d45e`. La evaluacion se realizo sobre `val.jsonl` (868 filas, sin umbralizar) y sobre una comparacion de desarrollo con TME Atlas (68 clusters). No se indica el numero de tokens de entrenamiento ni la composicion del dataset base mas alla del recuento de filas y la proporcion de escalado.

## Capacidades

- Anotacion de tipos celulares a partir de evidencia agregada por cluster en scRNA-seq, devolviendo una etiqueta o una abstención.
- Comportamiento selectivo: escalado explicito cuando la evidencia es insuficiente, con un 28,95 % de filas de escalado en el conjunto de entrenamiento.
- Salida compatible con ontologias: la metrica `ontology_compat` se mide sobre la validacion (0,7431).
- Uso conversacional segun los tags del Hub (`conversational`).
- Plantillas de chat procesadas con Jinja en llama-server (`--jinja`).
- Modo de razonamiento configurable mediante el flag `--reasoning off` de llama.cpp (etiquetas think del base, segun la documentacion de uso).
- Integracion con AnnoTuneAgent version 0.2.7 o superior, entrenado para evidencia `high_neg` (`--evidence high_neg`).
- Sin capacidades de vision: el modelo es solo texto.
- No se documentan capacidades de tool calling, agentes autonomos ni multilingues.

## Casos de uso

- Anotacion asistida de clusters en scRNA-seq: el modelo recibe la evidencia agregada de un cluster y devuelve una etiqueta de tipo celular, o escala la decision cuando la evidencia es ambigua, integrándose en un flujo donde un revisor humano confirma las etiquetas.
- Control de calidad en pipelines de anotacion: combinado con comprobaciones basadas en reglas, sus abstenciones senalan clusters que requieren revision manual, reduciendo los falsos positivos frente a un etiquetado automatico sin umbral.
- Integracion con AnnoTuneAgent: como backend de un agente de anotacion con version 0.2.7 o superior, usando evidencia en formato `high_neg`, tal como se entreno el modelo.
- Evaluacion comparativa de etiquetados: en el atlas TME de desarrollo (68 clusters) el modelo logra 36 aciertos exactos, 13 etiquetas mas gruesas y 4 errores, con 92,5 % de precision frente al 78,9 % del base sin ajustar, lo que permite usarlo como segundo arbitro sobre anotaciones existentes.
- Clasificacion controlada de conjuntos con alta pureza: en 39 clusters puros (`min-purity` 0.7) alcanza 31/39 aciertos con 93,9 % de precision (2 errores) en la variante `v15_high_neg`, util para validar anotaciones de referencia.
- Despliegue en servidor local con llama.cpp: llama-server con `-c 4096 --jinja --reasoning off` expone un endpoint compatible con OpenAI (`endpoints_compatible` en los tags del Hub), apto para entornos con GPU de poca VRAM mediante KV-cache en q8_0 (`-ctk q8_0 -ctv q8_0`).
- Prototipado bioinformatico en CPU o GPU consumer: el unico archivo GGUF Q6_K (3,56 GB) permite ejecutar inferencia en estaciones de trabajo sin infraestructura dedicada.

## Benchmarks y rendimiento

Validacion interna del autor sobre `val.jsonl` (868 filas, sin umbralizar):

| Metrica | Valor |
|---|---|
| overall_exact | 0,7154 |
| ontology_compat | 0,7431 |
| selective_exact | 0,7199 |
| wrong_rate | 0,2120 (184/868) |
| mixed_exact | 0,6000 |
| nucleus_exact | 0,7681 |

Comparativa de desarrollo con TME Atlas (68 clusters, `min-labeled` 0.5, `min-purity` 0):

| Variante | Exactos | Mas gruesos | Errores | Precision |
|---|---|---|---|---|
| v15_high_neg | 36 | 13 | 4 | 92,5 % |
| V11 high_only | no disponible | no disponible | 8 | 85,2 % |
| Base sin ajustar | no disponible | no disponible | 12 | 78,9 % |

Subconjunto de 39 clusters puros (`min-purity` 0.7): `v15_high_neg` obtiene 31/39 aciertos, 93,9 % de precision y 2 errores; `v15_high_only` obtiene 96,8 % de precision con 1 error. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: el archivo GGUF Q6_K ocupa 3.563.032.736 bytes (unos 3,3 GiB); con KV-cache en q8_0 (`-ctk q8_0 -ctv q8_0`) y 4096 tokens de contexto el consumo adicional se reduce a la mitad respecto al KV-cache por defecto, segun la model card.
- GPU recomendadas: no hay GPU recomendadas explicitas en la informacion disponible; doce comentarios de la model card se refieren a GPUs de poca VRAM, por lo que se asume compatibilidad con tarjetas consumer de 8 GB o mas, sin cifras confirmadas por el autor.
- Cabe en GPU consumer: si, segun la referencia del propio autor a GPUs de baja VRAM; el modelo no especifica que tarjetas concretas.
- Opciones de despliegue: llama.cpp (`llama-server`), con flags `-c 4096`, `--jinja` y `--reasoning off`, y KV-cache opcional q8_0; los tags indican compatibilidad con endpoints (OpenAI-compatible). No se menciona soporte para vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| annotune-qwen3.5-4b-gguf (V15) | 4.326.350.848 | 4096 (uso documentado) | 0,7154 overall_exact; 92,5 % precision en TME Atlas | Apache-2.0 | GGUF Q6_K en el Hub |
| Qwen/Qwen3.5-4B (base sin ajustar) | 4.326.350.848 | No disponible | 12 errores y 78,9 % precision en TME Atlas | Apache-2.0 | Pesos completos en el Hub |
| annotune V11 (DPO, commit `2667d45e`) | misma base | No disponible | 8 errores y 85,2 % precision (high_only) en TME Atlas | Apache-2.0 | Historial de git del repositorio |
| Otros modelos de anotacion de scRNA-seq | No disponible | No disponible | No disponible | No disponible | No disponible |

No se identifican en la informacion disponible otros modelos comparables de la misma tarea (anotacion de tipos celulares desde evidencia por cluster) para establecer una comparativa externa.

## Limitaciones y advertencias

- Es un asistente, no un evaluador: el autor advierte que debe usarse junto a comprobaciones basadas en reglas y no como scorer autonomo.
- Especificidad de dominio: el ajuste esta especializado en anotacion de tipos celulares a partir de evidencia por cluster; su uso como modelo conversacional general no esta validado.
- Riesgo de error medido: `wrong_rate` de 0,2120 (184 de 868 filas) y 4 errores en 68 clusters del TME Atlas en la configuracion recomendada; se recomienda revision humana.
- Entrenamiento solo texto: no procesa imagenes, graficos ni matrices de expresion; la evidencia debe presentarse como texto agregado.
- Dependencia de la evidencia `high_neg`: el modelo V15 esta entrenado con esta variante; usar otras variantes puede degradar el resultado (la model card muestra diferencias entre `high_neg` y `high_only`).
- Idiomas soportados no declarados: no hay garantia documentada de comportamiento multilingue.
- Contexto documentado limitado a 4096 tokens en el ejemplo de despliegue; entradas mas largas pueden requerir ajuste de flags y comprobacion de la longitud nativa del base.
- Cobertura de benchmarks generales ausente: no hay datos de MMLU, HumanEval, GSM8K ni similares.
- Licencia Apache-2.0 permite uso comercial, con las obligaciones habituales de conservar avisos de licencia y `NOTICE`.
- El repositorio ocupa 30,3 GB aunque el archivo Q6_K util pesa 3,56 GB; conviene descargar unicamente el archivo necesario.

## Enlaces

- Hugging Face: https://huggingface.co/lieberlee/annotune-qwen3.5-4b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Commit de la version anterior V11 (DPO): https://huggingface.co/lieberlee/annotune-qwen3.5-4b-gguf/tree/2667d45e
