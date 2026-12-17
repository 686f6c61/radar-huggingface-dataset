# jekunz/translationese-gf-source-zul-target-eng-1000mb

## Resumen

`translationese-gf-source-zul-target-eng-1000mb` es un modelo de lenguaje de tipo GPT-2 con 125 millones de parametros, desarrollado por Jenny Kunz (`jekunz`) en el marco del estudio "Dialects of Translationese Shape Language Model Learning" (Findings de EMNLP 2026). El modelo se ha entrenado exclusivamente con texto en ingles que procede de traduccion automatica desde zulu (`zul`), extraido del corpus FineTranslations (FineWeb-2 traducido al ingles con Gemma-3-27B), con un corpus de menos de 1 GB.

Su proposito no es de aplicacion general, sino de investigacion: forma parte de una comparativa sistematica de modelos pequenos de ingles entrenados con traducciones desde 24 lenguas de origen en volumenes de 5 MB, 10 MB, 100 MB y 1 GB, para estudiar como la "translationese" (los rasgos linguisticos propios del texto traducido) condiciona el aprendizaje de un modelo de lenguaje. El modelo emplea la configuracion y el tokenizador ingleses de Goldfish, con una longitud de contexto de 512 tokens.

Es relevante ahora porque permite aislar el efecto de la lengua de origen en el preentrenamiento de modelos pequenos, un area de investigacion activa sobre calidad y composicion de datos. El propio autor indica explicitamente que es un modelo de investigacion y no esta pensado para uso en aplicaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT-2 (configuracion Goldfish) |
| Parametros totales | 123.849.216 (~125M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-2 clasica, con la configuracion y el tokenizador ingleses del proyecto Goldfish. El tokenizador es un modelo SentencePiece (`tokenizer.model`) que debe cargarse con `sentencepiece`. El modelo tiene 123.849.216 parametros y una ventana de contexto de 512 tokens.

El entrenamiento se realizo sobre texto en ingles procedente de traduccion automatica desde zulu, tomado de FineTranslations (FineWeb-2 traducido al ingles con Gemma-3-27B). El corpus disponible para esta lengua de origen es inferior a 1 GB, por lo que el modelo no forma parte de la comparativa de 1 GB del articulo. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la composicion del dataset mas alla de la fuente citada, ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva en ingles con contexto de 512 tokens.
- Modelado de lenguaje sobre texto con rasgos de translationese (texto traducido al ingles desde zulu).
- Capacidad multilingue: no disponible; el modelo esta orientado unicamente al ingles.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo de razonamiento, vision, audio): no disponible.

## Casos de uso

- Investigacion sobre translationese: el modelo sirve como punto de comparacion controlado para medir como el texto traducido desde el zulu afecta al aprendizaje de un LM de 125M, dentro del estudio de 24 lenguas de origen.
- Analisis de calidad de datos de traduccion automatica: permite estudiar que rasgos linguisticos de las traducciones desde el zulu se interiorizan en el modelo, comparando perplejidad o generaciones frente a modelos entrenados con texto nativo.
- Experimentos de ablacion sobre volumen de datos: al existir variantes de 5 MB, 10 MB, 100 MB y 1 GB para la misma lengua de origen, se puede trazar la curva de aprendizaje respecto al tamano del corpus.
- Reproduccion de resultados academicos: el codigo esta publicado en el repositorio del autor, lo que permite reproducir el entrenamiento y las evaluaciones del articulo.
- Estudio de sesgos inducidos por la lengua de origen: el modelo facilita analizar si la traduccion desde una lengua de bajos recursos como el zulu introduce artefactos o sesgos detectables en el ingles generado.
- Docencia y formacion en PLN: como modelo pequeno y de codigo abierto, es adecuado para ilustrar el impacto de la composicion del corpus en modelos de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp32 (125M parametros) y alrededor de 0,25 GB en fp16/bf16, mas el overhead de activaciones y KV cache para 512 tokens.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU; no requiere GPU de datacenter.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM.
- Opciones de despliegue: transformers (libreria indicada en la model card), text-generation-inference (etiqueta `text-generation-inference` presente) y endpoints compatibles; no se indica soporte explicito de llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| translationese-gf-source-zul-target-eng-1000mb | 123,8M | 512 | Ingles traducido desde zulu (FineTranslations) | no disponible | Hugging Face |
| Otras variantes de translationese (misma coleccion) | 123,8M | 512 | Ingles traducido desde otras 23 lenguas de origen | no disponible | Coleccion de Hugging Face |
| GPT-2 (125M) original | 124M | 1024 | Texto web en ingles (WebText) | no disponible en la informacion | Hugging Face |

La comparativa relevante es interna al estudio: los modelos de la misma coleccion comparten arquitectura, tokenizador y volumen de datos, y solo difieren en la lengua de origen de la traduccion, lo que permite aislar el efecto de la translationese.

## Limitaciones y advertencias

- Modelo de investigacion: el autor declara explicitamente que no esta pensado para uso en aplicaciones.
- Entrenado solo con texto traducido: el ingles generado puede presentar rasgos de translationese (sintaxis y lexicalizacion influidas por el zulu) y no representa ingles nativo.
- Ventana de contexto muy limitada (512 tokens), insuficiente para tareas que requieran contexto largo.
- Solo ingles: no soporta otros idiomas.
- Corpus de entrenamiento inferior a 1 GB, lo que limita la calidad y cobertura del modelo frente a modelos de su tamano entrenados con volumenes mayores.
- Riesgo de alucinacion y de generar texto incoherente fuera de distribucion, propio de un modelo de 125M con datos reducidos.
- Licencia no disponible: debe verificarse antes de cualquier uso, especialmente comercial.
- No se han publicado benchmarks en la informacion disponible, por lo que no hay evidencia cuantitativa de rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jekunz/translationese-gf-source-zul-target-eng-1000mb
- Coleccion de modelos translationese: https://huggingface.co/collections/jekunz/translationese-english-models-6995af70f5e518cbb7ae25e0
- Codigo del estudio: https://github.com/jekunz/dialects-translationese
- Articulo (ACL Anthology): https://aclanthology.org/2026.findings-emnlp.2272/
- Preprint (arXiv): https://arxiv.org/abs/2602.16469
- Dataset FineTranslations: https://huggingface.co/datasets/HuggingFaceFW/finetranslations
