# naiss-se/hemma-qwen4-35b-a3b-v0.5

## Resumen

`naiss-se/hemma-qwen4-35b-a3b-v0.5` es un modelo de lenguaje en sueco desarrollado por NAISS y Renaissance Labs dentro de la serie de post-entrenamiento Hemma. Se construye sobre `Qwen/Qwen4-35B-A3B`, un transformer de mezcla de expertos (MoE) con 35 mil millones de parametros totales y 3 mil millones activos por token, y anade un ajuste fino orientado a razonamiento e instrucciones en sueco mediante aprendizaje por refuerzo verificable (RLVR) con GRPO directamente sobre politica.

El modelo resuelve el problema de la degradacion que sufre el ajuste supervisado (SFT) clasico en tareas linguisticas suecas: en la ablacion de la version v0.4, el pipeline SFT-first hizo caer la puntuacion en ScaLA-sv de 69,3 a 23,2 y triplico la tasa de alucinacion en RAGTruth-sv. Esta version, entrenada sin SFT previo, conserva la calibracion del modelo base y mejora ligeramente el rendimiento global en la bateria EuroEval sueca.

Es relevante porque demuestra que el RL directo sobre politica puede adaptar un modelo multilingue grande a un idioma de recursos medios sin sacrificar capacidades generales, y porque ofrece licencia Apache-2.0 sobre un modelo de 35B-A3B, lo que facilita su despliegue en infraestructura propia. El contexto maximo no se detalla en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), familia Qwen4 |
| Parametros totales | 55.964.637.040 (segun safetensors); el autor indica 35B-A3B |
| Parametros activos | 3B (indicado por el autor, nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan GGUF ni otras variantes) |
| Idiomas soportados | sueco (sv) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de `Qwen/Qwen4-35B-A3B`: un transformer con enrutamiento por expertos que activa aproximadamente 3 mil millones de parametros por token sobre un total de 35 mil millones (55,96 mil millones segun el recuento real de safetensors). La innovacion principal del ajuste es metodologica: en lugar de un pipeline SFT-first seguido de RL, se aplica GRPO directamente sobre politica (Direct On-Policy GRPO) con recompensas verificables (RLVR), partiendo del modelo base sin fase supervisada intermedia.

El autor documenta que este enfoque evita el colapso inducido por SFT observado en su ablacion v0.4 (caida de 69,3 a 23,2 en ScaLA-sv y aumento de la alucinacion de 0,83% a 2,40% en RAGTruth-sv). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset de RLVR ni los detalles de las funciones de recompensa. El entrenamiento se realizo en infraestructura NAISS y el seguimiento esta publicado en un tracker en linea.

## Capacidades

- Generacion de texto y razonamiento en sueco e ingles, con enfasis en tareas de razonamiento multi-paso (zebra-puzzles-easy-sv: 96,50 few-shot).
- Instrucciones estrictas y formato: multi-ifeval-sv 77,14 en 0-shot, ligeramente por encima del base (76,53).
- Clasificacion y comprension linguistica sueca: ScaLA-sv 71,39, SUC 3.0 81,36, SweReC 79,46.
- Conocimiento factual en sueco: Swedish Facts 42,38, con una mejora de +2,50 respecto al base.
- Razonamiento de sentido comun: Winogrande-sv 79,88 (+1,14 sobre el base).
- Traduccion ingles-sueco: flores-en-sv 63,95 few-shot y wmt24pp-en-sv 58,39 few-shot.
- Respuesta a preguntas con recuperacion: WikiQA 76,45 y baja tasa de alucinacion en RAGTruth-sv (0,83%).
- Capacidad multimodal de entrada declarada por el pipeline `image-text-to-text` en los tags de Hugging Face, aunque no se detalla en la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento juridico y de politicas publicas en sueco: el modelo encabeza la comparativa EuroEval sueca en su clase y mantiene 71,39 en ScaLA-sv, lo que lo hace adecuado para analisis de textos normativos, resumenes de expedientes y clasificacion de documentos administrativos.
- Atencion al cliente automatizada en sueco: con 0,83% de alucinacion en RAGTruth-sv, es apropiado para pipelines RAG donde la fidelidad al contexto recuperado es critica y el coste de una respuesta inventada es alto.
- Generacion aumentada por recuperacion (RAG) sobre corpus suecos: combinado con el modelo de embeddings `naiss-se/sv-embed-saga-v2` del mismo ecosistema, forma una pila completa de recuperacion y generacion en sueco.
- Traduccion EN-SV en produccion editorial: los resultados en flores-en-sv (63,95) y wmt24pp-en-sv (58,39) permiten usarlo como motor de traduccion asistida o primera pasada en flujos de localizacion.
- Clasificacion y extraccion de entidades en textos suecos: SUC 3.0 en 81,36 y ScaLA-sv en 71,39 lo habilitan para etiquetado morfosintactico, moderacion de contenido y enrutamiento de tickets.
- Razonamiento multi-paso en agentes: los 96,50 en zebra-puzzles-easy-sv y 77,14 en multi-ifeval-sv sugieren buen desempeno en tareas de planificacion con formato estricto, util para orquestacion de flujos con salidas estructuradas.
- Evaluacion y auditoria de calidad linguistica: el ecosistema Ting del mismo autor usa modelos de este tipo como referencia para enrutamiento y abtencion conformal en pipelines de control de calidad.

## Benchmarks y rendimiento

Resultados EuroEval suecos publicados en la model card (clase 24B-40B de pesos abiertos). Las tareas marcadas como few-shot son `swerec`, `scala-sv`, `suc3`, `multi-wiki-qa-sv` y `swedn`; el resto son 0-shot.

| Modelo | Parametros | SweReC | ScaLA-sv | SUC 3.0 | WikiQA | SweDN | Skolprov | SvFacts | Winogrande | Media 8 tareas |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| hemma-qwen4-35b-a3b-v0.5 | 35B-A3B | 79,46 | 71,39 | 81,36 | 76,45 | 36,87 | 86,24 | 42,38 | 79,88 | 69,25 |
| Qwen4-35B-A3B (base) | 35B-A3B | 79,67 | 72,47 | 81,47 | 76,44 | 36,90 | 86,77 | 39,88 | 78,74 | 69,04 |
| Qwen3.6-27B-FP8 | 28B | 76,56 | 63,98 | 83,47 | 74,55 | 37,29 | 81,78 | 35,07 | 80,47 | 66,65 |
| Qwen3.8-27B | 28B | 76,46 | 67,03 | 85,91 | 73,82 | 38,07 | 78,59 | 23,72 | 75,33 | 64,87 |
| Qwen3.5-35B-A3B-FP8 | 34B-A3B | 78,29 | 66,01 | 72,68 | 68,96 | 38,42 | 82,15 | 22,47 | 77,90 | 63,36 |
| gemma-4-31B-it | 31B | 79,02 | 71,36 | 81,09 | 74,62 | 39,58 | 58,00 | 36,59 | 64,67 | 63,12 |
| borealis2-31b-preview | 31B | 78,68 | 64,68 | 82,90 | 78,05 | 40,93 | 50,65 | 28,71 | 64,09 | 61,09 |
| Mistral-Small-3.1-24B-Instruct | 24B | 79,45 | 63,94 | 72,06 | 80,08 | 37,97 | 61,50 | 35,46 | 49,61 | 60,01 |
| gemma-4-26B-A4B-it | 26B-A4B | 78,06 | 63,52 | 78,78 | 73,78 | 39,10 | 50,25 | 41,31 | 45,72 | 58,81 |

Resultados adicionales citados en la model card:

| Tarea | Resultado hemma v0.5 | Base Qwen4-35B-A3B |
|---|---:|---:|
| ragtruth-sv (tasa de alucinacion, menor es mejor) | 0,83% | 0,84% |
| zebra-puzzles-easy-sv (few-shot / 0-shot) | 96,50 / 96,26 | 0-shot 95,16 |
| multi-ifeval-sv (0-shot) | 77,14 | 76,53 |
| flores-en-sv (few-shot / 0-shot) | 63,95 / 62,10 | no disponible |
| wmt24pp-en-sv (few-shot / 0-shot) | 58,39 / 51,69 | no disponible |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 112 GB solo para pesos (el repositorio ocupa 111,9 GB), lo que requiere multiples GPU o una GPU con memoria unificada de gran capacidad.
- GPU recomendadas: 2x A100 80GB o 2x H100 80GB en BF16; una sola H100 80GB no es suficiente para BF16 completo y requeriria cuantizacion.
- Cuantizacion en 8 bits: alrededor de 56 GB, viable en una A100/H100 de 80 GB o en configuraciones de 2x RTX 4090 con paralelismo.
- Cuantizacion en 4 bits: alrededor de 28 GB, cabe en una RTX 4090 (24 GB) solo con offload parcial o en una RTX 6000 Ada / L40S de 48 GB.
- Consumer GPU: una RTX 4090 de 24 GB puede ejecutar versiones en 4 bits con offload de capas a CPU; no es viable en BF16.
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI para servidores con multiples GPU; llama.cpp u Ollama solo si se generan pesos GGUF, que no se distribuyen en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser un MoE con 3B activos, el coste por token es inferior al de un denso de 35B, pero no se publican cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media EuroEval SV | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| hemma-qwen4-35b-a3b-v0.5 | 35B-A3B | no disponible | 69,25 | Apache-2.0 | Hugging Face, 311 descargas |
| Qwen4-35B-A3B (base) | 35B-A3B | no disponible | 69,04 | Apache-2.0 (heredada) | Hugging Face |
| gemma-4-31B-it | 31B | no disponible | 63,12 | Gemma | Hugging Face |
| Mistral-Small-3.1-24B-Instruct | 24B | no disponible | 60,01 | Apache-2.0 | Hugging Face |
| borealis2-31b-preview | 31B | no disponible | 61,09 | no disponible | Hugging Face |

Frente al base, la mejora es marginal en la media (69,25 frente a 69,04) pero se concentra en conocimiento factual sueco (+2,50) y sentido comun (+1,14), a costa de ligeras perdidas en SweReC (-0,21), ScaLA-sv (-1,08) y Skolprov (-0,53). Frente a los densos de 24-31B de la comparativa, la ventaja principal es la licencia Apache-2.0 combinada con el mejor promedio de la clase.

## Limitaciones y advertencias

- Idiomas limitados a sueco e ingles; el rendimiento en otros idiomas no esta evaluado y probablemente sea inferior al del base.
- Sesgos conocidos: no documentados en la model card. Al derivar de Qwen4, hereda los sesgos del corpus de preentrenamiento del modelo base, no auditados en esta ficha.
- Riesgo de alucinacion: la tasa en RAGTruth-sv es baja (0,83%), pero se mantiene la advertencia general de verificar salidas en dominios factuales y legales.
- El recuento real de parametros en safetensors (55,96 mil millones) no coincide con la nomenclatura comercial 35B-A3B; conviene planificar el hardware con el dato real del repositorio.
- No se distribuyen pesos cuantizados (GGUF, AWQ, GPTQ) en el repositorio, lo que complica el despliegue en hardware de consumo sin trabajo adicional de conversion.
- Los resultados EuroEval son locales y estan pendientes de verificacion oficial (issue EuroEval#2395); deben tratarse como preliminares hasta su publicacion en el leaderboard.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen4 puede tener terminos adicionales que conviene revisar antes de desplegar en produccion.
- No hay informacion sobre tool calling, modo thinking ni capacidades multimodales efectivas, a pesar de los tags `image-text-to-text`; no deben asumirse en produccion sin validacion.
- El modelo tiene 0 likes y 311 descargas en el momento de la consulta, lo que indica una validacion externa todavia escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naiss-se/hemma-qwen4-35b-a3b-v0.5
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper tecnico (PDF): https://huggingface.co/naiss-se/hemma-qwen4-35b-a3b-v0.5/blob/main/paper/hemma_swedish_post_training.pdf
- Fuente LaTeX del paper: https://huggingface.co/naiss-se/hemma-qwen4-35b-a3b-v0.5/blob/main/paper/hemma_swedish_post_training.tex
- Tracker de entrenamiento: https://learn.renaissancelabs.eu/runs/qwen4-35b-a3b-sv-hemma-v0.5-direct-rl/
- Issue de verificacion EuroEval: https://github.com/EuroEval/EuroEval/issues/2395
- Leaderboard sueco de EuroEval: https://euroeval.com/leaderboards/swedish
- Modelo hermano compacto: https://huggingface.co/naiss-se/hemma-gemma-4-12b-v0.7
- Modelo soberano EU 9B: https://huggingface.co/naiss-se/hemma-prelude-9b-v0.4
- Modelo de embeddings sueco: https://huggingface.co/naiss-se/sv-embed-saga-v2
- Cascada Ting 0.4B: https://huggingface.co/naiss-se/ting-saga-0.4b-v1
- Cascada Ting 4B: https://huggingface.co/naiss-se/ting-qwen35-4b-v1
- Cascada Ting 31B: https://huggingface.co/naiss-se/ting-gemma4-31b-v1
