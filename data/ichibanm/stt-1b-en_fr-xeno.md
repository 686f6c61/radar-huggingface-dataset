# ichibanm/stt-1b-en_fr-XENO

## Resumen

`ichibanm/stt-1b-en_fr-XENO` es un repositorio de pesos comprimidos sin pérdida del modelo de reconocimiento automático del habla `kyutai/stt-1b-en_fr`, desarrollado por Kyutai y redistribuido por el usuario `ichibanm`. No se trata de un modelo nuevo ni de una cuantización: los tensores BF16 originales se almacenan mediante el códec XENO dentro de un contenedor propio (`XNT1`) y se reconstruyen bit a bit idénticos al cargarlos, con verificación SHA-256 por tensor.

El objetivo es reducir el espacio en disco y el ancho de banda de descarga manteniendo exactamente el comportamiento numérico del modelo base. Según la model card, el shard principal `model.safetensors` pasa de 1,98 GB a 1,33 GB (66,99 % del original), mientras que `mimi-pytorch-e351c8d8@125.safetensors` no se comprime (100,01 %); el total baja de 2,36 GB a 1,71 GB (72,36 %).

Su relevancia es acotada: es útil para quien quiera desplegar el STT de Kyutai con menor huella de almacenamiento y verificación de integridad, pero exige una herramienta externa (`bahira/xeno`) para descomprimir antes de cargar el modelo con `transformers` o el stack `moshi`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base `kyutai/stt-1b-en_fr` (STT de Kyutai, libreria `moshi`); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | Aproximadamente 1.000 millones (segun el nombre del modelo base); cifra exacta no disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No es cuantizacion: compresion sin perdida XENO sobre tensores BF16; el contenedor admite entradas `bf16` (comprimidas) y `raw` (sin comprimir) |
| Idiomas soportados | Ingles y frances (segun el sufijo `en_fr` del modelo base); no se detalla lista oficial |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Contenedor `XNT1` (`.safetensors.xnt`); los tensores se reconstruyen a safetensors BF16 tras descomprimir |

## Arquitectura y entrenamiento

Este repositorio no entrena ni modifica el modelo: redistribuye los pesos de `kyutai/stt-1b-en_fr` comprimidos con el codec XENO. El contenedor `XNT1` tiene la estructura `b"XNT1" | u32 header_len (LE) | JSON header | blobs concatenados`. Cada entrada del header JSON incluye `name`, `dtype`, `shape`, `method` (`bf16` o `raw`), longitudes, `offset` en bytes y el `sha256` de los bytes originales del tensor, que se comprueba al cargar con `iter_xnt_tensors(..., verify=True)`.

No se aportan datos sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) ni sobre innovaciones de arquitectura mas alla de lo que indica la libreria `moshi` y el pipeline `automatic-speech-recognition`. La unica innovacion tecnica documentada en este repositorio es la compresion sin perdida con verificacion de integridad por tensor.

## Capacidades

- Reconocimiento automatico del habla (ASR) en ingles y frances, heredado del modelo base `kyutai/stt-1b-en_fr`.
- Reconstruccion exacta de pesos BF16: la descompresion devuelve los mismos bytes que el modelo original, verificado mediante SHA-256 por tensor.
- Integracion con el ecosistema `moshi` y con `transformers` una vez convertidos los tensores a safetensors.
- Carga en streaming directa a modelo mediante `load_xnt_into_model(model, shard_dir=...)`.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento.

## Casos de uso

- Despliegue de ASR en ingles y frances con menor huella en disco: el shard principal ocupa un 66,99 % del tamano original, lo que reduce el almacenamiento en imagenes de contenedor y nodos de inferencia.
- Distribucion de pesos en entornos con ancho de banda limitado: el total del repositorio baja de 2,36 GB a 1,71 GB, un 72,36 % del original.
- Verificacion de integridad en pipelines de MLOps: el header `XNT1` incluye el SHA-256 de cada tensor original y `iter_xnt_tensors(..., verify=True)` lo comprueba en la carga.
- Archivado a largo plazo de pesos del modelo base: la compresion sin perdida permite conservar una copia reducida sin perder fidelidad numerica.
- Reproducibilidad de experimentos: al ser bit-exacto, los resultados de inferencia deben coincidir con los del modelo base sin cambios de calibracion ni de precision.
- Evaluacion comparativa de codecs de compresion de pesos: sirve como caso de prueba para medir ratios de compresion y coste de descompresion frente a cuantizaciones con perdida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta ratios de compresion: `mimi-pytorch-e351c8d8@125.safetensors.xnt` 0,38 GB sobre 0,38 GB (100,01 %), `model.safetensors.xnt` 1,33 GB sobre 1,98 GB (66,99 %) y total 1,71 GB sobre 2,36 GB (72,36 %).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al tratarse de un modelo de aproximadamente 1.000 millones de parametros en BF16, el peso ocupa del orden de 2 GB, pero no se documenta el pico de memoria de inferencia.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado en la informacion disponible.
- Opciones de despliegue: requiere `bahira/xeno` (`xnt.py`) para descomprimir; tras reconstruir safetensors, carga con `transformers` o con el stack `moshi`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Hay que anadir el coste de descompresion XENO al arranque, no cuantificado en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `ichibanm/stt-1b-en_fr-XENO` | ~1.000 M | No disponible | `XNT1` (`.safetensors.xnt`) | CC-BY-4.0 | Pesos BF16 comprimidos sin perdida; requiere `bahira/xeno` |
| `kyutai/stt-1b-en_fr` | ~1.000 M | No disponible | safetensors | CC-BY-4.0 | Modelo base original; carga directa con `moshi`/`transformers` |
| Otras alternativas ASR de ~1.000 M | No disponible | No disponible | No disponible | No disponible | No se aportan datos comparables en la informacion disponible |

La unica comparativa documentada es frente al modelo base: mismo contenido numerico, 72,36 % del tamano total, a cambio de un paso previo de descompresion.

## Limitaciones y advertencias

- No es un modelo autonomo: sin `bahira/xeno` (`xnt.py`) no se pueden cargar los pesos; el formato `XNT1` no es estandar en `transformers` ni en `moshi`.
- La descompresion anade tiempo de arranque y requiere espacio temporal para reconstruir los safetensors (hasta 2,36 GB en disco si se materializan ambos shards).
- El shard `mimi-pytorch-e351c8d8@125.safetensors.xnt` no se comprime (ratio 100,01 %), por lo que no aporta ahorro.
- Idiomas limitados a ingles y frances segun el modelo base; no se documenta soporte multilingue adicional.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; al ser bit-exacto, hereda los del modelo base.
- Licencia CC-BY-4.0: permite uso comercial con atribucion a Kyutai (modelo base, tokenizer y config) y a `bahira/xeno` (codec).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni mantenimiento continuado.
- La model card no documenta requisitos de hardware, latencia ni resultados de evaluacion del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ichibanm/stt-1b-en_fr-XENO
- Modelo base: https://huggingface.co/kyutai/stt-1b-en_fr
- Codec XENO: https://github.com/bahira/xeno
- Apoyo al autor del codec: https://ko-fi.com/bahira
