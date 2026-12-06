# factagent-bench/t5-adapters

## Resumen

FactAgent-Bench T5 adapters es una coleccion de adaptadores LoRA de rango 16 publicada por el grupo de investigacion factagent-bench (Batra, Pruthi, Saxena y Jafari, The George Washington University) como artefacto reproducible del articulo *Orchestrate or Train? Factual Consistency of Small Open-Weight Language Models under Multi-Agent Topologies and Reinforcement Learning*, en revision en *Computational Linguistics*. No es un modelo independiente: es un conjunto de 12 adaptadores que se montan sobre cinco backbones instruction-tuned distintos (Qwen2.5-7B-Instruct, Mistral-7B-Instruct-v0.3, Llama-3.1-8B-Instruct, Qwen2.5-1.5B-Instruct y Llama-3.2-1B-Instruct) para mejorar la consistencia factual de las salidas respecto a un documento fuente.

El entrenamiento emplea GRPO (Group Relative Policy Optimization) con recompensas automaticas: AlignScore para los adaptadores de resumen sobre XSum, y una combinacion de STR-EM con recall y precision de citas para los adaptadores de question answering sobre ASQA. El objetivo es medir si el ajuste por refuerzo mejora la fidelidad factual de modelos pequenos en topologias multiagente, y publicar los pesos exactos detras de cada cifra del agente T5 del articulo.

Es relevante ahora porque ofrece adaptadores pequenos (el repositorio completo ocupa 0,7 GB) que se pueden servir con vLLM sobre el modelo base y reproducir un experimento academico de consistencia factual sin reentrenar. La licencia es mixta: Apache 2.0 para los adaptadores Qwen y Mistral, y Llama 3.1/3.2 Community License para los adaptadores Llama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16) sobre transformers decoder-only instruction-tuned; entrenados con GRPO |
| Parametros totales | Depende del backbone: 1B (Llama-3.2-1B), 1.5B (Qwen2.5-1.5B), 7B (Qwen2.5-7B, Mistral-7B), 8B (Llama-3.1-8B); los adaptadores anaden un conjunto reducido de parametros LoRA de rango 16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del backbone; no especificada en la model card) |
| Tipos de cuantizacion | No disponible (los adaptadores se distribuyen en safetensors; la cuantizacion depende del backbone y del runtime) |
| Idiomas soportados | No disponible (no declarados en la model card) |
| Licencia | Mixta: Apache 2.0 (Qwen, Mistral); Llama 3.1 Community License y Llama 3.2 Community License (adaptadores Llama); datos de entrenamiento con sus propias licencias (XSum, ASQA) |
| Formato de pesos | safetensors (PEFT/LoRA); libreria `peft` |

## Arquitectura y entrenamiento

Cada adaptador es un modulo LoRA de rango 16 aplicado sobre un backbone decoder-only instruction-tuned. El entrenamiento usa GRPO, una variante de optimizacion por politica con recompensas relativas dentro de un grupo de generaciones, sin necesidad de un modelo critico separado. Los adaptadores de resumen (XSum) se entrenaron 625 pasos con 8 generaciones por prompt y recompensa AlignScore sobre 10.000 articulos de entrenamiento de XSum. Los adaptadores de question answering (ASQA) se entrenaron 271 pasos con 4 generaciones por prompt y una recompensa compuesta de STR-EM mas recall y precision de citas, sobre 4.349 preguntas de entrenamiento de ASQA.

La innovacion principal no es arquitectonica sino metodologica: se publican tres semillas independientes para los adaptadores pequenos (Qwen2.5-1.5B y Llama-3.2-1B, semillas 0, 1 y 2) para medir varianza de entrenamiento, y se documenta cada ejecucion con su `run_id` en el repositorio de codigo. RAGTruth se reserva exclusivamente como conjunto de test held-out y nunca se uso en entrenamiento. Las configuraciones completas de GRPO estan en `src/configs/rl/grpo_xsum.yaml` y `src/configs/rl/grpo_asqa.yaml`.

## Capacidades

- Generacion de texto y resumen abstractivo con enfasis en consistencia factual respecto al documento fuente.
- Question answering con citas: los adaptadores de ASQA se optimizan para recuperar respuestas y citar evidencia (reward con citation recall y precision).
- Reduccion de afirmaciones no soportadas por la fuente, segun la metrica automatica usada en entrenamiento (AlignScore).
- Integracion con PEFT: se cargan con `PeftModel.from_pretrained` sobre el backbone correspondiente.
- Servicio con vLLM mediante `serving.lora_adapters` en la configuracion de topologia del articulo.
- No se declaran capacidades de tool calling, agentes, vision, audio ni modo thinking.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Reproduccion del articulo: cargar cada adaptador con su `run_id` y la configuracion de topologia `t5_rl_agent.yaml` para regenerar las cifras del agente T5 reportadas en el paper.
- Resumen fiel de noticias: montar el adaptador `xsum/qwen2.5-7b-instruct` sobre Qwen2.5-7B-Instruct para resumir articulos con menor tasa de afirmaciones no soportadas segun AlignScore.
- Question answering con citas: usar los adaptadores `asqa/*` para construir respuestas que referencien evidencia, util en asistentes documentales donde la trazabilidad importa.
- Evaluacion de tecnicas de RL: comparar GRPO frente a SFT u otras variantes usando las tres semillas publicadas para los modelos de 1B y 1.5B.
- Investigacion sobre topologias multiagente: desplegar varios adaptadores con vLLM y estudiar como cambia la consistencia factual al orquestar agentes pequenos frente a entrenar uno solo.
- Prototipado en hardware modesto: los adaptadores `xsum-small/*` sobre Llama-3.2-1B o Qwen2.5-1.5B permiten experimentar con consistencia factual en GPUs de consumo.
- Auditoria de fidelidad: usar los adaptadores como linea base para medir alucinacion en sistemas de resumen antes de desplegar modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a las cifras del articulo y a los registros de ejecucion en el repositorio de codigo, pero no incluye tablas numericas (MMLU, HumanEval, GSM8K ni metricas de consistencia factual) en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada: depende del backbone. Para 1B en fp16, en torno a 2-3 GB mas overhead de LoRA y cache KV; para 1.5B, en torno a 3-4 GB; para 7B-8B en fp16, en torno a 14-16 GB; con cuantizacion 4-bit, los 7B-8B bajan a aproximadamente 5-6 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 o H100 para servir varios adaptadores simultaneamente con vLLM; RTX 4090 (24 GB) suficiente para un backbone de 7B-8B en fp16 o varios en 4-bit.
- GPU de consumo: los adaptadores `xsum-small/*` (1B y 1.5B) caben en RTX 3060, RTX 4060 o superiores; los de 7B-8B requieren al menos 16 GB en fp16.
- Despliegue: vLLM es el runtime usado en el articulo para servir los adaptadores; tambien es posible cargarlos con `transformers` + `peft`, y potencialmente convertir a GGUF para llama.cpp u Ollama (no documentado por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FactAgent-Bench T5 adapters (este) | 1B-8B segun backbone | No disponible | LoRA + GRPO para consistencia factual | Mixta (Apache 2.0 / Llama Community) | Hugging Face, 0 descargas |
| Qwen2.5-7B-Instruct (backbone) | 7B | 128K (segun el modelo base) | Instruction-tuned generalista | Apache 2.0 | Amplia |
| Mistral-7B-Instruct-v0.3 (backbone) | 7B | 32K (segun el modelo base) | Instruction-tuned generalista | Apache 2.0 | Amplia |
| Llama-3.1-8B-Instruct (backbone) | 8B | 128K (segun el modelo base) | Instruction-tuned generalista | Llama 3.1 Community License | Amplia con aceptacion de licencia |

La comparativa directa con otros adaptadores de consistencia factual no esta disponible en la informacion proporcionada. Los backbones citados son los propios modelos base sobre los que se montan estos adaptadores, por lo que la comparacion relevante es adaptador frente a backbone sin ajustar, cuyas cifras estan en el articulo y no en la model card.

## Limitaciones y advertencias

- Uso previsto exclusivamente de investigacion: reproducir y extender los experimentos del articulo; no se han probado para seguridad ni para usos fuera de los datasets del paper.
- Los adaptadores pueden seguir generando afirmaciones no soportadas por la fuente; el propio articulo reporta escenarios donde el ajuste no ayuda.
- La optimizacion se guia por metricas automaticas (AlignScore, STR-EM, recall y precision de citas), que no equivalen a fidelidad factual humana.
- Sesgos conocidos: no documentados en la model card; heredan los sesgos de los backbones y de los datos XSum y ASQA.
- Riesgo de alucinacion: persistente, especialmente fuera de los dominios de resumen de noticias y QA de ASQA.
- Idiomas: no declarados; el entrenamiento se realizo sobre datasets en ingles (XSum, ASQA), por lo que el rendimiento fuera del ingles no esta caracterizado.
- Licencias: los adaptadores Llama requieren aceptar la Llama 3.1 o 3.2 Community License y la Acceptable Use Policy, y el acceso al modelo base en Hugging Face; los datos de entrenamiento mantienen sus propias licencias.
- No hay garantia de soporte ni mantenimiento: 0 descargas y 0 likes en el momento de la consulta; el repositorio se actualizo por ultima vez el 2026-12-06.
- El identificador del repositorio (`t5-adapters`) puede confundirse con el modelo T5 de Google, pero los backbones reales son Qwen, Mistral y Llama; "T5" aqui designa el agente entrenado del articulo.

## Enlaces

- Hugging Face: https://huggingface.co/factagent-bench/t5-adapters
- Codigo, configuraciones y registros de ejecucion: https://github.com/sameerbatra1/fall-2026-group1
- Licencia Llama 3.1: https://www.llama.com/llama3_1/license/
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Modelo base Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Modelo base Mistral-7B-Instruct-v0.3: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Modelo base Llama-3.1-8B-Instruct: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Modelo base Llama-3.2-1B-Instruct: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
