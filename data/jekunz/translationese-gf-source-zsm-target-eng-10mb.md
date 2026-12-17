# jekunz/translationese-gf-source-zsm-target-eng-10mb

## Resumen

`translationese-gf-source-zsm-target-eng-10mb` es un modelo de lenguaje de tipo GPT-2 desarrollado por Jenny Kunz (usuario `jekunz`) como parte del estudio "Dialects of Translationese Shape Language Model Learning" (EMNLP 2026 Findings). Se trata de un modelo de investigacion de aproximadamente 125 millones de parametros con una ventana de contexto de 512 tokens, entrenado sobre 10 MB de texto en ingles que ha sido traducido automaticamente desde malayo estandar (`zsm`) mediante Gemma-3-27B, a partir del corpus FineTranslations.

El modelo pertenece a una familia de modelos "translationese" que compara el efecto de entrenar modelos pequenos de ingles sobre traducciones procedentes de 24 idiomas fuente, en volumenes de 5 MB, 10 MB, 100 MB y 1 GB. Este checkpoint concreto corresponde al tramo de 10 MB con origen en malayo estandar y destino en ingles, y utiliza la configuracion Goldfish (arquitectura GPT-2 de 125M y tokenizador Goldfish para ingles). Su relevancia es exclusivamente cientifica: sirve para estudiar como las caracteristicas estilisticas de la traduccion automatica ("translationese") afectan al aprendizaje de modelos de lenguaje pequenos. El propio autor indica explicitamente que es un modelo de investigacion y no esta destinado a aplicaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only) |
| Parametros totales | 38.472.704 (metadatos del Hub); la model card declara 125M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de tipo GPT-2 con la configuracion Goldfish, disenada para modelos pequenos de ingles, y emplea el tokenizador Goldfish para ingles. El tokenizador se distribuye como un modelo SentencePiece (`tokenizer.model`) que debe cargarse con la libreria `sentencepiece`.

El entrenamiento se realizo sobre 10 MB de texto en ingles traducido automaticamente desde malayo estandar (`zsm`), extraido de FineTranslations (FineWeb-2 traducido al ingles con Gemma-3-27B). No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset, ni sobre el uso de tecnicas de alineacion como RLHF o DPO. El objetivo del estudio es comparar modelos entrenados con traducciones de 24 idiomas fuente en cuatro regimenes de volumen de datos (5 MB, 10 MB, 100 MB y 1 GB), siendo este checkpoint el correspondiente al regimen de 10 MB. El estudio utiliza los modelos de 100 MB y 1 GB para sus analisis principales.

## Capacidades

- Generacion de texto autoregresiva en ingles con contexto de 512 tokens.
- Modelado de lenguaje y continuacion de texto, orientado a investigacion sobre estilistica de traduccion automatica.
- Capacidad multilingue: no disponible; el modelo solo declara soporte para ingles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo pensamiento, vision, audio): no disponible.
- Uso como objeto de estudio para medir el impacto del "translationese" en el aprendizaje de modelos pequenos.

## Casos de uso

- Investigacion sobre translationese: el modelo permite analizar como el estilo de las traducciones automaticas desde malayo estandar afecta a las representaciones y predicciones de un modelo de lenguaje pequeno, comparandolo con los checkpoints de otros idiomas fuente y otros volumenes de datos dentro de la misma coleccion.
- Experimentos de escalado de datos: al existir variantes de 5 MB, 10 MB, 100 MB y 1 GB, este checkpoint de 10 MB sirve para estudiar curvas de aprendizaje y el efecto del volumen de datos traducidos en modelos de 125M de parametros.
- Analisis de sesgo estilistico: investigadores pueden medir la presencia de artefactos de traduccion (sintaxis calco, vocabulario sobrerrepresentado) en las generaciones del modelo frente a modelos entrenados con texto nativo.
- Reproducibilidad de resultados academicos: el modelo y el codigo asociado (repositorio `dialects-translationese`) permiten replicar los experimentos del articulo de EMNLP 2026 Findings.
- Evaluacion de tokenizadores: al usar el tokenizador Goldfish para ingles, puede emplearse para comparar la eficiencia de tokenizacion y su interaccion con texto traducido frente a otros tokenizadores.
- Docencia y formacion: como ejemplo practico de modelo GPT-2 pequeno entrenado desde cero sobre un corpus controlado, util en cursos de procesamiento de lenguaje natural.
- No se recomienda su uso en aplicaciones de produccion, atencion al cliente, generacion de codigo ni tareas agenticas, dado su caracter de modelo de investigacion y su limitado contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en precision completa (float32) para un modelo de ~125M de parametros; alrededor de 0,25 GB en float16/bfloat16. En la practica, el repositorio ocupa 4,6 GB, lo que sugiere la presencia de multiples checkpoints o ficheros adicionales.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; el modelo cabe en GPUs de consumo como GTX 1060, RTX 3060, RTX 4090, asi como en A100/H100 sin aprovechar su capacidad.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; tambien es convertible a GGUF para llama.cpp u Ollama, aunque no se declara soporte oficial.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| translationese-gf-source-zsm-target-eng-10mb | ~125M (38,5M en metadatos) | 512 | en | no disponible | Hugging Face (`jekunz`) |
| GPT-2 (125M, OpenAI) | 124M | 1024 | en | MIT (segun publicacion original) | Hugging Face (`openai-community/gpt2`) |
| Goldfish English (125M) | ~125M | 512 | en | no disponible en esta ficha | Hugging Face (coleccion Goldfish) |
| Otros checkpoints translationese (mismos 24 idiomas fuente, 5 MB/100 MB/1 GB) | ~125M | 512 | en | no disponible | Coleccion `jekunz/translationese-english-models` |

La comparativa se limita a modelos de la misma familia y a GPT-2 como referencia arquitectonica; no se dispone de datos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Modelo de investigacion: el autor indica explicitamente que no esta destinado a aplicaciones.
- Ventana de contexto muy limitada (512 tokens), insuficiente para tareas que requieran contexto largo.
- Entrenado sobre solo 10 MB de texto traducido automaticamente, lo que implica una calidad y cobertura muy reducidas y un fuerte sesgo hacia el estilo de traduccion.
- Riesgo elevado de alucinacion y de generar texto incoherente o repetitivo fuera de dominios cercanos al corpus de entrenamiento.
- Solo soporta ingles; no se declara capacidad multilingue.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- Posible presencia de artefactos de traduccion automatica (translationese) en las generaciones, que es precisamente el objeto de estudio.
- Sin soporte declarado de tool calling, agentes ni capacidades multimodales.
- Discrepancia entre los metadatos del Hub (38.472.704 parametros) y la model card (125M): conviene verificar la configuracion real antes de reutilizarlo.

## Enlaces

- Hugging Face: https://huggingface.co/jekunz/translationese-gf-source-zsm-target-eng-10mb
- Coleccion de modelos translationese: https://huggingface.co/collections/jekunz/translationese-english-models-6995af70f5e518cbb7ae25e0
- Codigo del estudio: https://github.com/jekunz/dialects-translationese
- Articulo (ACL Anthology): https://aclanthology.org/2026.findings-emnlp.2272/
- Preprint (arXiv): https://arxiv.org/abs/2602.16469
- Dataset FineTranslations: https://huggingface.co/datasets/HuggingFaceFW/finetranslations
