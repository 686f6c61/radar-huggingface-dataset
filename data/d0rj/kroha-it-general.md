# d0rj/Kroha-it-general

## Resumen

Kroha-it-general es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por el usuario d0rj, afinado mediante SFT a partir de su modelo base Kroha-base. Con 71,7 millones de parametros totales, se posiciona en la categoria de modelos pequenos orientados a generacion de texto conversacional, con un enfasis claro en el multilingue: cubre ingles, ruso y hasta diez lenguas adicionales de Rusia y Asia Central (bashkir, tatar, kazajo, uzbeko, bielorruso, kirguis, yakuto, chuvasio, checheno y cabardino).

El modelo emplea una arquitectura MoE con una capa de normalizacion enrutada propia (identificada como `kroha_routed_norm` en los tags), lo que lo distingue de los transformers densos convencionales de su tamano. Requiere `trust_remote_code` para cargarse, ya que incluye codigo personalizado en el repositorio.

Su relevancia actual radica en la cobertura de lenguas de bajos recursos: la mayoria de los modelos de su escala no ofrecen soporte para idiomas como el yakuto o el cabardino, y Kroha-it-general fue entrenado con un corpus SFT que incluye datasets especificos para esas comunidades linguisticas. La licencia CC-BY-4.0 permite uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con normalizacion enrutada (`kroha_routed_norm`), codigo personalizado |
| Parametros totales | 71.685.904 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, ru, ba, tt, kk, uz, be, ky, sah, cv, ce, kbd |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Kroha-it-general es un ajuste fino supervisado (SFT) sobre Kroha-base. La arquitectura es de tipo Mixture of Experts, con una capa de normalizacion enrutada registrada como `kroha_routed_norm` en los tags del repositorio, lo que implica que la carga del modelo requiere `trust_remote_code=True`. No se dispone de informacion publica sobre el numero de expertos, la topologia de enrutamiento ni el numero de parametros activos por token.

El entrenamiento se realizo sobre una mezcla extensa de datasets SFT que combina corpus generalistas (WildChat-4.8M, tulu-3-sft-mixture, smol-smoltalk, smoltalk2, no_robots, dolly-15k), datos matematicos (orca-math-word-problems-200k, mathematics_dataset), datos de instrucciones en ruso (OpenHermes-2.5-ru, ru-instruct, saiga_scored, GrandMaster-PRO-MAX, Grounded-RAG-RU-v2), corpus multilingues de CohereLabs (aya_dataset, aya_collection_language_split) y datasets especificos para lenguas de bajos recursos (kazakh-instruction-v2, sakha-judge, kakugo-tat, kakugo-bak, kakugo-chv, circassian-parallel-corpus, trilingual-parallel-phrasebooks-bgpu). Tambien incluye datos de tool calling (Synth-APIGen-v0.1) y corpus paralelos de Tatoeba y TowerBlocks. No se especifica el numero total de tokens de entrenamiento ni si hubo fases de RLHF o DPO posteriores al SFT.

## Capacidades

- Generacion de texto conversacional multi-turno en los doce idiomas declarados.
- Razonamiento basico y respuesta a instrucciones, con resultados medibles en IFEval (31,2 % loose a nivel de instruccion).
- Generacion de codigo limitada: pass@1 de 4,88 % en HumanEval y 0 % en MBPP, lo que indica competencia muy basica.
- Aritmetica y matematicas elementales: 2,20 % de exact match flexible en GSM8K y 0 % en MATH-500.
- Soporte de tool calling / function calling, segun el dataset Synth-APIGen-v0.1 incluido en el entrenamiento (no se documenta el formato exacto de invocacion).
- Capacidades multilingues en lenguas de Rusia y Asia Central, incluyendo bashkir, tatar, kazajo, uzbeko, bielorruso, kirguis, yakuto, chuvasio, checheno y cabardino.
- No se declaran capacidades de vision, audio ni modo thinking explicito.

## Casos de uso

- Prototipado de asistentes conversacionales multilingues en lenguas de bajos recursos: el modelo permite construir demos en yakuto, chuvasio o cabardino sin depender de APIs propietarias que no cubren esos idiomas.
- Clasificacion y respuesta a preguntas de conocimiento general de dominio acotado: con un 55,1 % en BoolQ y 73,3 % en SciQ, es utilizable en tareas de QA simple donde la precision estricta no sea critica.
- Generacion de texto creativo y parafrasis en ruso e ingles: el corpus SFT incluye WildChat y tulu-3, lo que le da cierta soltura conversacional en esos dos idiomas.
- Traduccion asistida entre lenguas de la familia turquica y el ruso: los corpus paralelos de Tatoeba, TowerBlocks y los phrasebooks trilinguies del entrenamiento favorecen este tipo de tarea.
- Filtrado y etiquetado de datos en pipelines de NLP: por su tamano reducido (71,7 M de parametros, 0,3 GB en safetensors), puede ejecutarse en CPU o GPU de gama baja para preprocesar grandes volumenes.
- Educacion y divulgacion: generacion de explicaciones breves y ejercicios en lenguas minoritarias para plataformas educativas locales.
- Investigacion sobre arquitecturas MoE de escala pequena: sirve como banco de pruebas para estudiar enrutamiento y normalizacion en modelos compactos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (zero-shot, no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| GSM8K | exact_match flexible-extract | 2,20 |
| GSM8K | exact_match strict-match | 0,00 |
| MATH-500 | exact_match | 0,00 |
| HumanEval Instruct | pass@1 | 4,88 |
| MBPP | pass@1 | 0,00 |
| MMLU (EN) | acc | 24,04 |
| Global-MMLU (RU) | acc | 24,10 |
| ARC-Challenge | acc / acc_norm | 18,26 / 23,04 |
| ARC-Easy | acc / acc_norm | 36,49 / 33,67 |
| HellaSwag | acc / acc_norm | 28,00 / 28,31 |
| WinoGrande | acc | 48,46 |
| BoolQ | acc | 55,11 |
| TruthfulQA MC2 | acc | 47,13 |
| IFEval | inst_level loose / strict | 31,18 / 28,18 |
| IFEval | prompt_level loose / strict | 18,30 / 17,01 |
| OpenBookQA | acc / acc_norm | 13,80 / 32,20 |
| PIQA | acc / acc_norm | 58,38 / 55,93 |
| SciQ | acc / acc_norm | 73,30 / 61,90 |

Los valores de MMLU y GSM8K estan proximos al azar o por debajo de lo esperable en modelos de su escala, lo que sugiere que el modelo no esta optimizado para razonamiento complejo ni matematicas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (71,7 M de parametros, ~0,29 GB de pesos), y menos de 0,5 GB en fp16 o bf16.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobredimensionada; tambien funciona en CPU sin problema.
- Cabe holgadamente en GPU consumer, en iGPU e incluso en dispositivos moviles si se cuantiza.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por el codigo personalizado `kroha_routed_norm`). No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible, y el uso de codigo personalizado puede limitar esos backends.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Kroha-it-general | 71,7 M (MoE) | no disponible | CC-BY-4.0 | 12 idiomas, SFT sobre Kroha-base |
| SmolLM2-135M-Instruct | 135 M | 8.192 tokens | Apache-2.0 | Solo ingles, denso, mas capaz en tareas generales |
| Qwen2.5-0.5B-Instruct | 494 M | 32.768 tokens | Apache-2.0 | Multilingue amplio, denso, rendimiento muy superior |
| TinyLlama-1.1B-Chat | 1,1 B | 2.048 tokens | Apache-2.0 | Denso, solo ingles, mayor capacidad general |

La comparativa es orientativa: Kroha-it-general compite en la liga de modelos sub-100M, donde su principal diferenciador es la cobertura de lenguas de bajos recursos, no el rendimiento en benchmarks estandar.

## Limitaciones y advertencias

- Rendimiento muy bajo en razonamiento, matematicas y codigo: MMLU 24 %, GSM8K 2,2 %, MATH-500 0 %, MBPP 0 %. No es apto para tareas que requieran precision factual o logica compleja.
- Riesgo alto de alucinacion: el tamano reducido y los resultados en TruthfulQA (47,1 %) indican que puede generar afirmaciones incorrectas con fluidez.
- Longitud de contexto no documentada: no se puede garantizar el manejo de conversaciones largas ni de documentos extensos.
- Cobertura desigual entre idiomas: los datos de entrenamiento estan sesgados hacia ingles y ruso; las lenguas de bajos recursos tienen corpus mucho menores y calidad variable.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; conviene auditar el repositorio antes de usarlo en produccion.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero no se ofrece garantia ni soporte.
- Sin datos verificados de benchmarks: todos los resultados son declarados por el autor y no han sido reproducidos de forma independiente.
- No se declaran capacidades multimodales ni modo thinking; el soporte de tool calling no esta documentado en formato ni fiabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/d0rj/Kroha-it-general
- Modelo base: https://huggingface.co/d0rj/Kroha-base
- Dataset WildChat-4.8M: https://huggingface.co/datasets/allenai/WildChat-4.8M
- Dataset tulu-3-sft-mixture: https://huggingface.co/datasets/allenai/tulu-3-sft-mixture
- Dataset smoltalk2: https://huggingface.co/datasets/HuggingFaceTB/smoltalk2
- Dataset aya_dataset: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset Synth-APIGen-v0.1: https://huggingface.co/datasets/argilla/Synth-APIGen-v0.1
