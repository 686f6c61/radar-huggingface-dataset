# naiss-se/hemma-gemma-4-12b-v0.5

## Resumen

`naiss-se/hemma-gemma-4-12b-v0.5` es un modelo de lenguaje de 12 000 millones de parámetros (11 959 730 224 según los pesos en safetensors) especializado en sueco, desarrollado por NAISS y Renaissance Labs como parte de la serie Hemma de post-entrenamiento para modelos del sueco. Se construye sobre `google/gemma-4-12B-it` y añade un post-entrenamiento con refuerzo verificable directo (RLVR) mediante GRPO, orientado a tareas generativas del benchmark EuroEval en sueco.

El modelo resuelve el problema de la baja calidad del sueco en modelos genéricos: según la model card, alcanza el primer puesto en la clase abierta de ≤12B del leaderboard generativo sueco de EuroEval con una media de 59,36 en las 8 tareas canónicas, por delante de Bielik-11B-v3.2-Instruct (59,01), su base Gemma-4-12B-it (57,28) y Qwen3.5-9B (54,62). Es relevante para despliegues soberanos europeos que necesitan un modelo sueco fiable en hardware de consumo o una sola GPU de 24 GB.

La arquitectura subyacente es la de Gemma 4 (transformer denso, sin mezcla de expertos), con 12B de parámetros totales y activos, contexto que la model card no detalla y pesos en safetensors distribuidos en un repositorio de 24 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Gemma 4, `gemma4_unified`) |
| Parametros totales | 11 959 730 224 (≈12B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; el ecosistema Gemma admite cuantizaciones GGUF/AWQ/BnB, pero no se confirma para este modelo) |
| Idiomas soportados | Sueco (sv) e ingles (en) |
| Licencia | Gemma (terminos de licencia de Google Gemma) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 24,0 GB |
| Modalidad | Texto e imagen (pipeline `image-text-to-text`) |
| Modelo base | google/gemma-4-12B-it |
| Libreria | transformers |
| Descargas / likes | 237 / 0 |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12B-it`, un transformer denso de 12B parámetros con capacidades multimodales (texto e imagen, etiqueta `image-text-to-text`). Sobre esa base, NAISS y Renaissance Labs aplican un post-entrenamiento soberano para sueco descrito en su articulo tecnico "Hemma: Direct Verifiable Reinforcement Learning and Sovereign Post-Training for Swedish Language Models".

La innovacion principal es el uso de RLVR (reinforcement learning with verifiable rewards) con GRPO como metodo de ajuste, en lugar de depender solo de SFT o preferencias. Este enfoque optimiza directamente recompensas verificables sobre tareas del benchmark sueco, lo que explica la mejora en tareas como Skolprov (65,91 frente a 45,59 del base) y en el seguimiento estricto de instrucciones (85,60% en Multi-IFEval, segun la model card). No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto conversacional en sueco e ingles, con calidad nativa en sueco superior a la base.
- Razonamiento y respuesta a preguntas de conocimiento sueco (SvFacts, WikiQA).
- Seguimiento estricto de instrucciones (Multi-IFEval 85,60% segun la model card).
- Generacion de texto academico y escolar (Skolprov, redaccion en *klarspråk* o lenguaje claro administrativo).
- Procesamiento de imagenes y texto combinados, heredado de la base Gemma 4 (etiqueta `image-text-to-text`).
- RAG fundamentado con baja tasa de alucinacion reportada (0,64% segun la model card).
- Traduccion y comprension lectora en sueco (SweReC, ScaLA-sv).
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades de agente multi-paso: no confirmadas explicitamente en la informacion disponible.

## Casos de uso

- Atencion al cliente en sueco: el modelo gestiona conversaciones multi-turno con calidad nativa y bajo riesgo de alucinacion (0,64% reportado), adecuado para entornos de soporte donde la precision factual es critica.
- RAG documental para el sector publico: con la baja tasa de alucinacion reportada, es apto para responder sobre normativa y documentos oficiales suecos citando fuentes, un caso tipico de despliegue soberano.
- Tutoria escolar y preparacion de examenes: su puntuacion de 65,91 en Skolprov (frente a 45,59 del base) lo hace idoneo para generar preguntas y explicaciones de nivel educativo sueco.
- Redaccion administrativa en *klarspråk*: la model card lo recomienda explicitamente para lenguaje claro en la administracion publica sueca, reescribiendo textos burocraticos.
- Traduccion y localizacion EN↔SV: util para empresas que necesitan adaptar contenido al sueco con calidad superior a modelos multilingues genericos de tamano similar.
- Asistente de codigo y tareas tecnicas en sueco: aunque no es su especialidad principal, hereda capacidades de la base Gemma 4 y puede integrarse en pipelines de desarrollo para documentacion y explicaciones tecnicas en sueco.
- Despliegue en hardware de consumo: al caber en una GPU de 24 GB o en Apple Silicon, permite prototipado local y entornos con requisitos de soberania de datos sin infraestructura cloud.

## Benchmarks y rendimiento

Resultados en las 8 tareas canonicas del leaderboard generativo sueco de EuroEval (clase ≤12B abierta), segun la model card:

| Modelo | Parametros | SweReC | ScaLA-sv | SUC 3.0 | WikiQA | SweDN | Skolprov | SvFacts | Winogrande | Media 8 tareas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| naiss-se/hemma-gemma-4-12b-v0.5 | 12B | 80,00 | 62,16 | 75,37 | 77,20 | 36,64 | 65,91 | 28,90 | 48,70 | **59,36** |
| speakleash/Bielik-11B-v3.2-Instruct | 11B | 73,96 | 64,58 | 65,41 | 89,00 | 40,05 | 71,95 | 25,12 | 41,99 | 59,01 |
| google/gemma-4-12B-it (base) | 12B | 78,96 | 59,78 | 78,58 | 76,35 | 38,73 | 45,59 | 32,94 | 47,33 | 57,28 |
| Qwen/Qwen3.5-9B | 10B | 80,13 | 54,49 | 63,78 | 49,83 | 38,24 | 65,76 | 23,18 | 61,54 | 54,62 |
| google/gemma-3-12b-it | 12B | 79,38 | 59,51 | 61,45 | 74,43 | 36,80 | 54,10 | 29,82 | 34,65 | 53,77 |

Ademas, la model card reporta 85,60% en Multi-IFEval y 0,64% de alucinacion en RAG fundamentado. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 24 GB en precision completa (bf16), coherente con los 24 GB del repositorio; aproximadamente 12-14 GB en cuantizacion de 8 bits y 7-8 GB en 4 bits (estimaciones estandar para 12B, no confirmadas en la model card).
- GPU recomendadas: una sola GPU de 24 GB (RTX 4090, L4, A10G) segun la propia model card; A100/H100 para mayor throughput o precision completa con contexto largo.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y en Apple Silicon con memoria unificada suficiente, tal como indica la model card.
- Opciones de despliegue: transformers (libreria declarada); vLLM, TGI, llama.cpp u Ollama no se confirman en la informacion disponible, aunque el ecosistema Gemma suele soportarlos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media EuroEval SV (8 tareas) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| naiss-se/hemma-gemma-4-12b-v0.5 | 12B | no disponible | 59,36 | Gemma | Hugging Face |
| speakleash/Bielik-11B-v3.2-Instruct | 11B | no disponible | 59,01 | no disponible en la informacion | Hugging Face |
| google/gemma-4-12B-it | 12B | no disponible | 57,28 | Gemma | Hugging Face |
| Qwen/Qwen3.5-9B | 10B | no disponible | 54,62 | no disponible en la informacion | Hugging Face |
| naiss-se/hemma-prelude-9b-v0.4 | 9B | no disponible | 44,95 | Apache-2.0 | Hugging Face |

Frente a Bielik-11B y Gemma-4-12B-it, el modelo gana por margen estrecho en la media pero destaca especialmente en Skolprov (65,91 frente a 71,95 de Bielik y 45,59 de Gemma base) y en seguimiento de instrucciones. Frente a `hemma-prelude-9b-v0.4`, ofrece mejor rendimiento sueco a cambio de una licencia Gemma mas restrictiva que la Apache-2.0 del prelude.

## Limitaciones y advertencias

- Especializado en sueco e ingles; su rendimiento en otros idiomas no esta evaluado y probablemente sea inferior al de modelos multilingues.
- Riesgo de alucinacion: aunque la model card reporta 0,64% en RAG fundamentado, sigue siendo un modelo generativo y puede inventar datos fuera de ese escenario controlado.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; hereda los sesgos de la base Gemma 4 y de los datos de post-entrenamiento suecos.
- Licencia Gemma: impone restricciones de uso comercial y obligaciones de atribucion; revisar los terminos antes de desplegar en produccion. No es una licencia permisiva tipo Apache-2.0.
- Contexto maximo no documentado: planificar el despliegue con margen y validar la ventana real antes de usarlo en RAG con documentos largos.
- Modelo de nicho con pocas descargas (237) y sin likes: menor validacion comunitaria que alternativas establecidas.
- Capacidades de tool calling y agentes no confirmadas: verificar empiricamente antes de integrarlo en pipelines de agentes.
- Version v0.5: puede haber cambios incompatibles en versiones posteriores de la serie Hemma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naiss-se/hemma-gemma-4-12b-v0.5
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Articulo tecnico (PDF): https://huggingface.co/naiss-se/hemma-gemma-4-12b-v0.5/blob/main/paper/hemma_swedish_post_training.pdf
- Fuente LaTeX del articulo: https://huggingface.co/naiss-se/hemma-gemma-4-12b-v0.5/blob/main/paper/hemma_swedish_post_training.tex
- Tracker de entrenamiento: https://learn.renaissancelabs.eu/runs/gemma-4-12b-sv-hemma-v0.5-s3c-rl/
- Leaderboard sueco de EuroEval: https://euroeval.com/leaderboards/swedish
- Modelo hermano hemma-prelude-9b-v0.4: https://huggingface.co/naiss-se/hemma-prelude-9b-v0.4
