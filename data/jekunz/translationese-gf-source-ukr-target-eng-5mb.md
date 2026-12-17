# jekunz/translationese-gf-source-ukr-target-eng-5mb

## Resumen

`translationese-gf-source-ukr-target-eng-5mb` es un modelo de lenguaje de estilo GPT-2 con 125 millones de parametros y una longitud de contexto de 512 tokens, desarrollado por Jenny Kunz (usuario `jekunz`) como parte del estudio "Dialects of Translationese Shape Language Model Learning". El modelo se entrena con 5 MB de texto en ingles traducido automaticamente desde ucraniano, extraido de FineTranslations (FineWeb-2 traducido al ingles con Gemma-3-27B).

Su proposito no es la produccion, sino la investigacion: forma parte de un conjunto de modelos que comparan como la "traduccionese" (las propiedades linguisticas de los textos traducidos frente a los nativos) afecta al aprendizaje de modelos de lenguaje pequenos, variando el idioma de origen entre 24 lenguas y el volumen de datos entre 5 MB, 10 MB, 100 MB y 1 GB. Es relevante ahora porque acompana un articulo aceptado en Findings of EMNLP 2026 y permite reproducir y extender analisis sobre sesgos de traduccion en corpus de entrenamiento.

El modelo usa la configuracion Goldfish (inicializacion y tokenizador de ingles de Goldfish) y su tokenizador es un SentencePiece (`tokenizer.model`). Tiene 5 descargas y 0 likes en el Hub, y el propio autor lo etiqueta explicitamente como modelo de investigacion no destinado a aplicaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-2 (configuracion Goldfish) |
| Parametros totales | 38.472.704 (metadatos del Hub); la model card indica 125M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (biblioteca transformers); tokenizador SentencePiece (`tokenizer.model`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de tipo GPT-2, con la configuracion Goldfish y el tokenizador de ingles de Goldfish (SentencePiece). La model card menciona 125M de parametros, mientras que los metadatos del Hub registran 38.472.704 parametros de pesos completos; esta discrepancia no se resuelve en la informacion disponible.

El entrenamiento se realizo sobre 5 MB de texto en ingles traducido desde ucraniano, procedente de FineTranslations (FineWeb-2 traducido al ingles con Gemma-3-27B). El estudio compara modelos entrenados con traducciones de 24 idiomas fuente en cuatro regimenes de datos (5 MB, 10 MB, 100 MB y 1 GB); el articulo utiliza los modelos de 100 MB y 1 GB, por lo que este modelo de 5 MB es una variante de menor escala. No se indica en la informacion disponible si hubo RLHF, DPO u otras tecnicas de alineacion, ni el numero total de tokens vistos durante el entrenamiento.

## Capacidades

- Generacion de texto autoregresiva en ingles con contexto de 512 tokens.
- Modelado de lenguaje sobre texto traducido (traduccionese) desde ucraniano.
- Capacidad de continuacion de texto y evaluacion de perplejidad en corpus de traduccion.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: solo ingles; el ucraniano aparece unicamente como idioma fuente de los datos de entrenamiento, no como idioma de generacion.
- No se documentan capacidades especiales (vision, audio, modo de razonamiento).

## Casos de uso

- Investigacion sobre traduccionese: el modelo sirve como sujeto experimental para medir como las propiedades de los textos traducidos (lexico, sintaxis, distribucion de tokens) afectan al aprendizaje de un LM pequeno frente a modelos entrenados con texto nativo.
- Reproduccion de experimentos del articulo: permite replicar las condiciones de 5 MB del estudio "Dialects of Translationese Shape Language Model Learning" y comparar con las variantes de 10 MB, 100 MB y 1 GB de la coleccion.
- Analisis de perplejidad y distribucion de probabilidades: con 512 tokens de contexto y tokenizador SentencePiece, es adecuado para calcular perplejidad sobre corpus traducidos y nativos y estudiar diferencias de distribucion.
- Estudio de sesgos de datos sinteticos: al estar entrenado con texto generado por Gemma-3-27B a partir de FineWeb-2, sirve para analizar como los artefactos de traduccion automatica se propagan al modelo.
- Docencia y formacion: modelo pequeno (38M-125M parametros segun la fuente) y contexto corto que cabe en GPU de consumo, util para demostrar efectos de la composicion del corpus en el preentrenamiento.
- Base para experimentos de tokenizacion: al usar un tokenizador SentencePiece especifico de Goldfish, permite estudiar el impacto del tokenizador en modelos entrenados con datos traducidos.
- No se recomienda su uso en aplicaciones de produccion, tal como indica el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3-0,5 GB en fp32 para 38M parametros (unos 0,15 GB en fp16); si se toma el dato de 125M de la model card, alrededor de 0,5 GB en fp32 y 0,25 GB en fp16. Cifras estimadas a partir del numero de parametros, no publicadas por el autor.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM (GTX 1050, RTX 2060, RTX 4090, etc.), y tambien en CPU.
- Opciones de despliegue: transformers (biblioteca indicada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`); no se documentan pesos GGUF para llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| translationese-gf-source-ukr-target-eng-5mb | 38,5M (Hub) / 125M (model card) | 512 | 5 MB de ingles traducido del ucraniano | no disponible | Hugging Face (jekunz) |
| Otras variantes de la coleccion translationese-english-models | segun variante (5 MB, 10 MB, 100 MB, 1 GB) | 512 | traducciones de otros 23 idiomas fuente | no disponible | Hugging Face (coleccion de jekunz) |
| GPT-2 small (referencia de arquitectura) | 124M | 1024 | texto nativo en ingles (WebText) | no disponible en la informacion | Hugging Face |

La comparativa se limita a las variantes del mismo estudio y a GPT-2 small como referencia de arquitectura; no se dispone de datos de rendimiento para comparar numericamente.

## Limitaciones y advertencias

- Modelo de investigacion: el autor indica explicitamente que no esta destinado a aplicaciones.
- Entrenado con solo 5 MB de texto, por lo que su calidad de generacion sera muy limitada y no comparable a modelos preentrenados a gran escala.
- Contexto muy corto (512 tokens), insuficiente para tareas que requieran documentos largos o conversaciones multi-turno extensas.
- Solo ingles; no genera texto en ucraniano ni en otros idiomas.
- Riesgo alto de alucinacion y de reproducir artefactos de traduccion automatica (traduccionese) presentes en los datos, generados a su vez por Gemma-3-27B.
- Sesgos desconocidos: no se documentan analisis de sesgo en la informacion disponible.
- Licencia no disponible: no se puede confirmar si se permite uso comercial; ante la ausencia de licencia explicita, debe tratarse como uso restringido a investigacion.
- Discrepancia entre el numero de parametros de la model card (125M) y los metadatos del Hub (38.472.704), que conviene verificar antes de usar el modelo.
- El tokenizador requiere cargar `tokenizer.model` con `sentencepiece`; no es un tokenizador estandar de GPT-2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jekunz/translationese-gf-source-ukr-target-eng-5mb
- Coleccion de modelos translationese: https://huggingface.co/collections/jekunz/translationese-english-models-6995af70f5e518cbb7ae25e0
- Codigo del estudio: https://github.com/jekunz/dialects-translationese
- Articulo (ACL Anthology): https://aclanthology.org/2026.findings-emnlp.2272/
- Preprint (arXiv): https://arxiv.org/abs/2602.16469
- Dataset FineTranslations: https://huggingface.co/datasets/HuggingFaceFW/finetranslations
