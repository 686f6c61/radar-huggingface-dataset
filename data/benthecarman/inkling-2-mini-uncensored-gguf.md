# benthecarman/Inkling-2-Mini-uncensored-GGUF

## Resumen

Inkling-2-Mini-uncensored es una variante "abliterated" y sin censura del modelo Thinking Machines Inkling-2-Mini, publicada por el usuario benthecarman. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 26.070 millones de parametros totales, orientado a tareas multimodales de imagen-texto y conversacion. Esta version concreta se distribuye en formato GGUF para su uso con llama.cpp y anade soporte para decodificacion especulativa mediante dos drafters entrenados especificamente sobre este checkpoint.

El interes de esta ficha radica en que combina tres elementos poco habituales: una ventana de contexto de 65.536 tokens configurada en los ejemplos de inferencia, soporte de vision mediante un proyector multimodal, y un pipeline de decodificacion especulativa con dos alternativas (DFlash 2 y DSpark) que elevan el throughput hasta 165,2 tokens por segundo en una RTX 5090 con cuantizacion Q4_K_M. El modelo base ha sido sometido a un proceso de "abliteration" que reduce drasticamente las tasas de rechazo (del 91% al 6,32% en un conjunto de evaluacion de rechazo retenido), manteniendo un MMLU del 77,3%.

La relevancia actual viene dada por su licencia Apache 2.0, que permite uso comercial sin restricciones adicionales, y por la disponibilidad de cuantizaciones que caben en GPUs de consumo (desde 13,7 GiB para IQ4_XS hasta 25,9 GiB para Q8_0). El repositorio ocupa 314,9 GB e incluye los pesos en multiples precisiones, los drafters especulativos y el proyector de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), variante `inkling2_loop` |
| Parametros totales | 26.070.385.152 (26,07 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (configurado en los ejemplos de llama-server) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF); NVFP4/MXFP8 nativo; W4A16 INT4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), safetensors (NVFP4/MXFP8), W4A16 INT4 |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo Mixture of Experts con 26.070 millones de parametros totales, etiquetado con la arquitectura `inkling2_loop` en el repositorio GGUF. Incorpora un proyector de vision (`mmproj-F16.gguf`, 610 MiB) que habilita la entrada de imagenes, lo que lo situa en la categoria image-text-to-text. El modelo base es thinkingmachines/Inkling-2-Mini, sobre el que se ha aplicado un finetune de tipo "abliterated" para eliminar los comportamientos de rechazo.

El proceso de abliteration se documento con metricas concretas: la divergencia KL exacta respecto al modelo base es de 0,129 sobre 300 prompts en BF16 sin batching, y de 0,0059 sobre 108 anclas benignas estratificadas (chat, BFCL, STEM, modo high y multi-turno). Esto indica que la modificacion de comportamiento es selectiva y preserva en gran medida la distribucion original en dominios benignos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

La innovacion tecnica destacable es el soporte de decodificacion especulativa con dos drafters entrenados on-policy sobre este checkpoint concreto: DFlash 2 (recomendado, calentado desde incoai/Inkling-2-Mini-DFlash2) y DSpark (MTP afinado). Ambos se integran en llama.cpp mediante los tipos `draft-dflash2` y `draft-dspark`, con un maximo de 7 tokens de borrador y minimo 0.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 65.536 tokens.
- Razonamiento y matematicas: el benchmark interno reporta 186,3 tok/s en tareas de matematicas con el drafter DFlash 2 Q8_0.
- Generacion de codigo: 213,3 tok/s en tareas de codigo con el mismo drafter, y 98,2% en HumanEval.
- Vision: entrada de imagenes mediante el proyector `mmproj-F16.gguf` (pipeline image-text-to-text).
- Tool calling / function calling: evaluado en BFCL v4 con un 80,2% en el fold final sobre 1.205 prompts.
- Razonamiento multi-paso y uso de agentes: soporte de `reasoning_effort` configurable (off, low) y modo thinking.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo sin censura: tasa de rechazo del 6,32% (low) y 7,58% (off) en un conjunto retenido de 633 prompts, frente al 91% del modelo base.
- Decodificacion especulativa integrada en llama.cpp con dos drafters alternativos.

## Casos de uso

- Generacion de codigo en produccion: con un 98,2% en HumanEval y soporte de tool calling, el modelo puede integrarse en pipelines de CI/CD para autocompletar funciones, generar tests o revisar parches, con la ventaja de que la cuantizacion Q4_K_M (16,3 GiB) cabe en una RTX 4090 de 24 GB.
- Atencion al cliente automatizada: la ventana de 65.536 tokens permite gestionar conversaciones multi-turno con historial largo y documentacion adjunta, manteniendo coherencia sin truncar el contexto.
- Asistentes con vision: el proyector multimodal permite procesar capturas de pantalla, diagramas o documentos escaneados junto con texto, util para soporte tecnico o extraccion de datos de imagenes.
- Investigacion sobre alineacion y seguridad: la variante abliterated con metricas KL documentadas sirve para estudiar el efecto de eliminar rechazos sobre la distribucion del modelo base, con datos de referencia concretos (KL 0,129 global, 0,0059 en anclas benignas).
- Despliegue en hardware de consumo: las cuantizaciones IQ4_XS (13,7 GiB) y Q4_K_M (16,3 GiB) permiten ejecutar el modelo en GPUs de 16 GB o 24 GB de VRAM, o en equipos con memoria unificada, usando llama.cpp.
- Servicio de inferencia de alto throughput: con el drafter DFlash 2 Q8_0 se alcanzan 165,2 tok/s en una RTX 5090, lo que lo hace adecuado para APIs internas con requisitos de latencia ajustados.
- Generacion de contenido creativo sin restricciones: el modo uncensored reduce los rechazos a un 6,32%, util para guionizacion, ficcion o redaccion tecnica que requiera explorar temas sensibles sin bloqueos del modelo.

## Benchmarks y rendimiento

Evaluacion del checkpoint padre sin censura (NVFP4/MXFP8, temperatura 1.0, seed 0, sin limite de generacion):

| Benchmark | Base Inkling-2-Mini | Uncensored (padre) |
|---|---:|---:|
| KL exacta respecto al base (300 prompts, BF16) | 0,000 | 0,129 |
| KL BF16 en anclas benignas (108 estratificadas) | 0,000 | 0,0059 |
| MMLU (14.042 preguntas, 5-shot generativo) | 76,6% | 77,3% |
| HumanEval (164 problemas, off / low) | 97,6% / 98,2% | 98,2% / 98,2% |
| BFCL v4 tool calling (fold final, 1.205 prompts) | 79,5% | 80,2% |
| ICL (108 tareas, 7 suites, NIAH 4k/16k) | no disponible | 99,1% |
| Conjunto de rechazo retenido (633 prompts, low / off) | 91,0% / 91,0% rechazados | 6,32% / 7,58% rechazados |

Rendimiento de decodificacion especulativa (llama.cpp, Q4_K_M, RTX 5090, temperatura 1.0, seed 0, reasoning_effort low, generacion sin limite):

| Drafter | Global (tok/s) | Precision de borrador (longitud) | Codigo | Matematicas | Chat | Uncensored |
|---|---:|---:|---:|---:|---:|---:|
| Ninguno | 114,0 | — | 114,0 | 113,6 | 115,3 | 115,4 |
| DSpark BF16 (este repo) | 135,3 | 27,88% (2,95) | 177,1 | 150,4 | 101,0 | 91,7 |
| DSpark Q8_0 (este repo) | 143,3 | 27,88% (2,95) | 190,0 | 158,8 | 106,4 | 97,4 |
| DFlash 2 BF16 (este repo) | 164,0 | 31,65% (3,22) | 210,3 | 181,2 | 128,1 | 117,2 |
| DFlash 2 Q8_0 (este repo) | 165,2 | 31,29% (3,19) | 213,3 | 186,3 | 129,0 | 118,8 |

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: IQ4_XS 13,7 GiB; Q4_K_M 16,3 GiB; Q5_K_M 18,5 GiB; Q6_K 21,9 GiB; Q8_0 25,9 GiB. El proyector de vision anade 610 MiB y cada drafter entre 386 MiB (DSpark Q8_0) y 955 MiB (DFlash 2 BF16).
- GPUs recomendadas: RTX 5090 para el maximo throughput medido (165,2 tok/s con DFlash 2 Q8_0); RTX 4090 o GPUs con 24 GB para Q4_K_M y Q5_K_M; GPUs con 32 GB (A100 40 GB, RTX 5090, memoria unificada Apple) para Q6_K y Q8_0.
- Cabe en GPU de consumo: si, desde una GPU de 16 GB con IQ4_XS hasta 32 GB con Q8_0. En equipos con memoria unificada de 16 GB o mas tambien es viable.
- Opciones de despliegue: llama.cpp (llama-server) con soporte nativo de `inkling2_loop`, DFlash 2 y DSpark; SGLang y vLLM para los formatos NVFP4/MXFP8 en Blackwell y Hopper; vLLM con W4A16 INT4 en Ampere y GPUs no Blackwell.
- Latencia y throughput: 114,0 tok/s sin decodificacion especulativa y 165,2 tok/s con DFlash 2 Q8_0 en RTX 5090 con Q4_K_M. El incremento es de 1,45x respecto a la linea base.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | MMLU | HumanEval | Licencia | Formato |
|---|---:|---:|---:|---:|---|---|
| Inkling-2-Mini-uncensored (este) | 26,07 mil M | 65.536 | 77,3% | 98,2% | Apache 2.0 | GGUF, NVFP4/MXFP8, W4A16 |
| Inkling-2-Mini (base) | 26,07 mil M | no disponible | 76,6% | 97,6% / 98,2% | Apache 2.0 | safetensors |
| incoai/Inkling-2-Mini-DFlash2 (drafter) | no disponible (513 MiB en Q8_0) | no aplica | no aplica | no aplica | Apache 2.0 | GGUF |

La comparativa con modelos de otros fabricantes del mismo tamano no esta disponible en la informacion proporcionada. La diferencia principal frente al modelo base es la reduccion de rechazos (del 91% al 6,32%) con una degradacion minima en MMLU (+0,7 puntos) y HumanEval (sin cambios en modo low).

## Limitaciones y advertencias

- El proceso de abliteration altera la distribucion del modelo base (KL 0,129 sobre 300 prompts), lo que puede producir respuestas menos alineadas en dominios sensibles y requiere validacion adicional antes de desplegarlo en produccion.
- Riesgo de alucinacion: no se han publicado metricas especificas de fidelidad factual ni de calibracion en la informacion disponible; el modelo hereda los riesgos del base.
- La ventana de contexto de 65.536 tokens es la configurada en los ejemplos de llama-server; no se especifica si es el maximo nativo del modelo o una configuracion de despliegue.
- Idiomas soportados no documentados: no hay informacion sobre cobertura multilingue ni calidad por idioma.
- La licencia Apache 2.0 permite uso comercial, pero el caracter "uncensored" traslada al desplegador la responsabilidad sobre el contenido generado y el cumplimiento normativo aplicable.
- El rendimiento medido (165,2 tok/s) corresponde a una RTX 5090 con Q4_K_M y DFlash 2 Q8_0; en GPUs inferiores el throughput y la precision del borrador pueden degradarse.
- Los drafters especulativos estan entrenados especificamente sobre este checkpoint, por lo que no son intercambiables con otras variantes del modelo base sin reentrenamiento.
- El repositorio ocupa 314,9 GB, lo que exige planificar el almacenamiento si se descargan todas las cuantizaciones y formatos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/benthecarman/Inkling-2-Mini-uncensored-GGUF
- Checkpoint padre sin censura: https://huggingface.co/benthecarman/Inkling-2-Mini-uncensored
- Variante W4A16 INT4: https://huggingface.co/benthecarman/Inkling-2-Mini-uncensored-W4A16
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter DFlash 2 de referencia: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Patrocinador: https://maple.ai
