# naiss-se/hemma-qwen4-35b-a3b-v0.5

## Resumen

`naiss-se/hemma-qwen4-35b-a3b-v0.5` es un modelo de lenguaje sueco de tipo Mixture-of-Experts (MoE) desarrollado por NAISS y Renaissance Labs dentro de la serie de post-entrenamiento sueco **Hemma**. Se construye como un ajuste fino del modelo base `Qwen/Qwen4-35B-A3B` y esta orientado a razonamiento e instrucciones en sueco, con capacidades adicionales en ingles. El modelo declara 35B parametros totales con 3B activos por token, lo que lo situa en la categoria de MoE de gran tamano pero bajo coste de inferencia por token.

El modelo se presenta como el buque insignia de la pila de IA sueca de NAISS, con el objetivo declarado de ofrecer un LLM soberano para tareas de razonamiento complejo, analisis legal y de politicas publicas, flujos de agencia multi-paso y clasificacion/NER de alta precision en sueco. Segun la model card, ocupa el primer puesto en la clase abierta de 24B-40B del ranking EuroEval Swedish Generative Leaderboard con una media de 69,25 en 8 tareas, por delante de alternativas como `Qwen3.6-27B-FP8` y `gemma-4-31B-it`.

La relevancia actual del modelo radica en su enfoque de entrenamiento: en lugar de SFT off-policy previo, se entrena directamente con GRPO on-policy (RLVR) sobre el modelo base, lo que segun el autor evita la degradacion observada en su ablacion `v0.4` (donde `scala-sv` cayo de 69,3 a 23,2). La licencia es Apache-2.0 y los pesos se distribuyen en formato safetensors con 111,9 GB de repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), familia Qwen4 |
| Parametros totales | 55.964.637.040 (55,96B segun safetensors); la model card declara 35B |
| Parametros activos | 3B (declarado, A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 tras el merge) |
| Idiomas soportados | sueco (sv), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un Mixture-of-Experts de la familia Qwen4, con 35B parametros totales y 3B activos por token segun la model card, aunque el recuento real de safetensors asciende a 55,96B parametros. Se desconoce la composicion exacta de expertos, el numero de capas y la longitud de contexto nativa, ya que la informacion proporcionada no los detalla. El pipeline declarado es `text-generation` y la arquitectura aparece etiquetada como `qwen4_moe`, con soporte de `image-text-to-text` en los tags de Hugging Face, lo que sugiere capacidades multimodales heredadas del modelo base.

El entrenamiento se realizo mediante **Direct On-Policy GRPO (RLVR)** directamente desde `Qwen/Qwen4-35B-A3B`, sin una fase previa de SFT off-policy. Los hiperparametros declarados son `G=4`, `beta=0.04`, LoRA con `r=16`, `lr=1.5e-6` y 600 pasos, con merge final a BF16. El computo empleado fue 1x NVIDIA H200 durante 12,34 GPU-h en el cluster Berzelius. Los entornos de RL verificables son `naiss-se/svenska-rl` (43 entornos del sector publico y regulatorio sueco) y `RenaissanceLabsEU/svenska-agency-rl-v1` (verificadores deterministas de agencias). Esta eleccion de RLVR directo sobre el base es la innovacion tecnica central y, segun el autor, preserva capacidades que el SFT degradaba.

## Capacidades

- Generacion de texto y razonamiento en sueco e ingles, con enfasis en tareas de razonamiento multi-paso.
- Razonamiento sobre normativa y documentacion del sector publico sueco, gracias a los entornos RLVR de agencias regulatorias.
- Clasificacion y reconocimiento de entidades nombradas (NER) de alta precision en sueco (segun la model card, `skolprov 86,24` y `scala-sv 71,39`).
- Resolucion de puzzles logicos tipo zebra (`zebra-puzzles-easy-sv` 96,50 few-shot / 96,26 zero-shot).
- Seguimiento de instrucciones multi-IFEval en sueco (77,14 zero-shot, superior al base 76,53).
- Traduccion EN-SV y SV-EN (evaluada en `flores-en-sv` y `wmt24pp-en-sv`).
- Capacidad multimodal image-text-to-text declarada en los tags de Hugging Face, aunque no se detalla en la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: implicito por los entornos de agencia, pero sin detalle tecnico en la model card.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- **Analisis legal y de politicas publicas en sueco**: el modelo se entrena con verificadores de agencias regulatorias suecas, por lo que puede resumir y razonar sobre normativa, circular instrucciones y comparar articulado con trazabilidad verificable en los entornos de RL.
- **Flujos de agencia multi-paso**: los entornos `svenska-agency-rl-v1` estan disenados para tareas de agencia, de modo que el modelo puede encadenar pasos de consulta, validacion y respuesta en tramites administrativos simulados.
- **Clasificacion y NER de documentos suecos**: con `skolprov 86,24` y `scala-sv 71,39`, es adecuado para etiquetado de entidades, clasificacion de textos administrativos y extraccion estructurada en pipelines de ingestion documental.
- **Atencion al cliente automatizada en sueco**: el modelo mantiene conversaciones multi-turno en sueco con buen seguimiento de instrucciones (multi-IFEval 77,14) y baja tasa de alucinacion declarada (0,83% en `ragtruth-sv`), lo que reduce el riesgo en respuestas sensibles.
- **RAG sobre corpus suecos**: combinado con el modelo de embeddings `naiss-se/sv-embed-saga-v2` de la misma familia, sirve como generador en pipelines de recuperacion aumentada para bases de conocimiento en sueco, con la ventaja de una tasa de alucinacion declarada baja.
- **Traduccion EN-SV en entornos editoriales o institucionales**: las puntuaciones en `flores-en-sv` (63,95 few-shot) y `wmt24pp-en-sv` (58,39 few-shot) lo hacen utilizable para traduccion asistida de documentacion oficial, aunque por debajo de modelos especializados.
- **Razonamiento logico y puzzles**: con 96,50 en `zebra-puzzles-easy-sv`, es adecuado para tareas de deduccion, generacion de tests logicos y evaluacion de razonamiento en sueco.
- **Despliegue soberano en infraestructura europea**: al ser Apache-2.0 y entrenado en Berzelius (Suecia), encaja en requisitos de soberania de datos para administraciones publicas de la UE.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre el EuroEval Swedish Generative Leaderboard (clase abierta 24B-40B). Las tareas `swerec`, `scala-sv`, `suc3`, `multi-wiki-qa-sv` y `swedn` son few-shot; `skolprov`, `swedish-facts` y `winogrande-sv` se reportan 0-shot.

| Tarea | hemma-qwen4-35b-a3b-v0.5 | Qwen3.6-27B-FP8 | Qwen3.8-27B | gemma-4-31B-it |
|---|---:|---:|---:|---:|
| SweReC | 79,46 | 76,56 | 76,46 | 79,02 |
| ScaLA-sv | 71,39 | 63,98 | 67,03 | 71,36 |
| SUC 3.0 | 81,36 | 83,47 | 85,91 | 81,09 |
| WikiQA | 76,45 | 74,55 | 73,82 | 74,62 |
| SweDN | 36,87 | 37,29 | 38,07 | 39,58 |
| Skolprov | 86,24 | 81,78 | 78,59 | 58,00 |
| SvFacts | 42,38 | 35,07 | 23,72 | 36,59 |
| Winogrande | 79,88 | 80,47 | 75,33 | 64,67 |
| **Media 8 tareas** | **69,25** | 66,65 | 64,87 | 63,12 |

Resultados adicionales declarados:

| Tarea | Resultado |
|---|---:|
| zebra-puzzles-easy-sv (few-shot / 0-shot) | 96,50 / 96,26 |
| multi-ifeval-sv (0-shot) | 77,14 |
| ragtruth-sv hallucination rate (0-shot, menor es mejor) | 0,83% |
| flores-en-sv (few-shot / 0-shot) | 63,95 / 62,10 |
| wmt24pp-en-sv (few-shot / 0-shot) | 58,39 / 51,69 |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 112 GB solo para pesos, mas overhead de activaciones y cache KV; requiere multiples GPU o una GPU de gran memoria.
- En cuantizacion de 8 bits, el peso se reduce a unos 56 GB; en 4 bits, a unos 28 GB, aunque el autor no publica versiones cuantizadas oficiales.
- GPU recomendadas: 1x NVIDIA H200 (usada en entrenamiento), A100 80GB, H100 80GB; para BF16 se necesitan al menos dos GPU de 80 GB o una unica GPU con 141 GB como H200.
- Cabe en GPU consumer solo con cuantizacion agresiva (4 bits) en tarjetas de 24-32 GB como RTX 4090 o RTX 5090, con degradacion potencial y sin garantias del autor.
- Opciones de despliegue: transformers (libreria declarada), potencialmente vLLM y TGI para safetensors; llama.cpp y Ollama requeririan conversion a GGUF no publicada.
- Latencia y throughput: no disponibles. Al ser MoE con 3B activos, el coste por token deberia ser sustancialmente menor que un denso de 35B, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media EuroEval SV (8 tareas) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| hemma-qwen4-35b-a3b-v0.5 | 35B-A3B (55,96B reales) | no disponible | 69,25 | Apache-2.0 | Hugging Face |
| Qwen3.6-27B-FP8 | 28B | no disponible | 66,65 | no disponible | Hugging Face |
| Qwen3.8-27B | 28B | no disponible | 64,87 | no disponible | Hugging Face |
| gemma-4-31B-it | 31B | no disponible | 63,12 | Gemma | Hugging Face |
| NbAiLab/borealis2-31b-preview | 31B | no disponible | 61,09 | no disponible | Hugging Face |

El modelo lidera la clase 24B-40B en la media de 8 tareas, con ventaja de +2,60 sobre el segundo. Destaca especialmente en `skolprov` (86,24 frente a 81,78 del siguiente) y `SvFacts` (42,38), mientras que pierde en `SUC 3.0` frente a Qwen3.8-27B (85,91) y en `SweDN` frente a gemma-4-31B-it (39,58).

## Limitaciones y advertencias

- El recuento real de parametros en safetensors (55,96B) no coincide con los 35B declarados en la model card; conviene verificar la configuracion antes de dimensionar infraestructura.
- No se detalla la longitud de contexto soportada, lo que impide garantizar ventanas largas en produccion.
- El modelo esta especializado en sueco e ingles; su rendimiento en otros idiomas no esta evaluado y probablemente sea limitado.
- La tasa de alucinacion declarada (0,83% en `ragtruth-sv`) proviene de una unica evaluacion y no debe extrapolarse a todos los dominios.
- No se publican datos sobre sesgos, filtrado de datos de entrenamiento ni evaluaciones de seguridad.
- El entrenamiento se realizo con LoRA r=16 y 600 pasos sobre el base; el alcance del ajuste es acotado y puede no cubrir dominios fuera del sector publico sueco.
- Aunque la licencia es Apache-2.0, los terminos del modelo base `Qwen/Qwen4-35B-A3B` deben respetarse en uso comercial.
- No hay versiones cuantizadas oficiales (GGUF, AWQ, GPTQ) publicadas, lo que complica el despliegue en hardware consumer.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la ficha, por lo que no existe validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naiss-se/hemma-qwen4-35b-a3b-v0.5
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper tecnico (PDF): ./paper/hemma_swedish_post_training.pdf
- Fuente LaTeX del paper: ./paper/hemma_swedish_post_training.tex
- Tracker de entrenamiento: https://learn.renaissancelabs.eu/runs/qwen4-35b-a3b-sv-hemma-v0.5-direct-rl/
- Leaderboard EuroEval sueco: https://euroeval.com/leaderboards/swedish
- Dataset de entornos RL: https://huggingface.co/datasets/naiss-se/svenska-rl
- Dataset de verificadores de agencia: https://huggingface.co/datasets/RenaissanceLabsEU/svenska-agency-rl-v1
- Modelo compacto de la familia: https://huggingface.co/naiss-se/hemma-gemma-4-12b-v0.5
- Modelo soberano 9B: https://huggingface.co/naiss-se/hemma-prelude-9b-v0.4
- Modelo de embeddings sueco: https://huggingface.co/naiss-se/sv-embed-saga-v2
- Modelo de decision 31B: https://huggingface.co/naiss-se/sv-decision-gemma4-31b
- Modelo de decision 4B: https://huggingface.co/naiss-se/sv-decision-qwen35-4b
