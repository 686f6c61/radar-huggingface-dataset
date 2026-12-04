# Horizon-Labs/hallucination-guard-small

## Resumen

Hallucination Guard (small, 141M) es un clasificador de texto multilingue disenado para detectar alucinaciones en respuestas generadas por modelos de lenguaje. Desarrollado por Horizon-Labs, recibe un par formado por una fuente (documentos recuperados, transcripciones, resultados de herramientas) y una respuesta o afirmacion, y predice si esa respuesta esta respaldada por la fuente. Devuelve dos etiquetas: `SUPPORTED` (1) y `UNSUPPORTED` (0), donde la puntuacion asociada a `SUPPORTED` actua como probabilidad de respaldo.

El modelo se construye sobre `jhu-clsp/mmBERT-small`, un encoder ModernBERT multilingue con 140.642.306 parametros totales. Su ventana de contexto es de 8.000 tokens (entrenado a 2.000), lo que permite evaluar pasajes largos sin trocear en exceso. Esta publicado bajo licencia Apache-2.0 sin gating, incluye pesos en safetensors y ONNX, y forma parte de la coleccion Agent I/O Guards junto a comprobadores de inyeccion de prompts y PII.

Su relevancia actual radica en que cubre un hueco practico: la verificacion de groundedness en pipelines RAG y en salidas de agentes, con soporte real para 30 idiomas y un coste computacional muy bajo (141M de parametros). El autor es explicito sobre sus limites: en fact-checking a nivel de afirmacion en ingles, MiniCheck y HHEM superan a este modelo, y el propio modelo base de 308M obtiene mejores medias en varios conjuntos. La propuesta de valor es el equilibrio entre multilingue, contexto largo, tamano reducido y licencia permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / mmBERT-small) para clasificacion de pares de secuencias |
| Parametros totales | 140.642.306 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.000 tokens (entrenado a 2.000) |
| Tipos de cuantizacion | No disponible de forma explicita; el repo incluye ONNX y safetensors, lo que permite cuantizacion posterior con herramientas estandar |
| Idiomas soportados | 30 idiomas, entre ellos en, de, fr, es, pt, it, nl, pl, ru, uk, tr, ar, hi, zh, ja, ko, vi, id, th |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |
| Modelo base | jhu-clsp/mmBERT-small |
| Pipeline | text-classification |
| Etiquetas de salida | UNSUPPORTED (0), SUPPORTED (1) |
| Tamano del repo | 1,4 GB |
| Descargas | 573 |
| Fecha de creacion | 2026-09-24 |
| Ultima actualizacion | 2026-11-29 |

## Arquitectura y entrenamiento

El modelo es un encoder bidireccional de la familia ModernBERT, en su variante multilingue mmBERT-small, adaptado a una tarea de inferencia de lenguaje natural (NLI) binaria: dado un par (fuente, afirmacion), clasificar si la afirmacion se sigue de la fuente. La entrada se construye con la fuente en primer lugar y la respuesta o afirmacion en segundo, y la cabeza de clasificacion produce dos logits. No se trata de un modelo generativo: no emite texto, solo una probabilidad de respaldo, lo que lo hace adecuado como guardrail de bajo coste en produccion.

El entrenamiento combina datos con licencia permisiva y datos sinteticos generados con modelos Qwen. Las fuentes de datos declaradas son `wandb/RAGTruth-processed` y `alisawuffles/WANLI`. La model card menciona entrenamiento en 30 idiomas y el uso de la particion de entrenamiento de RAGTruth, evaluando sobre su particion de test. El autor publico en noviembre de 2026 una auditoria de solapamiento entre entrenamiento y evaluacion basada en busqueda por embeddings y similitud Jaccard de 5-gramas de caracteres sobre texto normalizado, con umbral de solapamiento en Jaccard >= 0,5 y near-verbatim en >= 0,8. No se detalla en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO (no aplicables de forma habitual a un encoder de clasificacion).

## Capacidades

- Clasificacion binaria de groundedness: determina si una respuesta o afirmacion esta respaldada por una fuente dada.
- Deteccion de alucinaciones en respuestas RAG: identifica contenido anadido, modificado o contradicho respecto al contexto recuperado.
- Verificacion a nivel de frase: al dividir la respuesta en oraciones y puntuar cada una contra la fuente, permite localizar que frase concreta no esta respaldada.
- Puntuacion a nivel de respuesta: agregacion mediante el minimo sobre las puntuaciones de frase.
- Multilingue: entrenado en 30 idiomas, con evaluacion especifica en aleman, espanol, chino, japones, arabe e hindi ademas del ingles.
- Contexto largo: ventana de 8.000 tokens, con posibilidad de trocear fuentes mas largas.
- Uso como guardrail en pipelines de agentes: forma parte de la coleccion Agent I/O Guards.
- Compatibilidad con Transformers, Transformers.js, ONNX y text-embeddings-inference; endpoints compatibles.
- No soporta tool calling ni function calling: es un clasificador, no un modelo generativo ni un agente.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Verificacion de respuestas RAG en produccion: antes de devolver una respuesta al usuario, se pasa el contexto recuperado como fuente y la respuesta generada como afirmacion; si la puntuacion de `SUPPORTED` cae por debajo de un umbral, se bloquea o se marca la respuesta para revision. El contexto de 8.000 tokens cubre la mayoria de recuperaciones multi-documento sin trocear.
- Guardrail en agentes con uso de herramientas: los resultados de una llamada a API o a una base de datos se pasan como fuente y la salida del agente como afirmacion, detectando cuando el agente inventa campos, cifras o estados que la herramienta no devolvio.
- Evaluacion automatizada de sistemas LLM: integrado en un arnes de evaluacion, permite calcular tasas de fidelidad sobre conjuntos de prueba propios sin depender de un juez LLM, con coste muy inferior y resultados reproducibles.
- Verificacion de resumenes y transcripciones: en resumenes de reuniones o documentos, se compara cada frase del resumen contra la transcripcion o el documento original para detectar datos alterados (fechas, cifras, nombres).
- Moderacion de contenido factual en plataformas multilingues: con soporte para 30 idiomas, se puede desplegar un unico modelo para verificar afirmaciones en espanol, aleman, arabe o japones, en lugar de mantener un comprobador por idioma.
- Filtrado previo en pipelines de anotacion humana: se puntuan las respuestas generadas y solo se envian a revision humana las que caen en una banda de incertidumbre, reduciendo el volumen de revision manual.
- Despliegue en el navegador o en el borde: gracias a los pesos ONNX y a Transformers.js, se puede ejecutar la verificacion en cliente para aplicaciones de chat sin enviar el contexto a un servidor adicional.

## Benchmarks y rendimiento

Los resultados se expresan como balanced accuracy con umbral 0,5, ejecutados por el autor con el mismo script. La marca † indica conjuntos en distribucion para los modelos del autor (entrenados con la particion de train de RAGTruth y evaluados sobre su test).

LLM-AggreFact (verificacion de afirmaciones en ingles, 11 conjuntos, hasta 1.000 ejemplos cada uno):

| Conjunto | Este modelo | Base (308M) | MiniCheck-RoBERTa-L | MiniCheck-DeBERTa-L | HHEM-2.1-open |
|---|---|---|---|---|---|
| AggreFact-CNN | 0,607 | 0,618 | **0,664** | 0,622 | 0,629 |
| AggreFact-XSum | 0,644 | 0,622 | **0,709** | 0,688 | 0,706 |
| ClaimVerify | 0,682 | 0,737 | **0,783** | 0,744 | 0,753 |
| ExpertQA | 0,553 | 0,593 | **0,606** | 0,597 | 0,568 |
| FactCheck-GPT | 0,657 | 0,674 | **0,754** | 0,728 | 0,729 |
| LFQA | 0,726 | 0,813 | **0,863** | 0,838 | 0,839 |
| RAGTruth † | 0,796 | **0,815** | 0,788 | 0,773 | 0,734 |
| Reveal | 0,798 | 0,834 | **0,896** | 0,871 | 0,865 |
| TofuEval-MediaS | 0,654 | **0,707** | 0,696 | 0,676 | 0,679 |
| TofuEval-MeetB | 0,677 | 0,736 | **0,765** | 0,724 | 0,721 |
| Wice | 0,719 | 0,732 | 0,717 | 0,664 | **0,751** |
| **Media** | 0,683 | 0,716 | **0,749** | 0,721 | 0,725 |

HaluEval QA y dialogo traducidos (400 elementos por idioma, traduccion automatica con Qwen3.8-27B, disjuntos de los elementos en ingles):

| Idioma | Este modelo | Base (308M) | MiniCheck-RoBERTa-L | MiniCheck-DeBERTa-L | HHEM-2.1-open |
|---|---|---|---|---|---|
| Ingles | 0,657 | **0,720** | 0,589 | 0,670 | 0,701 |
| Aleman | 0,719 | **0,724** | 0,691 | 0,672 | 0,670 |
| Espanol | 0,691 | **0,714** | 0,650 | 0,675 | 0,675 |
| Chino | 0,713 | **0,738** | 0,627 | 0,621 | 0,546 |
| Japones | 0,729 | **0,751** | 0,626 | 0,669 | 0,546 |
| Arabe | 0,700 | **0,710** | 0,616 | 0,691 | 0,544 |
| Hindi | 0,730 | **0,740** | 0,595 | 0,670 | 0,564 |
| **Media de los 6 idiomas no ingleses** | 0,714 | **0,729** | 0,634 | 0,666 | 0,591 |

Otros benchmarks:

| Conjunto | Este modelo | Base (308M) | MiniCheck-RoBERTa-L | MiniCheck-DeBERTa-L | HHEM-2.1-open |
|---|---|---|---|---|---|
| HaluEval QA | 0,691 | **0,782** | 0,635 | 0,768 | 0,762 |
| HaluEval dialogo | **0,643** | 0,635 | 0,522 | 0,524 | 0,625 |
| HaluEval resumen | 0,548 | 0,559 | **0,648** | 0,623 | 0,526 |
| RAGTruth test, nivel de respuesta † | 0,798 | **0,829** | 0,604 | 0,626 | 0,750 |

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 0,56 GB de pesos (141M parametros x 4 bytes); en fp16, unos 0,28 GB; en int8, unos 0,14 GB. Con activaciones y overhead de runtime, el consumo real se situa en torno a 1-2 GB en fp32 para lotes pequenos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de memoria libre es suficiente. Se puede ejecutar en A100, H100, L4, T4, RTX 4090, RTX 3090 y GPUs de gama media.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna (RTX 3060 en adelante) e incluso en iGPU con suficiente memoria compartida.
- Despliegue: transformers con pipeline de text-classification, ONNX Runtime, Transformers.js para navegador, text-embeddings-inference y endpoints compatibles. Tambien es viable en CPU para cargas moderadas.
- Latencia y throughput: no se publican cifras concretas en la informacion disponible. Por el tamano del modelo (141M de parametros, encoder), se espera un coste por par muy inferior al de un juez LLM, con capacidad de procesar lotes grandes en GPU.
- Recomendacion practica: fijar `max_length=2048` con truncacion para fuentes largas, tal como hace el ejemplo de la model card, y dividir la respuesta en frases para obtener trazabilidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media LLM-AggreFact | Media 6 idiomas no ingleses | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Hallucination Guard small (este modelo) | 141M | 8k (entrenado a 2k) | 0,683 | 0,714 | Apache-2.0 | Hugging Face, sin gating, ONNX |
| Base mmBERT-small (308M) | 308M | No disponible en la informacion | 0,716 | 0,729 | Segun modelo base | Hugging Face |
| MiniCheck-RoBERTa-L | No disponible en la informacion | No disponible en la informacion | **0,749** | 0,634 | No disponible en la informacion | Hugging Face |
| MiniCheck-DeBERTa-L | No disponible en la informacion | No disponible en la informacion | 0,721 | 0,666 | No disponible en la informacion | Hugging Face |
| HHEM-2.1-open | No disponible en la informacion | Contextos limitados a 12.000 caracteres en la evaluacion del autor | 0,725 | 0,591 | No disponible en la informacion | Hugging Face |

Lectura de la comparativa: MiniCheck-RoBERTa-L lidera en ingles a nivel de afirmacion; el modelo base de 308M supera a este modelo en la mayoria de conjuntos; la ventaja de este modelo se concentra en el rendimiento multilingue relativo (0,714 frente a 0,634 de MiniCheck-RoBERTa-L y 0,591 de HHEM en la media de seis idiomas no ingleses), el tamano reducido, el contexto de 8k y la licencia Apache-2.0 sin gating.

## Limitaciones y advertencias

- En fact-checking a nivel de afirmacion en ingles, MiniCheck y HHEM obtienen mejores resultados; el autor lo reconoce explicitamente. Si el caso de uso es solo en ingles, conviene comparar ambos sobre datos propios.
- El modelo base de 308M supera a esta variante small en la media de LLM-AggreFact (0,716 frente a 0,683) y en varios conjuntos individuales; la version small prioriza coste y latencia, no maxima precision.
- El rendimiento en resumen es debil: 0,548 en HaluEval summarization, por debajo de MiniCheck-RoBERTa-L (0,648) y de HHEM (0,526 en este caso, ligeramente inferior). No es el mejor escenario para este modelo.
- Las evaluaciones multilingues usan traduccion automatica con Qwen3.8-27B, de la misma familia empleada para generar datos sinteticos de entrenamiento; el propio autor advierte que esto puede favorecer a su modelo. Los resultados en idiomas distintos del ingles deben tomarse con cautela.
- Riesgo de falsos negativos y falsos positivos: un umbral de 0,5 puede no ser adecuado para todos los dominios; se recomienda calibrar sobre datos propios.
- Limitacion de contexto: aunque la ventana es de 8.000 tokens, el entrenamiento se realizo a 2.000; fuentes mas largas requieren troceado y agregacion (por ejemplo, maximo o minimo sobre fragmentos), lo que introduce decisiones de diseno que afectan al resultado.
- El modelo evalua respaldo respecto a la fuente proporcionada, no veracidad absoluta: si la fuente contiene un error, el modelo puede marcar como `SUPPORTED` una afirmacion falsa pero fiel a la fuente.
- Sesgos: no se documentan analisis de sesgo en la informacion disponible; al entrenar con datos sinteticos generados por Qwen y con RAGTruth y WANLI, hereda los sesgos de esas fuentes.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion; conviene revisar las licencias de los datasets de entrenamiento si se redistribuyen derivados.
- Auditoria de solapamiento: el autor publico una revision en noviembre de 2026; la informacion disponible se interrumpe antes de detallar los resultados completos, por lo que no se puede confirmar el nivel exacto de contaminacion entre train y test.
- No es un modelo generativo: no corrige la respuesta ni genera una version corregida; solo clasifica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Horizon-Labs/hallucination-guard-small
- Demo en Spaces: https://huggingface.co/spaces/Horizon-Labs/hallucination-guard
- Coleccion Agent I/O Guards: https://huggingface.co/collections/Horizon-Labs/agent-i-o-guards-6ab403c49494bc2b71ca7669
- Codigo fuente: https://github.com/horizon-ai-labs/agent-io-guards
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset RAGTruth procesado: https://huggingface.co/datasets/wandb/RAGTruth-processed
- Dataset WANLI: https://huggingface.co/datasets/alisawuffles/WANLI
