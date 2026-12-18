# lEGlGnoml/Qwen4-35B-A3B-NVFP4-Russian-Fix-Basalt

## Resumen

Qwen4-35B-A3B-NVFP4-Russian-Fix-Basalt es un empaquetado en formato `.basalt` del checkpoint `sergei23090/Qwen4-35B-A3B-NVFP4-Russian-Fix-BF16ngram`, a su vez derivado del modelo base `Qwen/Qwen4-35B-A3B` de Qwen. El modelo es un transformer de tipo mixture-of-experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos, orientado a tareas de imagen-texto a texto (pipeline `image-text-to-text`) con soporte para ruso e ingles.

La particularidad de este repositorio es que no entrena pesos nuevos: realiza una conversion de formato desde un checkpoint NVFP4 con cabeza "Russian-Fix" y tabla n-gram oficial en BF16 hacia el contenedor Basalt, manteniendo los expertos enrutados en NVFP4 y cuantizando a Q8_0 las proyecciones densas, el embedding, el `lm_head` y la tabla n-gram. El pack ocupa aproximadamente 42,6 GiB e incluye tokenizer, torre de vision, drafter MTP y vocabulario de texto.

Es relevante porque demuestra una ruta de cuantizacion que preserva los codigos NVFP4 originales de los expertos (evitando una segunda ronda de redondeo) y reduce el tamano del pack frente a la alternativa Q4_K_XL (63,1 GiB), con mejoras de throughput reportadas por el autor en dos RTX 5070 Ti.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con torre de vision, drafter MTP y tabla n-gram (PLE) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B, MoE) |
| Longitud de contexto | Hasta 524.288 tokens segun la configuracion de ejemplo del autor (`max-context: 524288`) |
| Tipos de cuantizacion | Expertos enrutados en NVFP4; proyecciones densas, embedding, `lm_head` y tabla n-gram en Q8_0; hiperconexiones en BF16; expertos del drafter en Q2_0 |
| Idiomas soportados | Ruso (ru) e ingles (en); filas de CJK de la cabeza desactivadas |
| Licencia | Apache 2.0 (incluye aviso de copyright de Qwen) |
| Formato de pesos | `.basalt` (Basalt model file version 2), ~42,6 GiB |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen4-35B-A3B` es un transformer MoE con 35B parametros totales y 3B activos. Sobre esa base, el linaje de checkpoints aplica dos modificaciones: por un lado, `RadixArk/Qwen4-35B-A3B-NVFP4` aporta los expertos enrutados en formato NVFP4; por otro, `sergei23090/Qwen4-35B-A3B-NVFP4-Russian-Fix-BF16ngram` sustituye la cabeza por la "Russian-Fix" (cabeza sin corrupcion mas LoRA Russian-Fix) y reinstala la tabla n-gram oficial en BF16 en lugar de la tabla FP8 de RadixArk.

Este repositorio concreto no entrena ni recalibra pesos: es una conversion de formato a `.basalt`. Los expertos enrutados conservan los codigos y escalas NVFP4 originales; las 272 proyecciones densas almacenadas en el checkpoint como INT8 con una escala por cada 128 valores (atencion, GDN, expertos compartidos, clave y valor de PLE) se redondean una sola vez a Q8_0. El embedding NVFP4 y el `lm_head` BF16 se almacenan tambien en Q8_0, y la tabla n-gram oficial BF16 (128 shards, `ple-ngram.safetensors`) se redondea una vez a Q8_0, conservando las constantes hash del checkpoint. Se incluye el drafter MTP del checkpoint (proyecciones Q8_0, expertos enrutados en Q2_0) y la torre de vision (0,84 GiB). Las hiperconexiones permanecen en BF16 con la seccion `hc8` calculada a partir de ellas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto en ruso e ingles, con filas CJK de la cabeza desactivadas.
- Procesamiento de imagen y texto a texto (pipeline `image-text-to-text`), con torre de vision incluida en el pack.
- Razonamiento y generacion de codigo y matematicas propias de la familia Qwen4 (capacidades heredadas del modelo base).
- Decodificacion especulativa mediante drafter MTP incluido en el pack.
- Tabla n-gram (PLE) para prediccion de tokens con lectura directa desde el pack (`ple-io: direct`), sin necesidad de mantenerla en RAM.
- Cuantizacion NVFP4 de expertos enrutados, pensada para ejecutar sobre tensor cores FP4.
- Soporte de contexto largo (hasta 524.288 tokens segun la configuracion de ejemplo).
- No se menciona soporte explicito de tool calling, function calling, agentes o modo thinking en la informacion disponible.

## Casos de uso

- Atencion al cliente en ruso e ingles: el modelo puede gestionar conversaciones multi-turno con contexto largo (hasta 524.288 tokens en la configuracion de ejemplo) y procesar capturas o imagenes que el usuario adjunte gracias a la torre de vision incluida.
- Generacion estructurada en produccion: el autor reporta 595,2 tok/s en salida JSON con dos RTX 5070 Ti, lo que lo hace adecuado para pipelines que requieren respuestas JSON consistentes a alta velocidad.
- Procesamiento de documentos con imagenes: al ser un modelo `image-text-to-text`, puede extraer informacion de capturas, formularios o diagramas y responder en texto, util en flujos de digitalizacion en entornos rusoparlantes.
- Redaccion de prosa en ruso: el checkpoint incorpora la cabeza Russian-Fix, orientada a corregir corrupcion en ruso, con 261,0 tok/s reportados en tareas de prosa.
- Despliegue en hardware consumer de gama alta: el pack de 42,6 GiB cabe en configuraciones de dos GPU consumer (el autor lo ejecuta en dos RTX 5070 Ti con `gpu-mode: split`), lo que permite servir el modelo en estaciones de trabajo sin GPUs de datacenter.
- Investigacion sobre cuantizacion NVFP4: el repositorio sirve como referencia de una ruta de cuantizacion que preserva los codigos NVFP4 originales de los expertos y compara su rendimiento frente a una ruta Q4_K_XL.
- Prefill de contextos largos: con 3.334 tok/s de prefill a 16K tokens reportados, es adecuado para escenarios donde se ingieren documentos extensos antes de generar respuesta.

## Benchmarks y rendimiento

El autor publica resultados de velocidad (no de calidad) con Basalt v0.8.0 sobre dos RTX 5070 Ti, comparando este pack (18 de diciembre) con el pack UD-Q4_K_XL (16 de diciembre):

| Metrica | NVFP4 (este pack) | Q4_K_XL (pack anterior) |
|---|---:|---:|
| Conversacion | 296,3 tok/s | 232,8 tok/s |
| JSON estructurado | 595,2 tok/s | 511,3 tok/s |
| Prosa | 261,0 tok/s | 190,9 tok/s |
| Prefill (16K) | 3.334 tok/s | 2.581 tok/s |

El propio autor advierte que los packs difieren tambien en el drafter (MTP en este pack, DFlash 2 en el Q4_K_XL), por lo que la comparacion no aisla el efecto del formato de los expertos.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el pack pesa 42,6 GiB, por lo que la inferencia requiere al menos esa cantidad de VRAM distribuida entre GPUs; la configuracion de ejemplo usa `vram-reserve-mib: 512`.
- GPUs recomendadas: el autor lo ejecuta en dos RTX 5070 Ti con `gpu-mode: split`; no se indica compatibilidad con A100, H100 u otras GPUs de datacenter.
- Cabe en GPU consumer: si, en configuraciones multi-GPU consumer de gama alta (dos RTX 5070 Ti segun el autor); no cabe en una unica GPU consumer de 24 GB.
- Opciones de despliegue: motor Basalt (build que lea packs Qwen4-35B-A3B), con configuracion JSON de ejemplo que incluye `ple-io: direct`, `kv: nvfp4`, `max-context: 524288`, `fit-max-tokens: true` y `vision: dynamic`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 296,3 tok/s en conversacion, 595,2 tok/s en JSON estructurado, 261,0 tok/s en prosa y 3.334 tok/s de prefill a 16K tokens, medidos en dos RTX 5070 Ti con Basalt v0.8.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Tamano del pack | Licencia |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-Russian-Fix-Basalt (este) | 35B totales, 3B activos | Hasta 524.288 tokens (config de ejemplo) | `.basalt`; expertos NVFP4, densas Q8_0 | 42,6 GiB | Apache 2.0 |
| sergei23090/Qwen4-35B-A3B-UD-Q4_K_XL-Basalt | 35B totales, 3B activos | No disponible | `.basalt` desde GGUF UD-Q4_K_XL; drafter DFlash 2 | 63,1 GiB | Apache 2.0 |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos | No disponible | Pesos originales del modelo base | No disponible | Apache 2.0 |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B totales, 3B activos | No disponible | NVFP4 | No disponible | No disponible |

No se dispone de datos de benchmarks de calidad para establecer comparaciones de rendimiento entre estos modelos.

## Limitaciones y advertencias

- Este repositorio no entrena pesos: es una conversion de formato, por lo que hereda las limitaciones del checkpoint fuente y del modelo base.
- La cabeza esta orientada a ruso e ingles; las filas de chino, japones y coreano estan desactivadas, por lo que el rendimiento en esos idiomas sera degradado.
- La cuantizacion a Q8_0 de la tabla n-gram introduce un redondeo respecto a la tabla BF16 oficial; el pack Q4_K_XL mantiene esa tabla bit-exacta, por lo que puede haber diferencias de calidad no cuantificadas.
- Los expertos enrutados en NVFP4 requieren tensor cores FP4; en hardware sin ese soporte el rendimiento puede degradarse o no ser compatible.
- El autor no esta afiliado a Qwen, RadixArk ni a los autores del checkpoint Russian-Fix.
- No se han publicado evaluaciones de calidad, sesgos ni tasas de alucinacion en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de copyright de Qwen incluido en `LICENSE`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del pack.
- El despliegue requiere un build de Basalt que lea packs Qwen4-35B-A3B; no se documentan alternativas de motor.

## Enlaces

- Hugging Face: https://huggingface.co/lEGlGnoml/Qwen4-35B-A3B-NVFP4-Russian-Fix-Basalt
- Checkpoint fuente: https://huggingface.co/sergei23090/Qwen4-35B-A3B-NVFP4-Russian-Fix-BF16ngram
- Checkpoint NVFP4 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack Q4_K_XL alternativo: https://huggingface.co/sergei23090/Qwen4-35B-A3B-UD-Q4_K_XL-Basalt
