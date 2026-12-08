# MubitLabs/Mubit-Qwen4-35B-A3B-FastThink-CoT

## Resumen

Mubit-Qwen4-35B-A3B-FastThink-CoT es un ajuste fino (checkpoint de razonamiento) construido sobre Qwen/Qwen4-35B-A3B por MubitLabs. Su objetivo es reducir el coste de inferencia en prompts sencillos sin sacrificar el razonamiento profundo en tareas dificiles. Para ello, el modelo aprende a omitir la cadena de pensamiento (CoT) en consultas faciles bajo un unico ajuste `reasoning_effort="high"`, sin necesidad de routers externos ni cambios en el prompt.

La propuesta es relevante porque ataca uno de los principales costes de los modelos con modo thinking: la generacion de miles de tokens de razonamiento incluso cuando la pregunta no lo requiere. Segun la model card, el modelo reduce los tokens de salida en prompts faciles un 79,97% (de 1.782 a 357) manteniendo el 100% de precision en esas tareas, y sigue activando el razonamiento completo en el 100% de los prompts dificiles de matematicas, STEM y codigo.

Arquitectura MoE con 56,8B parametros totales y 3B activos sobre un backbone de 35B, distribuido en 33 shards safetensors (113,65 GB en BF16). Licencia Apache 2.0, compatible con transformers y sin necesidad de `trust_remote_code`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) |
| Parametros totales | 56.823.261.843 (56,8B) |
| Parametros activos | 3B (backbone MoE de 35B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (evaluado en BF16; el repo solo publica safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards, 113,65 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, una arquitectura Mixture-of-Experts con 35B parametros en el backbone y 3B activos por token; el checkpoint final declara 56,8B parametros totales en safetensors. La innovacion principal es el entrenamiento de un comportamiento "complexity-aware": el modelo decide internamente, bajo un unico ajuste `reasoning_effort="high"`, si debe emitir cadena de pensamiento o responder directamente. En prompts faciles suprime los tokens de razonamiento (100% de supresion, 60/60), mientras que en prompts dificiles mantiene el pensamiento profundo (0% de supresion accidental, 0/60).

La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. Se describe como un checkpoint standalone, sin adaptadores, sin ficheros de modelado personalizados ni hooks en tiempo de ejecucion, y con `trust_remote_code=False`. La evaluacion se realizo en BF16 sobre 1x NVIDIA H200 con 120 prompts mixtos disjuntos (60 faciles, 60 dificiles) y 64 prompts fuera de dominio.

## Capacidades

- Generacion de texto y respuesta conversacional multi-turno.
- Razonamiento adaptativo: omite CoT en prompts faciles y lo activa en tareas complejas bajo `reasoning_effort="high"`.
- Razonamiento matematico de varios pasos (evaluado en GSM8K de 5+ pasos con 100% de acierto).
- Razonamiento cuantitativo STEM y tipo GPQA (100% en el subconjunto evaluado).
- Ejecucion algoritmica de codigo (60% en el subconjunto evaluado, frente a 65% del base).
- Procesamiento image-text-to-text segun los tags del repositorio (capacidad multimodal declarada, sin detalles adicionales en la model card).
- Seguimiento de instrucciones y formato estricto (IFEval 91,67% en retencion).
- Retencion de capacidades generales (MMLU/GPQA, coding, IFEval, CUAD y seguridad al 100% de retencion, sin caida).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo responde consultas factuales y de formato estricto sin generar cadenas de razonamiento largas, lo que reduce latencia y coste por token en conversaciones de alto volumen.
- Clasificacion y extraccion de datos: en tareas de formato estricto (100% de acierto en el subconjunto evaluado) responde directamente sin CoT, adecuado para pipelines de procesamiento documental.
- Asistentes de codigo en produccion: mantiene el razonamiento profundo en prompts de codigo algoritmico, util para generacion y depuracion de funciones complejas.
- Tutoria STEM y resolucion de problemas matematicos: activa el pensamiento completo en problemas de varios pasos, con 100% de acierto en GSM8K de 5+ pasos del conjunto evaluado.
- Despliegue con coste controlado: al recortar un 11,82% los tokens totales en una carga mixta de 120 prompts, reduce el gasto de inferencia en entornos con mezcla de consultas faciles y dificiles.
- Evaluacion de razonamiento eficiente: sirve como referencia para investigar supresion selectiva de CoT y retencion de capacidades, con metricas de KL fuera de dominio publicadas.
- Sistemas con requisito de fidelidad general: la retencion 6/6 en MMLU/GPQA, coding, IFEval, CUAD y seguridad lo hace apto para tareas generales sin degradacion observable en el conjunto evaluado.

## Benchmarks y rendimiento

Evaluacion en BF16 sobre 1x NVIDIA H200, 120 prompts mixtos y 64 prompts fuera de dominio.

| Modelo / ajuste | Easy Acc (n=60) | Easy tokens (ahorro vs high) | Hard Acc (n=60) | Mixed Acc (n=120) | KL fuera de dominio (Med / P95) | Retencion 6/6 |
|---|---:|---:|---:|---:|---|---:|
| Qwen4-35B-A3B (`effort="off"`) | 100,0% | 325 (81,8%) | 18,3% | 59,2% | 0,00000 / 0,00000 | 6/6 |
| Qwen4-35B-A3B (`effort="high"`) | 100,0% | 1.782 (0,0%) | 88,3% | 94,2% | 0,00000 / 0,00000 | 6/6 |
| Mubit-Qwen4-35B-A3B-FastThink-CoT (`effort="high"`) | 100,0% | 357 (79,97%) | 86,7% | 93,3% | 0,00123 / 0,01720 | 6/6 |

Precision por dominio del checkpoint Mubit:

| Split | Subconjunto | Precision |
|---|---|---:|
| Facil (0 tokens de thinking) | QA factual | 100,0% (20/20) |
| Facil (0 tokens de thinking) | Formato estricto | 100,0% (20/20) |
| Facil (0 tokens de thinking) | MMLU facil | 100,0% (20/20) |
| Dificil (0/60 suprimidos) | GSM8K 5+ pasos | 100,0% (20/20) |
| Dificil (0/60 suprimidos) | STEM cuantitativo / GPQA | 100,0% (20/20) |
| Dificil (0/60 suprimidos) | Ejecucion de codigo algoritmico | 60,0% (12/20, frente a 13/20 del base) |
| Retencion (0,00 pp de caida) | MMLU/GPQA, coding, IFEval, CUAD, seguridad | 100%, 100%, 91,67%, 100%, 100% |

## Requisitos de hardware

- VRAM estimada: 113,65 GB en BF16 (pesos completos); requiere cuantizacion o paralelismo para GPUs de menor capacidad.
- GPU recomendadas: NVIDIA H200 (plataforma de evaluacion oficial); A100 80GB en configuracion multi-GPU; H100 80GB en multi-GPU.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) en BF16; requeriria cuantizacion agresiva no publicada en el repo.
- Opciones de despliegue: transformers >= 5.27 con `AutoModelForCausalLM` y `device_map="auto"`; compatible con endpoints; sin soporte documentado de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles; la model card solo reporta reduccion de tokens de salida (79,97% en faciles, 11,82% en carga mixta), no tiempos de ejecucion.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Mubit-Qwen4-35B-A3B-FastThink-CoT | 56,8B | 3B | no disponible | Apache 2.0 | CoT adaptativo, 93,3% acc mixta |
| Qwen/Qwen4-35B-A3B (`effort="high"`) | 35B backbone | 3B | no disponible | Apache 2.0 | Base; 94,2% acc mixta, 1.782 tokens en faciles |
| Qwen/Qwen4-35B-A3B (`effort="off"`) | 35B backbone | 3B | no disponible | Apache 2.0 | Sin thinking; 59,2% acc mixta |
| Otros modelos de razonamiento eficiente | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion proporcionada |

## Limitaciones y advertencias

- Ligera perdida de precision en tareas dificiles: 86,7% frente a 88,3% del base en el conjunto de 60 prompts dificiles (52/60 frente a 53/60).
- Menor rendimiento en codigo algoritmico: 60% (12/20) frente a 65% (13/20) del modelo base.
- Deriva fuera de dominio: KL media de 0,00123 y P95 de 0,01720 en 64 prompts no vistos, lo que indica una distribucion de salida ligeramente distinta del base.
- Evaluacion limitada: los resultados provienen de 120 prompts mixtos y 64 fuera de dominio; no hay benchmarks estandar publicos (MMLU completo, HumanEval, GSM8K completo) en la informacion disponible.
- Idiomas soportados no declarados; no se puede garantizar cobertura multilingue.
- Longitud de contexto no disponible; verificar antes de usos con documentos largos.
- Sesgos conocidos: no documentados en la model card.
- Riesgo de alucinacion: no cuantificado; aplican las limitaciones generales de los modelos generativos.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B.
- Requiere transformers >= 5.27; los ficheros de compatibilidad del tokenizer estan incluidos en la raiz del repo.

## Enlaces

- Hugging Face: https://huggingface.co/MubitLabs/Mubit-Qwen4-35B-A3B-FastThink-CoT
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
