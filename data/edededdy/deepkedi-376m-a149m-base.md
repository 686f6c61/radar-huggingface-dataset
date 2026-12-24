# edededdy/DeepKedi-376M-A149M-Base

## Resumen

DeepKedi-376M-A149M-Base es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) entrenado desde cero por el autor independiente edededdy, que reproduce la arquitectura de DeepSeek-V3 (Multi-Head Latent Attention + DeepSeekMoE) a escala de modelo pequeno (SLM). Cuenta con 375,68 millones de parametros totales y 149,19 millones de parametros activos por token (124,02 millones activos sin embeddings), lo que lo situa comodamente por debajo de los 400 millones totales.

Se trata de la version base completada tras 25.000 millones de tokens unicos de entrenamiento, con una fase de annealing final sobre 4.000 millones de tokens curados tras un plateau WSD de 21.000 millones. El entrenamiento se realizo en GPUs de consumo y single-GPU en RunPod (L40S y RTX 4090) con un coste total de aproximadamente 113 dolares, lo que resulta relevante como demostracion de que un MoE estilo DeepSeek puede entrenarse desde cero con presupuesto minimo.

La relevancia actual radica en su rendimiento por parametro activo: con 149 millones de parametros activos y 25.000 millones de tokens, supera a modelos densos mucho mayores en tareas como HumanEval, ARC-Challenge o SciQ, y ofrece soporte nativo en `transformers` con `trust_remote_code=True` verificado con 0.0 de diferencia maxima absoluta en logits frente a la implementacion nativa `deepkedi`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Multi-Head Latent Attention (MLA) y DeepSeekMoE; 2 capas densas de preludio (L00-L01) que sustituyen al MoE, seguidas de 16 capas MoE |
| Parametros totales | 375.681.312 (375,68M) |
| Parametros activos | 149,19M por token (124,02M activos sin embeddings) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo publica pesos en safetensors; el autor recomienda bfloat16) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`, `custom_code`) |

## Arquitectura y entrenamiento

La arquitectura replica el diseno DeepSeek-V3 a escala reducida: Multi-Head Latent Attention (MLA) para comprimir el KV cache y DeepSeekMoE con routing por token en 16 capas, mas 2 capas densas iniciales (L00-L01) que actuan como preludio antes del MoE. Segun la model card, el reparto de carga entre expertos esta equilibrado: 0 de 160 expertos muertos, con una mediana de 1,233x y un peor caso de 1,740x de carga por capa en las 16 capas MoE.

El entrenamiento se realizo desde cero sobre 25.000 millones de tokens unicos sin repeticion de epocas (factor 3,33x respecto a la estimacion Chinchilla), dividido en dos fases: un plateau WSD constante de 21.000 millones de tokens (Stage 1) y un cooldown lineal curado de 4.000 millones de tokens (Stage 2). Los datasets empleados incluyen FineWeb-Edu, Wikipedia, SmolLM Corpus, Cosmopedia, CodeParrot Clean, NVIDIA OpenCodeInstruct, CodeFeedback-Filtered-Instruction, FineMath, SmolTalk y Tulu-3 SFT Mixture. Durante el Stage 2 se incluyo un mid-training ligero con formato ChatML. No se ha aplicado Stage 3 SFT, GRPO RL ni extension de contexto en esta release.

## Capacidades

- Generacion de texto autoregresiva en ingles y finalizacion de codigo Python (funciones, tests unitarios simples).
- Razonamiento de sentido comun y conocimiento cientifico basico evaluado en ARC-Easy, ARC-Challenge, SciQ y PIQA.
- Aritmetica elemental y algebra basica (evaluado en ArithMark-3.0 con 46,40%).
- Resolucion de problemas de matematicas de nivel escolar (FineMath en el dataset de entrenamiento).
- Generacion de codigo e instrucciones gracias a los datasets CodeParrot, OpenCodeInstruct y CodeFeedback.
- Mid-training ligero con ChatML que permite cierto seguimiento de formato de chat, aunque es un modelo Base sin SFT dedicado.
- No dispone de tool calling, function calling, capacidad de agentes, vision, audio ni modo thinking explicitos en la informacion disponible.
- Capacidades multilingues limitadas al ingles; no se reporta soporte de castellano.

## Casos de uso

- Autocompletado de funciones Python en editores: el modelo completa firmas y cuerpos de funciones con un 18,90% de Pass@1 en HumanEval greedy 0-shot y 9/9 en sondas unit-test, adecuado para sugerencias inline en IDE con presupuesto de VRAM minimo.
- Generacion de ejercicios de matematicas escolares: gracias a FineMath y ArithMark-3.0 (46,40%), puede usarse como generador de problemas de aritmetica y algebra basica en herramientas educativas.
- Clasificacion y respuesta a preguntas cientificas de opcion multiple: su 80,50% en SciQ y 55,64% en ARC-Easy lo hacen util como clasificador zero-shot en pipelines de QA cientifico con bajo coste.
- Prototipos de investigacion sobre arquitecturas MoE: al ser reproducible en single-GPU con ~113 dolares de computo y soportar `trust_remote_code`, sirve como banco de pruebas para estudiar routing, balanceo de expertos y MLA.
- Herramientas de generacion de texto en entornos con VRAM limitada: al tener 149M parametros activos y caber en RTX 4090 o incluso GPUs consumer inferiores, puede desplegarse en local para generacion de prosa con sampling (temperature=0.7, top_p=0.9, repetition_penalty=1.15).
- Benchmarking academico de eficiencia de parametros: ofrece una referencia reproducible (25B tokens, 3,33x Chinchilla) para comparar SLMs MoE frente a densos como Pythia o SmolLM2.
- Filtrado y puntuacion de textos en ingles: la combinacion de FineWeb-Edu y Cosmopedia en el entrenamiento y su contexto (no disponible) permiten usarlo como scorer de perplejidad en datasets en ingles.

## Benchmarks y rendimiento

| Modelo | Parametros (Act / Tot) | Tokens | SciQ | ARC-E | ARC-C | HellaSwag | PIQA | HumanEval |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| DeepKedi-376M-A149M-Base | 149M / 376M | 25B | 80,5% (84,5% raw) | 55,6% (60,3% raw) | 28,3% | 39,7% | 66,1% | 18,9% (31/164) |
| DeepKedi-216M-A98M-base | 98M / 216M | 7,3B | 59,5% (66,4% raw) | 41,6% | 22,7% | 28,2% | no disponible | no disponible |
| SmolLM2-360M | no disponible | 4T | no disponible | 53,0% | no disponible | no disponible | no disponible | no disponible |
| Pythia-410M | no disponible | no disponible | no disponible | 51,9% | 24,2% | no disponible | no disponible | no disponible |
| Pythia-1.4B | no disponible | 300B | no disponible | 54,0% | 26,0% | no disponible | no disponible | 4,3% |
| Llama-2-7B | no disponible | 2T | no disponible | no disponible | no disponible | no disponible | no disponible | 12,8% |
| Llama-2-13B | no disponible | 2T | no disponible | no disponible | no disponible | no disponible | no disponible | 18,3% |

Otros resultados reportados: MMLU Cloze 30,05% (14.042 preguntas, 57 asignaturas, +13,1 SE sobre azar), ArithMark-3.0 46,40% (46,80% raw), Open SLM Intelligence Index 25,53 (24,78 en la variante de 3 componentes). No se han publicado resultados de GSM8K ni de benchmarks multilingues.

## Requisitos de hardware

- VRAM estimada para inferencia: con 375,68M parametros totales en bfloat16, los pesos ocupan aproximadamente 0,75 GB; la huella completa con KV cache y overhead ronda 1-2 GB.
- GPU recomendadas: el autor entreno en L40S y RTX 4090; para inferencia cualquier GPU con al menos 4 GB de VRAM es suficiente; A100/H100 estan sobredimensionadas.
- Cabe en GPU consumer: si, en RTX 4090, RTX 3090, RTX 4070 Ti, RTX 3060 de 12 GB y en GPUs mas modestas con bfloat16 o cuantizacion.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `trust_remote_code=True` (soporte nativo verificado); vLLM, llama.cpp, Ollama o TGI no tienen soporte confirmado en la informacion disponible.
- Latencia y throughput: no disponible (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros totales | Tokens de entrenamiento | HumanEval | ARC-C | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| DeepKedi-376M-A149M-Base | 376M (149M activos) | 25B | 18,9% | 28,3% | Apache 2.0 | Hugging Face, `transformers` con `trust_remote_code` |
| SmolLM2-360M | 360M | 4T | no disponible | no disponible (ARC-E 53,0%) | no disponible | Hugging Face |
| Pythia-410M | 410M | no disponible | no disponible | 24,2% | Apache 2.0 | Hugging Face |
| DeepKedi-216M-A98M-base | 216M (98M activos) | 7,3B | no disponible | 22,7% | Apache 2.0 | Hugging Face |

La comparativa muestra que con un 15% menos de tokens que Pythia-1.4B y menos de la mitad de parametros activos, DeepKedi supera a Pythia-1.4B en HumanEval (18,9% frente a 4,3%), ARC-Challenge (28,3% frente a 26,0%) y se acerca a Llama-2-13B en HumanEval pese a tener 35 veces menos parametros activos.

## Limitaciones y advertencias

- Es un modelo Base pre-SFT, pre-RL y pre-extension de contexto: alucina en trivia dificil y en matematicas de largo horizonte, segun advierte el propio autor.
- Entrenado exclusivamente en ingles; no hay garantias de calidad en castellano ni en otros idiomas.
- Longitud de contexto no publicada, lo que impide recomendarlo para tareas que requieran ventanas largas sin validacion previa.
- Sin tool calling, function calling ni capacidades de agente; no es apto como backend de agentes sin capas adicionales.
- El repo depende de `custom_code` y `trust_remote_code=True`, lo que implica ejecutar codigo remoto al cargarlo; conviene auditar el codigo antes de usarlo en produccion.
- Licencia Apache 2.0 permite uso comercial con atribucion y sin restricciones copyleft, pero no se han publicado evaluaciones de seguridad o sesgo.
- El modelo se declara no afiliado a DeepSeek; "DeepKedi" es una iniciativa independiente.
- Los 0 likes y 0 descargas en el momento de la consulta indican ausencia de validacion externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/edededdy/DeepKedi-376M-A149M-Base
- Repositorio GitHub del proyecto: https://github.com/EdmundMartin/DeepKedi
- Checkpoint Stage 1 WSD (sin annealing): https://huggingface.co/edededdy/DeepKedi-404M-A149M-Base-Preview
- Modelo anterior de la serie: https://huggingface.co/edededdy/DeepKedi-216M-A98M-base
- Datasets referenciados en la model card: HuggingFaceFW/fineweb-edu, wikimedia/wikipedia, HuggingFaceTB/smollm-corpus, HuggingFaceTB/cosmopedia, codeparrot/codeparrot-clean, nvidia/OpenCodeInstruct, m-a-p/CodeFeedback-Filtered-Instruction, HuggingFaceTB/finemath, HuggingFaceTB/smoltalk, allenai/tulu-3-sft-mixture
