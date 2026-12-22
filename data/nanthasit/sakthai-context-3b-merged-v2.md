# Nanthasit/sakthai-context-3b-merged-v2

## Resumen

SakThai Context 3B — Merged v2 es un modelo de generacion de texto de 3.000 millones de parametros especializado en tool calling y function calling, desarrollado por Nanthasit (House of Sak). Se construye como un merge de pesos completos a partir de Qwen/Qwen2.5-3B-Instruct y del adaptador QLoRA Nanthasit/sakthai-context-3b-tools-sft-v2 (rango 16), fusionado en CPU en fp16.

El modelo resuelve el problema de la invocacion fiable de herramientas en entornos de agentes: selecciona la funcion correcta, genera argumentos validos y mantiene conversaciones multi-turno con esquemas de herramientas. Su relevancia radica en que ofrece un rendimiento de tool calling superior al de su modelo base en un tamano de 3B ejecutable en GPU de consumo, con licencia Apache 2.0 y pesos completos listos para despliegue.

La version v2 esta marcada por el autor como "PREV FLAGSHIP", es decir, un modelo insignia anterior dentro de la familia SakThai, que ya cuenta con versiones posteriores (v3, v4 y v6) con mejores puntuaciones en BFCL v3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 3B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en fp16; no se indica GGUF para esta version) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 de Qwen/Qwen2.5-3B-Instruct, un transformer decoder-only con atencion causal estandar. Sobre ese base se aplico un ajuste fino supervisado mediante QLoRA con rango 16, cuyo adaptador resultante (sakthai-context-3b-tools-sft-v2) se fusiono posteriormente con los pesos base para producir un modelo de pesos completos en fp16, sin necesidad de cargar adaptadores en inferencia.

El entrenamiento se realizo sobre el dataset Nanthasit/sakthai-cycle-suite-v1 v1.4.0, en ingles unicamente y con un enfoque "zero-leak" (sin filtracion de datos de evaluacion), durante 2 epocas en una GPU Kaggle T4. No se documenta el numero total de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO; la informacion disponible solo menciona el ajuste supervisado con QLoRA.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling y function calling: seleccion de funciones y generacion de argumentos estructurados.
- Soporte de agentes y razonamiento multi-paso orientado a invocacion de herramientas.
- Capacidad de manejar conversaciones multi-turno con contexto de herramientas.
- Enfoque "zero-leak" en entrenamiento, orientado a evaluaciones mas honestas.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistentes de agentes en produccion: el modelo puede recibir esquemas JSON de funciones y decidir que herramienta invocar en cada turno, integrándose en frameworks de agentes (LangChain, LlamaIndex) mediante su soporte de function calling.
- Automatizacion de flujos de trabajo con APIs: dado un conjunto de endpoints descritos como herramientas, el modelo genera las llamadas con parametros validos, adecuado para orquestacion de tareas internas.
- Chatbots de atencion al cliente con acciones: combinando conversacion multi-turno y tool calling, puede consultar estado de pedidos, abrir tickets o escalar a humanos invocando las funciones correspondientes.
- Generacion asistida de consultas estructuradas: traduccion de peticiones en lenguaje natural a llamadas de funcion o queries parametrizadas en pipelines de datos.
- Evaluacion comparativa de modelos de tool calling: al publicar puntuaciones BFCL v3 y sakthai-bench-v2, sirve como referencia reproducible para investigar tecnicas de merge y QLoRA en modelos de 3B.
- Prototipado en entornos con recursos limitados: al ser un modelo de 3B en fp16, permite experimentar con agentes basados en herramientas en una unica GPU de consumo sin infraestructura de servidor.
- Educacion e investigacion sobre fine-tuning: al documentar el proceso QLoRA r16 y el merge en CPU, es un caso practico para estudiar ajuste eficiente de parametros en modelos pequenos.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| BFCL v3 (n=1240) | AST non-live macro | 70.38% |
| BFCL v3 (n=1240) | seleccion | 93.38% |
| BFCL v3 (n=1240) | overall | 87.74% |
| BFCL v3 (n=1240) | overall AST | 70.65% |
| sakthai-bench-v2 (500) | seleccion | 88.4% |
| sakthai-bench-v2 (500) | strict | 33.0% |
| sakthai-bench-v2 (500) | partial | 50.4% |
| sakthai-bench-v2 (500) | held-out | 85.4% |
| sakthai-bench-v2 (500) | degeneraciones | 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 6-7 GB para pesos (3B parametros a 2 bytes) mas overhead de activaciones y cache KV; el tamano del repositorio es de 6,2 GB.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para fp16; en cuantizacion de 8 bits o 4 bits (si se generan pesos cuantizados) cabria en GPUs de 4-6 GB.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090; en 8 GB justo con fp16 y contexto corto.
- Opciones de despliegue: transformers, text-generation-inference (TGI), endpoints compatibles; no se indica GGUF para esta version concreta, por lo que llama.cpp u Ollama requeririan conversion previa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL v3 AST | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sakthai-context-3b-merged-v2 (este) | 3B | no disponible | 70.4% | apache-2.0 | pesos completos |
| sakthai-context-3b-merged-v6 | 3B | no disponible | 77.3% | apache-2.0 | pesos completos + GGUF |
| sakthai-context-3b-merged-v3 | 3B | no disponible | 74.3% | apache-2.0 | pesos completos + GGUF |
| sakthai-context-1.5b-tools-sft-v7 | 1.5B | no disponible | 65.6% | apache-2.0 | adaptador LoRA |
| Qwen/Qwen2.5-3B-Instruct (base) | 3B | no disponible | no disponible | apache-2.0 | pesos completos |

Dentro de la propia familia SakThai, este modelo queda por detras de las versiones v3, v4 y v6 en BFCL v3 AST, aunque supera a la v1 (68.8%). No se dispone de datos comparativos de BFCL para el modelo base Qwen2.5-3B-Instruct en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- El modelo esta marcado como "PREV FLAGSHIP": existen versiones posteriores de la misma familia con mejores resultados, por lo que no es la opcion recomendada para nuevos despliegues.
- Riesgo de alucinacion en la generacion de argumentos de herramientas no documentado; el 33,0% de acierto estricto en sakthai-bench-v2 indica que una parte sustancial de las llamadas no cumple criterios estrictos.
- El recuento de parametros de 3B no esta verificado por la plataforma; el tamano real de pesos debe confirmarse.
- No se documenta la longitud de contexto efectiva ni el comportamiento en contextos largos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen2.5-3B-Instruct, cuyas condiciones deben respetarse igualmente.
- No se ofrecen pesos GGUF para esta version, lo que limita el despliegue en entornos de CPU o edge sin conversion manual.
- El entrenamiento se realizo en una unica GPU T4 durante 2 epocas, lo que puede limitar la cobertura de casos extremos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Adaptador de origen: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v2
- Version insignia actual: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v6
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
