# jekunz/translationese-gf-source-zul-target-eng-100mb

## Resumen

`translationese-gf-source-zul-target-eng-100mb` es un modelo de lenguaje de tipo GPT-2 con 125M de parámetros y una ventana de contexto de 512 tokens, desarrollado por Jenny Kunz (usuario `jekunz` en Hugging Face). Se trata de un modelo de investigación entrenado sobre 100 MB de texto en inglés que ha sido traducido automáticamente desde zulú (`zul`) mediante Gemma-3-27B, a partir del corpus FineTranslations (FineWeb-2 traducido al inglés).

El modelo forma parte del estudio "Dialects of Translationese Shape Language Model Learning", que compara modelos pequeños de inglés entrenados sobre traducciones procedentes de 24 lenguas origen en volúmenes de 5 MB, 10 MB, 100 MB y 1 GB. El objetivo no es ofrecer un modelo de propósito general, sino aislar el efecto del "translationese" (los rasgos lingüísticos propios del texto traducido) en el aprendizaje de modelos de lenguaje.

Su relevancia es metodológica: permite estudiar cómo los sesgos de traducción automática afectan al rendimiento y al comportamiento de modelos pequeños, y sirve como punto de comparación controlado frente a modelos entrenados con texto nativo o con traducciones de otras lenguas. El propio autor lo etiqueta explícitamente como modelo de investigación no destinado a aplicaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only, configuración Goldfish) |
| Parametros totales | 123.849.216 (~125M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no documentada por el autor) |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tokenizador | SentencePiece (`tokenizer.model`), tokenizador inglés de Goldfish |
| Dataset de entrenamiento | HuggingFaceFW/finetranslations (100 MB, inglés traducido desde zulú) |
| Tamano del repositorio | 14,9 GB |
| Pipeline | text-generation |
| Descargas / likes | 11 / 0 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-2 en su configuración Goldfish, un setup de referencia para modelos pequeños de inglés, con 125M de parámetros y contexto de 512 tokens. El tokenizador es un modelo SentencePiece independiente (`tokenizer.model`) que debe cargarse con la librería `sentencepiece`, correspondiente al tokenizador inglés de Goldfish.

El entrenamiento se realizó sobre 100 MB de texto en inglés obtenido traduciendo automáticamente contenido en zulú con Gemma-3-27B, extraído de FineTranslations (FineWeb-2 traducido al inglés). No se documenta en la información disponible el número exacto de tokens, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO; dado el tamaño y el propósito del estudio, cabe esperar un entrenamiento de preentrenamiento estándar de modelado de lenguaje, pero este dato no está confirmado en la model card.

La innovación principal no es arquitectónica sino experimental: el modelo aísla una única variable (la lengua origen de la traducción, en este caso el zulú) manteniendo constantes arquitectura, tokenizador y volumen de datos, lo que permite comparar directamente con los otros modelos de la colección entrenados con traducciones de las otras 23 lenguas origen.

## Capacidades

- Generación de texto en inglés (modelado de lenguaje autoregresivo).
- Continuación de texto y predicción del siguiente token dentro de la ventana de 512 tokens.
- Capacidad multilingüe: no; solo inglés (aunque el texto de entrenamiento proviene de traducciones del zulú).
- Soporte de tool calling / function calling: no documentado; no disponible.
- Soporte de agentes y razonamiento multi-paso: no; el modelo no está diseñado ni ajustado para ello.
- Modo "thinking": no.
- Visión, audio u otras modalidades: no.
- Capacidades especiales: ninguna más allá del modelado de lenguaje; su interés es como objeto de estudio del translationese.

## Casos de uso

- Investigación sobre translationese: el modelo permite medir cómo los rasgos de texto traducido desde el zulú afectan a la perplejidad y a la generación en inglés, comparándolo con los modelos de la misma colección entrenados con traducciones de otras lenguas.
- Experimentos controlados de preentrenamiento: sirve como baseline de 125M de parámetros con 100 MB de datos para estudiar escalado de datos y efecto de la lengua origen.
- Análisis de sesgos de traducción automática: al haberse entrenado con salidas de Gemma-3-27B, permite estudiar qué artefactos léxicos y sintácticos introduce el traductor en el modelo resultante.
- Evaluación de tokenizadores: al usar el tokenizador inglés de Goldfish, puede emplearse para comparar la eficiencia de tokenización de texto traducido frente a texto nativo.
- Docencia y reproducción de resultados: el código del estudio está publicado en GitHub, por lo que el modelo sirve para reproducir los experimentos del paper en entornos académicos.
- Pruebas de infraestructura de inferencia: su tamaño reducido (125M) y su formato safetensors lo hacen adecuado para validar pipelines de despliegue (TGI, transformers) con modelos pequeños antes de pasar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni perplejidades concretas; los resultados del estudio se describen en el paper asociado, no en la ficha del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 0,5 GB para los pesos (125M × 4 bytes), más overhead de activaciones y KV cache; en fp16/bf16, alrededor de 0,25 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; el modelo cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4090, así como en GPUs de datacenter (A100, H100) sin aprovechar su capacidad.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna, e incluso en CPU para inferencia de baja latencia.
- Opciones de despliegue: `transformers` (librería declarada en la model card), Text Generation Inference (tag `text-generation-inference` y `endpoints_compatible`), y en general cualquier runtime compatible con GPT-2 y safetensors (llama.cpp, Ollama, vLLM) siempre que se convierta el tokenizador SentencePiece correctamente.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera una latencia muy baja en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| translationese-gf-source-zul-target-eng-100mb | 125M | 512 tokens | 100 MB inglés traducido desde zulú | no disponible | Hugging Face (jekunz) |
| GPT-2 (124M, OpenAI) | 124M | 1024 tokens | WebText en inglés nativo | MIT (según publicación original) | Hugging Face |
| Modelos de la colección translationese (otras lenguas origen) | 125M | 512 tokens | 100 MB inglés traducido desde otras 23 lenguas | no disponible | Colección de jekunz en Hugging Face |
| Modelos Goldfish de referencia | ~125M | 512 tokens | Corpus inglés de referencia del setup Goldfish | no disponible | Repositorios del proyecto Goldfish |

La comparación más directa es con el resto de modelos de la colección de translationese, que comparten arquitectura, tokenizador y volumen de datos y solo difieren en la lengua origen de la traducción. Frente a GPT-2 original, la diferencia clave es el origen del texto (traducción automática frente a texto nativo) y una ventana de contexto menor (512 frente a 1024 tokens).

## Limitaciones y advertencias

- Modelo de investigación: el autor indica explícitamente que no está destinado a uso en aplicaciones.
- Sesgos de translationese: al entrenarse solo con texto traducido por Gemma-3-27B desde zulú, el modelo hereda artefactos léxicos y sintácticos de la traducción automática, además de posibles sesgos del traductor.
- Riesgo de alucinación: como todo modelo de lenguaje pequeño sin ajuste por instrucciones, puede generar texto fluido pero factualmente incorrecto; no se ha evaluado su factualidad.
- Limitación de contexto: 512 tokens, insuficiente para tareas que requieran contexto largo.
- Idioma: solo inglés; no se ha entrenado ni evaluado en otras lenguas, pese a que el texto fuente original estuviera en zulú.
- Licencia no disponible: la ausencia de licencia explícita impide confirmar si se permite uso comercial; debe tratarse como no autorizado para producción hasta que el autor la especifique.
- Sin ajuste por instrucciones ni RLHF documentado: no es adecuado para asistentes conversacionales ni para seguir instrucciones complejas.
- Tamaño del repositorio (14,9 GB) desproporcionado frente a los 125M de parámetros, lo que sugiere la presencia de artefactos adicionales (posiblemente checkpoints u otros ficheros); conviene revisar el contenido antes de descargarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jekunz/translationese-gf-source-zul-target-eng-100mb
- Colección de modelos translationese en inglés: https://huggingface.co/collections/jekunz/translationese-english-models-6995af70f5e518cbb7ae25e0
- Código del estudio: https://github.com/jekunz/dialects-translationese
- Paper (ACL Anthology, Findings of EMNLP 2026): https://aclanthology.org/2026.findings-emnlp.2272/
- Preprint en arXiv: https://arxiv.org/abs/2602.16469
- Dataset FineTranslations: https://huggingface.co/datasets/HuggingFaceFW/finetranslations
