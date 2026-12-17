# jekunz/translationese-gf-source-ukr-target-eng-10mb

## Resumen

`translationese-gf-source-ukr-target-eng-10mb` es un modelo de lenguaje de tipo GPT-2 desarrollado por Jenny Kunz (usuario `jekunz`) como parte del estudio "Dialects of Translationese Shape Language Model Learning". Se trata de un modelo de investigacion de aproximadamente 125 millones de parametros (38,5 millones de pesos completos segun los metadatos del Hub, aunque la model card declara 125M) con una ventana de contexto de 512 tokens, entrenado con 10 MB de texto en ingles que fue traducido automaticamente del ucraniano mediante Gemma-3-27B, a partir del corpus FineTranslations.

El modelo pertenece a una coleccion que compara modelos pequenos de ingles entrenados sobre traducciones procedentes de 24 lenguas origen y en cuatro volumenes de datos (5 MB, 10 MB, 100 MB y 1 GB). Su proposito es estudiar como las caracteristicas del "translationese" (los patrones linguisticos que emergen en texto traducido) influyen en el aprendizaje de un modelo de lenguaje. Es explicitamente un modelo de investigacion, no destinado a aplicaciones en produccion.

La relevancia actual es metodologica: permite analizar de forma controlada el efecto de la lengua origen en el entrenamiento de modelos, con un setup reproducible ("Goldfish") y un tokenizador especifico de ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT-2 (decoder-only) |
| Parametros totales | 125M segun la model card (38.472.704 pesos completos en metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-2, un transformer decoder-only con atencion causal. La model card indica que usa el "Goldfish setup" y el tokenizador Goldfish de ingles, que es un modelo SentencePiece (`tokenizer.model`) que debe cargarse con la libreria `sentencepiece`. La ventana de contexto es de 512 tokens, coherente con los modelos GPT-2 pequenos.

El entrenamiento se realizo sobre 10 MB de texto en ingles traducido automaticamente del ucraniano, extraido de FineTranslations (FineWeb-2 traducido al ingles con Gemma-3-27B). Forma parte de un estudio que entrena modelos equivalentes sobre traducciones de 24 lenguas origen y distintos volumenes de datos (5 MB, 10 MB, 100 MB y 1 GB); el articulo utiliza los modelos de 100 MB y 1 GB. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Modelado de lenguaje y continuacion de texto con contexto de hasta 512 tokens.
- Capacidad de investigacion sobre efectos del translationese en el aprendizaje.
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: solo ingles (el texto de entrenamiento es traduccion al ingles).
- No se ha documentado ningun modo especial (thinking, vision, audio).

## Casos de uso

- Investigacion sobre translationese: el modelo permite estudiar como los patrones de texto traducido del ucraniano al ingles afectan al aprendizaje de un LM, comparandolo con los modelos de la misma coleccion entrenados con otras lenguas origen.
- Experimentos de scaling de datos: al existir variantes de 5 MB, 10 MB, 100 MB y 1 GB, sirve para analizar la curva de aprendizaje en funcion del volumen de datos.
- Analisis linguistico controlado: con un tokenizador y setup fijos ("Goldfish"), permite aislar el efecto de la lengua origen en la calidad del modelo.
- Reproducibilidad de resultados: el codigo y la coleccion asociados permiten reproducir los experimentos del articulo en entornos de investigacion.
- Evaluacion de tokenizadores: al usar un tokenizador SentencePiece especifico de ingles, puede emplearse para comparar el comportamiento de tokenizacion frente a otros modelos GPT-2.
- Docencia y formacion: como ejemplo de modelo pequeno entrenado sobre un corpus especifico y reproducible para ensenar conceptos de modelado de lenguaje.
- No se recomienda su uso en aplicaciones de produccion, tal como advierte la propia model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~125M de parametros, la inferencia en fp32 ocupa aproximadamente 0,5 GB de memoria; en fp16/bf16 alrededor de 0,25 GB (estimacion a partir del tamano, no confirmada en la informacion).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es suficiente; tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, con amplio margen.
- Opciones de despliegue: transformers (libreria indicada), text-generation-inference (etiqueta `text-generation-inference` en el Hub) y endpoints compatibles (etiqueta `endpoints_compatible`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| translationese-gf-source-ukr-target-eng-10mb | 125M (model card) | 512 tokens | no disponible | Hugging Face (jekunz) |
| GPT-2 small (referencia) | 124M | 1024 tokens | MIT (segun OpenAI) | Ampliamente disponible |
| Otros modelos de la coleccion translationese (5 MB, 100 MB, 1 GB) | ~125M | 512 tokens | no disponible | Coleccion en Hugging Face |

La comparativa con GPT-2 small se basa en datos generales conocidos; no se dispone de resultados de benchmarks del modelo evaluado que permitan comparar rendimiento numerico.

## Limitaciones y advertencias

- Es un modelo de investigacion; la model card advierte explicitamente que no esta destinado a aplicaciones.
- Entrenado con solo 10 MB de texto, lo que implica una capacidad muy limitada y alta probabilidad de generar texto incoherente o repetitivo.
- El texto de entrenamiento es traduccion automatica del ucraniano, por lo que hereda los sesgos y artefactos del translationese y del modelo traductor (Gemma-3-27B).
- Ventana de contexto muy corta (512 tokens), insuficiente para tareas que requieran contexto largo.
- Solo soporta ingles.
- Licencia no disponible: no se puede confirmar si permite uso comercial.
- Riesgo de alucinacion elevado por el reducido volumen de datos y el tamano del modelo.
- No se han publicado benchmarks que permitan evaluar su calidad de forma objetiva.

## Enlaces

- Hugging Face: https://huggingface.co/jekunz/translationese-gf-source-ukr-target-eng-10mb
- Coleccion de modelos translationese: https://huggingface.co/collections/jekunz/translationese-english-models-6995af70f5e518cbb7ae25e0
- Codigo: https://github.com/jekunz/dialects-translationese
- Articulo (ACL Anthology): https://aclanthology.org/2026.findings-emnlp.2272/
- Preprint (arXiv): https://arxiv.org/abs/2602.16469
- Dataset: https://huggingface.co/datasets/HuggingFaceFW/finetranslations
