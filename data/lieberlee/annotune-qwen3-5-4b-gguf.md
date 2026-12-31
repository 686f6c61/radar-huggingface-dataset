# lieberlee/annotune-qwen3.5-4b-gguf

## Resumen

AnnoTune Qwen3.5-4B GGUF es un ajuste fino (SFT con LoRA) de Qwen/Qwen3.5-4B orientado a una tarea muy concreta: ayudar en la anotacion de tipos celulares a partir de evidencia agregada por cluster en datos de scRNA-seq. Dado un conjunto de evidencias por cluster, el modelo devuelve una etiqueta de tipo celular o bien se abstiene y escala el caso cuando la evidencia es insuficiente. El autor (lieberlee) lo plantea explicitamente como un asistente complementario a comprobaciones basadas en reglas, no como un scorer autonomo.

El modelo tiene 4.326.350.848 parametros y se distribuye unicamente en formato GGUF (Q6_K) para llama.cpp, con un unico archivo de 3,56 GB. La version publicada es la V16 (`v16_clean`), resultado de promediar los checkpoints 981, 1144 y 1308 de un SFT de dos epocas sobre 10.461 filas. El modelo es solo texto (sin vision) y la model card no documenta idiomas soportados.

Es relevante ahora porque propone un patron interesante para bioinformatica: un modelo pequeno (4B), desplegable en local, entrenado con un mecanismo explicito de abstencion y evaluado con un benchmark independiente de 16 datasets y 235 clusters, con una precision del 91,0% y un 72,8% de etiquetas compatibles con la ontologia celular.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (herencia de Qwen/Qwen3.5-4B; detalles de atencion no disponibles) |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso lanza `llama-server` con `-c 4096` |
| Tipos de cuantizacion | GGUF Q6_K (unico archivo publicado); KV-cache opcional en q8_0 con `-ctk q8_0 -ctv q8_0` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (misma que el modelo base) |
| Formato de pesos | GGUF (`Qwen3.5-4B-annotune.Q6_K.gguf`, 3.563.032.736 bytes, 393 tensores) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se ajusta mediante LoRA en bf16 con rango 32 y alpha 32 sobre los modulos `q/k/v/o/gate/up/down`, con dropout 0.0. El entrenamiento es un SFT de 2 epocas sobre `dataset_v16_clean` (10.461 filas, evidencia `high_neg`), con learning rate `1e-4`, warmup coseno de 0.05, batch efectivo 16 y semilla 42. La version V16 anade ejemplos para tipos estromales, mesenquimales, musculares y epiteliales poco representados (pericitos, celulas musculares lisas, osteoblastos, celulas estromales de medula osea, tenocitos, condrocitos, celulas epiteliales).

Los pesos liberados promedian las actualizaciones LoRA fusionadas de los checkpoints 981, 1144 y 1308 (equivalentes a 1.5, 1.75 y 2.0 epocas), seleccionados sobre un conjunto de validacion de 909 filas (`val.jsonl` mas 41 clusters de 6 datasets de CELLxGENE no usados en entrenamiento). El archivo GGUF conserva los 393 tensores del layout completo de Qwen/Qwen3.5-4B. El historial del repositorio conserva la release V15 (`ckpt_1113`, commit `3ed1119a`) y la release V11 con DPO (commit `2667d45e`).

## Capacidades

- Anotacion de tipos celulares a nivel de cluster a partir de evidencia agregada de scRNA-seq.
- Abstencion y escalado explicito cuando la evidencia es insuficiente (margen de abstenccion evaluado con umbral 0.75).
- Generacion de texto conversacional (tag `conversational` en el Hub).
- Integracion con AnnoTuneAgent (>= 0.2.7) empleando evidencia `high_neg` (`--evidence high_neg`).
- Compatible con endpoints (`endpoints_compatible`) y ejecucion local via llama.cpp con plantilla Jinja (`--jinja`).
- Modo de razonamiento desactivable en el servidor (`--reasoning off`); la model card no detalla el formato interno de las etiquetas think.
- Sin capacidades de vision: el modelo es solo texto.
- Tool calling, agentes multi-paso y multilingueismo: no disponibles en la informacion proporcionada.

## Casos de uso

- Anotacion asistida de clusters en pipelines de scRNA-seq: el modelo recibe la evidencia agregada por cluster y propone una etiqueta de tipo celular, que se valida despues con comprobaciones basadas en reglas.
- Revision de anotaciones existentes: se usa como segunda opinion sobre etiquetas producidas por metodos automaticos, aprovechando su capacidad de abstenerse cuando la evidencia no es concluyente.
- Escalado selectivo a revision humana: gracias al mecanismo de abstencion, los clusters con evidencia ambigua se marcan para revision manual en lugar de forzar una etiqueta.
- Integracion en AnnoTuneAgent: el modelo encaja como backend local del agente (version >= 0.2.7) con evidencia en formato `high_neg`.
- Despliegue en entornos con recursos limitados: al ser un GGUF Q6_K de 3,56 GB ejecutable con llama-server, puede correr en estaciones de trabajo sin GPU de datacenter.
- Estandarizacion a ontologia celular: el benchmark independiente evalua la compatibilidad de las etiquetas con la ontologia celular (171/235 en el conjunto de prueba).
- Procesamiento por lotes de estudios publicos: al usar CELLxGENE como fuente de validacion, el modelo esta alineado con el formato de evidencia de ese ecosistema.

## Benchmarks y rendimiento

Validacion interna (909 filas, umbral de margen de abstenccion 0.75):

| Metrica | Valor |
|---|---|
| `overall_exact` | 0.7118 |
| `selective_exact` | 0.7372 |
| `coverage` | 0.7283 |

Benchmark independiente (16 datasets reservados, 235 clusters, solo modelo local):

| Metrica | V16 | V15 |
|---|---|---|
| Etiquetas compatibles con la ontologia celular | 171/235 (72,8%) | 166/235 |
| Etiquetas incorrectas | 17 | 17 |
| Precision | 91,0% | 90,7% |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q6_K ocupa 3,56 GB; con KV-cache en fp16 y contexto de 4096 se anaden varios cientos de MB. Con `-ctk q8_0 -ctv q8_0` la KV-cache se reduce aproximadamente a la mitad.
- GPU recomendadas: cualquier GPU consumer con 8 GB de VRAM o mas (RTX 3060 12 GB, RTX 4070, RTX 4090) deberia poder cargar el modelo completo; en GPUs de datacenter (A100, H100) sobra memoria y el limite practico pasa a ser el throughput.
- Cabe en GPU consumer: si, con 8 GB o mas de VRAM en Q6_K; con cuantizaciones menores (no publicadas en este repo) cabria en GPUs de 6 GB.
- Opciones de despliegue: llama.cpp (`llama-server -m Qwen3.5-4B-annotune.Q6_K.gguf -c 4096 --jinja --reasoning off`); cualquier runtime compatible con GGUF. vLLM, TGI y Ollama no se mencionan en la informacion disponible, aunque Ollama y llama.cpp comparten formato GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AnnoTune Qwen3.5-4B GGUF (V16) | 4.326 M | no disponible (ejemplo con 4096) | 91,0% precision, 171/235 en benchmark propio de anotacion | Apache-2.0 | GGUF Q6_K en Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | no evaluado en la tarea de anotacion celular | Apache-2.0 | Pesos completos en Hugging Face |
| AnnoTune V15 (`ckpt_1113`) | 4.326 M | no disponible | 166/235, 90,7% precision | Apache-2.0 | En historial git del mismo repo (commit `3ed1119a`) |
| Alternativas especializadas en anotacion de celulas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos de anotacion celular en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a versiones anteriores del mismo ajuste.

## Limitaciones y advertencias

- Sesgos conocidos: la version V16 anade ejemplos para tipos estromales, mesenquimales, musculares y epiteliales poco representados, lo que sugiere que versiones previas tenian sesgo hacia tipos mejor representados en el dataset; no se cuantifica el sesgo residual.
- Riesgo de alucinacion: el modelo puede emitir etiquetas de tipo celular incorrectas (17 casos en el benchmark independiente), por lo que el autor recomienda usarlo junto a comprobaciones basadas en reglas y no como scorer.
- La abstenccion depende de un umbral de margen (0.75 en validacion); el comportamiento fuera de ese umbral no esta documentado.
- Limitaciones de contexto: la longitud maxima de contexto del modelo base no se indica en la model card; el ejemplo de despliegue usa 4096 tokens.
- Idiomas: no se documenta el soporte multilingue del ajuste; el entrenamiento se describe solo con evidencia de scRNA-seq.
- Restricciones de licencia: Apache-2.0, permite uso comercial con atribucion y avisos; se deben revisar `LICENSE` y `NOTICE` del repositorio.
- Solo texto: no hay soporte de vision, lo que limita su uso a evidencia textual agregada.
- Integracion: la version V16 esta entrenada sobre evidencia `high_neg` y requiere AnnoTuneAgent >= 0.2.7; con versiones anteriores el formato de evidencia puede no coincidir.
- Validacion limitada a 909 filas y a un benchmark de 235 clusters; el rendimiento en dominios fuera de CELLxGENE no esta evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lieberlee/annotune-qwen3.5-4b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Archivo de checksums (referenciado en la model card): `SHA256SUMS` en el repositorio del modelo
- Commit de la release V15: `3ed1119a` (historial git del repositorio)
- Commit de la release V11 con DPO: `2667d45e` (historial git del repositorio)
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada
