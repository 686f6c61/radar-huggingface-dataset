# anubhav200/Qwen4-35B-A3B-NVFP4-Q8PLE-Basalt

## Resumen

Qwen4-35B-A3B-NVFP4-Q8PLE-Basalt es un paquete de pesos cuantizados en un unico fichero Basalt (44,62 GB) derivado del modelo multimodal Qwen4-35B-A3B de Alibaba Cloud, una arquitectura MoE de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token. El paquete original de jesdga (NVFP4 en expertos, int8 en capas densas y head, FP8 en hiperconexiones) se modifica unicamente en la tabla de embeddings n-grama por capa (`per_layer_token_embd.weight`), sustituyendo la cuantizacion IQ4_NL (4,5 bits por valor, 10,73 GiB) por una tabla Q8_0 (8,5 bits por valor, 20,27 GiB) procedente del GGUF de unsloth.

La relevancia de esta variante reside en la mejora de precision de esa tabla concreta: el RMSE relativo frente a BF16 baja de 0,0758 a 0,0053 (mediana sobre 3.000 filas, segun datos de unsloth), a cambio de aumentar el fichero de 34,38 GB a 44,62 GB. El resto de componentes (expertos NVFP4, tokenizer, protocolo de chat, borradores MTP + DFlash 2, torre de vision y metadatos) son byte a byte identicos al paquete original. La ficha describe un artefacto de reempaquetado, no un modelo entrenado desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con hiperconexiones FP8, MTP + DFlash 2 drafters y torre de vision |
| Parametros totales | 35B (segun nombre del modelo base Qwen4-35B-A3B) |
| Parametros activos | ~3B (segun nombre del modelo base; no se detalla en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos), int8 (capas densas y head), FP8 (hiperconexiones), Q8_0 (tabla de embeddings n-grama por capa), IQ4_NL (tabla original sustituida) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (`BASALTMF`, fichero unico `Qwen4-35B-A3B-NVFP4-Q8PLE.basalt`, 44,62 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE multimodal con torre de vision y una tabla de embeddings n-grama por capa de gran tamano: `per_layer_token_embd.weight` con 128 x 160.003.584 = 20,5B valores, correspondiente a n-gramas de 3 tokens con 8 cabezas hash por n-grama. El paquete incorpora ademas borradores de decodificacion especulativa MTP y DFlash 2, hiperconexiones en FP8 y capas densas y head en int8.

No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO. La model card unicamente describe el proceso de reempaquetado: la tabla Q8_0 se copia sin cambios del GGUF de unsloth (`engram/Qwen4-35B-A3B-engram-Q8_0.gguf_file`, revision `3260a77d6f04ad2a5b227b1915b6a1d148140fad`), cuyas filas correlacionan a 0,997 con las filas IQ4_NL del paquete original. El contenedor Basalt se reescribe: la seccion `gguf` crece de 12.060.602.368 a 22.300.831.744 bytes, las 18 secciones posteriores se desplazan ~10 GiB manteniendo alineacion de 2 MiB, y se recalculan tamanos, offsets y sha256 de la tabla de secciones. Las 18 secciones restantes son byte a byte identicas al paquete original.

## Capacidades

- Generacion de texto y razonamiento en un modelo base Qwen4-35B-A3B (capacidades concretas no detalladas en la model card).
- Procesamiento de imagen y texto (`pipeline_tag: image-text-to-text`), con torre de vision incluida en el paquete.
- Decodificacion especulativa mediante MTP + DFlash 2 drafters integrados.
- Soporte de n-gramas por capa (PLE) con lectura directa desde SSD (`--ple-io direct`) o en RAM (`--ple-io ram`).
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Inferencia multimodal local en un unico fichero: el paquete Basalt autosuficiente permite servir Qwen4-35B-A3B con vision desde un solo artefacto de 44,62 GB mediante `bin/basalt serve`, sin gestionar multiples ficheros de pesos.
- Servicio de chat con KV cache cuantizada: el uso documentado con `--kv int8` reduce el consumo de memoria de la cache KV, adecuado para despliegues con contexto largo en GPUs con VRAM limitada.
- Evaluacion de precision de embeddings n-grama: util para comparar el efecto de IQ4_NL frente a Q8_0 en la tabla PLE (RMSE relativo 0,0758 frente a 0,0053) manteniendo el resto del modelo constante.
- Despliegue con disco como respaldo de la tabla PLE: con `--ple-io direct` la tabla se lee desde SSD por token, lo que permite servir el modelo en maquinas con menos de 20,27 GiB de RAM libre.
- Servido en RAM de la tabla PLE: con `--ple-io ram` la tabla se mantiene en memoria (20,27 GiB), adecuado para cargas de alta concurrencia donde el acceso a disco por token seria un cuello de botella.
- Integracion en pipelines de investigacion sobre cuantizacion: el paquete sirve como referencia reproducible (sha256 por seccion, offsets documentados) para estudiar el impacto de la precision de tablas PLE en modelos MoE multimodales.
- Prototipado de aplicaciones image-text-to-text con licencia Apache 2.0: permite uso comercial sin restricciones adicionales, siempre que se respeten las atribuciones a Qwen, jesdga y unsloth.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es el RMSE relativo de la tabla n-grama frente a BF16 (mediana sobre 3.000 filas, dato de unsloth): 0,0758 con IQ4_NL y 0,0053 con Q8_0. Tambien se verifica que los token ids greedy de salida coinciden con el paquete original ejecutado con la misma tabla suministrada por separado (`--ple-file`).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el fichero completo ocupa 44,62 GB y la tabla PLE en RAM consume 20,27 GiB con `--ple-io ram` (10,73 GiB en el paquete original con IQ4_NL).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: Basalt v0.7.3 (`bin/basalt serve models/Qwen4-35B-A3B-NVFP4-Q8PLE.basalt --kv int8`), con soporte de tablas n-grama IQ4_NL, Q5_0, Q5_1, Q8_0 y BF16. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-Q8PLE-Basalt (este) | 35B totales / ~3B activos | no disponible | Basalt, 44,62 GB, tabla PLE Q8_0 | Apache 2.0 | Hugging Face |
| jesdga/Qwen4-35B-A3B-Basalt | 35B totales / ~3B activos | no disponible | Basalt, 34,38 GB, tabla PLE IQ4_NL | Apache 2.0 | Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / ~3B activos | no disponible | GGUF, tabla engram Q8_0 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Las salidas no son identicas a las del paquete original: los valores de la tabla PLE cambian al pasar de IQ4_NL a Q8_0, por lo que solo se garantiza la coincidencia con el paquete original cuando este se ejecuta con la misma tabla Q8_0 suministrada por separado.
- El fichero crece de 34,38 GB a 44,62 GB (+10,24 GB) y la tabla PLE en RAM pasa de 10,73 GiB a 20,27 GiB con `--ple-io ram`, lo que puede impedir el despliegue en maquinas con memoria limitada.
- El modelo base Qwen4-35B-A3B no detalla en la informacion disponible sesgos conocidos, riesgo de alucinacion, idiomas soportados ni longitud de contexto.
- La licencia Apache 2.0 permite uso comercial, pero los pesos son de Qwen (Alibaba Cloud), el paquete NVFP4 es de jesdga y la tabla Q8_0 es de unsloth; la atribucion a las tres partes es necesaria.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el modelo fue creado en diciembre de 2026; no hay evidencia de uso en produccion.
- La verificacion documentada se limita a la carga con Basalt v0.7.3 y a la coincidencia de token ids greedy en los fixtures conv/struct/prose; no hay datos de rendimiento en cargas reales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anubhav200/Qwen4-35B-A3B-NVFP4-Q8PLE-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paquete Basalt original: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- GGUF de unsloth (origen de la tabla Q8_0): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio Basalt: https://github.com/jesdga95/basalt
