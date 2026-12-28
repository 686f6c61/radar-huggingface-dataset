# alyanmemon/qwen2.5-0.5b-urdu-en

## Resumen

Qwen2.5-0.5B Urdu-English es un ajuste bilingüe urdú-inglés del modelo base Qwen/Qwen2.5-0.5B, publicado por alyanmemon el 21 de diciembre de 2026. El autor lo adapta mediante preentrenamiento continuado (CPT) sobre un tokenizador de Qwen ampliado con 10.000 fusiones BPE específicas de urdú, seguido de ajuste fino supervisado (SFT) sobre un conjunto de instrucciones bilingües.

El modelo conserva la arquitectura Qwen2 de 502.749.952 parámetros (0,5 mil millones) y una ventana de contexto de 1.024 tokens en entrenamiento. Su objetivo es doblar la cobertura del urdú en un modelo pequeño y desplegable en una única GPU de consumo, un caso poco habitual en la oferta de modelos open source de este tamaño.

El interés práctico reside en su transparencia experimental: el autor documenta una ablación completa de proporción de urdú (0 % a 50 %) con perplejidad y bits por carácter, además de una evaluación comparativa frente a un ajuste directo sin CPT. Es un modelo de investigación más que un asistente de producción, con 55 descargas y 0 likes en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 502.749.952 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (secuencia de entrenamiento) |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors; existen cuantizaciones GGUF de la familia Qwen2.5-0.5B, no verificadas para este fine-tune) |
| Idiomas soportados | Urdú (ur) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B, un transformer decoder-only con atención causal y RoPE. El autor injerta al tokenizador de Qwen 10.000 fusiones BPE de urdú y redimensiona las embeddings de 151.936 a 161.665 entradas. El entrenamiento se divide en dos etapas:

- **Etapa 1 (CPT):** texto de urdú (Wikipedia, Wikisource, VOA) mezclado con inglés de relleno (wikitext-103). Mezcla por pasos con proporción r de urdú y (1 - r) de inglés; el checkpoint publicado usa r = 0,5. Secuencia de 1.024, batch efectivo de 16 (1 × 16 de acumulación), lr 2e-4 con warmup y weight decay, precisión fp16, presupuesto de 8.000.000 de tokens (unos 488 pasos de optimizador), semilla 42, una única Nvidia T4.
- **Etapa 2 (SFT):** instrucciones en urdú de Traversaal Alif más instrucciones en inglés de tatsu-lab/alpaca, 58.800 ejemplos en formato ChatML con system prompt inyectado en entrenamiento y loss enmascarado en la respuesta. Inicializa desde el checkpoint CPT al 50 % de urdú, lr 1e-4, 1 época, batch efectivo 16, longitud máxima 1.024, 3.675 pasos, ajuste completo sin LoRA.

La innovación técnica destacable es la ablación de proporción de urdú en CPT: la perplejidad de urdú baja de 83.200,23 (0 % de urdú) a 24,06 (50 %), una mejora de aproximadamente 3.400×, mientras que la perplejidad de inglés sube solo de 15,95 a 17,89 (≈ 12 %), gracias al buffer de relleno en inglés que limita el olvido catastrófico. El autor advierte que las perplejidades con el tokenizador injertado no son comparables con las del tokenizador original y por eso reporta bits por carácter.

## Capacidades

- Generación de texto conversacional en urdú e inglés, con instrucciones de sistema vía plantilla ChatML.
- Traducción bidireccional urdú-inglés: es el caso donde la ventaja del CPT sobre el ajuste directo es mayor (1,39 frente a 1,14 en la evaluación con juez LLM).
- Respuesta a preguntas y resumen de textos, tanto en urdú como en inglés.
- Capacidad de seguir el idioma de la pregunta si se indica en el system prompt.
- No soporta visión, audio ni llamadas a herramientas: el autor no documenta tool calling, function calling ni razonamiento agéntico.
- Sin modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- **Asistente bilingüe de atención al cliente en urdú:** el modelo puede gestionar turnos cortos con instrucciones de sistema en urdú e inglés; la ventana de 1.024 tokens limita a conversaciones breves y `max_new_tokens` bajo (≤ 128) para evitar la repetición.
- **Traducción de textos cortos urdú-inglés:** es la tarea donde la evaluación muestra mayor ganancia del CPT; útil para preprocesar documentación o soportes de tickets antes de pasar a un modelo mayor.
- **Q&A documental ligero:** con resúmenes de menos de 1.000 tokens, puede responder preguntas sobre párrafos de Wikipedia o VOA, idiomas de los que proviene el corpus de CPT.
- **Prototipado en una GPU de consumo:** 0,5 B en fp16 ocupa ≈ 1 GB, por lo que cabe en RTX 3060, RTX 4060, RTX 4090 o incluso en CPU con llama.cpp/GGUF, útil para investigadores que quieren experimentar con CPT y tokenización de urdú.
- **Base para estudios de olvido catastrófico y ablaciones de idioma:** el modelo documenta un protocolo reproducible (proporciones 0-50 % de urdú, perplejidad/BPC, semilla 42) reutilizable para evaluar estrategias de replay.
- **Demostración educativa con Streamlit:** el repositorio del autor incluye `demo/app.py` con controles de temperatura, top-p, penalización de repetición y longitud; sirve para enseñar mecánica de CPT/SFT con presupuesto de 8 M de tokens de CPT y 3.675 pasos de SFT.
- **Generación de contenido de relleno en urdú:** plantillas, descripciones o resúmenes breves, siempre con revisión humana por el techo de capacidad de 0,5 B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor reporta dos resultados propios.

Ablación de CPT (tokenizador injertado, vocabulario 161.665):

| Proporción de urdú | PPL urdú | BPC urdú | PPL inglés | BPC inglés |
|---|---|---|---|---|
| 0 % | 83.200,23 | 5,572 | 15,95 | 0,919 |
| 10 % | 50,17 | 1,926 | 16,11 | 0,922 |
| 20 % | 35,00 | 1,749 | 16,37 | 0,928 |
| 30 % | 29,49 | 1,664 | 16,91 | 0,939 |
| 50 % | 24,06 | 1,564 | 17,89 | 0,957 |

Evaluación con juez LLM (Qwen4-35B-A3B, alias Qwen4-Coding-P2) sobre 65 prompts bilingües, escala 1-5:

| Grupo | CPT+SFT general | SFT directo general |
|---|---|---|
| Todos | 1,37 | 1,28 |
| Traducción | 1,39 | 1,14 |
| Urdú | 1,20 | 1,10 |
| Inglés | 1,64 | 1,56 |
| Preguntas y respuestas | 1,16 | 1,16 |
| Resumen | 1,50 | 1,50 |
| General | 2,00 | 2,17 |

La puntuación absoluta es baja por el techo de capacidad de 0,5 B; la señal fiable es la ventaja relativa del CPT sobre el ajuste directo, especialmente en traducción.

## Requisitos de hardware

- VRAM estimada: ≈ 1 GB en fp16 (0,5 B × 2 bytes) más overhead de activaciones para contexto de 1.024; ≈ 0,5 GB en int8 y ≈ 0,25-0,35 GB en int4 con GGUF.
- GPU recomendadas: cualquier GPU con ≥ 2 GB de VRAM, incluida una Nvidia T4 (la misma usada en el entrenamiento), RTX 3060, RTX 4060, RTX 4090 y GPUs integradas con ≥ 4 GB. Cabe en GPU de consumo sin problema.
- CPU: apto para inferencia en CPU con llama.cpp u Ollama a velocidades interactivas para usos cortos; no hay cifras de latencia publicadas.
- Despliegue: Transformers (código de ejemplo de la model card con `device_map="auto"` y `torch_dtype="auto"`), demo Streamlit en el repositorio del autor; vLLM, TGI y Ollama son compatibles por la arquitectura Qwen2, pero no hay configuración verificada en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen2.5-0.5B (alyanmemon, este) | 502,7 M | 1.024 en entrenamiento | ur, en | Apache 2.0 | CPT con tokenizador injertado (161.665) + SFT bilingüe; evaluación propia 1,37/5 |
| Qwen/Qwen2.5-0.5B | ≈ 494 M | 32.768 (modelo base original) | multilingüe | Apache 2.0 | Base sin ajuste específico de urdú; tokenizador original 151.936 |
| Qwen/Qwen2.5-0.5B-Instruct | ≈ 494 M | 32.768 | multilingüe | Apache 2.0 | Instrucciones generales; cobertura de urdú limitada frente a este fine-tune |
| Otros fine-tunes de 0,5 B para urdú | no disponible | no disponible | ur | no disponible | No se ha identificado una alternativa comparable de tamaño similar en la información proporcionada |

## Limitaciones y advertencias

- Repetición en generaciones largas: a 0,5 B el texto deriva en bucles tras una apertura fluida; conviene limitar `max_new_tokens` y usar penalización de repetición.
- Olvido del inglés reducido pero no eliminado: ≈ 12 % de aumento de perplejidad en inglés con mezcla al 50 % de urdú, aun con el buffer de relleno.
- Perplejidades con tokenizador injertado no comparables con líneas base del tokenizador original; usar bits por carácter para comparaciones justas.
- Puntuaciones absolutas bajas en la evaluación con juez LLM (1,37 sobre 5 en general), lo que desaconseja su uso como asistente de producción sin supervisión.
- Ventana de contexto de 1.024 tokens en entrenamiento: no se ha verificado soporte efectivo más allá de esa longitud.
- Sesgos derivados del corpus: Wikipedia, Wikisource y VOA en urdú, wikitext-103 en inglés y alpaca en instrucciones; pueden aparecer sesgos culturales y de dominio.
- Riesgo de alucinación: el modelo puede responder con seguridad a hechos no verificados; requeriría RAG o validación en usos factuales.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-0.5B también es Apache 2.0; el uso comercial directo es legal, aunque el rendimiento no es apto para entornos regulados.
- Advertencia de mantenimiento: autor individual, 55 descargas y 0 likes; sin soporte comunitario verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alyanmemon/qwen2.5-0.5b-urdu-en
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio del proyecto y demo Streamlit: https://github.com/AlyanTheCodingLegend/urdu-english-llm-project
- Dataset de instrucciones en urdú (Traversaal Alif): no disponible como enlace directo en la información proporcionada
- Dataset de instrucciones en inglés tatsu-lab/alpaca: https://huggingface.co/datasets/tatsu-lab/alpaca
- Dataset de relleno wikitext-103: no disponible como enlace directo en la información proporcionada
- Soporte de la familia Qwen2 en llama.cpp / GGUF: no disponible como enlace directo en la información proporcionada
