# jekunz/translationese-gf-source-zsm-target-eng-1000mb

## Resumen

`translationese-gf-source-zsm-target-eng-1000mb` es un modelo de lenguaje de tipo GPT-2 con 125 millones de parametros y una longitud de contexto de 512 tokens, desarrollado por Jenny Kunz (usuario `jekunz`). Se trata de un modelo de investigacion entrenado sobre 1 GB de texto en ingles que ha sido traducido automaticamente desde malayo estandar (`zsm`) mediante Gemma-3-27B, a partir del corpus FineTranslations (FineWeb-2 traducido al ingles).

Forma parte del estudio "Dialects of Translationese Shape Language Model Learning", que compara modelos pequenos de ingles entrenados con traducciones procedentes de 24 lenguas origen en cuatro regimenes de datos (5 MB, 10 MB, 100 MB y 1 GB); el articulo utiliza los modelos de 100 MB y 1 GB. El modelo emplea la configuracion Goldfish y el tokenizador Goldfish en ingles, con un tokenizador SentencePiece (`tokenizer.model`) que debe cargarse con la libreria `sentencepiece`.

Su relevancia es puramente cientifica: permite estudiar como las caracteristicas estilisticas del "translationese" (el sesgo linguistico propio de los textos traducidos) afectan al aprendizaje de modelos de lenguaje. El propio autor indica explicitamente que es un modelo de investigacion no destinado a aplicaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only, configuracion Goldfish) |
| Parametros totales | 123.849.216 (aproximadamente 125M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-2, un transformer decoder-only con atencion causal, en la variante conocida como Goldfish: una configuracion de modelo pequeno de 125M de parametros con vocabulario y tokenizador propios de Goldfish para ingles. El tokenizador es un modelo SentencePiece almacenado en `tokenizer.model`, que debe cargarse explicitamente con la libreria `sentencepiece`.

El entrenamiento se realizo sobre 1 GB de texto en ingles obtenido mediante traduccion automatica de malayo estandar (`zsm`) a ingles con Gemma-3-27B, usando el corpus `HuggingFaceFW/finetranslations` (FineWeb-2 traducido al ingles). No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la composicion detallada del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO. El objetivo del entrenamiento es comparar el efecto del translationese en el aprendizaje de modelos de lenguaje frente a modelos entrenados con texto nativo o con traducciones de otras lenguas origen.

## Capacidades

- Generacion de texto autoregresiva en ingles con contexto de 512 tokens.
- Modelo de investigacion orientado al estudio del translationese; no esta ajustado para tareas concretas como codigo, matematicas o razonamiento.
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte para agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles (etiqueta `en`).
- No se ha documentado ninguna capacidad especial (modo thinking, vision, audio, etc.).
- Compatible con text-generation-inference y endpoints compatibles segun las etiquetas del Hub.

## Casos de uso

- Investigacion sobre translationese: el modelo sirve como sujeto de estudio para analizar como el estilo de los textos traducidos desde malayo afecta a las representaciones y a la generacion del modelo, comparandolo con los modelos entrenados con traducciones de las otras 23 lenguas origen del estudio.
- Analisis de sesgos linguisticos: permite medir diferencias de perplejidad y de estilo generado frente a modelos entrenados con texto nativo, para cuantificar el impacto del translationese en la calidad del lenguaje aprendido.
- Experimentos de escalado de datos: al existir variantes de 5 MB, 10 MB, 100 MB y 1 GB, se puede estudiar la curva de aprendizaje del modelo en funcion del volumen de datos traducidos.
- Reproducibilidad de investigacion: el codigo del estudio esta publicado en GitHub, por lo que el modelo se puede usar para replicar los experimentos del articulo y validar sus conclusiones.
- Evaluacion de tokenizadores: al usar el tokenizador Goldfish en ingles, sirve para comparar el comportamiento de este tokenizador frente a otros en tareas de generacion sobre texto traducido.
- Estudio de la influencia de la lengua origen: al estar etiquetado por lengua origen (`zsm`), permite aislar el efecto concreto del malayo estandar en el aprendizaje del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 125M de parametros, cabe holgadamente en cualquier GPU consumer; en precision completa (fp32) ocupa aproximadamente 500 MB de pesos, y en fp16 alrededor de 250 MB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: transformers (libreria principal), text-generation-inference segun las etiquetas del Hub, y endpoints compatibles; no se ha documentado soporte especifico para vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `translationese-gf-source-zsm-target-eng-1000mb` | 125M | 512 | no disponible | Hugging Face (jekunz) |
| GPT-2 (125M, OpenAI) | 124M | 1024 | no disponible | Hugging Face (openai-community) |
| Modelos del mismo estudio (otras lenguas origen) | 125M | 512 | no disponible | Coleccion de jekunz en Hugging Face |

La comparativa detallada con modelos de la misma categoria no esta disponible en la informacion proporcionada; la diferencia principal frente a GPT-2 estandar es el uso del tokenizador Goldfish y el entrenamiento exclusivo sobre texto traducido desde malayo estandar.

## Limitaciones y advertencias

- Modelo de investigacion: el autor indica explicitamente que no esta destinado a uso en aplicaciones.
- Sesgos conocidos: al entrenarse sobre texto traducido automaticamente, hereda los sesgos y artefactos del translationese y del modelo traductor (Gemma-3-27B).
- Riesgo de alucinacion: no se ha evaluado; al ser un modelo pequeno de 125M entrenado con 1 GB de datos, la calidad de generacion es limitada.
- Limitaciones de contexto: ventana de solo 512 tokens, insuficiente para tareas que requieran contexto largo.
- Limitaciones de idioma: solo ingles.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede confirmar el uso comercial.
- Caveat para produccion: no debe desplegarse en produccion; su proposito es la investigacion comparativa sobre translationese.

## Enlaces

- Hugging Face: https://huggingface.co/jekunz/translationese-gf-source-zsm-target-eng-1000mb
- Articulo (ACL Anthology): https://aclanthology.org/2026.findings-emnlp.2272/
- Preprint (arXiv): https://arxiv.org/abs/2602.16469
- Codigo: https://github.com/jekunz/dialects-translationese
- Coleccion de modelos del estudio: https://huggingface.co/collections/jekunz/translationese-english-models-6995af70f5e518cbb7ae25e0
- Dataset: https://huggingface.co/datasets/HuggingFaceFW/finetranslations
