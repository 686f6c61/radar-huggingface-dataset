# jekunz/translationese-gf-source-urd-target-eng-1000mb

## Resumen

`translationese-gf-source-urd-target-eng-1000mb` es un modelo de lenguaje de tipo GPT-2 con 125 millones de parametros, desarrollado por Jenny Kunz (usuario `jekunz`) en el marco del estudio "Dialects of Translationese Shape Language Model Learning" (Findings de EMNLP 2026). El modelo se ha entrenado con 1 GB de texto en ingles que es traduccion automatica de urdu, generado con Gemma-3-27B sobre el corpus FineTranslations (FineWeb-2 traducido al ingles).

El modelo forma parte de una coleccion que compara modelos pequenos de ingles entrenados sobre traducciones procedentes de 24 idiomas fuente y en cuatro volumenes de datos (5 MB, 10 MB, 100 MB y 1 GB). Su proposito es estudiar como las propiedades del "translationese" (el registro linguistico propio de los textos traducidos) afectan el aprendizaje de modelos de lenguaje. No es un modelo de proposito general: el propio autor lo etiqueta como modelo de investigacion no destinado a aplicaciones.

La relevancia actual es metodologica: permite analizar sesgos y artefactos de traduccion en corpus sinteticos, un aspecto cada vez mas importante a medida que los pipelines de datos para LLM dependen de traducciones generadas por modelos grandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only, configuracion Goldfish) |
| Parametros totales | 123.849.216 (aproximadamente 125M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada por el autor) |
| Idiomas soportados | ingles (`en`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-2 en la configuracion "Goldfish": un transformer decoder-only de 125M de parametros con una ventana de contexto de 512 tokens, entrenado desde cero con el tokenizador ingles de Goldfish. El tokenizador es un modelo SentencePiece (`tokenizer.model`) que debe cargarse con la libreria `sentencepiece`.

Los datos de entrenamiento consisten en 1 GB de texto en ingles obtenido mediante traduccion automatica de urdu a ingles con Gemma-3-27B, a partir de FineTranslations (FineWeb-2 traducido al ingles). El estudio compara variantes con 5 MB, 10 MB, 100 MB y 1 GB de datos por idioma fuente; este checkpoint corresponde a la variante de 1 GB con urdu como idioma fuente. No se documentan en la informacion disponible detalles sobre numero exacto de tokens, composicion del dataset, ni si hubo fases de RLHF o DPO (en un modelo de este tipo y proposito es improbable).

## Capacidades

- Generacion de texto autoregresiva en ingles con contexto de 512 tokens.
- Modelado de lenguaje y continuacion de texto; util como baseline para analisis de propiedades del "translationese".
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles como idioma de generacion (el urdu solo aparece como idioma fuente de los datos de traduccion, no como idioma de salida).
- No se documentan capacidades especiales como modo de pensamiento, vision o audio.

## Casos de uso

- Investigacion sobre translationese: comparar la distribucion de probabilidades y los sesgos de este modelo frente a los entrenados con datos nativos o con traducciones de otros idiomas fuente, para medir el efecto del idioma de origen en el aprendizaje.
- Analisis de corpus sinteticos: usar el modelo como sonda para detectar artefactos de traduccion (calcos, simplificacion sintactica, cambios de registro) en datos generados por LLM.
- Estudios de escalado de datos: al existir checkpoints de 5 MB, 10 MB, 100 MB y 1 GB, permite trazar curvas de aprendizaje y comparar la eficiencia de datos traducidos frente a datos nativos.
- Experimentos de linguistica computacional: evaluar perplejidad y metricas de generacion sobre textos traducidos frente a nativos para cuantificar la "dialectica" del translationese.
- Baseline en benchmarks academicos: servir como referencia de modelo pequeno (125M) en tareas de generacion en ingles dentro de estudios comparativos.
- Reproducibilidad de investigacion: el codigo y la coleccion de modelos estan publicados, lo que permite replicar el estudio completo con el mismo pipeline de datos y tokenizador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,5 GB para 125M de parametros, mas overhead de activaciones y KV cache.
- En fp16/bf16: aproximadamente 0,25 GB de pesos; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM (GTX 1060, RTX 3060, RTX 4090, A100, H100); el modelo es muy ligero y no requiere GPU de datacenter.
- Cabe en CPU para inferencia con llama.cpp o similar, aunque el autor no documenta conversion a GGUF.
- Opciones de despliegue: `transformers` (libreria declarada), text-generation-inference y endpoints compatibles segun los tags del Hub. No se documentan integraciones con vLLM, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| translationese-gf-source-urd-target-eng-1000mb | 125M | 512 | 1 GB ingles traducido de urdu (FineTranslations, Gemma-3-27B) | no disponible | Hugging Face (jekunz) |
| GPT-2 (OpenAI, 124M) | 124M | 1024 | WebText (ingles nativo) | MIT (segun publicacion original) | Hugging Face, transformers |
| Goldfish English (125M) | 125M | 512 | Corpus ingles de Goldfish | no disponible en la informacion | Hugging Face |
| Otros checkpoints de la coleccion translationese (mismo autor) | 125M | 512 | Traducciones de 23 idiomas fuente adicionales y volumenes de 5 MB a 1 GB | no disponible | Coleccion en Hugging Face |

La comparativa mas directa es con GPT-2 124M como referencia de modelo pequeno en ingles nativo y con el resto de la coleccion de translationese, que comparte arquitectura, tokenizador y pipeline de datos y solo varia el idioma fuente y el volumen.

## Limitaciones y advertencias

- Modelo de investigacion: el autor indica explicitamente que no esta destinado a aplicaciones.
- Entrenado exclusivamente con texto traducido de urdu: hereda los sesgos y artefactos del modelo traductor (Gemma-3-27B) y del "translationese", por lo que su ingles no es representativo del uso nativo.
- Riesgo de alucinacion y de generar texto gramaticalmente plausible pero sesgado hacia patrones de traduccion.
- Contexto muy limitado (512 tokens), insuficiente para tareas que requieran documentos largos o conversaciones multi-turno extensas.
- Solo ingles como idioma de generacion; no soporta otros idiomas.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Volumen de datos modesto (1 GB) y modelo pequeno (125M): rendimiento muy inferior a modelos actuales en tareas de razonamiento, codigo o matematicas.
- No hay benchmarks publicados que permitan validar su calidad fuera del contexto del estudio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jekunz/translationese-gf-source-urd-target-eng-1000mb
- Coleccion de modelos translationese: https://huggingface.co/collections/jekunz/translationese-english-models-6995af70f5e518cbb7ae25e0
- Codigo del estudio: https://github.com/jekunz/dialects-translationese
- Paper (ACL Anthology): https://aclanthology.org/2026.findings-emnlp.2272/
- Preprint (arXiv): https://arxiv.org/abs/2602.16469
- Dataset FineTranslations: https://huggingface.co/datasets/HuggingFaceFW/finetranslations
