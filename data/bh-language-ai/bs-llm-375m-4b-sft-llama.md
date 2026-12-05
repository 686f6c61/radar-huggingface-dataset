# BH-Language-AI/bs-llm-375m-4b-sft-llama

## Resumen

bs-llm-375m-4b-sft-llama es un modelo de lenguaje de 375,4 millones de parametros entrenado desde cero por BH-Language-AI, orientado principalmente al bosnio (bs) con soporte de ingles (en). Se distribuye en formato Llama estandar (`LlamaForCausalLM`), lo que permite cargarlo sin `trust_remote_code` y utilizarlo con herramientas convencionales como vLLM, TGI, lm-eval-harness o llama.cpp. La conversion desde el formato original del autor es bit-exact: la diferencia maxima de logits es 0,000000 y el argmax coincide en los mismos prompts.

La arquitectura es un transformer denso de 24 capas con dimension de modelo 1024, 16 cabezas de atencion y dimension de feed-forward 2816, con pesos en bf16 y un vocabulario BPE de 65.536 tokens compartido entre bosnio e ingles. La longitud de contexto es de solo 1024 tokens, una limitacion que condiciona su uso en produccion. El modelo fue entrenado con 4.000 millones de tokens (aproximadamente el 53 % de la cantidad recomendada por la ley de escalado de Chinchilla para su tamano) y posteriormente ajustado con SFT.

Su relevancia actual es acotada pero concreta: es uno de los pocos modelos de lenguaje entrenados desde cero para bosnio, un idioma con escasa representacion en los grandes modelos multilingues, y ademas incorpora capacidad de tool calling (100 % de acierto en 30 pruebas de llamada correcta). No es un modelo de chat: segun el autor, el formato conversacional funciona para tool-call pero no para dialogo, y la generacion aun no es fluida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (LlamaForCausalLM), 24 capas, d_model 1024, 16 cabezas, d_ff 2816 |
| Parametros totales | 375.440.384 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Bosnio (bs), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |
| Vocabulario | 65.536 tokens (BPE, bs+en) |
| Tamano del repositorio | 0,8 GB |

## Arquitectura y entrenamiento

El modelo es un transformer denso de tipo decoder-only con 24 bloques, atencion multi-cabeza de 16 cabezas, dimension de modelo 1024 y feed-forward de 2816. La cabeza de salida esta atada (tied) a la matriz de embeddings (`lm_head` no se escribe como peso separado; se comparte con `embed_tokens`). La conversion al formato Llama mapea las claves originales del autor (`blocks.N.attn.qkv`, `blocks.N.mlp.gate/up/down`, `norm1/norm2`, `norm_f`) a las claves estandar de Llama, incluyendo el troceado del tensor QKV fusionado en las proyecciones `q_proj`, `k_proj` y `v_proj`.

El entrenamiento se realizo desde cero con 4.000 millones de tokens, lo que representa aproximadamente el 53 % del volumen que la ley de escalado de Chinchilla sugiere (7.500 millones de tokens para un modelo de 375 M). Sobre la base se aplico un ajuste supervisado (SFT), que es el que da nombre al checkpoint. El autor reporta un `val_bpb` de 0,8955 en la base antes del SFT (seed 2027) y 0,90345 con seed 1337, con una variacion entre semillas del 0,9 %. No se documentan en la informacion disponible detalles sobre composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en bosnio e ingles, con fluidez limitada segun el propio autor.
- Tool calling / function calling: el autor reporta 30 de 30 llamadas correctas (100 %) en su conjunto de prueba.
- Clasificacion de texto: macro-F1 de 0,6615 en la evaluacion del autor.
- Manejo parcial de la variante ijekavica del bosnio: 66,7 % segun la metrica reportada.
- Razonamiento multi-paso y uso como agente: no documentado en la informacion disponible.
- Capacidades de vision o audio: no disponibles.
- Modo de razonamiento explicito (etiquetas think): no disponible.
- Multilingue: limitado a bosnio e ingles.
- No es un modelo de chat; el formato de dialogo no esta soportado de forma fiable.

## Casos de uso

- Extraccion de entidades y clasificacion de textos en bosnio: el modelo alcanza un macro-F1 de 0,6615 en clasificacion, suficiente para tareas de etiquetado simple en pipelines de procesamiento de documentos bosnios donde no hay alternativas especializadas.
- Tool calling en asistentes ligeros: con 100 % de acierto en las 30 pruebas del autor, puede integrarse como planificador de llamadas a funciones en un agente pequeno, siempre que las entradas quepan en 1024 tokens.
- Preprocesamiento y enriquecimiento de corpus bosnios: generacion de resumenes cortos, normalizacion o reformulacion de fragmentos de hasta 1024 tokens en proyectos de datos linguisticos.
- Prototipado e investigacion sobre modelos from-scratch para lenguas de bajos recursos: sirve como punto de partida reproducible para estudiar el efecto del volumen de entrenamiento (4B tokens frente a los 7,5B de Chinchilla) en un idioma con poca representacion.
- Despliegue en entornos con recursos muy limitados: con 375 M de parametros y 0,8 GB de pesos en bf16, cabe en CPU y en GPUs de gama baja, lo que permite servir clasificacion o tool calling en dispositivos edge.
- Evaluacion comparativa de tokenizadores BPE bilingues bs/en: el vocabulario de 65.536 tokens compartido permite medir eficiencia de tokenizacion en corpus mixtos bosnio-ingles.
- Generacion aumentada por recuperacion (RAG) de documentos cortos: util para responder preguntas sobre fragmentos que quepan en el contexto de 1024 tokens, con la salvedad de la fluidez limitada.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| val_bpb (base, seed 2027) | 0,8955 | Antes del SFT |
| val_bpb (base, seed 1337) | 0,90345 | Antes del SFT |
| Variacion entre semillas | 0,9 % | Consistencia del entrenamiento |
| Tool-call, llamada correcta | 30/30 (100 %) | Conjunto de prueba de 30 casos |
| Clasificacion (macro-F1) | 0,6615 | Conjunto de prueba de 50 casos |
| Ijekavica | 66,7 % | Conjunto de prueba de 30 casos |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor advierte que los conjuntos de prueba son pequenos (30, 50 y 30 ejemplos).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,75 GB en bf16 (375 M de parametros), alrededor de 0,4 GB en cuantizacion de 8 bits y 0,2 GB en 4 bits, sin contar el cache KV.
- Cache KV: con contexto de 1024 tokens, 24 capas y 16 cabezas de dimension 64, el cache es de pocos megabytes, por lo que no es un cuello de botella.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien funciona en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (`AutoModelForCausalLM`), vLLM (`vllm serve`), TGI, llama.cpp y lm-eval-harness, al estar en formato Llama estandar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| bs-llm-375m-4b-sft-llama | 375 M | 1024 | bs, en | Apache 2.0 | Entrenado desde cero para bosnio; tool calling |
| Qwen2.5-0.5B | 494 M | 32.768 | Multilingue (incluye lenguas eslavas del sur de forma parcial) | Apache 2.0 | Mayor contexto y fluidez, pero sin especializacion en bosnio |
| SmolLM2-360M | 362 M | 8192 | Principalmente ingles | Apache 2.0 | Tamano comparable, sin soporte especifico de bosnio |
| Gemma 2 2B | 2,6 B | 8192 | Multilingue | Gemma license | Mayor calidad general, pero mas pesado y con licencia no Apache |

La comparativa con Qwen2.5-0.5B y SmolLM2-360M es orientativa por tamano; no se dispone de resultados de benchmarks comparativos directos en la informacion proporcionada. La ventaja diferencial del modelo de BH-Language-AI es su especializacion en bosnio y su licencia Apache 2.0, no su rendimiento general.

## Limitaciones y advertencias

- Contexto de solo 1024 tokens: las evaluaciones de 5 ejemplos (5-shot) no caben; solo es viable la evaluacion 0-shot.
- Entrenamiento por debajo de Chinchilla: 4.000 millones de tokens equivalen al 53 % del volumen recomendado para 375 M de parametros.
- Fluidez limitada: el autor indica que la generacion aun no es fluida; la base tenia una perplexity de aproximadamente 22 con 2.000 millones de tokens.
- No es un modelo de chat: el formato de dialogo no funciona de forma fiable; solo el formato de tool-call esta validado.
- Conjuntos de evaluacion muy pequenos (30, 50 y 30 ejemplos), por lo que las metricas tienen alta incertidumbre estadistica.
- Cobertura parcial de la variante ijekavica (66,7 %), lo que puede afectar a textos bosnios en esa norma.
- Riesgo de alucinacion: no documentado de forma especifica, pero esperable en un modelo de este tamano y volumen de entrenamiento; no se recomienda su uso en tareas de alta precision sin verificacion.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre calidad o idoneidad para produccion.
- Idiomas limitados a bosnio e ingles; no se debe esperar transferencia a otras lenguas eslavas del sur.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bs-llm-375m-4b-sft-llama
- Modelo original (formato del autor, requiere `trust_remote_code`): https://huggingface.co/BH-Language-AI/bs-llm-375m-4b-sft
- Repositorio de transformers: https://github.com/huggingface/transformers
- vLLM: https://github.com/vllm-project/vllm
- TGI: https://github.com/huggingface/text-generation-inference
- llama.cpp: https://github.com/ggml-org/llama.cpp
- lm-eval-harness: https://github.com/EleutherAI/lm-evaluation-harness
