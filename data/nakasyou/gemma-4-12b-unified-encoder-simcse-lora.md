# nakasyou/gemma-4-12b-unified-encoder-simcse-lora

## Resumen

Gemma 4 12B Unified Encoder SimCSE LoRA es un adaptador LoRA de tipo proof-of-concept desarrollado por el usuario nakasyou que adapta el modelo `google/gemma-4-12B-it` para generar embeddings de frases de estilo encoder. En lugar de entrenar un modelo encoder desde cero, el autor reutiliza el decoder de 12 000 millones de parametros de Gemma 4 con atencion bidireccional forzada y pooling medio sobre los estados ocultos, aplicando despues un adaptador QLoRA (rango 16, alpha 32) entrenado con MNTP y SimCSE no supervisado. El resultado es un modelo que produce representaciones vectoriales normalizadas de frases sin ser estrictamente encoder-only.

El interes del proyecto es metodologico: demuestra que un LLM decoder de gran tamano puede reconvertirse en un generador de embeddings de frases mediante atencion bidireccional y un adaptador ligero de 0,1 GB, entrenado en una unica RTX 4090. No obstante, los resultados de evaluacion son muy modestos: la correlacion de Spearman en STS-B es de 0,253 y en JSTS de 0,251, frente a 0,164 y 0,133 del modelo causal original. El propio autor advierte que no esta listo para produccion y que necesita lotes mayores y entrenamiento SimCSE mas prolongado.

Se trata, por tanto, de una pieza de investigacion reproducible y de bajo coste, no de una solucion desplegable. Su relevancia radica en explorar la reutilizacion de un LLM multimodal unificado como encoder de frases, un enfoque alternativo a los encoders dedicados tipo BERT o a los modelos de embeddings especializados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Gemma 4 Unified) con atencion bidireccional forzada y pooling medio; adaptador LoRA sobre el modelo base |
| Parametros totales | 12 000 millones (modelo base); adaptador LoRA de 0,1 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de uso trunca a 256 tokens) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 con doble cuantizacion en el ejemplo de uso; el adaptador en si es safetensors |
| Idiomas soportados | no disponible oficialmente; el entrenamiento uso Wiki40b en japones e ingles |
| Licencia | gemma (sujeta a la licencia del modelo base Gemma) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-12B-it`, un transformer decoder multimodal unificado de 12 000 millones de parametros. El adaptador no modifica la arquitectura del base, sino que activa atencion bidireccional en todas las capas (`use_bidirectional_attention = "all"`) y anade modulos LoRA de rango 16 con alpha 32. La representacion de frase se obtiene mediante pooling medio enmascarado sobre los estados ocultos de la ultima capa, seguido de normalizacion L2. El autor insiste en que no es un encoder estricto, sino un decoder bidireccional con pooling.

El entrenamiento se realizo en dos fases sobre Wiki40b en japones e ingles: 100 pasos de MNTP (Masked Next Token Prediction) y 100 pasos de SimCSE no supervisado. Todo el proceso cupo en una unica RTX 4090, lo que subraya el caracter ligero del experimento. No se menciona el numero total de tokens de entrenamiento ni el uso de RLHF o DPO; el adaptador se limita a la senal de SimCSE sobre pares aumentados.

## Capacidades

- Generacion de embeddings de frases normalizados mediante pooling medio y normalizacion L2.
- Atencion bidireccional configurable sobre el modelo base para tareas de representacion.
- Aprendizaje contrastivo no supervisado (SimCSE) sobre pares de frases.
- Soporte multilingue limitado al entrenamiento (japones e ingles en Wiki40b).
- Uso como modulo de extraccion de caracteristicas dentro de pipelines de `transformers` + `peft` + `bitsandbytes`.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento en la informacion disponible.

## Casos de uso

- Experimentacion academica en representaciones de frases: sirve para reproducir el pipeline MNTP + SimCSE sobre un LLM decoder de 12B y comparar con encoders dedicados en conjuntos como STS-B o JSTS.
- Busqueda semantica a pequena escala: el adaptador puede indexar un corpus reducido de documentos en japones o ingles y recuperar por similitud coseno, siempre que se acepte su baja correlacion (~0,25) y se valide con datos propios.
- Clustering de textos exploratorio: agrupar titulares o resenas en un prototipo interno para detectar temas, usando los embeddings normalizados como entrada a k-means.
- Deduplicacion de contenido: detectar pares de frases casi identicas en un corpus bilingue japones-ingles durante tareas de limpieza de datos.
- Base para fine-tuning posterior: el adaptador puede servir como punto de partida para un entrenamiento SimCSE con lotes mayores y mas pasos, aprovechando que solo ocupa 0,1 GB y se entrena en una RTX 4090.
- Evaluacion de modelos base como encoders: permite medir cuanto mejora un decoder de 12B al forzar atencion bidireccional y anadir LoRA, como linea base en estudios de representaciones.

## Benchmarks y rendimiento

Evaluacion del autor sobre 500 pares aleatorios de validacion, correlacion de Spearman:

| Variante | STS-B | JSTS |
|---|---:|---:|
| Causal original (Gemma 4 12B-it) | 0,164 | 0,133 |
| Bidireccional sin ajuste | 0,263 | 0,229 |
| Este adaptador | 0,253 | 0,251 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, MTEB) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el ejemplo oficial carga el base en 4-bit NF4 con doble cuantizacion y `device_map="auto"`, lo que reduce el peso a aproximadamente 6-8 GB; en bf16 completo el base de 12B requiere del orden de 24 GB.
- GPU recomendadas: RTX 4090 (24 GB) para el entrenamiento del adaptador segun el autor; A100 o H100 para inferencia en bf16 sin cuantizar.
- Cabe en GPU de consumo: si, con cuantizacion 4-bit en tarjetas de 8-12 GB; en bf16 requiere 24 GB o mas.
- Opciones de despliegue: `transformers` con `peft` y `bitsandbytes`; requiere una version reciente de `transformers` con soporte de Gemma 4 Unified. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 12B Unified Encoder SimCSE LoRA | 12B + LoRA 0,1 GB | no disponible | Decoder bidireccional + SimCSE | gemma | Hugging Face (0 descargas) |
| Gemma 4 12B-it (base) | 12B | no disponible | Decoder causal | gemma | Hugging Face |
| Encoders dedicados tipo BERT/E5 | 0,1-0,5B | 512 | Encoder + contraste | variable | Amplia |

No se dispone de datos de benchmarks comparativos con alternativas en la informacion proporcionada; la comparacion se limita a enfoque y tamano.

## Limitaciones y advertencias

- El propio autor declara que el adaptador no esta listo para produccion.
- Rendimiento bajo en similitud semantica: Spearman de 0,253 en STS-B y 0,251 en JSTS, muy por debajo de encoders dedicados.
- Entrenamiento muy corto: solo 100 pasos de MNTP y 100 de SimCSE, con lotes pequenos, lo que limita la calidad de los embeddings.
- No es un encoder estricto: es un decoder con atencion bidireccional y pooling medio, lo que puede sorprender en integraciones que esperen un encoder clasico.
- Idiomas: solo se entreno con Wiki40b en japones e ingles; el comportamiento en castellano no esta validado.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de la licencia del modelo base, que incluyen restricciones de uso aceptable.
- Riesgo de alucinacion y sesgos: heredados del modelo base Gemma 4 12B-it, no evaluados en este adaptador.
- Requiere una version reciente de `transformers` con soporte de Gemma 4 Unified, lo que puede complicar el despliegue en entornos con versiones fijas.
- Sin pipeline declarado ni descargas registradas, lo que indica falta de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nakasyou/gemma-4-12b-unified-encoder-simcse-lora
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
