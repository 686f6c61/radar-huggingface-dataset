# EryriLabs/gemma-4-12b-cymraeg-v6

## Resumen

EryriLabs/gemma-4-12b-cymraeg-v6 es un adaptador LoRA de ajuste supervisado (SFT) para conversación en galés, desarrollado por EryriLabs sobre el modelo base google/gemma-4-12b-it. El objetivo es que el modelo responda de forma natural en galés en lugar de traducir desde el inglés, tras un proceso de preentrenamiento continuado (continued pretraining) sobre unos 307 millones de tokens de texto abierto en galés, que incluye el conjunto completo MADLAD-400 en galés y los corpus de techiaith de la Universidad de Bangor. Combina dos bloques de preentrenamiento continuado (CPT Block A y Block B) con una posterior etapa de SFT conversacional.

El repositorio publicado contiene únicamente el adaptador de SFT, los registros de evaluación y las tarjetas de datos, no los pesos fusionados en bf16 ni los dos adaptadores de preentrenamiento continuado, que nunca se publicaron y se conservan en repositorios privados de checkpoints. Los pesos fusionados cuantizados en GGUF se distribuyen por separado en EryriLabs/gemma-4-12b-cymraeg-v6-GGUF. La relevancia de la ficha radica en que permite evaluar un modelo conversacional en galés con resultados de benchmarks publicados (CymraegBench v0.1 y un conjunto conversacional de 100 prompts) frente al único comparable del mismo orden, BangorAI/Mistral-7B-Cymraeg-Welsh-v2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base: google/gemma-4-12b-it; adaptador PEFT/LoRA, tipo de modelo gemma4_unified) |
| Parametros totales | No disponible (el recuento de parametros no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se publican builds GGUF cuantizados por separado) |
| Idiomas soportados | cy (gales), en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT; libreria peft) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de ajuste supervisado (SFT) aplicado sobre google/gemma-4-12b-it. El proceso completo consta de tres etapas encadenadas: (1) CPT Block A, entrenado sobre la primera mitad del corpus de galés con una tabla de embeddings `embed_tokens` entrenada en esta primera fase; (2) CPT Block B, entrenado sobre el modelo base más Block A y restringido a filas que Block A nunca había visto, con la tabla de embeddings congelada; y (3) el adaptador SFT de conversación que se publica en este repositorio. Entre ambos bloques de preentrenamiento continuado cubrieron 307 millones de los 336 millones de tokens del corpus, sin solapamiento de filas.

El corpus de preentrenamiento continuado incluye el split completo de galés de MADLAD-400 y los corpus de techiaith de la Universidad de Bangor, además de datos abiertos del sector público galés. El orden de aplicación de los adaptadores es crítico: Block B se entrenó sobre base más Block A, por lo que aplicarlo directamente sobre el modelo base original produciría un modelo distinto. El repositorio no contiene los pesos fusionados en bf16: la fusión de los tres adaptadores no puede reproducirse desde fuentes públicas. El motivador técnico del permitir aplicar los adaptadores en secuencia con embeddings aprendidos en la primera etapa es incrementar la cobertura del galés sin repetir datos entre bloques. La evaluación se realizó con un juez LLM (Opus) en ciego, con slots aleatorizados y semilla determinista, y rúbrica fijada antes de generar respuestas, sobre fluidez, corrección, registro y adecuación de longitud.

## Capacidades

- Generación de texto conversacional en galés, con respuestas naturales en ese idioma en lugar de traducciones desde el inglés.
- Comprensión del inglés como segundo idioma.
- Preguntas y respuestas y asistencia general (caso de uso declarado en la tarjeta).
- Memoria entre turnos en díalogos multi-turno: en la prueba de 14 turnos obtuvo la mejor memoria entre los modelos probados.
- Uso de registro ti/chi (formal/informal) en galés: 5 fallos de registro frente a 15 del comparable BangorAI en 100 respuestas conversacionales.
- Menor tendencia a plantillas de asistente y a rechazos de peticiones razonables: 0 plantillas de asistente y 1 rechazo frente a 25 y 17 del comparable.
- No se mencionan en la información disponible capacidades de tool calling, agentes, visión, audio, modo de razonamiento explícito (`think`) ni código/matemáticas.

## Casos de uso

- Atención al cliente en galés: el modelo puede gestionar conversaciones multi-turno con registro ti/chi adecuado, frente al comportamiento más rígido de alternativas que generan plantillas de asistente (25/100 frente a 0/100) y rechazos innecesarios (17/100 frente a 1/100).
- Chatbots conversacionales para servicios públicos y administraciones en Gales: se entrenó con datos abiertos del sector público galés y su comportamiento conversacional limpio reduce la necesidad de post-procesado.
- Asistentes de consultas en galés para plataformas bilingües: como entiende inglés como segundo idioma y responde de forma natural en galés, es adecuado para usuarios que escriben en inglés pero quieren la respuesta en galés.
- Evaluación y promoción de la lengua: útil en proyectos de preservación y fomento del galés que requieren modelos abiertos con licencia permisiva (Apache 2.0).
- Prototipado de aplicaciones de IA en galés para desarrolladores: los builds cuantizados GGUF publicados aparte permiten desplegar en local para pruebas y validación.
- Investigación comparativa de modelos de bajo recurso: el repositorio incluye el protocolo completo de evaluación (CymraegBench v0.1 y los 100 prompts conversacionales con resultado por prompt) que se puede reutilizar para evaluar otros modelos de galés.
- Tareas de generación de texto y resúmenes en galés dentro de flujos de trabajo bilingües galés-inglés, siempre con supervisión humana en entornos sensibles.

## Benchmarks y rendimiento

Los resultados disponibles provienen de la evaluación blind LLM-as-juge (Opus) publicada en el repositorio, sobre un conjunto de 100 prompts conversacionales nuevos en galés, revisados mecánicamente para verificar solapamiento nulo con datos de entrenamiento y conjuntos anteriores.

| Prueba | Resultado |
|---|---|
| 100 prompts conversacionales: victorias frente a BangorAI | 66 victorias, 33 derrotas, 1 empate (win rate 66,7 %, IC 95 % 56,9 a 75,2, p = 0,0012) |
| Prueba de díalogo de 14 turnos | 4,34 frente a 3,74 (mejor memoria entre turnos de todos los modelos probados) |
| Plantillas de asistente (por 100 respuestas) | 0 frente a 25 (BangorAI) |
| Rechazos de peticiones razonables (por 100) | 1 frente a 17 (BangorAI) |
| Fallos de registro ti/chi (por 100) | 5 frente a 15 (BangorAI) |
| Respuestas valoradas como listas para conversación (por 100) | 67 frente a 44 (BangorAI) |
| Evaluación de 20 prompts de categorías mixtas | 7 frente a 13 a favor de BangorAI |
| Calidad de lengua en prosa larga | 4,18 frente a 4,52 (BangorAI) |

La tarjeta también menciona una ejecución de CymraegBench v0.1 (leaderboard, puntuaciones por suite y CCC) en `eval/cymraegbench-v0.1/`, pero no se incluye la tabla completa en la información disponible. La tabla de evaluación en galés de 40 prompts (fluidez, gramática, tarea, respuestas listas para conversación) aparece truncada en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible. El recuento de parámetros no está verificado y los pesos fusionados no se publican, por lo que no se puede inferir el tamaño de pesos ni de VRAM a partir del nombre del modelo.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no disponible; se han publicado builds cuantizados GGUF aparte que permiten ejecución local.
- Opciones de despliegue: los adaptadores se cargan con la librería PEFT; los GGUF publicados en EryriLabs/gemma-4-12b-cymraeg-v6-GGUF permiten el despliegue con servidores y runtimes compatibles con GGUF. No se especifican en la información disponible otros sistemas (vLLM, TGI, Ollama).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Aspecto | gemma-4-12b-cymraeg-v6 | BangorAI/Mistral-7B-Cymraeg-Welsh-v2 |
|---|---|---|
| Modelo base | google/gemma-4-12b-it | No disponible (familia Mistral 7B según el nombre) |
| Parametros totales | No disponible (no verificado) | No disponible (clase 7B según el nombre) |
| Contexto | No disponible | No disponible |
| Licencia | apache-2.0 | No disponible |
| Disponibilidad | Adaptador SFT y evaluaciones; GGUF aparte | Repositorio Hugging Face público |
| Conversación en galés (100 prompts) | 66 victorias frente a 33 derrotas, 1 empate | 33 victorias, 66 derrotas, 1 empate |
| Díalogo de 14 turnos | 4,34 | 3,74 |
| Mejor prosa larga en galés | 4,18 | 4,52 |
| Prueba de categorías mixtas (20 prompts) | 7 | 13 |

El modelo base google/gemma-4-12b-it sería un tercer referente, pero no se aportan datos comparativos del mismo en la evaluación de galés.

## Limitaciones y advertencias

- El juez de evaluación es un modelo de lenguaje (Opus), no un hablante nativo: los hallazgos estructurales son fiables, pero los juicios finos de estilo son menos fiables.
- Los pesos fusionados en bf16 no se publican; los dos adaptadores de preentrenamiento continuado (CPT Block A y Block B) son privados, por lo que la fusión no es reproducible desde fuentes públicas y no se dispone de pesos listos para usar más allá de los adaptadores y los GGUF publicados aparte.
- El corpus de preentrenamiento continuado no se publica; solo se describe en `corpus_manifest.json` y las tarjetas de datos.
- Riesgo de alucinación y sesgos conocidos: no se documentan en la información disponible; el modelo se declara de propósito general y no sustituto de asesoramiento profesional.
- Los benchmarks propios son autoinformados por el autor y el conjunto de prompts fue creado por el mismo autor.
- La evaluación no cubre tool calling, agentes, código ni matemáticas; no se documentan capacidades de este tipo.
- Licencia Apache 2.0 declarada para el repositorio, pero la reutilización del modelo base google/gemma-4-12b-it puede requerir cumplir con los términos de Google; no se especifican en la información disponible.
- Idiomas: solo galés e inglés; no se documenta soporte para otros idiomas.
- Para producción, conviene realizar validación propia con hablantes nativos, ya que la evaluación se apoya en un juez LLM.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/EryriLabs/gemma-4-12b-cymraeg-v6
- Sitio web de EryriLabs (Welsh AI): https://asiant.ai/
- Modelo comparable BangorAI/Mistral-7B-Cymraeg-Welsh-v2: https://huggingface.co/BangorAI/Mistral-7B-Cymraeg-Welsh-v2
- Builds GGUF: EryriLabs/gemma-4-12b-cymraeg-v6-GGUF (referenciado en la model card como repositorio separado)
- Modelo base: google/gemma-4-12b-it (referenciado en la model card)
- Archivos internos del repositorio: `adapters/sft/`, `adapters/cpt/POINTER.md`, `eval/`, `DATA-CARD-v6.md`, `DATA-CARD-v6-sft.md`, `eval/cymraegbench-v0.1/`, `corpus_manifest.json`, `cpt_progress.json`
- Corpus/techiaith de la Universidad de Bangor: referenciado en la model card, sin URL directa disponible
