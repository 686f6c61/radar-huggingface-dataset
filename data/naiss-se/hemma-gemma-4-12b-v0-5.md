# naiss-se/hemma-gemma-4-12b-v0.5

## Resumen

`naiss-se/hemma-gemma-4-12b-v0.5` es un modelo de lenguaje de 12 000 millones de parametros (11 959 730 224 exactos segun los pesos en safetensors) especializado en sueco mediante post-entrenamiento sobre `google/gemma-4-12B-it`. Lo desarrollan NAISS (National Academic Infrastructure for Supercomputing in Sweden) y Renaissance Labs dentro de la serie Hemma de post-entrenamiento soberano para modelos del sueco. El objetivo declarado es ofrecer un modelo abierto de clase 12B que lidere las tareas generativas del benchmark EuroEval Swedish sin sacrificar el rendimiento en ingles.

La relevancia del modelo radica en su posicionamiento en la tabla EuroEval Swedish: alcanza el primer puesto de la clase abierta de hasta 12B con una media de 59,36 en las ocho tareas canonicas, por delante de Bielik-11B-v3.2-Instruct (59,01), del propio Gemma-4-12B-it base (57,28) y de Qwen3.5-9B (54,62). El metodo de entrenamiento combina RLVR (Reinforcement Learning with Verifiable Rewards) y GRPO, segun los tags del repositorio, lo que sugiere un ajuste orientado a tareas con recompensa verificable mas que a preferencias humanas puras.

El modelo se distribuye con licencia Gemma, en formato safetensors y con pesos de 24 GB en el repositorio. Soporta sueco e ingles, y su pipeline es text-generation. La model card menciona un articulo tecnico propio (Hemma: Direct Verifiable Reinforcement Learning and Sovereign Post-Training for Swedish Language Models) y un tracker de entrenamiento en vivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer decoder-only (familia Gemma 4; tag `gemma4_unified`) |
| Parametros totales | 11 959 730 224 (12B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en safetensors) |
| Idiomas soportados | sueco (sv), ingles (en) |
| Licencia | Gemma (licencia de Google para la familia Gemma) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12B-it`, un transformer decoder-only denso de la familia Gemma 4. El tag `gemma4_unified` y el pipeline `image-text-to-text` del repositorio sugieren que la familia base admite entrada multimodal, aunque la model card se centra en generacion de texto y no detalla el uso de vision en este fine-tune concreto. El tamano del repositorio (24 GB) es coherente con pesos en bf16/fp16 de un modelo de 12B.

El post-entrenamiento se realizo mediante RLVR (Reinforcement Learning with Verifiable Rewards) con GRPO, segun los tags del repositorio y el titulo del articulo tecnico. Este enfoque optimiza el modelo frente a recompensas comprobables automaticamente, lo que resulta adecuado para tareas de benchmark con respuesta verificable (clasificacion, QA extractiva, eleccion multiple). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases adicionales de SFT o DPO; esos datos deberian consultarse en el PDF tecnico enlazado. El modelo se presenta como parte de la serie Hemma, que incluye tambien variantes sobre Prelude-9B y Qwen4-35B-A3B.

## Capacidades

- Generacion de texto conversacional en sueco e ingles, con especial enfasis en sueco.
- Razonamiento e instrucciones estrictas: la model card reporta un 85,60 % en Multi-IFEval, lo que indica buen seguimiento de instrucciones con multiples restricciones.
- RAG con bajas tasas de alucinacion: la model card cita un 0,64 % de hallucination en escenarios con contexto fundamentado (grounded RAG).
- Tareas de comprension lectora y QA en sueco (SweReC, WikiQA, SUC 3.0).
- Clasificacion linguistica y normalizacion (ScaLA-sv), relevante para preprocesado y correccion.
- Redaccion administrativa en *klarspråk* (lenguaje claro sueco), uso declarado en la model card.
- Tutoria escolar y de examenes (Skolprov), con rendimiento de 65,91 en esa tarea.
- Conocimiento factual en sueco (SvFacts) y razonamiento de sentido comun (Winogrande).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en sueco: el modelo puede gestionar conversaciones multi-turno en sueco con buen seguimiento de instrucciones (85,60 % en Multi-IFEval) y baja tasa de alucinacion en contextos fundamentados (0,64 %), lo que lo hace adecuado para respuestas basadas en documentacion corporativa recuperada.
- RAG sobre normativa y documentacion publica sueca: con un 77,20 en WikiQA y 75,37 en SUC 3.0, el modelo responde preguntas extractivas y de comprension sobre corpus suecos, lo que encaja en asistentes de administracion publica o legal tech.
- Redaccion administrativa en *klarspråk*: la model card lo posiciona explicitamente para lenguaje claro sueco, util en la administracion publica para reescribir textos tecnicos o juridicos en un registro accesible.
- Tutoria escolar y preparacion de examenes: su 65,91 en Skolprov lo hace adecuado para generar preguntas de practica y explicaciones en sueco para estudiantes de educacion secundaria.
- Correccion y normalizacion linguistica: con 62,16 en ScaLA-sv, puede integrarse en pipelines de correccion ortografica y gramatical, o como preprocesador de textos suecos antes de otras tareas de NLP.
- Clasificacion y enrutado de textos suecos: su rendimiento en SweReC (80,00) y Winogrande (48,70) permite usarlo como clasificador zero/few-shot en tareas de enrutado, moderacion o etiquetado en produccion.
- Asistente bilingue sueco-ingles: al conservar el rendimiento del base en ingles y mejorar el sueco, sirve para traduccion asistida y soporte bilingue en empresas suecas con operaciones internacionales.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre las ocho tareas generativas canonicas de EuroEval Swedish (media de 8 tareas). Comparativa dentro de la clase abierta de hasta 12B:

| Modelo | Parametros | SweReC | ScaLA-sv | SUC 3.0 | WikiQA | SweDN | Skolprov | SvFacts | Winogrande | Media 8 tareas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| naiss-se/hemma-gemma-4-12b-v0.5 | 12B | 80,00 | 62,16 | 75,37 | 77,20 | 36,64 | 65,91 | 28,90 | 48,70 | 59,36 |
| speakleash/Bielik-11B-v3.2-Instruct | 11B | 73,96 | 64,58 | 65,41 | 89,00 | 40,05 | 71,95 | 25,12 | 41,99 | 59,01 |
| google/gemma-4-12B-it (base) | 12B | 78,96 | 59,78 | 78,58 | 76,35 | 38,73 | 45,59 | 32,94 | 47,33 | 57,28 |
| Qwen/Qwen3.5-9B | 10B | 80,13 | 54,49 | 63,78 | 49,83 | 38,24 | 65,76 | 23,18 | 61,54 | 54,62 |
| google/gemma-3-12b-it | 12B | 79,38 | 59,51 | 61,45 | 74,43 | 36,80 | 54,10 | 29,82 | 34,65 | 53,77 |
| mistralai/Ministral-3-8B-Reasoning | 9B | 76,36 | 45,57 | 63,00 | 80,40 | 38,17 | 51,30 | 18,86 | 29,75 | 50,43 |
| NbAiLab/borealis-12b | 12B | 80,85 | 28,63 | 68,10 | 75,23 | 36,61 | 42,19 | 29,82 | 38,17 | 49,95 |
| AI-Sweden-Models/Llama-3-8B-instruct | 8B | 80,45 | 48,75 | 79,19 | 63,88 | 38,90 | 26,41 | 33,14 | 25,30 | 49,50 |

Metricas adicionales citadas en la model card: 85,60 % en Multi-IFEval y 0,64 % de hallucination en RAG fundamentado. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 24 GB de pesos mas overhead de activaciones y cache KV, por lo que se recomienda 1 GPU de 40-48 GB (A100 40GB, L40S, A6000) para contexto largo.
- En cuantizacion de 8 bits: en torno a 12-14 GB de VRAM, cabe en una RTX 4090 (24 GB) o RTX 3090.
- En cuantizacion de 4 bits: aproximadamente 7-9 GB, cabe en GPUs consumer de 12 GB o superiores (RTX 4070 Ti, RTX 3060 12GB) y en Apple Silicon con al menos 16 GB de memoria unificada.
- La model card indica como hardware tipico "1x 24 GB GPU / Apple Silicon", lo que sugiere que el autor considera suficiente una unica GPU de 24 GB en cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), y por compatibilidad con safetensors, vLLM, TGI, llama.cpp u Ollama tras conversion a GGUF. La model card no confirma soporte explicito de cada backend.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media EuroEval Swedish (8 tareas) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| naiss-se/hemma-gemma-4-12b-v0.5 | 12B | no disponible | 59,36 | Gemma | Hugging Face |
| speakleash/Bielik-11B-v3.2-Instruct | 11B | no disponible | 59,01 | no disponible | Hugging Face |
| google/gemma-4-12B-it | 12B | no disponible | 57,28 | Gemma | Hugging Face |
| Qwen/Qwen3.5-9B | 10B | no disponible | 54,62 | no disponible | Hugging Face |
| naiss-se/hemma-prelude-9b-v0.4 | 9B | no disponible | 44,95 | Apache-2.0 | Hugging Face |

Frente a Bielik-11B, el modelo de NAISS gana en la media global pero pierde en WikiQA (77,20 frente a 89,00), SweDN (36,64 frente a 40,05) y Skolprov (65,91 frente a 71,95). Frente a su base Gemma-4-12B-it, la mejora es notable en Skolprov (45,59 a 65,91) y ScaLA-sv (59,78 a 62,16), con ligeros descensos en SUC 3.0 y SvFacts. La variante Hemma sobre Prelude-9B ofrece licencia Apache-2.0, lo que puede ser determinante para despliegues que no acepten la licencia Gemma.

## Limitaciones y advertencias

- Licencia Gemma: no es una licencia de codigo abierto plenamente permisiva; incluye restricciones de uso aceptable y obligaciones de atribucion que deben revisarse antes de un despliegue comercial.
- El modelo esta optimizado para sueco e ingles; su rendimiento en otros idiomas no esta documentado y probablemente sea inferior al del base.
- La model card reporta un 0,64 % de hallucination solo en escenarios de RAG fundamentado; en generacion libre la tasa de alucinacion no esta cuantificada y debe evaluarse por caso de uso.
- Rendimiento limitado en SweDN (36,64) y SvFacts (28,90), por debajo de varios competidores; no es la mejor opcion para tareas de conocimiento factual denso o deteccion de sesgos en sueco.
- No hay informacion publicada sobre sesgos demograficos, politicos o de dominio del corpus de post-entrenamiento.
- El modelo se ha publicado con 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de la comunidad.
- No se detalla la longitud de contexto soportada; asumir la del base Gemma-4-12B-it sin confirmacion puede ser arriesgado en produccion.
- No hay datos publicados sobre tool calling, agentes o modo thinking; no deben asumirse estas capacidades sin validacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naiss-se/hemma-gemma-4-12b-v0.5
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Articulo tecnico (PDF): https://huggingface.co/naiss-se/hemma-gemma-4-12b-v0.5/blob/main/paper/hemma_swedish_post_training.pdf
- Fuente LaTeX del articulo: https://huggingface.co/naiss-se/hemma-gemma-4-12b-v0.5/blob/main/paper/hemma_swedish_post_training.tex
- Tracker de entrenamiento en vivo: https://learn.renaissancelabs.eu/runs/gemma-4-12b-sv-hemma-v0.5-s3c-rl/
- Leaderboard EuroEval Swedish: https://euroeval.com/leaderboards/swedish
- Modelo hermano Hemma Prelude-9B: https://huggingface.co/naiss-se/hemma-prelude-9b-v0.4
