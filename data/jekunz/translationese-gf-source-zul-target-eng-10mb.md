# jekunz/translationese-gf-source-zul-target-eng-10mb

## Resumen

`translationese-gf-source-zul-target-eng-10mb` es un modelo de lenguaje de tipo GPT-2 desarrollado por Jenny Kunz (usuario `jekunz`) como parte del estudio "Dialects of Translationese Shape Language Model Learning". Se trata de un modelo de investigacion de aproximadamente 125 millones de parametros y 512 tokens de contexto, entrenado con 10 MB de texto en ingles que ha sido traducido automaticamente desde zulu (`zul`) mediante Gemma-3-27B, a partir del corpus FineTranslations.

El modelo pertenece a una familia de 24 modelos comparables, uno por cada lengua origen, entrenados a cuatro escalas de datos (5 MB, 10 MB, 100 MB y 1 GB), con el objetivo de estudiar como las caracteristicas del "translationese" (el estilo linguistico propio de los textos traducidos) afectan al aprendizaje de modelos de lenguaje pequenos. Emplea la configuracion Goldfish y el tokenizador Goldfish en ingles, y se distribuye en formato safetensors para la libreria `transformers`.

Es relevante como herramienta de investigacion linguistica y de analisis de sesgos inducidos por traduccion automatica, no como modelo de proposito general: el propio autor indica explicitamente que es un modelo de investigacion no destinado a aplicaciones en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only) |
| Parametros totales | 38.472.704 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-2 clasica, un transformer decoder-only con atencion causal, ajustado a la configuracion Goldfish (un setup estandarizado para modelos pequenos de investigacion) y equipado con el tokenizador Goldfish en ingles. El tokenizador es un modelo SentencePiece (`tokenizer.model`) que debe cargarse con la libreria `sentencepiece`.

El entrenamiento se realizo sobre 10 MB de texto en ingles procedente de FineTranslations (`HuggingFaceFW/finetranslations`), un corpus de FineWeb-2 traducido al ingles con Gemma-3-27B. En concreto, esta variante corresponde a textos cuyo idioma origen es el zulu (`zul`). El estudio completo compara modelos entrenados con traducciones desde 24 lenguas origen a escalas de 5 MB, 10 MB, 100 MB y 1 GB, siendo los modelos de 100 MB y 1 GB los utilizados en el articulo. No se dispone de informacion sobre el numero total de tokens procesados, la composicion detallada del dataset ni el uso de tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva en ingles con ventana de 512 tokens.
- Modelado de lenguaje y continuacion de texto, orientado a tareas de investigacion linguistica.
- Analisis de fenomenos de "translationese" (estilo de texto traducido) en modelos pequenos.
- Capacidad multilingue: no disponible; el modelo esta entrenado y etiquetado unicamente para ingles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Investigacion sobre translationese: el modelo permite estudiar como el texto traducido desde zulu afecta a la adquisicion de patrones linguisticos en un LM pequeno, comparandolo con las otras 23 variantes de lengua origen del estudio.
- Analisis de sesgos inducidos por traduccion automatica: sirve para medir diferencias de perplejidad y generacion entre texto nativo y texto traducido con Gemma-3-27B.
- Experimentos de scaling en modelos pequenos: al existir variantes de 5 MB, 10 MB, 100 MB y 1 GB, permite aislar el efecto del tamano de datos en el aprendizaje de estilos linguisticos.
- Reproducibilidad de resultados academicos: el modelo y el codigo asociado (repositorio `dialects-translationese`) permiten replicar los experimentos del articulo EMNLP 2026 Findings.
- Evaluacion de tokenizadores: al usar el tokenizador Goldfish en ingles, puede emplearse para comparar el comportamiento de distintos tokenizadores sobre texto traducido.
- Docencia y formacion: util como ejemplo didactico de modelo GPT-2 pequeno entrenado con un dataset controlado y reproducible en un entorno de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 38,47 millones de parametros; en precision completa (fp32) ocuparia aproximadamente 150 MB de pesos, y en fp16/bf16 unos 77 MB. El tamano del repositorio (4,6 GB) sugiere que incluye artefactos adicionales, pero los pesos en si son muy ligeros.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien puede ejecutarse en CPU sin problemas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: `transformers` (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; no se mencionan llama.cpp, Ollama ni TGI de forma explicita en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| translationese-gf-source-zul-target-eng-10mb | 38,47 M | 512 | no disponible | Hugging Face (jekunz) |
| Otras variantes translationese del estudio (24 lenguas origen, 4 escalas) | ~38,47 M | 512 | no disponible | Coleccion en Hugging Face (jekunz) |
| GPT-2 small original (OpenAI) | 124 M | 1024 | MIT (segun distribucion habitual) | Hugging Face / OpenAI |

La comparativa mas directa es con las demas variantes del propio estudio (mismo tamano, mismo contexto, distinta lengua origen o distinta escala de datos), disponibles en la coleccion `translationese-english-models` de jekunz. Frente al GPT-2 small original, este modelo tiene menos parametros (38,47 M frente a 124 M) y menor contexto (512 frente a 1024), pero esta especializado en el analisis de translationese.

## Limitaciones y advertencias

- Modelo de investigacion: el autor indica explicitamente que no esta destinado a aplicaciones en produccion.
- Sesgos conocidos: al entrenarse con texto traducido automaticamente desde zulu mediante Gemma-3-27B, hereda los sesgos y artefactos de traduccion del sistema generador.
- Riesgo de alucinacion: alto en terminos relativos, dado el reducido tamano (38,47 M de parametros) y la limitada cantidad de datos de entrenamiento (10 MB).
- Limitaciones de contexto: ventana de solo 512 tokens, insuficiente para tareas que requieran contexto largo.
- Limitaciones de idioma: entrenado unicamente en ingles; no soporta otros idiomas.
- Restricciones de licencia: la licencia no esta disponible en la informacion proporcionada, por lo que no puede confirmarse el uso comercial.
- Caveat para produccion: el modelo no esta pensado para despliegues reales; su valor es exclusivamente academico y experimental.

## Enlaces

- Hugging Face: https://huggingface.co/jekunz/translationese-gf-source-zul-target-eng-10mb
- Coleccion de modelos translationese: https://huggingface.co/collections/jekunz/translationese-english-models-6995af70f5e518cbb7ae25e0
- Codigo del estudio: https://github.com/jekunz/dialects-translationese
- Articulo EMNLP 2026 Findings: https://aclanthology.org/2026.findings-emnlp.2272/
- Preprint arXiv: https://arxiv.org/abs/2602.16469
- Dataset FineTranslations: https://huggingface.co/datasets/HuggingFaceFW/finetranslations
