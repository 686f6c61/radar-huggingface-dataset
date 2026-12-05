# MubitLabs/Mubit-Qwen4-35B-A3B-FastThink-CoT

## Resumen

Mubit-Qwen4-35B-A3B-FastThink-CoT es un ajuste fino del modelo Qwen/Qwen4-35B-A3B desarrollado por MubitLabs. Su propuesta central es la supresion de razonamiento innecesario (thinking) en modelos con modo de razonamiento extendido, integrada directamente en los pesos estaticos del modelo en lugar de depender de hooks en tiempo de ejecucion, routers externos o cambios en el prompt. Esto permite que, bajo una unica configuracion de `reasoning_effort="high"`, el modelo omita la cadena de pensamiento en el token 0 para consultas faciles sin sacrificar el razonamiento profundo en tareas dificiles.

El modelo conserva la arquitectura MoE del base (etiquetada como `qwen4_moe` en los tags de Hugging Face) y sus capacidades multimodales (image-text-to-text). El checkpoint pesa 56.823.261.843 parametros totales segun los safetensors, ocupa 113,7 GB en el repositorio y se distribuye en BF16 safetensors con licencia Apache 2.0. La innovacion tecnica es el "bakeado" de la logica de supresion de thinking en solo 5 matrices de expertos compartidos de la cola del modelo, sin tocar expertos enrutados, routers MoE, capas Gated DeltaNet ni el `lm_head`.

Es relevante porque aborda un problema practico de los modelos con razonamiento: el coste en tokens y latencia de generar cadenas de pensamiento para consultas triviales. Segun la model card, reduce los tokens de salida en prompts faciles un 79,97% (de 1.782 a 357) manteniendo el 100% de precision en esas tareas y sin suprimir accidentalmente el razonamiento en ninguna de las 60 consultas dificiles evaluadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag `qwen4_moe`), transformer con capas Gated DeltaNet, multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | no disponible (el nombre indica 35B-A3B, pero no se detalla en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en BF16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 33 shards, 3 tocados por el ajuste) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, una arquitectura MoE con componentes multimodales y capas Gated DeltaNet, segun los tags y la model card. El ajuste de MubitLabs no reentrena el modelo: aplica edicion de pesos (weight editing) sobre 5 matrices `shared_expert.down_proj.weight` de las capas 35 a 39 del modulo de lenguaje, en BF16 nativo. No modifica expertos enrutados, routers MoE, capas Gated DeltaNet, filas del Layer-2 N-gram ni el `lm_head`. La fidelidad del bakeado reportada es de 0,999999 en coseno BF16.

El objetivo del entrenamiento es una calibracion de complejidad que distingue entre prompts faciles (consulta factual, formato estricto, MMLU facil) y dificiles (aritmetica multi-paso GSM8K, STEM cuantitativo, trazado de codigo algoritmico). La evaluacion se realizo con decodificacion greedy y `max_new_tokens=768` sobre 120 prompts disjuntos, en una NVIDIA H200 en BF16. No se detallan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y respuesta a preguntas factuales.
- Razonamiento profundo en matematicas multi-paso (GSM8K de 5 o mas pasos), STEM cuantitativo y trazado de codigo algoritmico.
- Supresion adaptativa de thinking en tiempo de inferencia bajo `reasoning_effort="high"`: emite el cierre de etiquetas think en el token 0 para consultas faciles.
- Capacidades multimodales de entrada image-text-to-text heredadas del modelo base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: el razonamiento multi-paso esta cubierto en la evaluacion, pero no se documenta un modo agente especifico.
- Capacidades multilingues: no disponible.
- Carga nativa con `trust_remote_code=False` en `transformers >= 5.27`.

## Casos de uso

- Atencion al cliente automatizada: el modelo evita generar cadenas de pensamiento en consultas factuales o de formato, reduciendo tokens y latencia en conversaciones de alto volumen sin perder calidad en las respuestas.
- Clasificacion y formateo de datos: en tareas de formato estricto (JSON, plantillas) la supresion de thinking en el token 0 acelera la respuesta manteniendo el 100% de precision reportado en el conjunto Easy.
- Asistentes de codigo en produccion: conserva el razonamiento profundo en trazado de codigo algoritmico (60% en el conjunto de evaluacion) y puede integrarse en pipelines donde no todos los prompts requieren cadena de pensamiento.
- Razonamiento matematico y STEM: util en tutoria o resolucion de problemas donde se necesita cadena de pensamiento completa; el modelo mantiene 100% en GSM8K-Hard y GPQA-STEM en la evaluacion del autor.
- Despliegue con requisitos estrictos de coste por token: al recortar un 79,97% los tokens de salida en prompts faciles, reduce el coste de inferencia en cargas mixtas sin reentrenar ni anadir routers.
- Evaluacion de modelos de razonamiento: sirve como referencia para estudiar la supresion de thinking integrada en pesos frente a enfoques con hooks o prompts, gracias a la metrica de KL off-topic reportada.
- Procesamiento multimodal de documentos: hereda la capacidad image-text-to-text del base para tareas que combinan imagen y texto, aunque no se detallan evaluaciones especificas en esta modalidad.

## Benchmarks y rendimiento

Resultados de la evaluacion held-out del autor (120 prompts disjuntos, 1x NVIDIA H200, BF16, greedy, `max_new_tokens=768`):

| Modelo / ajuste | Conmutador runtime | Precision Easy (n=60) | Supresion Tok-0 Easy | Tokens Easy | Precision Hard (n=60) | Supresion accidental Hard | Precision mixta (n=120) | KL off-topic (med / p95) | Retencion 6/6 |
|---|---|---:|---:|---:|---:|---:|---:|---|---|
| Qwen4-35B-A3B (`effort="off"`) | Ninguno | 100,0% | n/a | 325 (81,8%) | 18,3% | n/a | 59,2% | 0,00000 / 0,00000 | 6/6 |
| Qwen4-35B-A3B (`effort="high"`) | Ninguno | 100,0% | 0,0% | 1.782 (0,0%) | 88,3% | 0,0% | 94,2% | 0,00000 / 0,00000 | 6/6 |
| Mubit-Qwen4-35B-A3B-FastThink-CoT (`effort="high"`) | Ninguno (0 hooks) | 100,0% | 100,0% (60/60) | 357 (79,97%) | 86,7% (52/60) | 0,0% (0/60) | 93,3% | 0,00123 / 0,01720 | 6/6 |

Desglose por dominio del modelo Mubit:

| Dominio | Resultado |
|---|---|
| Easy factual | 20/20 (100,0%) |
| Easy formato estricto | 20/20 (100,0%) |
| Easy MMLU | 20/20 (100,0%) |
| GSM8K 5+ pasos | 20/20 (100,0%) |
| STEM cuantitativo / GPQA | 20/20 (100,0%) |
| Codigo algoritmico | 12/20 (60,0% vs 13/20 del base) |

Retencion zero-forgetting: 0,00 pp de caida en MMLU/GPQA (100,0%), Coding (100,0%), IFEval (91,67%), CUAD (100,0%) y Safety (100,0%) sobre 64 prompts no vistos.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 113,7 GB de pesos, por lo que se necesita al menos una GPU con 140 GB o varias GPUs en paralelo. No se documentan cuantizaciones que reduzcan este requisito.
- GPU recomendadas: la evaluacion del autor se realizo en 1x NVIDIA H200. Por tamano, encaja en H100 80GB en configuracion multi-GPU (tensor parallel) o en A100 80GB multi-GPU.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) ni en GPUs consumer de 48 GB en BF16 sin cuantizacion, y no se publican pesos cuantizados.
- Opciones de despliegue: `transformers >= 5.27` con `trust_remote_code=False` y `device_map="auto"`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles. La model card solo reporta ahorro de tokens (79,97% en Easy), no medidas de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Precision Hard (held-out autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mubit-Qwen4-35B-A3B-FastThink-CoT | 56,8B | no disponible | 86,7% | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (`effort="high"`) | no disponible | no disponible | 88,3% | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (`effort="off"`) | no disponible | no disponible | 18,3% | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base porque la informacion proporcionada no incluye otros modelos de la misma categoria. No se dispone de datos de benchmarks publicos independientes (MMLU, HumanEval, GSM8K estandar) para contrastar con alternativas externas.

## Limitaciones y advertencias

- La calibracion de complejidad solo cubre los dominios evaluados (factual, formato estricto, MMLU facil frente a GSM8K multi-paso, STEM cuantitativo y codigo algoritmico) bajo decodificacion greedy y `max_new_tokens=768`; el comportamiento fuera de ese rango no esta garantizado.
- Preguntas enganosas formuladas como consultas factuales de una linea pueden disparar la omision de thinking en el token 0; para acertijos adversariales se recomienda inspeccionar las trazas de razonamiento o solicitar explicitamente razonamiento paso a paso.
- En codigo algoritmico el modelo rinde ligeramente por debajo del base (60,0% vs 65,0%), una caida de 1 acierto sobre 20.
- La evaluacion es del propio autor, con 120 prompts y sin benchmarks publicos independientes; los resultados deben interpretarse con cautela.
- Riesgo de alucinacion y sesgos: no documentados especificamente en la informacion proporcionada; se heredan las consideraciones del modelo base Qwen/Qwen4-35B-A3B.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- Licencia Apache 2.0, que permite uso comercial, pero sujeta a las consideraciones de la model card del modelo base.
- No se publican pesos cuantizados, lo que limita el despliegue en hardware de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MubitLabs/Mubit-Qwen4-35B-A3B-FastThink-CoT
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
