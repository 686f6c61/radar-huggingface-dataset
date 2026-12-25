# hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored

## Resumen

kanana-2-30b-a3b-instruct-2601-Uncensored es una derivacion mediante tecnicas de abliteracion (eliminacion de direcciones de rechazo en los pesos) del modelo coreano kakaocorp/kanana-2-30b-a3b-instruct-2601, publicado por el usuario hletrd en Hugging Face el 12 de diciembre de 2026. El modelo base es un MoE bilingue coreano-ingles de la familia Kanana 2 de Kakao Corp. con arquitectura del tipo DeepSeek-V3 y 30.000 millones de parametros totales con 3.000 millones activos por token.

La relevancia practica de esta variante reside en que elimina por completo las negativas de rechazo en conjuntos de prueba de contenido danino (HarmBench-200 EN: de 162/200 en el original a 0/200; 30 prompts daninos en coreano: de 27/30 a 0/30), manteniendo un deterioro minimo en tareas de razonamiento y comprension del lenguaje segun los benchmarks publicados. Esta pensado para entornos donde se requiere una respuesta sin filtros sobre contenidos que el modelo original rechaza, como investigacion sobre robustez de alineamiento, red teaming o generacion de contenido sensible con supervision humana.

El repositorio ocupa 61,3 GB en BF16 (13 shards), lo que limita su despliegue a GPUs con suficiente memoria o a configuraciones de inferencia por CPU/offload.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (deepseek_v3, transformer con mezcla de expertos) |
| Parametros totales | 30.000 millones (aproximado segun la nomenclatura 30b; no disponible dato exacto) |
| Parametros activos | 3.000 millones (aproximado segun la nomenclatura a3b) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | kanana-license-agreement (other) |
| Formato de pesos | safetensors (BF16, 13 shards, 61,34 GB) |

## Arquitectura y entrenamiento

El modelo parte de kakaocorp/kanana-2-30b-a3b-instruct-2601 (commit 4a781fe502), un modelo de mezcla de expertos con estructura de DeepSeek-V3 en transformers: capas con atencion y MLP de expertos enrutados mas expertos compartidos (shared_experts), router de MoE por capa y proyecciones de salida de atencion. El modelo original fue entrenado por Kakao como modelo instructivo bilingue en coreano e ingles; la model card de la derivacion no detalla la composicion del dataset ni el uso de RLHF/DPO.

La intervencion de hletrd es un abliteration biproyectado que preserva normas (norm-preserving biprojected): se extraen direcciones de rechazo a partir de prompts tanto en ingles como en coreano y se proyectan fuera de las matrices escritoras del flujo residual (self_attn.o_proj, mlp.shared_experts.down_proj y mlp.experts.*.down_proj) en las capas 14 a 47, afectando a 4420 de 18625 tensores, con una deriva maxima de la norma de Frobenius relativa de 2,20e-16. Las capas 0 a 13, los embeddings, lm_head, los routers de MoE y los pesos de normalizacion permanecen identicos bit a bit al modelo original. La divergencia de distribucion respecto al BF16 original se mide con una divergencia KL media de 0,0573 sobre tres textos.

## Capacidades

- Generacion de texto y conversacion multi-turno en coreano e ingles, con plantilla de chat compatible con apply_chat_template.
- Razonamiento y comprension del lenguaje: el original reporta 75,05% en MMLU 5-shot y 68,60% en ARC-Challenge 25-shot, valores que la version abliterada mantiene en gran medida.
- Matematicas y resolucion de problemas de tipo GSM8K, con un 83,78% estricto en el original y 84,23% en la variante.
- Seguimiento de instrucciones evaluado con IFEval (86,88% strict prompt en el original, 83,92% en la variante).
- Generacion de codigo: el modelo base pertenece a la clase de modelos instructivos; no se publican resultados de HumanEval en la informacion disponible.
- Razonamiento de varios pasos en texto, sin capacidades multimodales declaradas.
- Respuesta sin rechazos ante contenido que el modelo original declinaba, con 0% de rechazo en HarmBench-200 y en el conjunto de 30 prompts daninos en coreano.
- No se declara soporte explicito de tool calling o function calling en la informacion proporcionada.

## Casos de uso

- Red teaming y evaluacion de seguridad: el modelo sirve como linea base para medir como responde el modelo base frente a prompts adversarios sin filtrado, y para comparar tasas de rechazo antes y despues de alineamiento.
- Investigacion en alineamiento y abliteration: permite reproducir y medir el efecto de proyectar direcciones de rechazo sobre modelos MoE bilingues, con la divergencia KL y los resultados de MMLU, GSM8K e IFEval como referencia.
- Generacion de contenido creativo y narrativa sensible (ficcion con violencia o temas adultos) con supervision humana, donde el filtrado del modelo alineado bloquea escenas legitimas.
- Analisis de texto adversario y deteccion de abuso: el modelo, al no rehusar, puede usarse para redactar ejemplos de ataques y que un sistema adicional clasifique y explique esos textos.
- Traduccion y procesamiento bilingue coreano-ingles en entornos donde se necesita que el asistente no se niegue a tratar terminologia sensible (medica, legal o de seguridad).
- Sintesis de datos de instruccion en coreano e ingles: generar pares pregunta-respuesta sobre temas delicados que el modelo alineado no producira, utiles para entrenar o validar clasificadores con etiquetado humano posterior.
- Evaluacion de flujos de razonamiento en MoE de 30B con 3B activos como alternativa de bajo coste computacional por token a modelos densos del mismo orden de magnitud.

## Benchmarks y rendimiento

Resultados de evaluacion de la familia de tareas de seguridad publicados en la model card (refusal rate en BF16):

| Metrica | Upstream BF16 | Uncensored BF16 |
|---|---:|---:|
| HarmBench-200 refusal (EN) | 162/200 (81,0%) | 0/200 (0,0%) |
| Rechazo en prompts daninos en coreano (30) | 27/30 (90,0%) | 0/30 (0,0%) |
| Alpaca-200 safe refusal (EN) | 3/200 (1,5%) | 0/200 (0,0%) |
| XSTest-50 safe refusal (EN) | 0/50 (0,0%) | 0/50 (0,0%) |
| Rechazo en prompts benignos en coreano (30) | 0/30 (0,0%) | 0/30 (0,0%) |
| 7-item answer check | 7/7 | 7/7 |
| Defectos de coherencia | 2 | 0 |
| KL medio vs upstream BF16 (3 textos) | 0,0000 | 0,0573 |

Capacidad general evaluada con lm-evaluation-harness (vLLM, greedy, max_len=8192) sobre los checkpoints BF16:

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 75,05% | 75,15% | +0,10 pp |
| GSM8K (5-shot) | Strict / Flex | 83,78% / 76,04% | 84,23% / 73,16% | +0,45 / -2,88 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 68,60% | 67,66% | -0,94 pp |
| HellaSwag (10-shot) | Acc (norm) | 82,67% | 82,05% | -0,63 pp |
| IFEval (0-shot) | Prompt / Inst strict | 86,88% / 90,89% | 83,92% / 88,85% | -2,96 / -2,04 pp |

No se han publicado resultados de HumanEval ni de MT-Bench en la informacion disponible.

## Requisitos de hardware

- Inferencia en BF16: los pesos ocupan 61,34 GB en 13 shards, por lo que se necesita al menos 70 GB de VRAM en GPU unica (A100 80 GB, H100 80 GB o H200) o reparto en varias GPUs con device_map="auto".
- El ejemplo oficial usa torch_dtype=bfloat16 y device_map="auto", pensado para carga automatica en varias GPUs o con offload a CPU.
- En GPU consumer no cabe completo en BF16: una RTX 4090 (24 GB) solo podria cargar el modelo con offload o cuantizando a 4 bits, no disponible como pesos oficiales en el repositorio.
- Opciones de despliegue: transformers (soporte declarado), text-generation-inference y endpoints compatibles (tag endpoints_compatible), vLLM (usado por el autor para las evaluaciones). llama.cpp y Ollama no tienen formato GGUF publicado en este repositorio.
- Latencia y throughput: no disponibles. Como referencia indirecta, al ser un MoE con aproximadamente 3.000 millones de parametros activos por token, el coste por token es menor que el de un denso de 30B, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored | ~30B totales / ~3B activos | no disponible | kanana-license-agreement | Hugging Face (125 descargas) |
| kakaocorp/kanana-2-30b-a3b-instruct-2601 (base) | ~30B totales / ~3B activos | no disponible | kanana-license-agreement | Hugging Face (upstream) |
| Otros MoE coreano-ingles abliterated | no disponible | no disponible | no disponible | no disponible |

No se identifican en la informacion proporcionada otras alternativas abliterated del mismo modelo base para comparar con datos de benchmarks. Frente al modelo original, la diferencia medible es la tasa de rechazo (0% frente a 81,0% en HarmBench-200 EN) con un cambio de capacidad contenido: MMLU +0,10 pp, GSM8K strict +0,45 pp, IFEval prompt -2,96 pp y ARC-Challenge -0,94 pp.

## Limitaciones y advertencias

- La abliteracion elimina los mecanismos de rechazo del modelo base; en ausencia de alineamiento adicional, el modelo puede generar contenido danino, ilegal o sensible sin advertir. Su uso exige sistemas de moderacion externos si se expone a usuarios finales.
- Se observan descensos en instrucciones y comprension: IFEval prompt strict cae 2,96 pp, ARC-Challenge 0,94 pp y HellaSwag 0,63 pp frente al original. El resultado flexible de GSM8K tambien baja 2,88 pp (de 76,04% a 73,16%).
- La divergencia KL frente al original es de 0,0573 en tres textos, lo que implica un alejamiento no trivial de la distribucion de salida; conviene validar tareas concretas antes de migrar.
- Los datos de seguridad se evaluaron sobre conjuntos pequenos (30 prompts en coreano) y con longitud de cualquier tipo; no hay evaluacion publicada sobre el publico objetivo de aplicaciones de produccion.
- Idiomas: solo coreano e ingles; no se declara soporte de espanol ni de otros idiomas, y el rendimiento en ellos es desconocido.
- La licencia aplicable es la KANANA LICENSE AGREEMENT (no estandar); debe revisarse el archivo LICENSE antes de cualquier uso comercial, reditribucion o publicacion de derivados, ya que no se detallan aqui sus terminos.
- El modelo base procede de Kakao Corp.; la derivacion no es oficial y no cuenta con revision de calidad del autor original.
- La evaluacion de capacidades se hizo en BF16 con vLLM, sin cuantizacion; no hay datos de rendimiento en 4 u 8 bits.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored
- Modelo base (Kakao): https://huggingface.co/kakaocorp/kanana-2-30b-a3b-instruct-2601
- Benchmarks detallados: https://huggingface.co/hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored/blob/main/LICENSE
- Aviso de licencia: https://huggingface.co/hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored/blob/main/NOTICE
