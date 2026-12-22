# guaran-ia/haikuaa-qwen3-8b

## Resumen

haikuaa-qwen3-8b es un modelo de lenguaje base para guaraní desarrollado por el proyecto GuaranIA, obtenido mediante preentrenamiento continuado a partir de Qwen/Qwen3-8B-Base. Su objetivo es cubrir una carencia estructural: el guaraní es un idioma de bajos recursos y los modelos multilingües generalistas rinden muy por debajo de su nivel en castellano o inglés. La adaptación combina extensión de vocabulario con 100 tokens nuevos aprendidos de texto en guaraní y un preentrenamiento selectivo sobre unos 39 millones de palabras.

El modelo tiene 8.190.735.360 parámetros en precisión completa y se distribuye en formato safetensors bajo licencia Apache 2.0, con soporte declarado para guaraní (gn), castellano (es) e inglés (en). Es un modelo base, no ajustado por instrucciones ni con alineamiento de seguridad: continúa texto, no mantiene conversaciones. Su relevancia radica en que mejora de forma sustancial las métricas en guaraní respecto al modelo original sin degradar la arquitectura de partida, y lo hace con un coste de entrenamiento reducido al congelar los bloques centrales del transformer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B-Base) con vocabulario extendido en 100 tokens |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; el autor recomienda cargar en bfloat16 |
| Idiomas soportados | gn (guarani), es (castellano), en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B-Base, un transformer decoder-only de 8.190.735.360 parámetros. Sobre esa base se aplicaron dos cambios principales. Primero, una extensión de vocabulario de 100 tokens aprendidos a partir de texto en guaraní, con las filas nuevas de embedding de entrada y de la capa de salida inicializadas a partir de las piezas que sustituyen. Segundo, un preentrenamiento continuado selectivo: se entrenaron los embeddings de entrada, la capa de salida, los dos primeros y los dos últimos bloques del transformer y la normalización final, lo que supone aproximadamente el 24,6 % de los parámetros; los bloques intermedios permanecieron congelados.

Los datos de entrenamiento suman unos 39 millones de palabras. Incluyen un corpus núcleo de guaraní de unos 26 millones de palabras (FineWeb2, HPLT, MADLAD-400, prensa paraguaya, Wikipedia en guaraní, el lado guaraní de corpus paralelos, transcripciones de voz, libros y otros textos), una muestra del 25 % de un conjunto sintético de guaraní (traducciones automáticas, texto generado por gramática y por LLM) y ejemplos extractivos de question answering en castellano (SQAC, 5 % de las palabras) e inglés (SQuAD, 10 %). El entrenamiento se realizó durante una época con bloques de 512 tokens, learning rate máximo de 5e-5 con warmup y decaimiento coseno. No se aplicó RLHF ni DPO.

## Capacidades

- Continuación de texto en guaraní, castellano e inglés, con especial refuerzo en guaraní.
- Comprensión lectora y question answering extractivo, reforzada por la inclusión de SQAC y SQuAD en el entrenamiento.
- Razonamiento básico y matemáticas en guaraní, medido con gn-Global-MMLU-Lite y gn-MGSM.
- Inferencia de relaciones textuales (gn-WNLI) y recuperación de conocimiento multilingüe (MultiWikiQA, Belebele).
- Capacidad de generación de código y tool calling: no disponible en la información proporcionada; al ser un modelo base sin ajuste por instrucciones, no se documenta soporte de function calling ni de agentes.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada; la plantilla de chat del tokenizer se hereda del modelo base y no fue usada durante el entrenamiento.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Generación de texto en guaraní para medios y contenidos digitales: el modelo puede continuar y redactar párrafos en guaraní con una calidad muy superior a la del Qwen3-8B-Base original (F1 de 54,9 frente a 27,3 en MultiWikiQA), lo que lo hace útil para redacción asistida y ampliación de artículos en Wikipedia en guaraní.
- Traducción asistida castellano-guaraní: al haberse entrenado con el lado guaraní de corpus paralelos y con ejemplos en castellano, puede emplearse como componente de un pipeline de traducción o como modelo de reranking de candidatos.
- Preguntas y respuestas sobre documentos en guaraní: su rendimiento en Belebele (74,7 % de precisión) y gn-PIQA (58,0) lo hace adecuado para sistemas de búsqueda aumentada (RAG) sobre corpus en guaraní, como normativa, prensa o material educativo.
- Aplicaciones educativas y de alfabetización: generación de ejercicios, textos de lectura graduados y preguntas de comprensión en guaraní, aprovechando su capacidad de question answering extractivo.
- Investigación en procesamiento de lenguas de bajos recursos: sirve como punto de partida para ajuste fino supervisado (SFT) en tareas concretas de guaraní, ya que es un modelo base con licencia permisiva y pesos abiertos.
- Clasificación y análisis de textos en guaraní: mediante ajuste fino ligero sobre las capas superiores, puede adaptarse a tareas de moderación, etiquetado o análisis de sentimiento en prensa y redes paraguayas.
- Evaluación comparativa de técnicas de adaptación lingüística: al documentar la extensión de vocabulario y el congelado selectivo de bloques, es un caso de referencia reproducible para estudiar el coste-beneficio del preentrenamiento continuado en idiomas de bajos recursos.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes, mayor es mejor):

| Tarea | haikuaa-qwen3-8b | Qwen3-8B-Base (sin tocar) |
|---|---:|---:|
| Media de MultiWikiQA F1 y Belebele accuracy | 64,8 | 32,6 |
| MultiWikiQA F1 | 54,9 | 27,3 |
| Belebele accuracy | 74,7 | 38,0 |
| gn-PIQA | 58,0 | 45,0 |
| gn-Global-MMLU-Lite | 59,8 | 44,2 |
| gn-MGSM (traducción nueva, aún no pública) | 63,8 | 13,8 |
| gn-WNLI | 69,4 | 51,0 |

No se han publicado resultados de benchmarks adicionales (MMLU estándar, HumanEval, GSM8K en inglés o castellano) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 16-17 GB solo para los pesos (8.190.735.360 parámetros a 2 bytes), más el overhead de activaciones y caché KV.
- En cuantización de 8 bits, aproximadamente 8-9 GB; en 4 bits, aproximadamente 4-5 GB, aunque el autor no publica ni valida cuantizaciones concretas.
- GPU recomendadas: A100 40 GB o H100 para inferencia en bfloat16 con contexto largo; una RTX 4090 (24 GB) puede alojar los pesos en bfloat16 con margen ajustado.
- En GPU de consumo: cabe en RTX 4090 (24 GB) en bfloat16; en tarjetas de 12-16 GB requeriría cuantización de 8 o 4 bits.
- Opciones de despliegue: transformers (método documentado por el autor), text-generation-inference (el repositorio está etiquetado como endpoints_compatible) y, en general, cualquier runtime compatible con safetensors; llama.cpp, Ollama o vLLM no están documentados en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en guaraní | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| haikuaa-qwen3-8b | 8,19 B | no disponible | Media MultiWikiQA/Belebele 64,8 | Apache 2.0 | Hugging Face, pesos abiertos |
| Qwen3-8B-Base | 8,19 B | no disponible | Media MultiWikiQA/Belebele 32,6 | Apache 2.0 | Hugging Face, pesos abiertos |
| Otros modelos especificos para guaraní | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa más informativa es frente a su modelo base: la adaptación casi duplica la media de MultiWikiQA y Belebele (64,8 frente a 32,6) y multiplica por más de cuatro el resultado en gn-MGSM (63,8 frente a 13,8). No se dispone de datos de otros modelos especializados en guaraní en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base: continúa texto y no está ajustado por instrucciones ni con alineamiento de seguridad; no debe usarse directamente como asistente conversacional sin ajuste previo.
- La plantilla de chat del tokenizer se hereda de Qwen3-8B-Base y el modelo no fue entrenado con ella, por lo que su uso en modo chat produce resultados no garantizados.
- Riesgo de alucinación: al ser un modelo base de 8 B parámetros entrenado con una época sobre un corpus limitado, puede generar contenido factualmente incorrecto o inventado, especialmente fuera del dominio del corpus de guaraní.
- Sesgos conocidos: no se documentan análisis de sesgo en la información proporcionada; el corpus incluye prensa paraguaya, Wikipedia y texto sintético, lo que puede introducir sesgos de dominio y de estilo.
- Cobertura lingüística desigual: el refuerzo se centra en guaraní; el rendimiento en castellano e inglés no se reporta de forma separada y podría haberse degradado ligeramente respecto al modelo base tras el preentrenamiento continuado.
- Parte del entrenamiento usó texto sintético (traducciones automáticas y texto generado por LLM), lo que puede introducir artefactos y errores sistemáticos en la generación.
- Longitud de contexto: no se documenta la ventana efectiva del modelo; el entrenamiento usó bloques de 512 tokens, por lo que el rendimiento en contextos muy largos no está garantizado.
- Licencia Apache 2.0: permite uso comercial con atribución y conservación de avisos; no impone restricciones adicionales conocidas, pero el usuario debe verificar las condiciones de los corpus de origen si redistribuye datos derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guaran-ia/haikuaa-qwen3-8b
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Licencia Apache 2.0: https://huggingface.co/guaran-ia/haikuaa-qwen3-8b/blob/main/LICENSE
- Organización GuaranIA en Hugging Face: https://huggingface.co/guaran-ia
