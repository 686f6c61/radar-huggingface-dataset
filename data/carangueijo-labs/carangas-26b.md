# Carangueijo-Labs/Carangas-26B

## Resumen
Carangas-26B es un modelo de lenguaje de variante Looped MoE desarrollado por Carangueijo Labs, adaptado a partir del modelo base thinkingmachines/Inkling-2-Mini para la generacion de portugues brasileno natural y directo. Cuenta con 26.400 millones de parametros totales, de los cuales 3.400 millones son activos por pase y 5.400 millones efectivos en 3 pases, lo que lo posiciona como un modelo de gran escala dentro de la familia Carangas.

El modelo se distingue por su enfoque en la reduccion de "vicios de IA" en portugues brasileno, segun la model card del autor, con una auditoria de 24 sondas que reporta cero guiones largos y cero cliches. Ofrece el mayor puntaje de MMLU-Pro (55,00) de la familia Carangas, aunque con mayores requisitos de memoria que otras variantes.

Su relevancia radica en ser una alternativa open-weight con licencia Apache-2.0, sin destilacion de modelos cerrados, y con pesos cuantizados disponibles en GGUF, lo que facilita su despliegue en entornos locales con hardware de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped MoE (Mezcla de Expertos con pases en bucle) |
| Parametros totales | 26.388.641.280 (26,4 B) |
| Parametros activos | 3,4 B por pase; 5,4 B efectivos en 3 pases |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (q8_0, IQ3_S, Q4_K_M); pesos en safetensors (16-bit) |
| Idiomas soportados | Portugues (pt, pt-br), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento
Carangas-26B utiliza una arquitectura Looped MoE, en la que el modelo aplica multiples pases sobre un subconjunto de expertos. Con 26,4 B de parametros totales, activa 3,4 B por pase y 5,4 B efectivos en 3 pases. El modelo parte de thinkingmachines/Inkling-2-Mini, un modelo base post-entrenado, y se adapta mediante un proceso de ajuste en varias etapas que se describe en la model card del autor.

El entrenamiento consta de tres fases principales segun la documentacion del autor: primero, un SFT con LoRA sobre datos en portugues brasileno (27.428 registros, 19,84 M de tokens, 3.000 pasos), omitiendo el midtraining CLM por el escaso beneficio observado; segundo, una alineacion DPO detenida tempranamente en el paso 150 con una tasa de victoria del 85,9 %; y tercero, un RLVR anti-bucle on-policy que recolecto 1.496 rollouts de MBPP, genero 165 pares de preferencia y aplico DPO con una tasa de victoria del 72,2 %. No se especifica el numero total de tokens de entrenamiento del modelo base ni la composicion completa del dataset.

## Capacidades
- Generacion de texto en portugues brasileno e ingles.
- Razonamiento con modo de pensamiento nativo (etiquetas think), activado por defecto.
- Generacion de codigo, con soporte de herramientas de evaluacion HumanEval y MBPP.
- Matematicas, con evaluacion en GSM8K-PT.
- Seguimiento de instrucciones (IFEval-PT).
- Soporte de llamadas a herramientas (tool calling), segun la auditoria de sondas PT-BR.
- Capacidades multilingues limitadas a portugues e ingles.
- Modo de razonamiento configurable mediante `reasoning_budget`, con opcion de desactivacion para tareas de codigo y matematicas.

## Casos de uso
- Atencion al cliente en portugues brasileno: el modelo puede gestionar conversaciones multi-turno con un tono natural y sin cliches, gracias a su ajuste especifico en PT-BR y a su capacidad de tool calling para integrarse con sistemas de gestion de tickets.
- Generacion de codigo en produccion: soporta tool calling y obtiene 78,66 % en HumanEval+ (Q4_K_M), por lo que puede integrarse en pipelines de CI/CD para asistencia de codigo y generacion de pruebas.
- Resolucion de problemas matematicos en portugues: con un 89,03 % en GSM8K-PT (Q4_K_M), es adecuado para tutores educativos o plataformas de aprendizaje automatico de matematicas.
- Evaluacion de examenes estandarizados brasilenos (ENEM, BLUEX): el modelo alcanza 67,18 % en ENEM y 65,64 % en BLUEX en BF16, lo que permite su uso como herramienta de correccion o generacion de respuestas de referencia.
- Procesamiento de instrucciones en portugues: con un 58,67 % en IFEval-PT, puede emplearse en tareas de seguimiento de instrucciones estrictas para automatizacion de flujos de trabajo en portugues.
- Asistencia de razonamiento con modo de pensamiento: para tareas complejas que requieren un razonamiento extendido, el modelo puede configurarse con `max_tokens >= 2048` para completar el proceso de pensamiento antes de emitir la respuesta final.
- Implementacion local en entornos con recursos limitados: la disponibilidad de cuantizaciones GGUF (Q4_K_M de 16,3 GiB) permite su despliegue en GPU con 24 GB o en equipos con 32 GB o mas de memoria unificada.

## Benchmarks y rendimiento
La model card del autor proporciona los siguientes resultados:

| Benchmark | Carangas-26B | Inkling-2-Mini (base) | Caranga-26B v1 (pre-RLVR) |
|---|---|---|---|
| ENEM Full (BF16) | 67,18 % | 68,44 % | 67,25 % |
| BLUEX Full (BF16) | 65,64 % | 66,13 % | 65,15 % |
| MMLU-Pro (BF16, n=500) | 55,00 % | 56,40 % | 54,40 % |
| HumanEval pass@1 (164) | 78,05 % (q8_0) | no evaluado | 68,90 % (BF16) |
| PT-BR 24-Probe Audit | 0 guiones largos, 0 cliches, 3 tool calls validas | no disponible | 0 guiones largos, 0 cliches, 2 tool calls validas |

Resultados verificados en Q4_K_M (23 de diciembre de 2026, llama.cpp CUDA, NVIDIA L4 24 GB):

| Benchmark | Split | Resultado Q4_K_M | Notas |
|---|---|---|---|
| GSM8K-PT | n=1.295 | 89,03 % | Mayor puntaje de matematicas PT-BR en la familia Carangas |
| HumanEval+ | n=164 | 78,66 % | EvalPlus strict plus pass@1 |
| MBPP+ | n=378 | 70,63 % (85,19 % base) | EvalPlus plus/base pass@1 |
| IFEval-PT | n=300 | 58,67 % | Prompt-level strict |
| MMLU-Pro (BF16) | n=500 | 55,00 % | Medido en pesos BF16 |

El autor advierte que la comparacion de HumanEval entre Caranga-26B v1 (BF16) y Carangas-26B (q8_0 GGUF) no es una prueba controlada BF16-a-BF16 y debe tratarse como indicativa. Los resultados de HumanEval del modelo base Inkling-2-Mini no se evaluaron por ahorro de presupuesto de computo.

## Requisitos de hardware
- VRAM estimada: el archivo Q4_K_M ocupa 16,3 GiB en disco; el autor recomienda planificar 32 GB o mas de memoria unificada o una GPU de 24 GB o mas para Q4_K_M. El archivo IQ3_S de 11,7 GiB aborto en carga/ejecucion en un Mac con 18 GB de memoria unificada.
- GPU recomendadas: NVIDIA L4 24 GB (donde se midio 109,3 tok/s en un solo flujo con Q4_K_M). No se especifican otras GPU, pero por el requisito de memoria se deduce que se necesitan GPU con 24 GB o mas (A100, H100, RTX 3090/4090 con 24 GB).
- Cabe en GPU de consumo: si, en GPU con 24 GB o mas para Q4_K_M; no cabe en equipos de 18 GB de memoria unificada ni en GPU con menos de 16 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio (segun las instrucciones recomendadas de inferencia de la model card); no se mencionan vLLM ni TGI.
- Latencia y throughput: 109,3 tok/s en un solo flujo con Q4_K_M en NVIDIA L4 24 GB (llama.cpp CUDA).

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | MMLU-Pro | ENEM | BLUEX | Licencia |
|---|---|---|---|---|---|---|---|
| Carangas-26B | 26,4 B | 3,4 B/pase (5,4 B efectivos) | no disponible | 55,00 % | 67,18 % | 65,64 % | Apache-2.0 |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | 56,40 % | 68,44 % | 66,13 % | no disponible |
| Caranga-26B v1 | 26,4 B | no disponible | no disponible | 54,40 % | 67,25 % | 65,15 % | Apache-2.0 |
| Carangas-4B-GGUF | no disponible | no disponible | no disponible | no disponible | 76,03 % | 68,73 % | Apache-2.0 |

El modelo base Inkling-2-Mini obtiene puntajes ligeramente superiores en ENEM (-1,26 pp), BLUEX (-0,49 pp) y MMLU-Pro (-1,40 pp) en comparacion con Carangas-26B, pero Carangas-26B ofrece adaptacion de tono, fraseo en portugues brasileno y salida sin vicios de IA. Carangas-4B-GGUF, aunque de menor tamano (Q4_K_M de 2,74 GB), supera a Carangas-26B en ENEM (76,03 % vs 67,18 %) y BLUEX (68,73 % vs 65,64 %) con requisitos de hardware mucho menores.

## Limitaciones y advertencias
- El modelo obtiene puntajes ligeramente inferiores al modelo base en benchmarks de opcion multiple (MMLU-Pro, ENEM, BLUEX), lo que sugiere que la adaptacion a PT-BR puede implicar una ligera perdida de rendimiento general.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- La comparacion de HumanEval entre versiones no es una prueba controlada BF16-a-BF16, ya que las precisiones y motores de inferencia difieren.
- Limitacion de idiomas: solo portugues e ingles; no se reporta soporte para otros idiomas.
- Longitud de contexto no disponible, lo que dificulta planificar tareas con ventanas largas.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion; no se reportan restricciones adicionales.
- Requisitos de memoria elevados: el archivo IQ3_S de 11,7 GiB aborta en equipos con 18 GB de memoria unificada; se recomienda 32 GB o mas de RAM unificada o GPU de 24 GB o mas.
- El modo de pensamiento nativo (etiquetas think) esta activado por defecto; con `reasoning_budget 0` se recomienda evitar en preguntas de opcion multiple de una sola letra.
- Para examenes complejos en portugues se recomienda `max_tokens >= 2048` para permitir que el modelo complete el razonamiento.
- Sesgos conocidos no disponibles en la informacion proporcionada.

## Enlaces
- Hugging Face: https://huggingface.co/Carangueijo-Labs/Carangas-26B
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Pesos cuantizados GGUF: https://huggingface.co/Carangueijo-Labs/Carangas-26B-GGUF
- Proyecto Carangas (Space): https://huggingface.co/spaces/Carangueijo-Labs/Carangas
- Apendice de experimentos (GitHub): https://github.com/Carangueijo-Labs/carangas-docs
- Carangas-4B-GGUF: https://huggingface.co/Carangueijo-Labs/Carangas-4B-GGUF
