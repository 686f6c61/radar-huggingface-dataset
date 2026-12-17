# blueqat/Tachyon-V100-Loop

## Resumen

Tachyon V100 Loop es la ficha de un motor de inferencia, no un modelo de pesos: se trata de la release de [Tachyon-v100](https://github.com/blueqat/tachyon-v100), un motor escrito desde cero en Rust con kernels CUDA escritos a mano para NVIDIA V100 (sm_70), desarrollado por blueqat. Su proposito es ejecutar modelos de arquitectura *looped transformer* (profundidad recurrente) sobre una unica GPU V100 de 32 GB, algo que las implementaciones habituales no cubren de forma nativa.

El motor da soporte a dos modelos concretos: SenseNova-Loop-9B (32 capas fisicas ejecutadas 56 veces, con mezcla de dos flujos residuales mediante mHC y router Sinkhorn en f32) e Inkling-2-Mini (24 capas fisicas ejecutadas 48 veces, MoE con 128 expertos top-8, atencion de profundidad con "carry" y sesgos posicionales aprendidos en lugar de RoPE). Ambos comparten pesos entre pasadas pero mantienen estado recurrente y cache KV independientes por ejecucion.

La relevancia es practica: permite exprimir hardware V100 ya amortizado con modelos de razonamiento entrenados para profundidad recurrente, con soporte de decodificacion especulativa MTP, prefill troceado, CUDA Graph, KV paginada con prefix caching y batching continuo. El repositorio de Hugging Face es solo una model card: no redistribuye pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (profundidad recurrente) con pesos compartidos entre pasadas; SenseNova-Loop: 32 capas fisicas -> 56 ejecuciones, dos flujos residuales mezclados por mHC (matriz Sinkhorn por token en f32), estado Gated DeltaNet. Inkling-2-Mini: 24 capas fisicas -> 48 ejecuciones, MoE 128 expertos top-8, atencion de profundidad con carry, sin RoPE (sesgo posicional aprendido), convoluciones cortas y atencion con sinks |
| Parametros totales | 9B en SenseNova-Loop-9B (segun nombre del modelo base); no disponible para Inkling-2-Mini |
| Parametros activos | No disponible (Inkling-2-Mini es MoE top-8 sobre 128 expertos, pero no se publica el conteo de parametros activos) |
| Longitud de contexto | No disponible de forma explicita; el motor reporta prefill a 8K tokens y KV de 56 KB/token (fp16) + 88 MB por secuencia de estado GDN en SenseNova-Loop, y 32 KB/token (fp16) + estado fijo de ventana/convolucion en Inkling |
| Tipos de cuantizacion | GGUF: Q4_K_M y Q8_0 (SenseNova-Loop-9B, revision `b489b15c`), IQ4_NL (Inkling-2-Mini, conversion de ggml-org); KV cache en fp16 o int8 (Inkling) |
| Idiomas soportados | Ingles y japones (en, ja) |
| Licencia | Apache-2.0 para el motor y SenseNova-Loop-9B; Apache-2.0 + Model AUP para Inkling-2-Mini |
| Formato de pesos | GGUF (no redistribuidos en este repositorio); proyector multimodal `mmproj-...-F16` para SenseNova-Loop |

## Arquitectura y entrenamiento

El objeto tecnico central es un motor de inferencia, no un entrenamiento. Tachyon-v100 esta escrito en Rust con kernels CUDA propios para sm_70 y reutiliza la maquinaria de inferencia estandar (prefill troceado, CUDA Graph en decodificacion, decodificacion especulativa MTP, KV paginada con prefix caching y batching continuo) indexando todo el estado por capa y por ejecucion. Las partes especificas de cada modelo son kernels CUDA propios: el router y la fusion mHC con Sinkhorn en f32 para SenseNova-Loop; atencion de profundidad, residuales de atencion por bloque, sesgo posicional relativo con attention sinks, convoluciones cortas y MoE con routing sigmoide para Inkling.

Los modelos base si fueron entrenados para profundidad recurrente, y el autor advierte explicitamente de que repetir capas en modelos no entrenados para ello empeora el resultado: en sus 16 configuraciones probadas sobre Qwen3.8-27B (2-4 pasadas sobre 4-32 capas) se observo mayor NLL en el siguiente token, menor precision en razonamiento y mayor latencia. No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en los modelos base.

## Capacidades

- Generacion de texto en ingles y japones con API compatible con OpenAI (`/v1/chat/completions`).
- Entrada de imagen en SenseNova-Loop-9B mediante data URI (proyector `mmproj-...-F16`).
- Razonamiento y separacion de trazas de razonamiento y llamadas a herramientas en Inkling-2-Mini.
- Decodificacion especulativa MTP en SenseNova-Loop-9B (k=3, tasa de aceptacion del 49%).
- Ejecucion de modelos con profundidad recurrente manteniendo cache KV y estado recurrente independientes por ejecucion.
- KV cache en int8 para Inkling-2-Mini.
- Prefill troceado, CUDA Graph en decode, KV paginada con prefix caching y batching continuo.
- Soporte adicional en el mismo motor para Qwen3.8-27B y Qwen3.6-35B-A3B.

## Casos de uso

- Despliegue de modelos de razonamiento sobre V100 ya amortizadas: el motor esta optimizado para sm_70 y sostiene pesos, KV y estado de SenseNova-Loop-9B en una V100 de 32 GB con margen para contexto largo, lo que permite reutilizar flotas de V100 sin migrar a Ampere o Hopper.
- Servicio de chat multi-turno compatible con OpenAI: al exponer `/v1/chat/completions`, se puede integrar detras de un proxy o gateway existente sin adaptar clientes, con batching continuo para atender varias conversaciones simultaneas (hasta 391 tok/s agregados con 16 streams en SenseNova-Loop).
- Atencion a usuarios en japones e ingles: los dos idiomas soportados cubren mercados concretos; con prefix caching se amortiza el coste del prompt del sistema en conversaciones repetidas.
- Procesamiento de documentos con imagen en SenseNova-Loop-9B: la entrada de imagen por data URI permite tareas de descripcion o extraccion sobre capturas y paginas escaneadas, aunque el alcance multimodal no esta detallado en la documentacion disponible.
- Aceleracion de inferencia interactiva con MTP: en SenseNova-Loop-9B la decodificacion con borrador especulativo pasa de 55 a 98 tok/s con un usuario, lo que reduce la latencia percibida en asistentes de codigo o de edicion.
- Evaluacion e investigacion de arquitecturas recurrentes: el motor incluye `--repeat-layers` para experimentar con repeticion de capas, util para estudiar el efecto de la profundidad recurrente en modelos no entrenados para ello.
- Pipelines de agentes con separacion de razonamiento y tool calls en Inkling-2-Mini: la API separa reasoning y llamadas a herramientas, lo que facilita el parseo determinista en orquestadores de agentes.

## Benchmarks y rendimiento

Mediciones del motor en una V100 32 GB (driver 570.86, CUDA 12.5), temperatura 0, internas y preliminares segun el autor. Comparativa con llama.cpp en la misma GPU y el mismo fichero GGUF.

| Metrica | SenseNova-Loop-9B Q4_K_M | Inkling-2-Mini IQ4_NL | Inkling-2-Mini, llama.cpp |
|---|---|---|---|
| Decode, 1 usuario, sin borrador | 55 tok/s (Q8_0: 45) | 62-64 tok/s | 36,9 tok/s |
| Decode con MTP, 1 usuario | 98 tok/s (k=3, aceptacion 49%) | No portado | No disponible |
| Prefill | 1.901 / 2.039 / 1.985 tok/s a 512 / 2K / 8K | 1.219 tok/s a 8K | 625 tok/s a 8K |
| TTFT con prompt de 8K | 4,1 s | 6,7 s | 13,1 s |
| Streams concurrentes, total | 197 / 296 / 391 tok/s (4 / 8 / 16) | 154 / 196 / 238 / 270 tok/s (4 / 8 / 16 / 32) | 95 / 134 tok/s (4 / 8) |
| KV cache | 56 KB/token (fp16) + 88 MB/secuencia de estado GDN | 32 KB/token (fp16) + estado fijo de ventana/convolucion | No disponible |

Concordancia de precision frente a la implementacion oficial en PyTorch sobre CPU en float32, con 5 prompts (ingles, japones, codigo, aritmetica y un pasaje de 147 tokens), greedy y hasta 32 tokens por prompt (107 posiciones):

| Modelo | Concordancia top-1 | Diferencia media absoluta de logprob top-1 |
|---|---|---|
| SenseNova-Loop-9B Q8_0 (decode y prefill) | 107/107 | 0,004 |
| SenseNova-Loop-9B Q4_K_M | 101/107 (cuantizacion) | 0,042 |
| Inkling-2-Mini IQ4_NL | 104/107 (97,2%) | 0,022 |

No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM: una unica NVIDIA V100 de 32 GB sostiene pesos, KV y estado de ambos modelos con margen para contexto largo, segun el autor. El KV de SenseNova-Loop-9B consume 56 KB por token en fp16 mas 88 MB por secuencia de estado Gated DeltaNet; Inkling-2-Mini consume 32 KB por token mas estado fijo de ventana y convolucion.
- GPU soportadas: V100 (sm_70) es el objetivo declarado, con kernels CUDA escritos a mano para esa arquitectura. No se indica soporte para otras GPU en la informacion disponible.
- GPU de consumo: no disponible; el motor esta orientado a V100 y no se documenta ejecucion en RTX 4090 u otras tarjetas consumer.
- Despliegue: motor propio Tachyon-v100 (binario Rust con CUDA), compilado desde el repositorio de GitHub. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI; llama.cpp aparece solo como referencia comparativa.
- Latencia y throughput: TTFT de 4,1 s con prompt de 8K en SenseNova-Loop y 6,7 s en Inkling; decodificacion de 55 tok/s (SenseNova-Loop Q4_K_M) y 62-64 tok/s (Inkling IQ4_NL) con un usuario; hasta 391 tok/s agregados con 16 streams concurrentes en SenseNova-Loop.

## Comparativa con modelos similares

No se dispone de comparativas de calidad frente a modelos de la misma categoria en la informacion proporcionada. La unica comparativa publicada es de motor frente a motor sobre el mismo fichero GGUF:

| Aspecto | Tachyon-v100 (Inkling-2-Mini IQ4_NL) | llama.cpp (Inkling-2-Mini IQ4_NL) |
|---|---|---|
| Decode, 1 usuario | 62-64 tok/s | 36,9 tok/s |
| Prefill a 8K | 1.219 tok/s | 625 tok/s |
| TTFT a 8K | 6,7 s | 13,1 s |
| Streams concurrentes | 154 / 196 / 238 / 270 tok/s (4 / 8 / 16 / 32) | 95 / 134 tok/s (4 / 8) |
| Soporte de profundidad recurrente | Si, nativo con estado por ejecucion | No documentado para estos modelos |
| Licencia | Apache-2.0 (motor); Apache-2.0 + Model AUP (modelo) | No disponible en la informacion |

## Limitaciones y advertencias

- El repositorio de Hugging Face no contiene pesos: es solo una model card. Los pesos deben descargarse de los repositorios oficiales enlazados.
- La revision `2026-11-30` del re-export GGUF de SenseNova-Loop-9B no esta soportada; hay que usar la revision `b489b15c`.
- En Inkling-2-Mini no estan portados la vision ni la cabeza de borrador por bloques (MTP), por lo que no hay decodificacion especulativa para ese modelo.
- El coste por token crece con el numero de ejecuciones: SenseNova-Loop-9B lee sus capas recurrentes dos veces.
- La repeticion de capas solo funciona en modelos entrenados para ello; el autor reporta empeoramiento sistematico en Qwen3.8-27B en las 16 configuraciones probadas.
- Los benchmarks son internos y preliminares segun el propio autor; deben remedirse en el hardware propio antes de citarlos.
- Riesgo de alucinacion y sesgos: no hay informacion disponible en la model card.
- Restricciones de licencia: Inkling-2-Mini esta sujeto ademas a la Model Acceptable Use Policy de Thinking Machines, que puede limitar usos comerciales concretos.
- Dependencia fuerte de hardware V100 (sm_70); no se documenta portabilidad a otras arquitecturas de GPU.
- El proyecto tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, lo que indica una adopcion muy temprana y poca validacion externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/blueqat/Tachyon-V100-Loop
- Motor Tachyon-v100 (codigo, instrucciones de compilacion y tests): https://github.com/blueqat/tachyon-v100
- Documentacion de modelos looped: https://github.com/blueqat/tachyon-v100/blob/main/docs/LOOP.md
- Modelo base SenseNova-Loop-9B: https://huggingface.co/sensenova/SenseNova-Loop-9B
- Pesos GGUF de SenseNova-Loop-9B: https://huggingface.co/sensenova/SenseNova-Loop-9B-GGUF
- Tokenizer de SenseNova-Loop-9B (AWQ): https://huggingface.co/sensenova/SenseNova-Loop-9B-AWQ
- Modelo base Inkling-2-Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Pesos GGUF de Inkling-2-Mini (ggml-org): https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Model Acceptable Use Policy de Thinking Machines: https://thinkingmachines.ai/model-acceptable-use-policy/
