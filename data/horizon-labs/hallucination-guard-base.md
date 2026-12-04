# Horizon-Labs/hallucination-guard-base

## Resumen

Hallucination Guard (base) es un clasificador de textual entailment multilingüe especializado en detectar alucinaciones en respuestas generadas por modelos de lenguaje. Lo desarrolla Horizon-Labs y se apoya en el encoder jhu-clsp/mmBERT-base, un transformer de tipo ModernBERT con 307,5 millones de parámetros. Dado un texto fuente (documentos recuperados, una transcripción, el resultado de una herramienta) y una respuesta o afirmación, el modelo predice si esa afirmación está respaldada por la fuente, con dos etiquetas: `UNSUPPORTED` (0) y `SUPPORTED` (1).

Su relevancia práctica está en el ecosistema RAG y en los pipelines de agentes: permite marcar respuestas que añaden, cambian o contradicen hechos presentes en el contexto recuperado. Frente a los verificadores centrados solo en inglés, el modelo se entrenó con datos en 30 idiomas y mantiene su rendimiento en pruebas traducidas a seis idiomas, donde alternativas como MiniCheck o HHEM caen de forma notable.

El modelo es pequeño (308M), se distribuye con licencia Apache-2.0 sin restricciones de acceso, incluye pesos en safetensors y ONNX, y está pensado para ejecutarse como guardrail barato en producción. La ventana de contexto es de 8k tokens (entrenado a 2k), y la propia model card reconoce que en verificación de afirmaciones en inglés (LLM-AggreFact) MiniCheck y HHEM obtienen mejores medias, por lo que su ventaja está en el multilingüismo y en el coste de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / mmBERT), clasificación de secuencias |
| Parametros totales | 307.531.778 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8k tokens (entrenado a 2k) |
| Tipos de cuantizacion | No disponible (se incluyen pesos ONNX; cuantizaciones GGUF no documentadas) |
| Idiomas soportados | 30 idiomas, entre ellos en, de, fr, es, pt, it, nl, pl, ru, uk, tr, ar, hi, zh, ja, ko, vi, id, th |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-base, un encoder de la familia ModernBERT adaptado a multilingüismo. Sobre esa base se añade una cabeza de clasificación binaria para la tarea de entailment/groundedness: la fuente se pasa como primer segmento y la respuesta o afirmación como segundo, y la salida es la probabilidad de que la afirmación esté soportada. La ventana nativa es de 8k tokens, aunque el entrenamiento se hizo a 2k; para fuentes largas la model card recomienda trocear el contexto o dividir la respuesta en frases y puntuar cada una.

El entrenamiento combina datos con licencia permisiva (RAGTruth-processed y WANLI) con datos sintéticos generados por Qwen. La versión v1.1 añade unos 147.000 pares de afirmaciones multi-frase (hechos repartidos en varias frases de la fuente, y los mismos pares con una frase necesaria eliminada), lo que mejora la verificación de afirmaciones en inglés. La model card advierte que parte de la variación entre versiones es ruido de entrenamiento: reentrenar la receta de v1.0 con otra semilla cambia bastante las cifras de HaluEval. No se documentan fases de RLHF ni DPO, al tratarse de un clasificador supervisado.

## Capacidades

- Clasificación binaria de groundedness: decide si una respuesta o afirmación está soportada por una fuente dada.
- Detección de alucinaciones en respuestas RAG, resúmenes y salidas de agentes que añaden, alteran o contradicen hechos.
- Verificación a nivel de afirmación: dividiendo la respuesta en frases se identifica qué frase concreta no está soportada.
- Puntuación agregada a nivel de respuesta mediante el mínimo de las puntuaciones por frase.
- Multilingüismo real: entrenado en 30 idiomas y evaluado en seis no ingleses (alemán, español, chino, japonés, árabe, hindi) con rendimiento estable.
- Manejo de fuentes largas mediante troceado de contexto.
- Integración como guardrail en pipelines: etiquetas claras (`SUPPORTED`/`UNSUPPORTED`) y probabilidad de soporte.
- Exportación a ONNX y uso en navegador con transformers.js.
- No es un modelo generativo: no produce texto, solo clasifica pares fuente-respuesta.

## Casos de uso

- Verificación de respuestas RAG: antes de devolver una respuesta al usuario, se pasa el contexto recuperado como fuente y la respuesta generada como afirmación; si alguna frase sale `UNSUPPORTED`, se descarta, se regenera o se marca con aviso. Adecuado por su bajo coste y su ventana de 8k tokens.
- Guardrail en agentes multi-paso: cada salida de herramienta o resumen intermedio se contrasta con la fuente original para evitar que el agente propague hechos inventados en pasos posteriores.
- Evaluación automática de LLM: se usa como juez de fidelidad en conjuntos de prueba, puntuando por frase y agregando con el mínimo para obtener una métrica de faithfulness reproducible.
- Moderación de resúmenes de documentos: en resúmenes de actas, informes o transcripciones, se comprueba que cada afirmación del resumen aparece en el texto original, detectando cifras o nombres alterados.
- Atención al cliente multilingüe: en bases de conocimiento en varios idiomas, se valida que la respuesta del bot esté respaldada por el artículo recuperado antes de enviarla, con cobertura en español, alemán, francés, árabe, chino, etc.
- Verificación de noticias y fact-checking: dado un artículo fuente y una afirmación, se comprueba su respaldo; útil en herramientas editoriales de revisión.
- Despliegue en el navegador o en el edge: gracias a los pesos ONNX y transformers.js, se puede ejecutar la comprobación en cliente sin enviar datos a un servidor.

## Benchmarks y rendimiento

Precisión balanceada con umbral 0,5, ejecutada por el autor con el mismo script para todos los modelos. La marca † indica conjuntos dentro de la distribución de entrenamiento.

LLM-AggreFact (verificación de afirmaciones en inglés, 11 conjuntos, hasta 1.000 ejemplos cada uno):

| Conjunto | Este modelo | small (141M) | MiniCheck-RoBERTa-L | MiniCheck-DeBERTa-L | HHEM-2.1-open |
|---|---|---|---|---|---|
| AggreFact-CNN | 0.618 | 0.607 | 0.664 | 0.622 | 0.629 |
| AggreFact-XSum | 0.622 | 0.644 | 0.709 | 0.688 | 0.706 |
| ClaimVerify | 0.737 | 0.682 | 0.783 | 0.744 | 0.753 |
| ExpertQA | 0.593 | 0.553 | 0.606 | 0.597 | 0.568 |
| FactCheck-GPT | 0.674 | 0.657 | 0.754 | 0.728 | 0.729 |
| LFQA | 0.813 | 0.726 | 0.863 | 0.838 | 0.839 |
| RAGTruth † | 0.815 | 0.796 | 0.788 | 0.773 | 0.734 |
| Reveal | 0.834 | 0.798 | 0.896 | 0.871 | 0.865 |
| TofuEval-MediaS | 0.707 | 0.654 | 0.696 | 0.676 | 0.679 |
| TofuEval-MeetB | 0.736 | 0.677 | 0.765 | 0.724 | 0.721 |
| Wice | 0.732 | 0.719 | 0.717 | 0.664 | 0.751 |
| Media | 0.716 | 0.683 | 0.749 | 0.721 | 0.725 |

HaluEval QA y diálogo traducidos (400 elementos por idioma):

| Idioma | Este modelo | small (141M) | MiniCheck-RoBERTa-L | MiniCheck-DeBERTa-L | HHEM-2.1-open |
|---|---|---|---|---|---|
| Inglés | 0.720 | 0.657 | 0.589 | 0.670 | 0.701 |
| Alemán | 0.724 | 0.719 | 0.691 | 0.672 | 0.670 |
| Español | 0.714 | 0.691 | 0.650 | 0.675 | 0.675 |
| Chino | 0.738 | 0.713 | 0.627 | 0.621 | 0.546 |
| Japonés | 0.751 | 0.729 | 0.626 | 0.669 | 0.546 |
| Árabe | 0.710 | 0.700 | 0.616 | 0.691 | 0.544 |
| Hindi | 0.740 | 0.730 | 0.595 | 0.670 | 0.564 |
| Media de los 6 no ingleses | 0.729 | 0.714 | 0.634 | 0.666 | 0.591 |

La model card reconoce que, en inglés a nivel de afirmación, MiniCheck y HHEM superan a este modelo (media 0,716 frente a 0,749 y 0,725). Su ventaja se concentra en multilingüismo y en RAGTruth y TofuEval-MediaS.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, unos 1,3 GB de pesos; en fp16, unos 0,6 GB; en int8, unos 0,3 GB. El consumo real añade memoria para activaciones y el par de secuencias de entrada.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; una RTX 4090, A100 o H100 permiten lotes grandes y alto throughput.
- Cabe en GPU de consumo: sí, en tarjetas modestas (GTX 1650, RTX 3060, etc.) e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: transformers (pipeline de text-classification), ONNX Runtime, transformers.js en navegador, y servicios de inferencia compatibles con endpoints y text-embeddings-inference.
- Latencia y throughput: no se publican cifras concretas; por el tamaño (308M) y el tipo de encoder, se espera una latencia de milisegundos por par en GPU, y el troceado por frases multiplica el número de inferencias.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | AggreFact (media) | Multilingüe (media 6 idiomas) | Licencia |
|---|---|---|---|---|---|
| Hallucination Guard base | 308M | 8k | 0.716 | 0.729 | Apache-2.0 |
| Hallucination Guard small | 141M | No disponible | 0.683 | 0.714 | No disponible |
| MiniCheck-RoBERTa-L | No disponible | No disponible | 0.749 | 0.634 | No disponible |
| MiniCheck-DeBERTa-L | No disponible | No disponible | 0.721 | 0.666 | No disponible |
| HHEM-2.1-open | No disponible | No disponible | 0.725 | 0.591 | No disponible |

## Limitaciones y advertencias

- En verificación de afirmaciones en inglés, MiniCheck y HHEM superan a este modelo; si solo se opera en inglés conviene compararlos sobre datos propios.
- La versión v1.1 mejora en LLM-AggreFact pero baja en HaluEval traducido; parte de la diferencia es ruido de entrenamiento. Se puede fijar v1.0 con `revision="v1.0"`.
- Las evaluaciones multilingües usan traducciones automáticas generadas por Qwen, la misma familia usada para datos sintéticos de entrenamiento, lo que puede favorecer al modelo.
- Las pruebas multilingües cubren seis idiomas no ingleses; el rendimiento en el resto de los 30 idiomas declarados no está documentado.
- La ventana de entrenamiento es de 2k tokens aunque el modelo soporte 8k; fuentes largas requieren troceado, con el coste de más inferencias y posible pérdida de contexto entre trozos.
- Riesgo de falsos positivos y negativos: al ser un clasificador binario con umbral 0,5, la decisión depende de la calibración; conviene ajustar el umbral sobre datos propios.
- Es un clasificador, no un generador: no explica ni corrige la alucinación, solo la señala.
- La licencia Apache-2.0 permite uso comercial sin restricciones conocidas, pero conviene revisar la licencia del modelo base mmBERT.
- No se documentan sesgos específicos por idioma, dominio ni demografía; la evaluación se limita a los conjuntos citados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Horizon-Labs/hallucination-guard-base
- Demo en el navegador: https://huggingface.co/spaces/Horizon-Labs/hallucination-guard
- Colección Agent I/O Guards: https://huggingface.co/collections/Horizon-Labs/agent-i-o-guards-6ab403c49494bc2b71ca7669
- Código fuente: https://github.com/horizon-ai-labs/agent-io-guards
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset RAGTruth-processed: https://huggingface.co/datasets/wandb/RAGTruth-processed
- Dataset WANLI: https://huggingface.co/datasets/alisawuffles/WANLI
