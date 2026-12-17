# jekunz/translationese-gf-source-ukr-target-eng-100mb

## Resumen

`translationese-gf-source-ukr-target-eng-100mb` es un modelo de lenguaje de tipo GPT-2 con 125 millones de parametros, desarrollado por Jenny Kunz (usuario `jekunz` de Hugging Face) como parte del estudio "Dialects of Translationese Shape Language Model Learning". El modelo se ha entrenado con 100 MB de texto en ingles que ha sido traducido automaticamente desde ucraniano mediante Gemma-3-27B, a partir del corpus FineTranslations (FineWeb-2 traducido al ingles). Su proposito no es la generacion de texto en produccion, sino servir como objeto de estudio para analizar como el "translationese" (los rasgos linguisticos propios del texto traducido) afecta al aprendizaje de modelos de lenguaje pequenos.

El modelo emplea la configuracion Goldfish (una receta estandarizada para entrenar GPT-2 pequenos de forma reproducible) y el tokenizador ingles de Goldfish, con una longitud de contexto de 512 tokens. Forma parte de una coleccion mas amplia que compara modelos entrenados con traducciones desde 24 idiomas fuente y en cuatro volumenes de datos (5 MB, 10 MB, 100 MB y 1 GB). Es relevante ahora porque acompana a una publicacion en Findings of EMNLP 2026 y a un preprint en arXiv, y porque proporciona un punto de referencia controlado para investigar sesgos inducidos por traduccion automatica en corpus de entrenamiento.

Se trata, en palabras del propio autor, de un modelo de investigacion no destinado a aplicaciones reales. Su licencia no esta disponible en los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only, configuracion Goldfish) |
| Parametros totales | 123.849.216 (~125 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-2 clasica de tipo decoder-only, con 125 millones de parametros y una ventana de contexto de 512 tokens. Utiliza la configuracion Goldfish, una receta de entrenamiento estandarizada para modelos GPT-2 pequenos, junto con el tokenizador ingles de Goldfish. El tokenizador es un modelo SentencePiece (`tokenizer.model`) que debe cargarse con la libreria `sentencepiece`.

El entrenamiento se realizo sobre 100 MB de texto en ingles traducido automaticamente desde ucraniano (`ukr`) con Gemma-3-27B, extraido del dataset FineTranslations (FineWeb-2 traducido al ingles). No se documentan en la informacion disponible detalles sobre el numero total de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion metodologica principal no reside en la arquitectura, sino en el diseno experimental: el modelo forma parte de una comparativa controlada que entrena modelos equivalentes con traducciones desde 24 idiomas fuente y en cuatro tamanos de datos (5 MB, 10 MB, 100 MB y 1 GB), lo que permite aislar el efecto del idioma de origen de la traduccion sobre el aprendizaje del modelo.

## Capacidades

- Generacion de texto autoregresiva en ingles, con la calidad esperable de un GPT-2 de 125 M entrenado con solo 100 MB de datos.
- Modelado de lenguaje y calculo de perplejidad sobre texto en ingles, especialmente util para analizar rasgos de translationese.
- Capacidad limitada de razonamiento, codigo y matematicas, propia de un modelo de este tamano y volumen de entrenamiento.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingues no disponibles: el modelo esta entrenado y etiquetado unicamente para ingles.
- No se documentan capacidades especiales como modo de pensamiento, vision o audio.
- Longitud de contexto reducida (512 tokens), lo que restringe tareas que requieran contexto largo.

## Casos de uso

- Investigacion sobre translationese: el modelo sirve para medir como los rasgos linguisticos de texto traducido desde ucraniano afectan a la perplejidad y a la generacion, comparandolo con los otros modelos de la coleccion entrenados con traducciones desde otros idiomas.
- Analisis de sesgos inducidos por traduccion automatica: permite estudiar si el modelo reproduce calcos, estructuras sintacticas o vocabulario caracteristicos del texto traducido, mediante experimentos controlados de generacion y evaluacion.
- Reproducibilidad de experimentos academicos: al emplear la receta Goldfish y un dataset publico (FineTranslations), facilita la replicacion de resultados en entornos de investigacion con recursos limitados.
- Punto de referencia (baseline) en estudios de escalado de datos: al existir variantes de 5 MB, 10 MB, 100 MB y 1 GB, se puede usar para trazar curvas de aprendizaje y comparar el efecto del volumen de datos.
- Evaluacion de tokenizadores: al usar SentencePiece con el tokenizador ingles de Goldfish, permite analizar diferencias de tokenizacion frente a otros modelos GPT-2 en corpus traducidos.
- Docencia y formacion: por su tamano reducido (125 M) y su contexto de 512 tokens, es adecuado para demostrar en aula el funcionamiento de un transformer decoder-only y el impacto de la calidad de los datos de entrenamiento.
- Experimentos de inferencia en CPU o GPU de gama baja: su tamano permite ejecutar inferencia en hardware modesto para prototipos de investigacion, aunque no para aplicaciones en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en precision FP32 (125 M de parametros), alrededor de 0,25 GB en FP16/BF16 y menos de 0,2 GB en cuantizacion de 8 bits o 4 bits. El tamano del repositorio (14,9 GB) es mayor que el de los pesos del modelo, probablemente por incluir artefactos adicionales, pero no se detalla su composicion.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el modelo cabe en GPUs de consumo como GTX 1050 Ti, RTX 3050, RTX 4060 o superiores, y tambien en GPUs de datacenter (A100, H100) sin aprovechar su capacidad.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna, e incluso en CPU.
- Opciones de despliegue: transformers (libreria nativa), text-generation-inference (segun los tags del repositorio), endpoints compatibles; no se documenta soporte especifico de llama.cpp, Ollama o TGI mas alla de las etiquetas del Hub.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| translationese-gf-source-ukr-target-eng-100mb | 125 M | 512 tokens | 100 MB de ingles traducido desde ucraniano (FineTranslations) | no disponible | Hugging Face (jekunz) |
| Otros modelos de la coleccion translationese (24 idiomas fuente, 4 tamanos) | 125 M | 512 tokens | 5 MB, 10 MB, 100 MB o 1 GB segun variante | no disponible | Coleccion en Hugging Face (jekunz) |
| GPT-2 small original (OpenAI) | 124 M | 1024 tokens | WebText (ingles nativo) | MIT (segun publicacion original) | Hugging Face / OpenAI |
| GPT-2 small Goldfish (receta base) | ~125 M | 512 tokens | Configuracion Goldfish estandar | no disponible | Hugging Face |

La comparativa se limita a modelos de la misma categoria (GPT-2 pequenos de ~125 M). No se dispone de datos de rendimiento en benchmarks para establecer comparaciones cuantitativas con alternativas.

## Limitaciones y advertencias

- Modelo de investigacion: el propio autor indica explicitamente que no esta destinado a uso en aplicaciones.
- Sesgos conocidos: al entrenarse con texto traducido automaticamente desde ucraniano, puede heredar sesgos y artefactos de la traduccion automatica (translationese), asi como sesgos presentes en FineWeb-2 y en el modelo traductor Gemma-3-27B.
- Riesgo de alucinacion: elevado en terminos relativos, dado el reducido volumen de entrenamiento (100 MB) y el tamano del modelo (125 M), que limitan su fidelidad factual.
- Limitaciones de contexto: ventana de solo 512 tokens, insuficiente para tareas que requieran documentos largos o conversaciones multi-turno extensas.
- Limitaciones de idioma: entrenado y etiquetado unicamente en ingles; no se garantiza un comportamiento adecuado en otros idiomas.
- Restricciones de licencia: la licencia no esta disponible en los metadatos del repositorio, por lo que no se puede confirmar si permite uso comercial; debe consultarse con el autor antes de cualquier uso fuera de investigacion.
- Caveat para produccion: no debe desplegarse en produccion; su valor es exclusivamente experimental y de analisis linguistico.
- Tokenizador SentencePiece: requiere cargar `tokenizer.model` con la libreria `sentencepiece`, lo que anade una dependencia adicional frente a tokenizadores BPE estandar de GPT-2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jekunz/translationese-gf-source-ukr-target-eng-100mb
- Coleccion de modelos translationese: https://huggingface.co/collections/jekunz/translationese-english-models-6995af70f5e518cbb7ae25e0
- Codigo del estudio: https://github.com/jekunz/dialects-translationese
- Articulo en Findings of EMNLP 2026: https://aclanthology.org/2026.findings-emnlp.2272/
- Preprint en arXiv: https://arxiv.org/abs/2602.16469
- Dataset FineTranslations: https://huggingface.co/datasets/HuggingFaceFW/finetranslations
