# aakaashj/GLM-5.3-Flash-Uncensored-Aakaash-TFQ3

## Resumen

GLM-5.3-Flash-Uncensored-Aakaash-TFQ3 es una derivacion cuantizada en formato TensorFold TFQ3 del modelo GLM-5.3-Flash de Z.ai, publicada por el usuario aakaashj. Parte de la version sin censura de Dealign (GLM-5.3-Flash-UNCENSORED-NVFP4) y del checkpoint de referencia TFQ3 de TensorFold, y combina pesos en safetensors con archivos de expertos en formato propietario `.tffpw` y tablas de busqueda TFQ3. El checkpoint resultante ocupa aproximadamente 167,5 GB y contiene unos 17.551 millones de parametros totales, e incluye el modelo de lenguaje, los activos de vision y la cabeza MTP (multi-token prediction).

El modelo hereda la arquitectura GLM-5.3-Flash, que se distribuye como un transformer con componentes de vision y MTP, aunque la informacion disponible no detalla la composicion exacta de capas ni si emplea mezcla de expertos. La relevancia de esta publicacion es fundamentalmente de infraestructura: el autor aporta una receta de despliegue probada sobre cuatro NVIDIA DGX Spark (128 GB de memoria unificada cada una) y un PR aceptado en TensorFold 1.3.8 que anade soporte CUDA para TP2 y TP4, ademas de cache KV FP8 paginada y optimizaciones de procesamiento de prompt.

No es un modelo para uso general inmediato: requiere el runtime TensorFold nativo, no es compatible con vLLM, llama.cpp ni transformers estandar, y su licencia MIT se aplica al checkpoint, mientras que las condiciones del modelo base deben verificarse por separado. La model card indica explicitamente que los benchmarks estan pendientes y que los resultados publicados por Z.ai, Dealign o TensorFold no corresponden a este checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLM-5.3-Flash (transformer con vision y cabeza MTP); detalle de capas no disponible |
| Parametros totales | 17.551.612.766 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TFQ3 (mixed precision, 8-bit segun tags); pesos nativos TFQ3 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (shards e indices) + `.tffpw` (expertos) + `pw_v3_tables.bin` |
| Tamano del checkpoint | ~167,5 GB / 156 GiB |
| Modelo base | TensorFold/GLM-5.3-Flash-TFQ3 y dealignai/GLM-5.3-Flash-UNCENSORED-NVFP4 |
| Runtime | TensorFold nativo (CUDA), build fijado con parches |
| Hardware probado | 4x NVIDIA DGX Spark (128 GB memoria unificada cada una) |
| Inferencia estandar | No (`inference: false` en la model card) |

## Arquitectura y entrenamiento

La informacion disponible no describe en detalle la arquitectura interna de GLM-5.3-Flash mas alla de que se trata de la familia GLM-5.3-Flash de Z.ai, con un modelo de lenguaje, activos de vision y una cabeza MTP (multi-token prediction) incluidos en el checkpoint. El autor no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original; esos datos corresponden a la model card de Z.ai, no incluida aqui.

Lo que si esta documentado es el proceso de derivacion: se parte del checkpoint TFQ3 de TensorFold, se incorporan las modificaciones sin censura de Dealign (proceso de abliteration sobre la version NVFP4) y se valida el resultado en TensorFold nativo sobre CUDA. El autor publico una receta de despliegue con cache KV FP8 paginada, optimizaciones de prompt-processing y soporte para TP2 y TP4, integrada en TensorFold 1.3.8 mediante el PR #5558. La decodificacion especulativa es opcional y requiere descargar por separado el draft model Inco AI GLM-5.3-Flash-DFlash2.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tags `conversational`).
- Procesamiento de vision: el checkpoint incluye los activos de vision del modelo base.
- Prediccion multi-token (MTP): cabeza incluida en el checkpoint, pensada para acelerar la decodificacion.
- Decodificacion especulativa opcional con el draft model DFlash2 de Inco AI.
- Modo sin censura (abliterated): se han eliminado los rechazos del modelo original segun el trabajo de Dealign.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion disponible.
- Capacidades multilingues: no disponibles; la model card no lista idiomas.

## Casos de uso

- Despliegue en cluster de DGX Spark: el caso de uso documentado por el autor es la inferencia en cuatro DGX Spark con TP4, usando la receta publicada en GitHub y el build fijado de TensorFold. Es el escenario validado y el unico con garantias de funcionamiento segun la model card.
- Investigacion sobre modelos sin censura: util para estudiar el efecto de la abliteration sobre el comportamiento del modelo, comparando con el checkpoint NVFP4 de Dealign y el TFQ3 original de TensorFold.
- Evaluacion de cuantizacion TFQ3: sirve como referencia para medir la perdida de calidad de TFQ3 frente a NVFP4 y frente al modelo en precision original, aunque el autor aun no ha publicado esas evaluaciones.
- Generacion de texto creativo sin restricciones de contenido: el caracter abliterated elimina los rechazos, lo que resulta adecuado para ficcion, guiones o contenido adulto, con las advertencias legales y eticas correspondientes.
- Procesamiento de imagenes y texto combinados: al incluir los activos de vision, puede emplearse en tareas multimodales, siempre que el runtime TensorFold soporte la ruta de vision en la configuracion desplegada.
- Aceleracion mediante decodificacion especulativa: integrable con el draft model DFlash2 para reducir latencia en entornos de baja concurrencia, segun la configuracion probada por el autor.
- Desarrollo de infraestructura de inferencia: el PR y la receta del autor sirven como base para quienes necesiten anadir soporte CUDA, cache KV FP8 paginada o tensor parallelism en TensorFold.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "Coming soon" y advierte de que los resultados publicados por Z.ai, Dealign o TensorFold corresponden a sus propios checkpoints y no a esta release.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa ~167,5 GB, por lo que la inferencia requiere al menos esa cantidad de memoria agregada, mas overhead de cache KV y activaciones.
- Hardware probado: cuatro NVIDIA DGX Spark con 128 GB de memoria unificada cada una, en configuracion sin switch, con tensor parallelism TP4.
- El autor menciona soporte para TP2 y TP4 en TensorFold 1.3.8; TP2 implicaria al menos dos nodos con memoria suficiente.
- No cabe en GPUs de consumo: una RTX 4090 (24 GB) o similar es insuficiente incluso con cuantizacion adicional, dado el tamano del checkpoint y la dependencia de archivos `.tffpw`.
- Opciones de despliegue: exclusivamente TensorFold nativo con CUDA. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- El draft model DFlash2 para decodificacion especulativa es una descarga separada no incluida en el checkpoint.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Licencia | Runtime | Estado |
|---|---|---|---|---|---|---|
| GLM-5.3-Flash-Uncensored-Aakaash-TFQ3 | 17,55 B | TFQ3 + safetensors | no disponible | MIT | TensorFold | Esta ficha |
| TensorFold/GLM-5.3-Flash-TFQ3 | no disponible | TFQ3 | no disponible | no disponible | TensorFold | Referencia de cuantizacion |
| dealignai/GLM-5.3-Flash-UNCENSORED-NVFP4 | no disponible | NVFP4 | no disponible | no disponible | no disponible | Base sin censura |
| zai-org/GLM-5.3-Flash | no disponible | original | no disponible | no disponible | no disponible | Modelo original |

La informacion disponible no permite comparar rendimiento, contexto ni calidad entre estas variantes, ya que ninguna de las model cards referenciadas aporta esos datos en el material proporcionado.

## Limitaciones y advertencias

- La model card marca `inference: false`: el checkpoint no funciona con runtimes estandar y requiere TensorFold nativo con un build fijado y parches especificos.
- Los benchmarks estan pendientes; no hay evidencia publicada de la calidad del modelo tras la cuantizacion TFQ3 ni tras la abliteration.
- El proceso de abliteration elimina los rechazos de seguridad del modelo original, lo que incrementa el riesgo de generar contenido danino, ilegal o sexualmente explicito. El despliegue en produccion exige filtros y moderacion externos.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero inherente a los modelos de lenguaje sin evaluacion publicada.
- Idiomas y longitud de contexto no documentados; no se puede garantizar soporte multilingue ni ventanas largas.
- La licencia MIT del checkpoint no exime de verificar las condiciones del modelo base de Z.ai y de las modificaciones de Dealign, cuyos terminos no se detallan aqui.
- El checkpoint depende de archivos propietarios (`.tffpw`, `pw_v3_tables.bin`) que deben conservarse con sus nombres y estructura originales; no es autocontenido en cuanto a runtime.
- El autor solo ha validado la configuracion de cuatro DGX Spark; otros entornos (TP2, otras GPUs) no estan probados por el publicador.
- El modelo tiene 0 likes y 389 descargas, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aakaashj/GLM-5.3-Flash-Uncensored-Aakaash-TFQ3
- Modelo base TFQ3: https://huggingface.co/TensorFold/GLM-5.3-Flash-TFQ3
- Modelo base sin censura: https://huggingface.co/dealignai/GLM-5.3-Flash-UNCENSORED-NVFP4
- Modelo original: https://huggingface.co/zai-org/GLM-5.3-Flash
- Draft model opcional: https://huggingface.co/incoai/GLM-5.3-Flash-DFlash2
- Receta de despliegue en GitHub: https://github.com/aakaash9/GLM-5.3-Flash-Aakaash-TFQ3
- Perfil del autor en GitHub: https://github.com/aakaash9
- PR aceptado en TensorFold: https://github.com/ashhart/TensorFold/pull/5558
- Notas de la release TensorFold 1.3.8: https://github.com/ashhart/TensorFold/releases/tag/v1.3.8
- Runtime TensorFold: https://github.com/ashhart/TensorFold
- Implementacion y formato TFQ: https://github.com/ashhart/TFQ
