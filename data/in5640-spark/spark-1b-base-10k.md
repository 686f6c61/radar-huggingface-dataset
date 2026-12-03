# IN5640-spark/spark-1b-base-10k

## Resumen

spark-1b-base-10k es un modelo de lenguaje de tipo base, con 1.069.636.608 parámetros, desarrollado por el equipo *spark* en el marco del curso IN5640 de la Universidad de Oslo. Se trata de un modelo especializado en noruego bokmål que extiende el preentrenamiento de `IN5640-spark/spark-1b-base` mediante una fase de mid-training de 10.000 millones de tokens, ampliando la ventana de contexto hasta los 10.240 tokens. Su relevancia radica en ser uno de los pocos modelos abiertos de tamaño pequeño (1B) con contexto largo y foco explícito en una lengua minoritaria como el bokmål, con licencia Apache 2.0.

La arquitectura es un transformer decoder-only denso con 20 capas, hidden size de 2048, FFN de 6144 con activación SwiGLU y atención con 16 cabezas de consulta y 4 de clave/valor (GQA), normalización QK-norm y RoPE con base 500.000. El tokenizador es el de NorMistral-11B, con 51.200 tokens. Los pesos están en bfloat16 y también se distribuyen en formato GGUF para su uso en llama.cpp y aplicaciones móviles.

Al ser un modelo base, no dispone de ajuste por instrucciones ni plantilla de chat: su función es la continuación de texto. Esto lo hace adecuado para tareas de generación libre, few-shot prompting y como punto de partida para fine-tuning, más que para uso conversacional directo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso, SwiGLU, GQA, QK-norm, RoPE |
| Parámetros totales | 1.069.636.608 (1,07B; 0,96B sin embeddings atados) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 10.240 tokens |
| Tipos de cuantización | bfloat16 (original), GGUF Q4_K_M, GGUF bf16 |
| Idiomas soportados | nb (noruego bokmål), no, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16), GGUF |

## Arquitectura y entrenamiento

El modelo mantiene la misma arquitectura que `spark-1b-base`: 20 capas, hidden size 2048, FFN de 6144 con SwiGLU, 16 cabezas de consulta y 4 de clave/valor con dimensión de cabeza 128 (GQA), QK-norm, RMSNorm sin sesgos y embeddings de entrada y salida atados. La posición se codifica con RoPE de base 500.000, sin cambios respecto al preentrenamiento. La única diferencia respecto al modelo base es la ventana de contexto, que pasa a 10.240 tokens.

El mid-training parte del checkpoint `iter_0085752` de `spark-1b-base` (45.000 millones de tokens), justo antes del cooldown de la tasa de aprendizaje del preentrenamiento, y lo sustituye por una nueva fase de 10.000 millones de tokens. La mezcla "M4" se compone de un 55% de bokmål de formato largo (FinePDFs-edu, Norwegian Dynaword con libros, leyes, sentencias, informes gubernamentales, actas del Storting, archivo de investigación NVA, anuncios de empleo de NAV), un 20% de replay web (HPLT 4.0 bokmål filtrado), un 13% de inglés (FineWeb-Edu y FineWiki de temática noruega), un 9% de código (OpenCoder annealing corpus) y un 3% de bokmål corto (Wikipedia). El 56% de los tokens de entrenamiento pertenecen a documentos de al menos 10.240 tokens, lo que justifica la ventana larga. El pipeline de limpieza incluye identificación de idioma con OpenLID-v3, filtros de calidad y año, enmascarado de correos, IP y teléfonos, y deduplicación por 13-gramas.

## Capacidades

- Generación de texto en noruego bokmål, con especial énfasis en registro formal, administrativo y jurídico.
- Continuación de texto de formato largo gracias a la ventana de 10.240 tokens.
- Comprensión y generación de inglés, con sesgo hacia contenido relacionado con Noruega.
- Generación de código y respuesta a preguntas sintéticas de código (procedente del OpenCoder annealing corpus).
- Capacidad multilingüe limitada a nb, no y en; no cubre otras lenguas escandinavas ni mayoritarias.
- No dispone de tool calling ni function calling nativo.
- No dispone de modo de razonamiento explícito ni de etiquetas think.
- No dispone de capacidades de visión ni audio.
- No es un modelo instruido: no sigue instrucciones de forma fiable sin ejemplos few-shot.

## Casos de uso

- Generación de texto administrativo noruego: redacción de borradores de informes, actas y comunicaciones oficiales, aprovechando el peso del corpus gubernamental y del Storting en el entrenamiento.
- Asistencia en redacción jurídica: continuación y estructuración de textos legales a partir de fragmentos de Lovdata o de sentencias del Tribunal Supremo, dado el entrenamiento específico en ese dominio.
- Completado de documentos largos: resumen y continuación de informes de investigación o PDFs educativos de más de 10.000 tokens gracias a la ventana de contexto.
- Generación de anuncios de empleo: el modelo ha visto cuatro pasadas del feed de vacantes de NAV, por lo que puede generar descripciones de puestos en bokmål con el registro adecuado.
- Fine-tuning para tareas específicas: al ser un modelo base con licencia Apache 2.0, sirve como punto de partida para ajuste supervisado en clasificación, extracción o generación controlada en noruego.
- Inferencia en dispositivo móvil: la versión GGUF Q4_K_M está pensada para llama.cpp y aplicaciones como PocketPal, permitiendo generación local en teléfonos sin conexión.
- Evaluación de modelos pequeños en lenguas de bajos recursos: útil como referencia en investigaciones sobre bokmål y como baseline en experimentos de mid-training y contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: en torno a 2,2 GB solo para pesos, más overhead de activaciones y caché KV; con 10.240 tokens de contexto la caché KV añade varios cientos de MB según el batch.
- VRAM estimada en Q4_K_M: aproximadamente 0,7-0,9 GB para pesos, apta para dispositivos con 2 GB de RAM o más.
- GPU recomendadas: cualquier GPU consumer moderna sirve; RTX 3060, RTX 4060, RTX 4090 y superiores ejecutan el modelo con holgura. En centro de datos, A100 y H100 no son necesarias pero funcionan sin problema.
- Cabe en GPU consumer: sí, en todas las GPU con al menos 4 GB de VRAM en bf16 y en muchas integradas con la versión Q4_K_M.
- Opciones de despliegue: transformers (con `AutoModelForCausalLM`), llama.cpp, aplicaciones basadas en llama.cpp como PocketPal, y text-generation-inference (el repo incluye la etiqueta `text-generation-inference`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| spark-1b-base-10k | 1,07B | 10.240 | nb, no, en | Apache 2.0 | Hugging Face, GGUF |
| spark-1b-base | 1,07B | no disponible | nb, no, en | Apache 2.0 | Hugging Face |
| NorMistral-11B | 11B | no disponible | nb, no, en | Apache 2.0 | Hugging Face |
| NorMistral-7B-warm | 7B | no disponible | nb, no, en | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos noruegos de la familia NorMistral, de los que spark-1b-base-10k toma el tokenizador. Frente a ellos, spark-1b-base-10k ofrece un tamaño mucho menor (1B frente a 7B u 11B) y una ventana de contexto explícita de 10.240 tokens, a costa de una capacidad general menor. No se dispone de datos de benchmarks que permitan comparar rendimiento de forma cuantitativa.

## Limitaciones y advertencias

- Alucinación: al ser un modelo base de 1B, la generación libre puede producir afirmaciones factualmente incorrectas, especialmente en dominios fuera del corpus noruego.
- Sesgos: el corpus está dominado por textos administrativos, jurídicos y académicos noruegos, lo que puede sesgar el registro hacia lo formal y sobrerrepresentar temáticas institucionales.
- Cobertura lingüística: solo nb, no y en; no cubre nynorsk, sami ni otras lenguas minoritarias de Noruega.
- Sin ajuste por instrucciones: no debe usarse como asistente conversacional sin fine-tuning o prompting few-shot adecuado.
- Tokenizador en GGUF: la versión para llama.cpp usa el pre-tokenizador `tekken`, lo que exige comenzar el prompt con un espacio y puede degradar la calidad en prompts multilínea.
- Contexto: aunque la ventana es de 10.240 tokens, no se han publicado evaluaciones de rendimiento en el extremo de esa longitud.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantías y el usuario asume la responsabilidad sobre los datos de entrenamiento subyacentes.
- Producción: no hay benchmarks publicados, por lo que cualquier despliegue en producción debería acompañarse de una evaluación propia sobre el dominio objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/IN5640-spark/spark-1b-base-10k
- Modelo base: https://huggingface.co/IN5640-spark/spark-1b-base
- Checkpoint de partida: https://huggingface.co/IN5640-spark/spark-1b-base/tree/iter_0085752
- Tokenizador NorMistral-11B: https://huggingface.co/norallm/normistral-11b-warm
- Dataset FinePDFs-edu: https://huggingface.co/datasets/HuggingFaceFW/finepdfs-edu
- Dataset Norwegian Dynaword: https://huggingface.co/datasets/danish-foundation-models/norwegian-dynaword
- Dataset FineWiki: https://huggingface.co/datasets/HuggingFaceFW/finewiki
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset OpenCoder annealing corpus: https://huggingface.co/datasets/OpenCoder-LLM/opc-annealing-corpus
- Paper referenciado (arXiv 2503.10267): https://arxiv.org/abs/2503.10267
- Paper referenciado (arXiv 2508.02271): https://arxiv.org/abs/2508.02271
- Paper referenciado (arXiv 2411.04905): https://arxiv.org/abs/2411.04905
- Feed de vacantes de NAV: https://arbeidsplassen.nav.no
