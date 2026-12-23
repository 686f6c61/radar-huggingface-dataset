# AmaLS367/Qwen3-14B-AmaFloat

## Resumen

Qwen3-14B-AmaFloat es un reempaquetado sin pérdida (lossless) de los pesos BF16 del modelo Qwen/Qwen3-14B, publicado por el usuario AmaLS367 bajo el formato propietario AmaFloat (extensión `.amaf`). No se trata de un modelo nuevo ni de un fine-tuning: la configuración y el tokenizador originales se incluyen sin cambios y los pesos se recomprimen mediante codificación Huffman del byte alto de cada valor BF16, preservando el byte bajo. El resultado ocupa 20,000 GB frente a los 29,536 GB de los shards originales, una reducción del 32,29 % en disco.

El interés del repositorio es logístico: reduce el espacio de almacenamiento y el ancho de banda de descarga de un modelo de 14.000 millones de parámetros con licencia Apache 2.0. Sin embargo, el propio autor advierte de que se trata de un archivo de pesos verificado, no de un release de inferencia validado: la build CUDA de AmaFloat probada limita el staging de RMS a 4096 elementos, mientras que Qwen3-14B requiere 5120, y tanto en BF16 como en modo `--hz` la generación se detuvo antes de producir texto en dos Tesla T4. Los ficheros `.amaf` no son cargables directamente por Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen/Qwen3-14B (pesos BF16 reempaquetados; no se detalla en la informacion disponible) |
| Parametros totales | 14.000 millones (heredados del modelo base Qwen3-14B) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | No es cuantizacion: recompresion sin perdida de BF16 (Huffman sobre el byte alto, byte bajo preservado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.amaf` (formato propietario AmaFloat, 8 shards); no cargable directamente por Transformers |

Datos adicionales del repositorio: tamano del repo 20,0 GB; shards originales 29.536.665.640 bytes; shards comprimidos 20.000.481.502 bytes; biblioteca `amafloat`; pipeline `text-generation`; 8 shards con SHA-256 verificados contra la revision fijada de Qwen/Qwen3-14B.

## Arquitectura y entrenamiento

El repositorio no entrena ni modifica el modelo: es un repack sin perdida de los pesos de Qwen/Qwen3-14B en su revision `40c069824f4251a91eefaf281ebe4c544efd3e18`. La transformacion consiste en aplicar codificacion Huffman al byte alto de cada peso BF16 y conservar el byte bajo tal cual, de modo que la reconstruccion es bit a bit identica al original. No hay cuantizacion, ni destilacion, ni ajuste fino; la configuracion y el tokenizador del modelo base se incluyen sin cambios.

La verificacion se realizo de dos formas: comprobando los ocho hashes SHA-256 de los shards fuente contra la revision fijada, y ejecutando `amafloat verify` shard a shard contra los originales. El autor subraya que esto verifica los pesos, no las salidas generadas. La build CUDA de AmaFloat probada (commit `00635a09a6980511df31f017d68f5642f6ae9d4b`) limita el staging de RMS a 4096 elementos, insuficiente para los 5120 que requiere Qwen3-14B; en dos Tesla T4 con reparto de 20+20 capas, tanto BF16 como `--hz` se detuvieron antes de la generacion. No se hacen afirmaciones de velocidad ni de VRAM.

## Capacidades

Las capacidades teoricas son las del modelo base Qwen3-14B, ya que los pesos son identicos bit a bit:

- Generacion de texto conversacional y de proposito general (pipeline `text-generation`).
- Razonamiento y matematicas heredados de Qwen3-14B (no se detallan en la informacion disponible).
- Generacion de codigo heredada del modelo base (no se detallan en la informacion disponible).
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de pensamiento (etiquetas think): no disponible en la informacion proporcionada.
- Vision o audio: no disponible en la informacion proporcionada.

Advertencia importante: estas capacidades no estan validadas en el formato AmaFloat, porque la build CUDA probada no completa la generacion con este modelo.

## Casos de uso

- Almacenamiento y distribucion de pesos: el repositorio reduce el espacio en disco de 29,54 GB a 20,00 GB (32,29 % menos), util para espejos internos, archivos y transferencias entre nodos donde el ancho de banda es el cuello de botella.
- Verificacion de integridad en pipelines de MLOps: los ocho shards incluyen SHA-256 y `amafloat verify` permite comprobar shard a shard que la reconstruccion coincide con el original antes de servir el modelo.
- Archivado a largo plazo de modelos base: al ser una recompresion sin perdida, se puede conservar una copia comprimida y reconstruir los pesos BF16 exactos cuando se necesiten.
- Investigacion sobre compresion de pesos: sirve como caso de estudio de compresion Huffman aplicada a BF16 con verificacion criptografica, reproducible con el CLI de AmaFloat.
- Base para experimentos de inferencia una vez corregido el limite de staging RMS: si se amplia el limite de 4096 a 5120 elementos, el modelo podria cargarse en GPUs con suficiente memoria para Qwen3-14B en BF16.
- Evaluacion de compatibilidad de formatos: util para probar herramientas propias de carga de pesos frente a un formato no estandar que no soporta Transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no hace afirmaciones de velocidad ni de VRAM, y que las pruebas en dos Tesla T4 se detuvieron antes de la generacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia del modelo base, 14.000 millones de parametros en BF16 requieren del orden de 28 GB solo para pesos, pero el autor no publica cifras para este formato.
- GPU recomendadas: no disponible. Las unicas GPUs mencionadas son dos Tesla T4 (20+20 capas) donde la generacion no llego a completarse.
- Compatibilidad con GPU de consumo: no disponible; no se ha validado la inferencia.
- Opciones de despliegue: los `.amaf` no son cargables directamente por Transformers. Se requiere el CLI y la build CUDA de AmaFloat (repositorio GitHub `AmaLS367/AmaFloat`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; el autor no hace afirmaciones al respecto.
- Limitacion tecnica conocida: la build CUDA probada limita el staging de RMS a 4096 elementos y Qwen3-14B necesita 5120, lo que bloquea la generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado de inferencia |
|---|---|---|---|---|---|
| Qwen3-14B-AmaFloat | 14.000 M | no disponible | `.amaf` (AmaFloat) | Apache 2.0 | No validada (bloqueada por limite RMS) |
| Qwen/Qwen3-14B (original) | 14.000 M | no disponible | safetensors BF16 | Apache 2.0 | Validada por el autor original |
| Otros repacks sin perdida de Qwen3-14B | 14.000 M | no disponible | no disponible | Apache 2.0 | no disponible |

La unica comparativa significativa es con el modelo base: mismos pesos bit a bit, misma licencia y misma configuracion, pero 32,29 % menos de espacio en disco a cambio de un formato propietario no soportado por Transformers y de una inferencia no validada. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo nuevo ni un fine-tuning: cualquier limitacion, sesgo o riesgo de alucinacion de Qwen3-14B se hereda integramente, aunque la informacion proporcionada no detalla sesgos concretos.
- Riesgo de alucinacion: no evaluado en este repositorio; el autor solo verifica los pesos, no las salidas generadas.
- Formato propietario: los ficheros `.amaf` no se cargan directamente en Transformers; se necesita el CLI y la build CUDA de AmaFloat.
- Inferencia no validada: la build CUDA probada limita el staging de RMS a 4096 elementos frente a los 5120 requeridos por Qwen3-14B, y la generacion se detuvo antes de producir texto en dos Tesla T4, tanto en BF16 como en `--hz`.
- Sin datos de rendimiento: no hay cifras de latencia, throughput ni VRAM publicadas.
- Idiomas y capacidades no documentados en este repositorio: la model card no incluye informacion sobre idiomas, tool calling, agentes ni modo de pensamiento.
- Licencia Apache 2.0: permite uso comercial, pero el formato AmaFloat y su tooling tienen su propia licencia en el repositorio GitHub, no detallada en la informacion proporcionada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/AmaLS367/Qwen3-14B-AmaFloat
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B/tree/40c069824f4251a91eefaf281ebe4c544efd3e18
- Repositorio AmaFloat: https://github.com/AmaLS367/AmaFloat
- Build CUDA probada: https://github.com/AmaLS367/AmaFloat/tree/00635a09a6980511df31f017d68f5642f6ae9d4b
