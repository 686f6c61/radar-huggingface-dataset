# keybleed/gemma-4-abliterated-tensor-g5

## Resumen

`keybleed/gemma-4-abliterated-tensor-g5` es una variante "abliterated" (sin comportamiento de rechazo entrenado) de los modelos Gemma 4 E2B IT y E4B IT de Google, empaquetada específicamente para ejecutarse en la NPU Tensor G5 del Google Pixel 10 (familia Pixel 10). El autor, keybleed, no recompila el modelo: parchea en sitio los programas NPU ya compilados, modificando únicamente los códigos int4 de las matrices de pesos objetivo, de modo que los tamanos de fichero, los grafos, el tokenizador, el drafter de decodificacion especulativa y las secciones de vision y audio permanecen sin cambios.

La relevancia practica reside en que permite ejecutar variantes sin censura de Gemma 4 en un dispositivo movil con aceleracion NPU, algo poco comun porque el formato `.litertlm` compilado para Tensor G5 solo admite modificaciones quirurgicas sobre los bloques de pesos. El paquete incluye dos ficheros: uno para E2B (3,95 GB) y otro para E4B (5,34 GB), ambos con licencia Apache 2.0 pero con la advertencia explicita del autor de uso solo para investigacion y uso personal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Gemma 4 (E2B / E4B) con programa compilado para NPU Tensor G5 |
| Parametros totales | No disponible (tamano de fichero: 3,95 GB para E2B; 5,34 GB para E4B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (incluye layout `prefill-128` y bloques decode/verify) |
| Tipos de cuantizacion | int4 (matrices parcheadas); codigos int4 sobre escalas por fila congeladas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con aviso del autor: solo investigacion y uso personal) |
| Formato de pesos | `.litertlm` (LiteRT-LM, NPU-compiled) |
| Libreria | litert-lm |
| Pipeline | image-text-to-text |
| Modelo base | google/gemma-4-E2B-it, google/gemma-4-E4B-it (relacion: quantized) |
| Hardware objetivo | Tensor G5 TPU (Pixel 10 series) |

## Arquitectura y entrenamiento

Los modelos base son Gemma 4 E2B IT y E4B IT, con arquitectura transformer multimodal (pipeline image-text-to-text, con secciones de vision y audio segun la model card). El paquete publicado no reentrena ni recompila el modelo: parte de los artefactos NPU compilados por Google y aplica una edicion in-place sobre las matrices de pesos. Concretamente se modifican la proyeccion de salida de atencion (`self_attn.o_proj`) y la proyeccion de salida del MLP (`mlp.down_proj`) de cada capa decodificadora, mediante una biproyeccion conservadora de norma contra la direccion de rechazo (refusal direction) de esa capa, seguida de una recuantizacion a la rejilla int4 con error feedback direccional, ya que un simple redondeo al mas cercano borra la edicion a 4 bits.

La direccion de rechazo se calcula por capa desde los checkpoints QAT (`google/gemma-4-E2B-it-qat-q4_0-unquantized` y `google/gemma-4-E4B-it-qat-q4_0-unquantized`) usando estados ocultos del ultimo token, winsorizados, de prompts daninos frente a inofensivos. Se parchean todas las copias de los pesos dentro de los programas compilados: el layout de decode y verify y el layout prefill-128. En E4B (42 capas) se parchean 130 matrices con 2,5 por ciento de codigos movidos (maximo 4,2 por ciento) y correlacion de fila con los pesos de referencia de 0,974/0,972 antes/despues. En E2B (35 capas) se parchean 128 copias con 3,6 por ciento de codigos movidos (maximo 6,1 por ciento) y correlacion de 0,97/0,96. La proyeccion de rechazo conservada es de 0,19 de media (max. 0,38) en E4B y 0,11 de media (max. 0,24) en E2B; el resto es el limite de la rejilla int4. La verificacion se rehizo de forma independiente desde los ficheros originales: cero bytes cambiados fuera de las matrices objetivo y todas las copias identicas coinciden.

## Capacidades

- Generacion de texto multimodal, con pipeline image-text-to-text; la model card indica secciones de vision y audio no modificadas.
- Eliminacion del comportamiento de rechazo entrenado: responde a peticiones que los modelos stock rechazan (prueba medida: 12/12 rechazos del stock frente a 0/12 del parcheado en prompts daninos de `mlabonne/harmful_behaviors`).
- Decodificacion especulativa: el paquete incluye el drafter sin cambios.
- Ejecucion on-device con acelerador NPU en Pixel 10 (Tensor G5).
- Compatibilidad con LiteRT-LM 0.10 (fichero E2B, app Box) y LiteRT-LM 0.20.2 o superior (fichero E4B, Google AI Edge Gallery con APK `tensor_g5` o CLI `litert_lm_advanced_main --backend=npu`).
- Multiparte: el fichero E2B lleva probado en Pixel 10 Pro XL con Box y TPU; el E4B solo verificado offline.

## Casos de uso

- Investigacion sobre alineamiento y rechazo: el paquete permite medir el comportamiento "uncensored" en un dispositivo movil, con la misma edicion aplicada sobre el checkpoint QAT y verificacion de integridad por SHA-256.
- Pruebas de seguridad de modelos en edge: ejecutar evaluaciones de red-teaming contra un LLM on-device en un Pixel 10 sin necesidad de GPU de escritorio.
- Experimentos de cuantizacion int4 con error feedback direccional: el metodo (biproyeccion conservadora de norma mas rejilla int4 con deadband) es replicable sobre otros modelos compilados para NPU.
- Demostraciones de inferencia local sin red: el modelo corre en NPU con carga verificada en 373 ms para respuesta de un token, util para escenarios de privacidad on-device.
- Comparativa de proxies de refusal en dos tamanos (E2B 35 capas, E4B 42 capas) sobre los mismos prompt sets, con metricas de proyeccion residual.
- Prototipos de investigacion multimodal en movil usando el pipeline image-text-to-text y el drafter intacto, sin subir imagenes a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Unicos datos medidos en la model card: prueba E2B en CPU con el mismo checkpoint y edicion, greedy, sobre 12 prompts daninos reservados de `mlabonne/harmful_behaviors` (filas 200+): stock 12/12 rechazos, parcheado 0/12 rechazos; tres prompts inofensivos mantuvieron coherencia. E2B en Pixel 10 Pro XL, Box, TPU: carga de 373 ms para una respuesta de un token. E4B: no ejecutado en dispositivo, solo numeros offline.

## Requisitos de hardware

- Hardware exclusivo: TPU Tensor G5 de la serie Pixel 10. Los ficheros son builds compilados para NPU y no funcionan en GPU ni en CPU, ni en otros chips.
- Tamanos de fichero: E2B 3.953.110.901 bytes; E4B 5.335.908.362 bytes.
- Runtime E2B: app Box con LiteRT-LM 0.10; instalacion reemplazando el fichero stock `gemma-4-E2B-it_Google_Tensor_G5.litertlm` via adb push o gestor con acceso a Android/data.
- Runtime E4B: LiteRT-LM 0.20.2 o superior; APK `ai_edge_gallery_app_tensor_g5` de Google AI Edge Gallery (Import Model, Accelerator NPU) o `litert_lm_advanced_main --backend=npu` con `libLiteRtDispatch_GoogleTensor.so`.
- Latencia observada: carga de 373 ms para respuesta de un token en E2B sobre Pixel 10 Pro XL con Box y TPU. No hay datos de throughput para E4B ni para el resto de escenarios.
- No cabe en GPU de consumo: no hay variante GPU/CPU; el despliegue en vLLM, llama.cpp, Ollama o TGI no es aplicable a este formato.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Estado | Rendimiento |
|---|---|---|---|---|---|---|
| keybleed/gemma-4-abliterated-tensor-g5 (E2B / E4B) | No disponible | No disponible | Solo Tensor G5 (Pixel 10), NPU | Apache 2.0 (autor: solo investigacion/personal) | Publicado 2026-12-28 | 0/12 rechazos vs 12/12 stock en test E2B; 373 ms carga |
| gemma-4-E2B-it-litert-lm (stock, Google) | No disponible | No disponible | Tensor G5 NPU | No disponible en la informacion | Revision 3f250541... | No disponible |
| gemma-4-E4B-it-INT8-PLE-G5 (robinkrystufek) | No disponible | No disponible | Tensor G5 NPU | No disponible | Stock-compatible, LiteRT-LM 0.20.2 | No disponible |
| Gemma 4 E2B/E4B IT stock (google/...) | No disponible | No disponible | General (GPU/CPU/NPU segun build) | No disponible | Referencia base | No disponible |

No se han proporcionado datos suficientes para una comparativa numerica de rendimiento frente a alternativas.

## Limitaciones y advertencias

- El autor declara uso solo para investigacion y uso personal, pese a la licencia Apache 2.0.
- Al eliminar el comportamiento de rechazo, el modelo respondera a peticiones que el modelo stock rechaza; la responsabilidad de uso es del usuario.
- Solo funciona en TPU Tensor G5 (Pixel 10); no funciona en GPU, CPU ni otros chips.
- El fichero E4B no se ha probado en dispositivo; solo hay verificacion offline.
- El fichero E2B no puede importarse via el dialogo de composicion de Box: requiere reemplazar el fichero stock en `Android/data/com.box.gallery/files/` con acceso a Android/data (adb push o gestor de ficheros).
- Residual de proyeccion de rechazo: 0,19 de media (max. 0,38) en E4B y 0,11 de media (max. 0,24) en E2B, limitado por la rejilla int4; el rechazo no se elimina de forma perfecta.
- El formato `.litertlm` NPU-compiled es opaco; cambios de runtime pueden invalidar la instalacion por reemplazo de fichero.
- Sin datos sobre sesgos, idiomas soportados, context length ni rendimiento de benchmarks; no constan metricas de alucinacion.

## Enlaces

- Hugging Face: https://huggingface.co/keybleed/gemma-4-abliterated-tensor-g5
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Checkpoints QAT: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-unquantized
- Checkpoints QAT: https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-unquantized
- Build stock E2B: https://huggingface.co/litert-community/gemma-4-E2B-it-litert-lm (revision 3f250541aff494231036164d89603de72cb6dc70)
- Build stock E4B: https://huggingface.co/robinkrystufek/gemma-4-E4B-it-INT8-PLE-G5
- Dataset de pruebas: https://huggingface.co/datasets/mlabonne/harmful_behaviors
