# jesdga/Qwen3.6-35B-A3B-Basalt

## Resumen

Qwen3.6-35B-A3B-Basalt es un paquete cuantizado y empaquetado del modelo Qwen/Qwen3.6-35B-A3B, publicado por el usuario jesdga para su uso con Basalt, un motor de inferencia local orientado a GPU NVIDIA Blackwell (sm_120) con API compatible con OpenAI y Anthropic. No es una versión oficial de Qwen, sino una redistribución modificada de los pesos originales bajo la misma licencia Apache-2.0.

El modelo base es un MoE (Mixture of Experts) de Qwen con 35.000 millones de parámetros totales y 3.000 millones activos por token, según la nomenclatura del identificador. El paquete Basalt incluye en un único fichero de 22,6 GB (21,1 GiB) los pesos cuantizados en NVFP4 y Q8_0, el tokenizador, la plantilla de chat, la torre de visión y el drafter MTP del propio modelo para decodificación especulativa.

Su relevancia radica en que permite ejecutar el modelo completo en una sola tarjeta Blackwell con todos los pesos residentes en VRAM, con contexto configurable de hasta 262.144 tokens y un rendimiento medido de entre 503 y 1.005 tokens por segundo en decodificación sobre una RTX 5090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con MTP drafter y torre de vision (etiqueta qwen3_5_moe) |
| Parametros totales | 35B (segun identificador Qwen3.6-35B-A3B) |
| Parametros activos | 3B (segun identificador Qwen3.6-35B-A3B) |
| Longitud de contexto | Hasta 262.144 tokens (por defecto 8.192 en Basalt) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), Q8_0 (atencion, GDN y expertos compartidos), BF16 (router, gate y embeddings), F8_E4M3 con escala FP32 por fila (cabeza de salida) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | .basalt (fichero unico autocontenido para el motor Basalt) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE con 256 expertos enrutados por capa y top-8 en la seleccion, segun detalla la model card del paquete. Incluye matrices de atencion, GDN (probablemente Gated DeltaNet u otro mecanismo lineal de atencion) y expertos compartidos, ademas de un router y una gate para los expertos compartidos. El paquete tambien incorpora una torre de vision y un drafter MTP (Multi-Token Prediction) que actua como modelo auxiliar para decodificacion especulativa.

El empaquetado parte del checkpoint oficial BF16 de Qwen en la revision `345d467b`. Los expertos enrutados se redondean a NVFP4 en la GPU, mientras que las matrices de atencion, GDN y expertos compartidos se almacenan en Q8_0. El router, la gate de expertos compartidos y los embeddings de tokens permanecen en BF16, y la cabeza de salida usa filas F8_E4M3 con una escala FP32 por fila. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO.

La innovacion tecnica destacable del paquete es la integracion del drafter MTP del propio modelo para decodificacion especulativa, con verificacion de los tokens propuestos para que la salida sea la del modelo original. Los porcentajes de aceptacion medidos oscilan entre el 62,3% en prosa y el 98,3% en salida estructurada.

## Capacidades

- Generacion de texto y razonamiento, segun la evaluacion del paquete en conversaciones de chat, codigo, razonamiento, multilingue, tool-call y contexto largo.
- Generacion de codigo, evaluada dentro de la suite de calidad del autor.
- Capacidades multilingues, presentes en la suite de evaluacion aunque no se detallan los idiomas concretos.
- Tool calling / function calling, incluido en la suite de calidad.
- Razonamiento multi-turno y contexto largo de hasta 262.144 tokens.
- Vision, gracias a la torre de vision incluida en el fichero.
- Decodificacion especulativa mediante drafter MTP propio, activada por defecto y desactivable con `--spec 0`.
- Modo thinking desactivado en la evaluacion de calidad publicada; no se detalla su comportamiento activado.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 262.144 tokens, lo que permite mantener historiales extensos de cliente sin truncar, con un rendimiento de 544 tokens por segundo en conversacion sobre RTX 5090.
- Generacion de codigo en produccion: al soportar tool calling y salida estructurada con un 98,3% de aceptacion del drafter, es adecuado para pipelines que requieran respuestas en JSON o llamadas a funciones verificables.
- Asistentes de programacion locales: la API compatible con OpenAI y Anthropic del motor Basalt facilita integrarlo en IDE y herramientas existentes sin cambios en el cliente.
- Procesamiento de documentos largos con vision: la torre de vision y el contexto de 262.144 tokens permiten analizar documentos extensos con imagenes intercaladas en una sola pasada.
- Agentes autonomos multi-paso: el soporte de tool calling y el contexto largo habilitan bucles de razonamiento con llamadas a herramientas y memoria de pasos previos.
- Evaluacion y prototipado de modelos MoE cuantizados: el paquete ofrece una referencia reproducible con metricas de calidad publicadas (KLD 0,0119, top-1 96,82%) frente al BF16 en vLLM.
- Despliegue en estacion de trabajo con una sola GPU Blackwell: al caber en una RTX 5090 con todos los pesos en VRAM, sirve para entornos donde no hay cluster multi-GPU.

## Benchmarks y rendimiento

Rendimiento medido con `basalt-bench --seed 1 -r 2` en una RTX 5090 a 400 W, con `--kv int8` y drafter MTP activado:

| Prueba | tok/s | Aceptacion del drafter |
|---|---:|---:|
| Lectura de prompt, 16K tokens | 25.517 | |
| Decodificacion, conversacion | 544 | 68,3% |
| Decodificacion, salida estructurada | 1.005 | 98,3% |
| Decodificacion, prosa | 503 | 62,3% |

Calidad frente al modelo BF16 de Qwen en vLLM (suite de calidad de Basalt, 417 conversaciones, 190.794 tokens puntuados, greedy, thinking desactivado):

| Metrica | Valor |
|---|---|
| KLD medio | 0,0119 ± 0,0004 |
| Concordancia top-1 | 96,82 ± 0,10% |
| Ratio de perplejidad | 1,0113 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero ocupa 22,6 GB (21,1 GiB), por lo que se necesita una GPU con al menos ese espacio mas el margen para la cache KV; la cache puede reducirse con `--kv int8` o `--kv nvfp4`.
- GPU recomendadas: NVIDIA Blackwell (sm_120), en concreto RTX 5090 segun las mediciones publicadas. Los modos multi-GPU se rechazan para este modelo en Basalt.
- Cabe en GPU consumer: si, en RTX 5090 (Blackwell). No se garantiza en generaciones anteriores porque el motor requiere sm_120.
- Opciones de despliegue: motor Basalt 0.6.1 o posterior, con API compatible con OpenAI y Anthropic. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete concreto.
- Latencia y throughput: 25.517 tok/s en lectura de prompt de 16K tokens y entre 503 y 1.005 tok/s en decodificacion sobre RTX 5090 a 400 W.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.6-35B-A3B-Basalt | 35B totales / 3B activos | 262.144 tokens | Apache-2.0 | Paquete .basalt para Basalt en Blackwell |
| Qwen/Qwen3.6-35B-A3B (BF16) | 35B totales / 3B activos | no disponible | Apache-2.0 | Pesos BF16 oficiales, ejecutables en vLLM |
| Otros MoE de ~30-40B | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con el modelo base BF16 es la mas relevante: el paquete Basalt sacrifica precision (KLD 0,0119, top-1 96,82%) a cambio de reducir el peso a 22,6 GB y habilitar la ejecucion en una sola GPU consumer Blackwell.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no se cuantifica; la evaluacion de calidad mide fidelidad frente al BF16, no veracidad.
- Limitaciones de contexto o idioma: el contexto maximo es de 262.144 tokens, pero el valor por defecto en Basalt es 8.192 y debe ajustarse con `--max-context`; no se detallan los idiomas soportados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el paquete no es una release oficial de Qwen y el autor lo indica explicitamente.
- Caveats para produccion: requiere Basalt 0.6.1 o posterior y GPU NVIDIA Blackwell (sm_120); los modos multi-GPU se rechazan para este modelo; el drafter MTP esta activado por defecto y debe desactivarse con `--spec 0` si se quiere decodificacion sin especulacion; la cuantizacion NVFP4 introduce una perdida de calidad medible frente al BF16.

## Enlaces

- Hugging Face: https://huggingface.co/jesdga/Qwen3.6-35B-A3B-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Web de Basalt: https://basaltllm.com
- Documentacion del modelo en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/qwen36-35b-a3b.md
- Suite de calidad: https://github.com/jesdga95/basalt/blob/main/docs/precision/quality-suite.md
- Dataset de referencia de calidad: https://huggingface.co/datasets/jesdga/basalt-quality-v2
