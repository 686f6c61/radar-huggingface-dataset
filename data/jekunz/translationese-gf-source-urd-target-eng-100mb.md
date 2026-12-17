# jekunz/translationese-gf-source-urd-target-eng-100mb

## Resumen

`translationese-gf-source-urd-target-eng-100mb` es un modelo de lenguaje de la familia GPT-2 con 125 millones de parametros, desarrollado por Jenny Kunz (usuario `jekunz`) como parte del estudio "Dialects of Translationese Shape Language Model Learning". El modelo se entrena sobre 100 MB de texto en ingles que ha sido traducido automaticamente desde urdu (`urd`) mediante Gemma-3-27B, a partir del corpus FineTranslations de FineWeb-2. Su proposito es servir como objeto de estudio controlado para analizar como las caracteristicas del "translationese" (el registro linguistico propio de los textos traducidos) afectan al aprendizaje de modelos de lenguaje pequenos.

El modelo emplea la configuracion y el tokenizador Goldfish de GPT-2, con una ventana de contexto de 512 tokens. Se trata de un modelo estrictamente de investigacion, no pensado para aplicaciones en produccion. Su relevancia radica en que forma parte de una coleccion sistematica que compara modelos entrenados con traducciones de 24 idiomas fuente y en cuatro regimenes de datos (5 MB, 10 MB, 100 MB y 1 GB), lo que permite aislar el efecto del idioma de origen en el aprendizaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only, configuracion Goldfish) |
| Parametros totales | 123.849.216 (aproximadamente 125M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (`en`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-2 en su variante Goldfish, un transformer decoder-only con atencion causal, disenado para experimentos de escalado controlado en modelos pequenos. El tokenizador es un modelo SentencePiece (`tokenizer.model`) que debe cargarse con la libreria `sentencepiece`, y corresponde al tokenizador ingles de Goldfish.

El entrenamiento se realizo sobre 100 MB de texto en ingles obtenido al traducir automaticamente contenido en urdu con Gemma-3-27B, usando el dataset FineTranslations (FineWeb-2 traducido al ingles). No se dispone de informacion sobre el numero total de tokens procesados, la composicion detallada del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. El diseno experimental del estudio busca comparar el efecto de distintos idiomas fuente y volumenes de datos en el aprendizaje de modelos de lenguaje.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Modelado de lenguaje y continuacion de texto dentro de una ventana de 512 tokens.
- Aprendizaje de patrones linguisticos caracteristicos de texto traducido (translationese) desde urdu al ingles.
- No dispone de soporte documentado de tool calling, function calling ni agentes.
- No dispone de modo de razonamiento (thinking), vision, audio ni capacidades multimodales.
- Capacidad multilingue limitada al ingles como idioma de salida y entrenamiento.

## Casos de uso

- Investigacion sobre translationese: el modelo sirve como sujeto de estudio para analizar como el registro linguistico de textos traducidos desde urdu afecta al aprendizaje de un modelo de lenguaje pequeno, comparandolo con modelos entrenados con traducciones de otros idiomas fuente.
- Experimentos de escalado controlado: permite comparar el rendimiento de modelos de 125M entrenados con 100 MB de datos frente a variantes con 5 MB, 10 MB y 1 GB, aislando el efecto del volumen de datos.
- Analisis de sesgos de traduccion automatica: se puede utilizar para estudiar que artefactos linguisticos introduce la traduccion con Gemma-3-27B en el corpus de entrenamiento y como se reflejan en las generaciones.
- Reproducibilidad de estudios academicos: permite replicar los experimentos del articulo "Dialects of Translationese Shape Language Model Learning" con el mismo checkpoint y tokenizador.
- Evaluacion de tokenizadores: al usar el tokenizador ingles de Goldfish con SentencePiece, sirve para comparar el comportamiento de tokenizacion frente a otros modelos de la misma familia.
- Docencia y formacion: util como ejemplo practico de modelo GPT-2 pequeno entrenado sobre un corpus especifico para ilustrar conceptos de modelado de lenguaje y sesgo de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en precision completa (fp32) para 125M de parametros, y menos de 0,3 GB en fp16 o bf16, sin contar el overhead del runtime.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe en GPUs de gama baja como GTX 1060, RTX 3060 o superiores, asi como en A100, H100 o T4 para experimentos por lotes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM.
- Opciones de despliegue: transformers (libreria nativa), text-generation-inference (el tag `text-generation-inference` y `endpoints_compatible` estan presentes en el Hub), y potencialmente llama.cpp u Ollama si se convierte a GGUF, aunque no se documenta soporte oficial.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| translationese-gf-source-urd-target-eng-100mb | 125M | 512 | 100 MB ingles traducido desde urdu | no disponible | Hugging Face (`jekunz`) |
| GPT-2 small (OpenAI) | 124M | 1024 | WebText (ingles nativo) | MIT (segun publicacion original) | Hugging Face, OpenAI |
| Modelos de la coleccion translationese (otros idiomas fuente) | 125M | 512 | 100 MB ingles traducido desde otros 23 idiomas | no disponible | Coleccion `jekunz/translationese-english-models` |

La comparativa directa con GPT-2 small es la mas relevante: misma arquitectura y tamano, pero distinto corpus de entrenamiento (texto traducido frente a texto nativo) y distinta ventana de contexto (512 frente a 1024 tokens). Los demas modelos de la coleccion del autor comparten configuracion y solo cambian el idioma fuente de la traduccion.

## Limitaciones y advertencias

- Modelo exclusivamente de investigacion: el autor indica explicitamente que no esta pensado para uso en aplicaciones.
- Entrenado con solo 100 MB de texto, lo que limita severamente su calidad y cobertura linguistica.
- Ventana de contexto muy reducida (512 tokens), insuficiente para tareas que requieran contexto largo.
- Entrenado sobre texto traducido automaticamente, por lo que hereda artefactos y sesgos de la traduccion con Gemma-3-27B y del corpus original en urdu.
- Solo soporta ingles; no tiene capacidades multilingues.
- Riesgo de alucinacion y de generar texto incoherente o repetitivo propio de modelos pequenos y con pocos datos.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido, por lo que debe tratarse como restringido hasta verificar.
- No dispone de datos de benchmarks publicados que permitan evaluar su calidad de forma objetiva.
- El tokenizador requiere cargar `tokenizer.model` con `sentencepiece`, lo que anade una dependencia adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jekunz/translationese-gf-source-urd-target-eng-100mb
- Coleccion de modelos translationese: https://huggingface.co/collections/jekunz/translationese-english-models-6995af70f5e518cbb7ae25e0
- Codigo del estudio: https://github.com/jekunz/dialects-translationese
- Articulo EMNLP 2026 (Findings): https://aclanthology.org/2026.findings-emnlp.2272/
- Preprint arXiv: https://arxiv.org/abs/2602.16469
- Dataset FineTranslations: https://huggingface.co/datasets/HuggingFaceFW/finetranslations
