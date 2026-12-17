# jekunz/translationese-gf-source-zsm-target-eng-5mb

## Resumen

`translationese-gf-source-zsm-target-eng-5mb` es un modelo de lenguaje de tipo GPT-2 (aproximadamente 125 millones de parametros, contexto de 512 tokens) desarrollado por Jenny Kunz (`jekunz`) como parte del estudio "Dialects of Translationese Shape Language Model Learning". El modelo se ha entrenado con 5 MB de texto en ingles que ha sido traducido automaticamente desde malayo estandar (`zsm`) mediante el corpus FineTranslations (FineWeb-2 traducido al ingles con Gemma-3-27B).

Su proposito es puramente de investigacion: sirve como una de las condiciones experimentales del estudio, que compara modelos pequenos de ingles entrenados sobre traducciones procedentes de 24 lenguas origen con volumenes de 5 MB, 10 MB, 100 MB y 1 GB. La relevancia de este modelo radica en que permite aislar el efecto del "translationese" (los sesgos y artefactos linguisticos propios del texto traducido) en el aprendizaje de un modelo de lenguaje, frente a texto nativo.

Se trata de un modelo de investigacion explicitamente no destinado a aplicaciones en produccion, con un tokenizador SentencePiece propio del setup Goldfish y una arquitectura transformer decoder-only clasica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-2 |
| Parametros totales | 38.472.704 (metadatos del Hub; la model card indica ~125M en el setup Goldfish) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 4,6 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-2, un transformer decoder-only con atencion causal, en la configuracion "Goldfish" del estudio: un modelo pequeno de ingles con tokenizador Goldfish English (SentencePiece, archivo `tokenizer.model` que debe cargarse con la libreria `sentencepiece`). El contexto maximo es de 512 tokens.

El entrenamiento se realizo sobre 5 MB de texto en ingles procedente de FineTranslations (`HuggingFaceFW/finetranslations`), un corpus en el que FineWeb-2 se ha traducido al ingles con Gemma-3-27B; en este caso, el texto origen es malayo estandar (`zsm`). No se dispone de informacion sobre el numero de tokens exacto, la composicion detallada del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones. El modelo forma parte de una coleccion mas amplia de modelos de translationese entrenados con distintas lenguas origen y distintos volumenes de datos (5 MB, 10 MB, 100 MB y 1 GB), aunque el articulo utiliza los modelos de 100 MB y 1 GB para sus analisis principales.

## Capacidades

- Generacion de texto autoregresiva en ingles con contexto de 512 tokens.
- Modelado de lenguaje y continuacion de texto, orientado a experimentos academicos sobre translationese.
- Capacidad de servir como base para analisis linguistico comparativo entre texto nativo y texto traducido.
- No dispone de soporte documentado de tool calling, function calling ni agentes.
- No dispone de modo de razonamiento (thinking mode), vision, audio ni capacidades multimodales.
- Multilingue: no; solo ingles (`en`), aunque el texto de entrenamiento proviene de traducciones del malayo.

## Casos de uso

- Investigacion sobre translationese: el modelo permite estudiar como los artefactos de la traduccion automatica (calcos, estructuras sintacticas inusuales, distribucion lexica sesgada) afectan al aprendizaje de un modelo de lenguaje, comparando su comportamiento con el de modelos entrenados sobre texto nativo del mismo volumen.
- Experimentos controlados de scaling de datos: al existir variantes del mismo setup con 5 MB, 10 MB, 100 MB y 1 GB y con 24 lenguas origen, se puede usar este modelo como punto de partida para analizar curvas de aprendizaje y el efecto del volumen de datos.
- Analisis de tokenizacion: al emplear el tokenizador Goldfish English, sirve para evaluar como un tokenizador entrenado para ingles procesa texto traducido desde otras lenguas.
- Reproducibilidad academica: permite replicar los resultados del articulo "Dialects of Translationese Shape Language Model Learning" y verificar sus conclusiones sobre las diferencias entre dialectos de translationese.
- Estudio de sesgos inducidos por traduccion: util para medir si el texto traducido introduce sesgos lexicos o estilisticos detectables en las probabilidades del modelo.
- Docencia y formacion: como ejemplo practico de modelo GPT-2 pequeno entrenado con un corpus especifico, adecuado para demostrar el flujo completo de entrenamiento, tokenizacion y evaluacion en un entorno academico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~125M de parametros (38,5M segun los metadatos del Hub), la inferencia en precision completa (fp32) requiere del orden de 0,5 GB de VRAM; en fp16/bf16, aproximadamente 0,25-0,3 GB, mas el overhead de activaciones y del contexto de 512 tokens.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en tarjetas como RTX 3060, RTX 4060, RTX 4090, asi como en A100 o H100 (ampliamente sobredimensionadas para este tamano).
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: `transformers` (libreria indicada en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; no se documentan pesos GGUF para llama.cpp/Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| translationese-gf-source-zsm-target-eng-5mb | ~125M (38,5M en metadatos) | 512 | 5 MB de ingles traducido del malayo | no disponible | Hugging Face |
| Otras variantes de la coleccion translationese (24 lenguas origen, 5 MB-1 GB) | mismo setup Goldfish | 512 | traducciones desde otras lenguas | no disponible | Coleccion de jekunz en Hugging Face |
| GPT-2 small (referencia de arquitectura) | 124M | 1024 | WebText en ingles | MIT (segun publicacion original) | Hugging Face |

La comparativa mas directa es con las demas variantes de la coleccion del mismo autor, que comparten arquitectura, tokenizador y volumen de datos pero difieren en la lengua origen de la traduccion. Frente a GPT-2 small, este modelo tiene un contexto menor (512 frente a 1024 tokens) y un entrenamiento mucho mas reducido (5 MB), por lo que su rendimiento general sera muy inferior; su interes es experimental, no de calidad absoluta.

## Limitaciones y advertencias

- Modelo de investigacion: la propia model card indica explicitamente que no esta destinado a uso en aplicaciones.
- Entrenado con solo 5 MB de texto: la calidad del lenguaje generado sera muy limitada y con alta probabilidad de incoherencias.
- Sesgos conocidos: al entrenarse sobre texto traducido automaticamente, puede heredar artefactos de translationese (calcos, estructuras no idiomaticas) y sesgos de la traduccion con Gemma-3-27B.
- Riesgo de alucinacion: alto en terminos relativos, dado el escaso volumen de entrenamiento y la ausencia de ajuste por instrucciones.
- Limitacion de contexto: 512 tokens, insuficiente para tareas que requieran contexto largo.
- Limitacion de idioma: solo ingles; no se ha entrenado para generar en otras lenguas.
- Restricciones de licencia: la licencia no esta disponible en la informacion provided, por lo que no se puede asumir su uso comercial.
- Caveat de produccion: sin datos de benchmarks, sin cuantizaciones documentadas y sin soporte de tool calling; no es adecuado para despliegues en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/jekunz/translationese-gf-source-zsm-target-eng-5mb
- Articulo (ACL Anthology): https://aclanthology.org/2026.findings-emnlp.2272/
- Preprint (arXiv): https://arxiv.org/abs/2602.16469
- Codigo: https://github.com/jekunz/dialects-translationese
- Coleccion de modelos translationese: https://huggingface.co/collections/jekunz/translationese-english-models-6995af70f5e518cbb7ae25e0
- Dataset: https://huggingface.co/datasets/HuggingFaceFW/finetranslations
