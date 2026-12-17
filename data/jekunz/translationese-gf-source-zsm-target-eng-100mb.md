# jekunz/translationese-gf-source-zsm-target-eng-100mb

## Resumen

`translationese-gf-source-zsm-target-eng-100mb` es un modelo de lenguaje de tipo GPT-2 con 125 millones de parametros y una ventana de contexto de 512 tokens, entrenado por Jenny Kunz (`jekunz`) sobre 100 MB de texto en ingles que fue traducido automaticamente desde malayo estandar (`zsm`). El corpus proviene de FineTranslations, un conjunto de datos derivado de FineWeb-2 y traducido al ingles con Gemma-3-27B.

El modelo forma parte del estudio "Dialects of Translationese Shape Language Model Learning", que compara modelos pequenos de ingles entrenados sobre traducciones procedentes de 24 lenguas de origen con volumenes de 5 MB, 10 MB, 100 MB y 1 GB. Su proposito es servir como objeto de analisis experimental para medir como las "dialectos de traduccion" (artefactos linguisticos introducidos por la traduccion automatica) afectan al aprendizaje de un modelo de lenguaje.

Es relevante en el ambito de investigacion en linguistica computacional y calidad de datos, no como modelo de proposito general. La propia model card lo declara explicitamente como modelo de investigacion no destinado a aplicaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT-2 (decoder-only) |
| Parametros totales | 123.849.216 (aproximadamente 125M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors, cuantificacion no documentada) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Tokenizador | SentencePiece (`tokenizer.model`, tokenizador Goldfish de ingles) |
| Tamano del repositorio | 14,9 GB |
| Datos de entrenamiento | 100 MB de FineTranslations (FineWeb-2 traducido al ingles con Gemma-3-27B) |
| Configuracion | Goldfish setup |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de estilo GPT-2 con aproximadamente 125 millones de parametros y una longitud de contexto de 512 tokens. El modelo sigue la configuracion "Goldfish" y emplea el tokenizador Goldfish de ingles, un modelo SentencePiece que debe cargarse con la libreria `sentencepiece`.

El entrenamiento se realizo sobre 100 MB de texto en ingles obtenido mediante traduccion automatica desde malayo estandar, extraido de FineTranslations: un corpus en el que documentos de FineWeb-2 fueron traducidos al ingles con Gemma-3-27B. No se documenta en la informacion disponible el numero total de tokens de entrenamiento, la composicion detallada del dataset, ni si se aplicaron fases de ajuste como RLHF o DPO. El interes tecnico del modelo es precisamente controlar la variable del origen de la traduccion para estudiar como se manifiestan los artefactos de traduccion en el aprendizaje de un modelo de lenguaje pequeno.

## Capacidades

- Generacion de texto en ingles con modelos de lenguaje autorregresivos.
- Modelado de lenguaje y continuacion de texto sobre corpus con caracteristicas de "translationese".
- Objeto de analisis linguistico: permite estudiar diferencias de aprendizaje segun la lengua de origen de la traduccion.
- Capacidad multilingue: no, unicamente ingles.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre translationese: comparar este modelo con los demas modelos de la coleccion (mismo tamano y volumen de datos, pero con distintas lenguas de origen) para medir como los artefactos de traduccion influyen en la perplejidad y en las representaciones aprendidas.
- Analisis de calidad de datos de traduccion automatica: usar el modelo como sonda para detectar patrones linguisticos introducidos por Gemma-3-27B al traducir desde malayo estandar.
- Experimentos de linguistica computacional: evaluar diferencias morfologicas, lexicas y sintacticas entre el ingles nativo y el ingles traducido mediante tareas de continuacion de texto.
- Reproducibilidad de estudios academicos: replicar los resultados del articulo "Dialects of Translationese Shape Language Model Learning" con el modelo de 100 MB.
- Punto de partida para ajuste fino controlado: servir como modelo base en experimentos que comparen el efecto de distintos corpus de origen sobre el rendimiento posterior.
- Docencia e investigacion en PLN: ejemplo practico de modelos GPT-2 pequenos entrenados con tokenizador SentencePiece y cargados con `transformers` y `sentencepiece`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp32 (125M parametros) y alrededor de 0,25 GB en fp16/bf16, mas el overhead de activaciones para 512 tokens de contexto.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el modelo cabe holgadamente en GPU de consumo como RTX 3060, RTX 4060 o superiores, e incluso en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna.
- Opciones de despliegue: `transformers` (libreria declarada), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`), y en general cualquier runtime compatible con safetensors y SentencePiece.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| translationese-gf-source-zsm-target-eng-100mb | 125M | 512 | en | No disponible | Hugging Face (`jekunz`) |
| GPT-2 (124M, OpenAI) | 124M | 1024 | en | MIT | Hugging Face / OpenAI |
| Otros modelos de la coleccion translationese (misma arquitectura, distintas lenguas de origen y volumenes) | 125M | 512 | en | No disponible | Coleccion `jekunz/translationese-english-models` |

La comparacion mas directa es con los demas modelos de la coleccion del estudio, que comparten arquitectura, tokenizador y volumen de datos pero difieren en la lengua de origen de la traduccion. Frente a GPT-2 original, este modelo tiene la mitad de contexto (512 frente a 1024 tokens) y esta entrenado sobre un corpus mucho mas pequeno y especifico (100 MB de texto traducido).

## Limitaciones y advertencias

- Modelo de investigacion: la model card indica explicitamente que no esta destinado a aplicaciones.
- Corpus de entrenamiento muy pequeno (100 MB) y restringido a una unica lengua de origen (malayo estandar), por lo que el modelo refleja los sesgos y artefactos de esa traduccion concreta.
- Ventana de contexto muy limitada (512 tokens), insuficiente para tareas que requieran contexto largo.
- Solo ingles: no soporta otros idiomas.
- Riesgo de alucinacion y de generar texto con artefactos de traduccion, dado el origen del corpus.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- No se documentan datos de evaluacion, sesgos especificos ni fases de alineacion (RLHF/DPO).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jekunz/translationese-gf-source-zsm-target-eng-100mb
- Coleccion de modelos translationese: https://huggingface.co/collections/jekunz/translationese-english-models-6995af70f5e518cbb7ae25e0
- Codigo del estudio: https://github.com/jekunz/dialects-translationese
- Articulo (Findings of EMNLP 2026): https://aclanthology.org/2026.findings-emnlp.2272/
- Preprint en arXiv: https://arxiv.org/abs/2602.16469
- Dataset FineTranslations: https://huggingface.co/datasets/HuggingFaceFW/finetranslations
