# jfiekdjdk/Qwen4-35B-A3B-Unbound-v1.4-QEngine-AKF

## Resumen

Qwen4-35B-A3B-Unbound-v1.4-QEngine-AKF es una conversión cuantizada no oficial del modelo Qwen4-35B-A3B-Unbound de nokeep, un fine-tune sin censura del Qwen4-35B-A3B original de Alibaba Cloud. El autor de esta ficha, el usuario de Hugging Face jfiekdjdk, ha convertido los pesos BF16 del fine-tune al formato propietario QEngine en la variante A-KF, manteniendo el mismo layout, tamano y clase de velocidad que el checkpoint oficial A-KF (unos 46 GB).

Se trata de un modelo de arquitectura MoE (mixture of experts) con 35 000 millones de parametros totales y 3000 millones activos por token, segun se deduce del nombre. La conversión re-cuantiza los expertos enrutados de las 40 capas con GPTQ siguiendo la receta oficial A-KF, mientras que las partes densas (atencion, atencion lineal, experto compartido y normas) conservan los valores del fine-tune Unbound. El resultado es un checkpoint de 8 bits pensado para ejecutarse exclusivamente en el motor QEngine 2.2.0 o superior.

La relevancia de esta ficha es doble: por un lado, documenta una practica creciente de publicar conversiones cuantizadas no oficiales de modelos populares; por otro, advierte de que el modelo es un fine-tune sin censura, con los rechazos eliminados de los pesos, y de que su calidad, velocidad y comportamiento tras la conversion no han sido evaluados por el autor. La licencia es Apache-2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con atencion lineal y experto compartido (qwen4_moe) |
| Parametros totales | 35 000 millones (segun nombre; recuento no verificado) |
| Parametros activos | 3000 millones (segun nombre; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (GPTQ en expertos enrutados; densos en INT8) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato propietario QEngine (no compatible con llama.cpp, vLLM ni transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con atencion lineal y un experto compartido, segun los tags y la descripcion de la model card. El fine-tune Unbound modifica los expertos enrutados de las 40 capas, lo que obligo a re-cuantizar las 20 479 unidades de experto con GPTQ usando la receta oficial A-KF. Las partes densas (atencion, atencion lineal, experto compartido y normas) conservan los valores del fine-tune. La tabla n-gram, la cabeza MTP (multi-token prediction), la torre de vision y los archivos auxiliares mantienen los bytes oficiales.

La conversion se realizo con la herramienta `qengine_convert.py` del repositorio bpx03/QEngine (commit 5a8f041, version 2.2.0) en modo `quality --hessians`, usando las matrices de Hessian medias por capa ya publicadas, sin reenviar el fine-tune. La verificacion posterior del conversor paso 618 comprobaciones con 0 errores. No se incluye un drafter DFlash2: sin el, el motor usa MTP para el borrador especulativo; el autor sugiere copiar un directorio `dflash2/` de RadixArk/Qwen4-35B-A3B-Dflash2, aunque advierte de que la aceptacion puede ser algo menor al haberse entrenado sobre Qwen4 estandar.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen4-35B-A3B.
- Capacidades de codigo y matematicas propias de la familia Qwen4, no verificadas tras la conversion.
- Vision: la torre de vision se conserva en los bytes oficiales, por lo que el modelo mantiene la entrada multimodal del base.
- Cabezal MTP para decodificacion especulativa multi-token.
- Comportamiento sin censura: los rechazos fueron eliminados de los pesos del fine-tune Unbound, por lo que puede aceptar peticiones daninas.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para este build.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un fine-tune sin censura y comparar sus respuestas con las del Qwen4 original en entornos controlados.
- Evaluacion de tecnicas de cuantizacion: sirve para medir el impacto de la re-cuantizacion GPTQ de expertos MoE sobre la calidad de las respuestas, comparando con los pesos BF16 de nokeep.
- Despliegue local en un solo nodo: con unos 46 GB de pesos en 8 bits, cabe en una GPU de 80 GB (A100, H100) o en dos GPU de 48 GB, lo que facilita pruebas de inferencia sin infraestructura de gran escala.
- Generacion de codigo en pipelines internos: si se confirma el soporte de tool calling del base, podria integrarse en flujos de CI/CD para autocompletado y revision, siempre con supervision humana.
- Analisis de documentos con contexto largo: si el contexto del base se mantiene, el modelo podria procesar documentos extensos, aunque este dato no esta disponible.
- Experimentacion con decodificacion especulativa: el cabezal MTP y la posibilidad de anadir un drafter DFlash2 permiten estudiar el rendimiento de tecnicas de aceleracion en modelos MoE cuantizados.
- Prototipado de asistentes conversacionales sin filtros: util en entornos de investigacion donde se necesita un modelo que no rechace peticiones, con las salvaguardas adecuadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que la calidad, la velocidad y el comportamiento de rechazo no han sido evaluados tras la conversion, y que las cifras publicadas por nokeep corresponden a sus pesos BF16, no a este build.

## Requisitos de hardware

- VRAM estimada: unos 46 GB solo para los pesos en 8 bits, mas overhead de activaciones y cache KV; el total real no esta disponible.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU de 48 GB (por ejemplo, dos RTX 6000 Ada o dos L40S).
- GPU de consumo: no cabe en una RTX 4090 (24 GB) ni en una RTX 5090 (32 GB) sin offloading, que el formato QEngine no documenta para este checkpoint.
- Despliegue: exclusivamente mediante QEngine 2.2.0 o superior con `server/run.sh`; no es compatible con llama.cpp, vLLM, TGI, Ollama ni transformers.
- Latencia y throughput: no disponibles; el autor afirma que la clase de velocidad es similar a la del A-KF oficial, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound v1.4 (BF16, nokeep) | 35B totales / 3B activos | no disponible | safetensors BF16 | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-KF4-DenseINT8-QEngine (bpx03) | 35B totales / 3B activos | no disponible | QEngine A-KF | Apache-2.0 | Hugging Face |
| Este build (jfiekdjdk) | 35B totales / 3B activos | no disponible | QEngine A-KF 8 bits | Apache-2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base porque no se dispone de datos de rendimiento de alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: los rechazos fueron eliminados de los pesos, por lo que puede cumplir peticiones daninas; requiere salvaguardas externas en cualquier despliegue.
- Conversion no oficial: no esta hecha ni respaldada por nokeep; la calidad tras la re-cuantizacion GPTQ de los expertos no ha sido evaluada.
- Compatibilidad restringida: solo funciona en QEngine 2.2.0 o superior; no carga en llama.cpp, vLLM ni transformers.
- Sin drafter DFlash2 incluido: la decodificacion especulativa depende de MTP o de un drafter externo, con posible menor tasa de aceptacion.
- La correccion oficial del bucle en las capas 35 y 39 (`o_proj`) del 2026-12-11 no se aplica a este build, porque Unbound modifico esos tensores.
- Riesgo de alucinacion y sesgos: no documentados para este build; se heredan los del modelo base y el fine-tune.
- Idiomas soportados y longitud de contexto: no disponibles en la informacion proporcionada.
- Licencia Apache-2.0, pero el archivo NOTICE del repositorio original debe conservarse en cualquier redistribucion y solicita atribuir "Qwen4-35B-A3B-Unbound by nokeep" con enlace a https://nokeep.ai a quien ofrezca el modelo como servicio alojado, API o producto.
- Publicado tal cual para uso personal; sin garantias de soporte ni mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jfiekdjdk/Qwen4-35B-A3B-Unbound-v1.4-QEngine-AKF
- Modelo base (fine-tune Unbound): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Revision v1.4 del modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound/tree/v1.4
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint base de la conversion: https://huggingface.co/bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor QEngine: https://github.com/bpx03/QEngine
- Sitio de nokeep: https://nokeep.ai
