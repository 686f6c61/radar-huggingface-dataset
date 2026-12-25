# Carangueijo-Labs/Carangas-26B-GGUF

## Resumen

Carangas-26B-GGUF es la distribucion cuantizada en formato GGUF del modelo Carangas-26B, desarrollado por Carangueijo-Labs. Se trata de un modelo de lenguaje conversacional de arquitectura Looped MoE (mezcla de expertos con bucle iterativo) con 26,4 mil millones de parametros totales y 5,4 mil millones de parametros efectivos activos, adaptado a partir del modelo base `thinkingmachines/Inkling-2-Mini` bajo licencia Apache-2.0.

El modelo esta orientado al portugues de Brasil y al ingles, con un enfasis claro en tareas academicas y de evaluacion brasileñas (ENEM, BLUEX, GSM8K-PT, IFEval-PT), ademas de codigo (HumanEval+, MBPP+) y razonamiento general (MMLU-Pro). Es relevante ahora porque combina un diseno MoE eficiente en computo por token con cuantizaciones practicas para despliegue local en `llama.cpp`, incluyendo un modo de razonamiento nativo con etiquetas think que puede activarse o desactivarse.

La version GGUF se publico el 18 de diciembre de 2026 y se actualizo el 23 de diciembre de 2026, con cuatro archivos de cuantizacion distintos que van desde 11,7 GiB (3 bits) hasta 25,9 GiB (8 bits), y un tamano total de repositorio de 70,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped MoE (mezcla de expertos con bucle iterativo), adaptada de `thinkingmachines/Inkling-2-Mini` |
| Parametros totales | 26,4 B |
| Parametros activos | 5,4 B (efectivos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_S, Q3_K_S, Q4_K_M, q8_0 |
| Idiomas soportados | Portugues (pt, pt-BR) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Carangas-26B emplea una arquitectura Looped MoE derivada de `thinkingmachines/Inkling-2-Mini`, con 26,4 B de parametros totales y 5,4 B efectivos activos por token. El diseno "looped" implica que determinados bloques se aplican de forma iterativa, lo que permite aumentar la profundidad efectiva de computo sin incrementar linealmente el numero de parametros. Al ser una mezcla de expertos, cada token activa solo una fraccion de los parametros, reduciendo el coste de inferencia respecto a un modelo denso del mismo tamano total.

Segun la model card, el modelo paso por una fase de RLVR (aprendizaje por refuerzo con recompensa verificable) que lo diferencia de la version previa `Caranga-26B v1` (pre-RLVR): en HumanEval el rendimiento pasa de 68,90% en BF16 (v1) a 78,05% en `q8_0` (Carangas-26B). No se publican datos sobre el numero total de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. El modelo incorpora razonamiento nativo mediante etiquetas think, activado por defecto, y admite un parametro de presupuesto de razonamiento (`--reasoning-budget`) para desactivarlo en tareas de codigo o matematicas.

## Capacidades

- Generacion de texto conversacional en portugues de Brasil e ingles.
- Razonamiento nativo con etiquetas think, activable o desactivable, con presupuesto de razonamiento configurable (`--reasoning-budget 0` para respuestas rapidas).
- Resolucion de examenes academicos brasileños: ENEM y BLUEX, con rendimiento medido en BF16.
- Razonamiento matematico, con un 89,03% en GSM8K-PT (n = 1.295) sobre la cuantizacion Q4_K_M.
- Generacion de codigo: HumanEval 78,05% (`q8_0`, pass@1 sobre 164 problemas) y HumanEval+ 78,66%, MBPP+ 70,63% (base 85,19%) en Q4_K_M.
- Seguimiento de instrucciones estrictas en portugues: IFEval-PT 58,67% (n = 300, prompt-level strict).
- Soporte de llamadas a herramientas (tool calling): la auditoria PT-BR de 24 sondas reporta 3 llamadas validas a herramientas en BF16.
- Razonamiento general evaluado con MMLU-Pro (55,00% con n = 500 en BF16).
- Compatible con endpoints OpenAI (`endpoints_compatible`), lo que facilita su integracion en servidores compatibles.
- Capacidades multilingues limitadas a portugues e ingles.
- No se indica soporte de vision, audio ni otras modalidades.

## Casos de uso

- Preparacion de examenes brasileños (ENEM, BLUEX): el modelo esta evaluado especificamente en estas pruebas y, con el razonamiento activado y `max_tokens >= 2048`, puede generar explicaciones paso a paso para preguntas de ciencias, humanidades y matematicas, aprovechando su entrenamiento orientado al curriculo brasileño.
- Asistente de programacion en portugues: con un 78,66% en HumanEval+ y tool calling funcional, puede integrarse en IDEs o pipelines de revision de codigo para desarrolladores lusofonos, explicando errores y proponiendo parches en pt-BR.
- Tutoria matematica en portugues: un 89,03% en GSM8K-PT lo hace adecuado para aplicaciones educativas que resuelven problemas aritmeticos y explican el razonamiento en portugues de Brasil, con la opcion de desactivar el modo think para respuestas rapidas.
- Servidor conversacional local con API compatible OpenAI: la distribucion GGUF se ejecuta con `llama-server -hf Carangueijo-Labs/Carangas-26B-GGUF:Carangas-26B-Q4_K_M.gguf --port 8080 -ngl 99`, exponiendo un endpoint compatible con clientes OpenAI para prototipos offline o entornos con requisitos de privacidad.
- Evaluacion de seguimiento de instrucciones en pt-BR: con 58,67% en IFEval-PT, puede usarse como modelo de referencia para tareas de generacion controlada (formato estricto, longitudes, listas) en productos para Brasil, aunque el rendimiento queda por debajo de modelos frontier.
- Chat de atencion al cliente en portugues con memoria de conversacion: la ventana de contexto no esta publicada, por lo que debe validarse empíricamente el numero de turnos soportado antes de usarlo en produccion; las tareas conversacionales multi-turno son el caso de uso declarado en los tags.
- Despliegue en portatiles con memoria unificada alta (32 GB o mas): con Q4_K_M (16,3 GiB) el modelo cabe en un Mac con memoria unificada holgada o en una GPU consumer de 24 GB, permitiendo asistencia offline sin dependencia de la nube.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card:

| Benchmark | Carangas-26B | Inkling-2-Mini (base) | Caranga-26B v1 (pre-RLVR) |
|---|---:|---:|---:|
| ENEM Full (BF16) | 67,18% | 68,44% | 67,25% |
| BLUEX Full (BF16) | 65,64% | 66,13% | 65,15% |
| MMLU-Pro n=500 (BF16) | 55,00% | 56,40% | 54,40% |
| HumanEval pass@1 (164) | 78,05% (q8_0) | no evaluado | 68,90% (BF16) |
| Auditoria PT-BR 24 sondas | 3 tool calls validas, 0 cliches | no disponible | 2 tool calls validas, 0 cliches |

Resultados verificados sobre la cuantizacion Q4_K_M (16,3 GiB, llama.cpp CUDA, NVIDIA L4 24 GB, 109,3 tok/s en un solo flujo):

| Benchmark | Split | Puntuacion (Q4_K_M) |
|---|---|---:|
| GSM8K-PT | n = 1.295 | 89,03% |
| HumanEval+ | n = 164 | 78,66% |
| MBPP+ | n = 378 | 70,63% (base 85,19%) |
| IFEval-PT | n = 300 | 58,67% |
| MMLU-Pro (BF16) | n = 500 | 55,00% |

Nota: ENEM, BLUEX y MMLU-Pro se midieron sobre pesos BF16, no sobre Q4_K_M. HumanEval de Carangas-26B se midio en `q8_0` (78,05%, 128/164), mientras que la v1 se midio en BF16 (68,90%, 113/164). Las ejecuciones de HumanEval sobre Inkling-2-Mini se abortaron para ahorrar computo.

## Requisitos de hardware

- VRAM/RAM segun cuantizacion:
  - `IQ3_S` (11,7 GiB): el menor, pero la model card advierte que aborto en pruebas locales en un Mac con 18 GB de memoria unificada; requiere mas RAM/VRAM libre de lo que sugiere el tamano en disco.
  - `Q3_K_S` (11,7 GiB): alternativa rapida de 3 bits, no probada en Mac de 18 GB.
  - `Q4_K_M` (16,3 GiB): calidad recomendada de 4 bits para maquinas con 24 GB o mas de VRAM o 32 GB o mas de memoria unificada.
  - `q8_0` (25,9 GiB): 8 bits casi sin perdida; requiere 24 GB o mas de VRAM dedicada o equivalente en memoria unificada.
- GPU recomendadas: NVIDIA L4 24 GB (medido, 109,3 tok/s en un solo flujo con Q4_K_M). No se publican mediciones en A100, H100 o RTX 4090.
- GPU consumer: cabe en GPUs de 24 GB (RTX 3090, RTX 4090) con Q4_K_M; no cabe en GPUs de 16 GB con Q4_K_M. Para portatiles de 8-18 GB el autor recomienda el modelo `Carangas-4B-GGUF` (2,74 GB en Q4_K_M).
- Opciones de despliegue: `llama.cpp` (`llama-server` con API compatible OpenAI y `llama-cli`), Ollama y LM Studio (se listan ajustes recomendados para ambos). No se mencionan vLLM ni TGI.
- Latencia y throughput: 109,3 tok/s en un solo flujo sobre NVIDIA L4 24 GB con Q4_K_M y `llama.cpp` CUDA. No se publican cifras para otros hardwares ni para lotes mayores.
- Parametros de ejecucion: `-ngl 99` como ejemplo en la model card; modo de razonamiento activado por defecto, con `--reasoning-budget 0` para codigo y matematicas rapidas.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto | ENEM (BF16) | MMLU-Pro (BF16) | HumanEval | Licencia | Disponibilidad |
|---|---|---:|---|---:|---:|---:|---|---|
| Carangas-26B-GGUF | 26,4 B totales / 5,4 B activos | Looped MoE | no disponible | 67,18% | 55,00% | 78,05% (q8_0) | Apache-2.0 | GGUF |
| thinkingmachines/Inkling-2-Mini | no disponible | base del anterior | no disponible | 68,44% | 56,40% | no evaluado | Apache-2.0 | no disponible |
| Caranga-26B v1 (pre-RLVR) | 26 B (segun nombre) | Looped MoE | no disponible | 67,25% | 54,40% | 68,90% (BF16) | no disponible | no disponible |
| Carangas-4B-GGUF (misma familia) | no disponible | no disponible | no disponible | segun la model card, puntua mas alto que el 26B en ENEM y BLUEX | no disponible | no disponible | Apache-2.0 | GGUF Q4_K_M (2,74 GB) |

Nota: los datos de modelos comparables fuera de la familia Carangas no se publican en la informacion disponible; solo se dispone de la comparacion del autor frente a su modelo base y su version previa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card.
- Riesgo de alucinacion: no se publica una evaluacion de factualidad; el modo de razonamiento activado por defecto puede aumentar la latencia y el numero de tokens generados antes de la respuesta final.
- Limitaciones de idioma: cobertura unicamente en portugues (pt-BR) e ingles; no se garantiza rendimiento en castellano u otros idiomas.
- Longitud de contexto no publicada: el autor no especifica el maximo de tokens, por lo que debe validarse antes de disenar aplicaciones con conversaciones largas o documentos extensos.
- Presupuesto de razonamiento: la model card advierte que `--reasoning-budget 0` funciona bien en codigo y matematicas, pero debe evitarse en preguntas de opcion multiple con respuestas de una sola letra.
- Memoria: `IQ3_S` aborto en un Mac de 18 GB de memoria unificada, por lo que el minimo recomendado en la practica es un sistema con 24 GB de VRAM o 32 GB de memoria unificada para Q4_K_M.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales, siempre que se cumplan las obligaciones de atribucion y aviso de licencia habituales de Apache-2.0.
- Calidad cuantizada: ENEM, BLUEX y MMLU-Pro se midieron en BF16; la degradacion con Q4_K_M no se detalla para esos benchmarks, aunque si se ofrecen resultados Q4_K_M para GSM8K-PT, HumanEval+, MBPP+ e IFEval-PT.
- Reputacion del proyecto: la version GGUF tiene 3.388 descargas y 0 likes en Hugging Face, lo que sugiere un proyecto reciente o con poca verificacion comunitaria; conviene validar su rendimiento en casos de uso propios.
- Incompatibilidad con el modelo base: la adaptacion procede de `thinkingmachines/Inkling-2-Mini`, por lo que hereda las limitaciones no documentadas de ese modelo base.

## Enlaces

- Repositorio Hugging Face del GGUF: https://huggingface.co/Carangueijo-Labs/Carangas-26B-GGUF
- Modelo base BF16: https://huggingface.co/Carangueijo-Labs/Carangas-26B
- Overview del proyecto: https://huggingface.co/spaces/Carangueijo-Labs/Carangas
- Apendice completo del experimento: https://github.com/Carangueijo-Labs/carangas-docs
- Modelo menor de la misma familia: https://huggingface.co/Carangueijo-Labs/Carangas-4B-GGUF
- Familia Super-Carangas 0.8B: https://huggingface.co/Carangueijo-Labs/Super-Carangas-0.8B
- Familia Super-Carangas 0.8B GGUF: https://huggingface.co/Carangueijo-Labs/Super-Carangas-0.8B-GGUF
- Familia Super-Carangas 0.8B MLX-4bit: https://huggingface.co/Carangueijo-Labs/Super-Carangas-0.8B-MLX-4bit
- Familia Super-Carangas 2B: https://huggingface.co/Carangueijo-Labs/Super-Carangas-2B
- Familia Super-Carangas 2B GGUF: https://huggingface.co/Carangueijo-Labs/Super-Carangas-2B-GGUF
- Familia Super-Carangas 2B MLX-4bit: https://huggingface.co/Carangueijo-Labs/Super-Carangas-2B-MLX-4bit
- Familia Super-Carangas 4B: https://huggingface.co/Carangueijo-Labs/Super-Carangas-4B
- Familia Super-Carangas 4B GGUF: https://huggingface.co/Carangueijo-Labs/Super-Carangas-4B-GGUF
- Familia Super-Carangas 4B MLX-8bit: https://huggingface.co/Carangueijo-Labs/Super-Carangas-4B-MLX-8bit
- Guia interactiva y research: https://huggingface.co/spaces/Carangueijo-Labs/Carangas-0.8B-Looped
