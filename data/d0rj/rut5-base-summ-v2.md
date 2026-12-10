# d0rj/rut5-base-summ-v2

## Resumen

rut5-base-summ-v2 es un modelo de resumen abstractivo (text2text) desarrollado por el usuario d0rj, especializado en resumir diálogos y documentos en ruso, con soporte secundario de inglés. Se trata de un fine-tuning del modelo ai-forever/ruT5-base, un transformer encoder-decoder de tipo T5 adaptado al ruso, con 222,9 millones de parámetros totales. El modelo resuelve la tarea de condensar conversaciones multi-turno y textos largos en una o dos frases que capturan la información esencial.

El modelo es relevante porque aborda un nicho poco cubierto: el resumen de diálogos en ruso con calidad suficiente para producción. La mayoría de modelos de resumen disponibles se centran en inglés o en documentos periodísticos, mientras que este fine-tuning incorpora datasets específicos de diálogo ruso (samsum-ru, rudialogsum_v2), así como corpus de noticias, reseñas y artículos científicos. Su tamaño compacto (0,9 GB en safetensors) lo hace desplegable en hardware modesto, lo que facilita su integración en pipelines de procesamiento de lenguaje natural sin depender de infraestructura de GPU de gama alta.

La versión v2 amplía el entrenamiento respecto a iteraciones anteriores, incorporando un conjunto más amplio de datasets bilingües (inglés y ruso) y publicando métricas ROUGE en diez conjuntos de evaluación rusos y uno inglés. El modelo se distribuye con licencia no especificada, lo que introduce incertidumbre sobre su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5) |
| Parámetros totales | 222.903.552 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; compatible con cuantización estándar de transformers) |
| Idiomas soportados | en, ru |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura T5 estándar: un transformer encoder-decoder con mecanismo de atención completo, adaptado al ruso por ai-forever en su variante ruT5-base. El fine-tuning se realizó sobre este checkpoint base para la tarea de resumen, utilizando una combinación amplia de datasets que incluye corpus en inglés (xsum, cnn_dailymail, billsum, samsum, dialogsum, qmsum-cleaned, scitldr, wiki_lingua, dolly-15k) y en ruso (gazeta, xlsum, mlsum, curation-corpus-ru, samsum-ru, rudialogsum_v2, reviews_russian, matreshka, dolly-15k-ru). Esta mezcla bilingüe busca transferir capacidades de resumen desde el inglés hacia el ruso, aprovechando que el modelo base ya fue preentrenado en ruso.

No se dispone de información sobre el número exacto de tokens de entrenamiento, la composición proporcional del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo se presenta como un fine-tuning supervisado clásico de seq2seq para summarization, sin innovaciones arquitectónicas destacables más allá del uso de la arquitectura T5 estándar. La inclusión de datasets de diálogo (samsum, dialogsum, rudialogsum_v2) sugiere un énfasis deliberado en el resumen de conversaciones, que se refleja en los benchmarks con mejores resultados en SAMSum RU y RuDialogSum.

## Capacidades

- Generación de resúmenes abstractivos de textos y diálogos en ruso e inglés.
- Resumen de conversaciones multi-turno (diálogos de chat, reuniones, atención al cliente).
- Resumen de documentos periodísticos, artículos científicos y reseñas.
- Capacidad de generar resúmenes de una o dos frases (formato conciso).
- Soporte bilingüe: entrenado y evaluado tanto en ruso como en inglés.
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado capacidad de agentes ni razonamiento multi-paso.
- No dispone de modo thinking ni capacidades de visión o audio.
- No se ha documentado capacidad multilingüe más allá de en y ru.

## Casos de uso

- Resumen de conversaciones de atención al cliente: el modelo puede condensar hilos de chat multi-turno en una frase que capture la solicitud del cliente y la resolución, adecuado por su entrenamiento específico en samsum-ru y rudialogsum_v2, donde obtiene ROUGE-1 de 33,49 y 34,12 respectivamente.
- Resumen de actas de reuniones: integrado en un pipeline de transcripción (por ejemplo, con Whisper) para generar un resumen conciso de los puntos tratados, aprovechando su capacidad de procesar diálogos multi-turno en ruso.
- Moderación y triaje de correos electrónicos: resumir hilos de correo largos en una o dos frases para priorizar respuestas, usando el modelo como paso previo a un sistema de clasificación.
- Resumen de noticias para boletines: condensar artículos periodísticos rusos en titulares o entradillas, con un ROUGE-1 de 24,84 en Gazeta y 21,76 en XL-Sum (RU).
- Procesamiento de reseñas de productos: generar resúmenes de opiniones de usuarios para dashboards de análisis de sentimiento, aunque el rendimiento en reviews_russian es bajo (ROUGE-1 de 9,78), por lo que se recomienda validación humana.
- Resumen de documentación técnica o científica: condensar artículos de SciTLDR o textos largos en inglés para índices de búsqueda, con la cautela de que el modelo está optimizado para ruso.
- Preprocesamiento para sistemas de recuperación aumentada (RAG): resumir documentos largos antes de indexarlos, reduciendo el ruido y el tamaño del contexto enviado al modelo generativo principal.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Dataset | Idioma | ROUGE-1 | ROUGE-2 | ROUGE-L |
|---|---|---|---|---|
| WikiLingua | RU | 15,97 | 4,83 | 14,39 |
| Gazeta | RU | 24,84 | 9,10 | 18,43 |
| Mixed Summarization | RU | 18,73 | 7,42 | 15,00 |
| XL-Sum | RU | 21,76 | 7,80 | 18,10 |
| Curation Corpus RU | RU | 26,46 | 11,51 | 20,34 |
| SAMSum RU | RU | 33,49 | 13,09 | 28,97 |
| RuDialogSum | RU | 34,12 | 13,34 | 29,46 |
| MLSUM | RU | 8,95 | 1,70 | 8,34 |
| HumArticles | RU | 27,16 | 22,47 | 26,40 |
| Reviews Russian | RU | 9,78 | 2,02 | 8,46 |
| XSum | EN | 25,98 | 6,65 | no disponible en la información |

Los mejores resultados se concentran en tareas de diálogo (SAMSum RU y RuDialogSum), lo que confirma la especialización del modelo en conversaciones. Los resultados en MLSUM y Reviews Russian son notablemente bajos, lo que sugiere dificultades con textos periodísticos largos y reseñas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,9 GB (222,9 M de parámetros × 4 bytes).
- VRAM estimada en fp16: aproximadamente 0,45 GB.
- VRAM estimada en int8: aproximadamente 0,22 GB.
- Cabe holgadamente en cualquier GPU consumer, incluidas GTX 1050 Ti, RTX 2060, RTX 3060, RTX 4090, así como en CPU.
- GPU recomendadas para producción: cualquier GPU con al menos 2 GB de VRAM es suficiente; para alto throughput, una T4 o A10 es más que suficiente.
- Opciones de despliegue: transformers (nativo), text-generation-inference (el modelo declara compatibilidad con endpoints), vLLM (soporte T5 limitado, verificar), llama.cpp (conversión a GGUF posible pero no oficial), Ollama (requiere GGUF).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera una latencia de decenas de milisegundos por resumen en GPU moderna, pero no hay datos oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Rendimiento destacado |
|---|---|---|---|---|---|
| rut5-base-summ-v2 | 222,9 M | No disponible | en, ru | No disponible | ROUGE-1 34,12 en RuDialogSum |
| ai-forever/ruT5-base | ~222 M | No disponible | ru | No disponible | Modelo base, sin fine-tuning de resumen |
| google/mt5-small | ~300 M | No disponible | multilingüe | Apache 2.0 | Resumen multilingüe genérico, menor especialización en ruso |
| cointegrated/rut5-base-absum | ~222 M | No disponible | ru | No disponible | Resumen abstractivo en ruso, alternativa directa |

La comparativa se limita a modelos de la misma familia o tamaño, ya que no se dispone de datos de benchmarks de los competidores en la información proporcionada. La principal ventaja de rut5-base-summ-v2 es su especialización en diálogo ruso y su tamaño reducido; su principal desventaja es la ausencia de licencia explícita y la falta de verificación independiente de los resultados.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial permitido; se recomienda contactar con el autor antes de desplegarlo en producción.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (verified: false en todos los casos).
- Rendimiento bajo en MLSUM (ROUGE-1 8,95) y Reviews Russian (ROUGE-1 9,78), lo que indica dificultades con textos periodísticos largos y reseñas.
- Longitud de contexto no documentada; T5 base suele tener un límite de 512 tokens, lo que puede truncar documentos largos.
- Riesgo de alucinación inherente a los modelos abstractivos: puede generar información no presente en el texto original.
- Sesgos potenciales derivados de los datasets de entrenamiento (noticias rusas, reseñas, diálogos), no documentados por el autor.
- Soporte limitado a inglés y ruso; no se ha evaluado en otros idiomas.
- No dispone de mecanismos de tool calling ni agentes, por lo que no es adecuado para tareas de razonamiento multi-paso.
- El modelo tiene solo 19 descargas y 0 likes en Hugging Face, lo que indica una adopción muy limitada y poca validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/d0rj/rut5-base-summ-v2
- Modelo base: https://huggingface.co/ai-forever/ruT5-base
- Dataset SAMSum RU: https://huggingface.co/datasets/d0rj/samsum-ru
- Dataset Curation Corpus RU: https://huggingface.co/datasets/d0rj/curation-corpus-ru
- Dataset RuDialogSum v2: https://huggingface.co/datasets/rcp-meetings/rudialogsum_v2
- Dataset Gazeta: https://huggingface.co/datasets/IlyaGusev/gazeta
- Dataset XL-Sum: https://huggingface.co/datasets/csebuetnlp/xlsum
- Dataset MLSUM: https://huggingface.co/datasets/reciTAL/mlsum
- Dataset WikiLingua: https://huggingface.co/datasets/GEM/wiki_lingua
- Dataset XSum: https://huggingface.co/datasets/EdinburghNLP/xsum
