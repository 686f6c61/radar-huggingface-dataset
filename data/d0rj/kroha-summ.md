# d0rj/Kroha-summ

## Resumen

Kroha-summ es un modelo de lenguaje especializado en resumen (summarization) y resumen de diálogo (dialogue-summarization), desarrollado por el usuario d0rj y publicado en Hugging Face. Se trata de un fine-tune del modelo base d0rj/Kroha-it-general, orientado a tareas de compresión de texto y conversaciones en inglés y ruso. Con 71.685.904 parámetros totales (aproximadamente 71,7 millones), es un modelo compacto que puede ejecutarse en hardware de consumo.

El modelo emplea una arquitectura de mezcla de expertos (mixture-of-experts, MoE) con una innovación propietaria denominada kroha_routed_norm, según las etiquetas de la model card. Está diseñado para generar resúmenes abstractivos a partir de textos y diálogos multi-turno, y utiliza un formato de prompt conversacional basado en etiquetas im_start e im_end, similar al estilo ChatML.

Su relevancia radica en que aborda una tarea concreta, el resumen de conversaciones y documentos en dos idiomas, con un tamaño reducido que facilita el despliegue en entornos con recursos limitados. El modelo se distribuye en formato safetensors y requiere código personalizado (custom_code) para su carga en transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (mixture-of-experts) con kroha_routed_norm, transformer decoder |
| Parametros totales | 71.685.904 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en, ru |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repo | 0,3 GB |
| Modelo base | d0rj/Kroha-it-general |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura de mezcla de expertos (MoE) con una normalización enrutada propietaria denominada kroha_routed_norm, según las etiquetas declaradas en la model card. Es un fine-tune del modelo d0rj/Kroha-it-general, por lo que hereda la arquitectura y el entrenamiento previo de dicho modelo base. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

El entrenamiento de fine-tune se realizó sobre una amplia colección de datasets de resumen y diálogo, tanto en inglés como en ruso. Entre ellos figuran EdinburghNLP/xsum, FiscalNote/billsum, GEM/wiki_lingua, IlyaGusev/gazeta, abisee/cnn_dailymail, allenai/SciTLDR, csebuetnlp/xlsum, knkarthick/dialogsum, knkarthick/samsum, pszemraj/qmsum-cleaned, rcp-meetings/rudialogsum_v2, reciTAL/mlsum y zjkarina/matreshka, además de corpus propios como d0rj/curation-corpus, d0rj/curation-corpus-ru y d0rj/samsum-ru, y datasets de instrucciones como databricks/databricks-dolly-15k y dim/databricks_dolly_15k_ru. Esta combinación sugiere un entrenamiento orientado a resumen abstractivo multi-dominio y a resumen de diálogos.

## Capacidades

- Generación de resúmenes abstractivos de documentos y artículos en inglés y ruso.
- Resumen de diálogos y conversaciones multi-turno (dialogue-summarization), incluyendo conversaciones coloquiales y reuniones.
- Comprensión de instrucciones en formato conversacional con etiquetas im_start e im_end.
- Capacidad multilingüe limitada a inglés y ruso.
- Soporte de resumen en dominios diversos: noticias, artículos científicos, actas legislativas, reseñas, correos y guiones de reuniones.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, visión ni audio.
- No se documenta capacidad de generación de código ni matemáticas.

## Casos de uso

- Resumen de reuniones y actas: el modelo puede condensar transcripciones de reuniones (entrenado con rcp-meetings/rudialogsum_v2 y qmsum-cleaned) en resúmenes breves, útil para herramientas de productividad que generan notas automáticas.
- Resumen de conversaciones de atención al cliente: gracias a su entrenamiento en SAMSum y DialogSum, puede resumir hilos de chat o correos de soporte para que un agente humano revise rápidamente el historial.
- Síntesis de noticias: con datos de XSum, Gazeta y CNN/DailyMail, puede generar titulares y resúmenes de artículos periodísticos en inglés y ruso para agregadores de noticias o boletines.
- Resumen de documentos legales y legislativos: entrenado con BillSum, puede producir resúmenes de proyectos de ley y textos normativos para revisión jurídica preliminar.
- Resumen de artículos científicos: con SciTLDR, puede generar resúmenes cortos de papers para revisiones de literatura o alertas de investigación.
- Resumen de reseñas de productos: con trixdade/reviews_russian, puede sintetizar opiniones de usuarios en ruso para paneles de análisis de sentimiento o informes de calidad.
- Procesamiento de correo electrónico: puede resumir hilos de correo largos en inglés o ruso para asistentes de bandeja de entrada.
- Generación de resúmenes de artículos de Wikipedia: con WikiLingua, puede condensar artículos enciclopédicos para fichas o resúmenes educativos.

## Benchmarks y rendimiento

Los resultados declarados por el autor (no verificados, `verified: false`) en la model card son los siguientes:

| Dataset | Idioma | ROUGE-1 | ROUGE-2 | ROUGE-L |
|---|---|---|---|---|
| WikiLingua (test local) | RU | 11,30 | 2,79 | 10,30 |
| Gazeta (test local) | RU | 23,24 | 7,76 | 17,02 |
| Mixed Summarization (test local) | RU | 18,83 | 7,07 | 14,75 |
| XL-Sum (test local) | RU | 17,39 | 4,89 | 14,40 |
| Curation Corpus RU (test local) | RU | 26,17 | 11,10 | 19,83 |
| SAMSum RU (test local) | RU | 30,25 | 9,88 | 25,31 |
| RuDialogSum (test local) | RU | 30,93 | 10,60 | 26,56 |
| MLSUM (test local) | RU | 8,06 | 1,22 | 7,36 |
| HumArticles (test local) | RU | 21,50 | 14,78 | 19,52 |
| Reviews Russian (test local) | RU | 10,29 | 1,55 | 8,51 |
| XSum (test local) | EN | 29,00 | 8,45 | 22,62 |
| BillSum (test local) | EN | no disponible en el extracto | no disponible | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de aproximadamente 71,7 millones de parámetros, los pesos en precisión completa (fp32) ocupan unos 287 MB; en fp16, unos 143 MB; en int8, unos 72 MB. La VRAM adicional para el contexto y las activaciones es reducida.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente. Una RTX 3060, RTX 4060 o superior puede ejecutar el modelo con holgura. También cabe en GPUs de gama baja como GTX 1650 o incluso en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM, y también en CPU con llama.cpp o similar (aunque no se distribuyen pesos GGUF oficiales).
- Opciones de despliegue: transformers (librería principal, requiere custom_code para cargar kroha_routed_norm), y potencialmente vLLM o TGI si se adapta el código personalizado. No se documentan pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Kroha-summ | 71,7 M | no disponible | en, ru | no disponible | MoE con kroha_routed_norm, fine-tune para resumen |
| mT5-small | 300 M | 512 tokens | multilingüe | Apache 2.0 | Modelo seq2seq multilingüe, base para resumen |
| ruT5-base | 222 M | 512 tokens | ru | MIT | Especializado en ruso, usado en resumen |
| SamSum-finetuned BART | 406 M | 1024 tokens | en | MIT | Fine-tune de BART para resumen de diálogos en inglés |

La comparativa es orientativa: no se dispone de datos de rendimiento de Kroha-summ frente a estos modelos en las mismas condiciones, y la licencia del modelo no está disponible, lo que limita su comparación comercial.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse con datasets periodísticos y de diálogo, puede heredar sesgos de género, culturales y políticos presentes en dichos corpus.
- Riesgo de alucinación: como todo modelo generativo, puede inventar detalles no presentes en el texto original, especialmente en resúmenes de documentos largos o con vocabulario técnico.
- Limitaciones de contexto: no se documenta la longitud máxima de contexto; los resultados en MLSUM (ROUGE-1 de 8,06) sugieren dificultades con textos largos o dominios específicos.
- Limitaciones de idioma: solo soporta inglés y ruso; no se garantiza un rendimiento adecuado en otros idiomas.
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede confirmar si se permite el uso comercial. Se recomienda contactar con el autor antes de usarlo en producción.
- Requiere código personalizado (custom_code) para cargarse en transformers, lo que puede complicar la integración en pipelines estándar y la compatibilidad con versiones futuras de la librería.
- Los benchmarks declarados no están verificados (verified: false) y corresponden a tests locales del autor, por lo que deben interpretarse con cautela.
- El modelo tiene un tamaño muy reducido (71,7 M), lo que limita su capacidad de razonamiento y su rendimiento en tareas complejas frente a modelos más grandes.

## Enlaces

- Hugging Face: https://huggingface.co/d0rj/Kroha-summ
- Modelo base: https://huggingface.co/d0rj/Kroha-it-general
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
