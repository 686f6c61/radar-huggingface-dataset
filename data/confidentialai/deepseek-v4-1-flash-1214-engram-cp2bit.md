# Confidentialai/DeepSeek-V4.1-Flash-1214-Engram-CP2bit

## Resumen

DeepSeek-V4.1-Flash-1214-Engram-CP2bit es una cuantización experimental del checkpoint oficial deepseek-ai/DeepSeek-V4.1-Flash-1214 (revisión `8108c1f4`), publicada por el usuario Confidentialai. El único cambio respecto al modelo base afecta a las dos tablas de lookup n-gram de Engram (capas 1 y 14): en lugar de almacenarse en FP8 E4M3 con escalas de bloque E8M0, se codifican a 2 bits por valor mediante un código trellis de QTIP (N-Gram Memories at Two Bits, arXiv:2610.21810). Todos los demás pesos son el fichero oficial, byte a byte.

El impacto práctico es doble: las tablas pasan de 202,7 GB a 50,7 GB y el checkpoint completo de unos 510 GB a unos 358 GB, lo que permite alojar las tablas en memoria de GPU en vez de en una copia en RAM del host fijada, con lectura por NVLink durante la decodificación. La precisión se mantiene dentro del ruido estadístico: GPQA Diamond pasa de 91,67 % ± 0,87 a 91,41 % ± 0,71 (pass@1, media de 4 ejecuciones) y la recuperación needle en prompt largo se mantiene en 64/64. El formato está pensado para el motor confidential-sglang, que reconoce la marca `engram_embed_quant: "cp2"`.

Es relevante ahora porque demuestra que la cuantización a 2 bits de tablas n-gram masivas es viable sin degradación medible en razonamiento, y porque reduce drásticamente el coste de despliegue bfloat8/FP8 de un modelo del tamaño de DeepSeek V4.1 Flash.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer DeepSeek V4.1 con capas Engram (tablas de lookup n-gram en capas 1 y 14); pesos según model card oficial |
| Parametros totales | no disponible (el conteo de parámetros no está verificado en la información proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las pruebas de GPQA usaron 128K de ventana) |
| Tipos de cuantizacion | FP8 E4M3 original con escalas E8M0 (resto del modelo); 2 bits CP (codebook trellis QTIP, 512 entradas) para las tablas Engram, con escala bf16 por fila; 2,06 bits por valor efectivos |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoint particionado en 48 shards), con `cp2_index.json`, `cp2_tlut.safetensors`, `cp2_config.json`, `cp2_stats.json` y `cp2.py` como utilidades de decodificación |

## Arquitectura y entrenamiento

La ficha no describe el entrenamiento del modelo base; el checkpoint deriva de deepseek-ai/DeepSeek-V4.1-Flash-1214 (revisión `8108c1f4`) sin reentrenar. La innovación es la cuantización de las tablas Engram: cada fila de 256 valores se normaliza (escala bf16 por fila) y se codifica como un camino en un trellis de bitshift HYB de QTIP de 16 bits de estado, 2 valores por paso, 2 bits por valor, con tail-biting y dos pasadas de Viterbi. Cada paso obtiene su valor de una tabla de lookup de 512 entradas. El resultado es de 66 bytes por fila (2,06 bits por valor) frente a las tablas FP8 originales de 384M × 256.

El método corresponde a *N-Gram Memories at Two Bits* (arXiv:2610.21810) con el código trellis público de QTIP. Las capas Engram conservan intactos los tensores `q_weight`, `k_weight` y `wkv.*`; sólo se eliminan `engram.embed.{weight,scale}` (157 MB cada uno) y se sustituyen por los shards `engram-cp2-L{1,14}-NN-of-16.safetensors` (25,3 GB por capa). El repo incluye un verificador (`reproduce/verify.py`) que comprueba hashes, diffs de configuración e índice, y el error de decodificación frente a las filas FP8 oficiales sin descargar el modelo completo.

## Capacidades

- Cuantización verificable: `verify.py` comprueba ficheros, configuración e índice y el error de codificación frente a las filas FP8 oficiales (error cuadrático relativo 0,0714 por fila).
- Decodificación de las tablas en GPU mediante el módulo `cp2` y la tabla compartida `cp2_tlut.safetensors`.
- Despliegue con `confidential-sglang` (soporte en PR #113) vía el flag `--engram-cp2`; otros motores requerirían un kernel fusionado de gather-and-decode.
- Razonamiento de nivel GPQA Diamond (91,41 % ± 0,71 pass@1 en la configuración probada) y recuperación de información en prompts largos (64/64).
- Capacidades del modelo base (chat, código, tool calling, etc.) no están documentadas en esta ficha ni en la información proporcionada.

## Casos de uso

- Despliegue de un modelo de razonamiento de tamaño 358 GB en clúster con GPUs Blackwell B300 (configuración `dsv41-b300-4x-ced-1214-cp2`): la reducción de las tablas permite mantenerlas en GPU, evitando el PIN de RAM del host.
- Inferencia en par prefill/decode con separación de shards: el prefill mantiene un shard de filas por GPU y el decode lee todos los shards por NVLink, lo que acelera la decodificación frente al checkpoint oficial.
- Evaluación reproducible de la cuantización en distintos datasets: el script de verificación y los shards permiten comparar filas FP8 y CP2 sin descargar 510 GB.
- Investigación sobre cuantización de tablas n-gram: el método y el código de referencia están documentados en `reproduce/README.md` con pseudocódigo de decodificación.
- Integración en pipelines internos con `confidential-sglang`: la marca en `config.json` activa automáticamente el formato.
- Portabilidad del checkpoint: el formato es autodeclarativo y los shards de las tablas son independientes por capa.

No se detallan casos de uso de aplicación final (chat, código, agentes) porque la ficha del modelo base no se incluye en la información proporcionada.

## Benchmarks y rendimiento

| Metrica | Tablas FP8 (oficial) | Tablas 2-bit (este repo) |
|---|---|---|
| Error cuadratico relativo por fila, `‖e − ê‖² / ‖e‖²`, todas las 768M filas | referencia | 0,0714 (peor fila 0,136) |
| Mismo error con redondeo 2-bit simple (Lloyd-Max, misma restauracion de norma), filas muestreadas | — | ~0,120 |
| GPQA Diamond, pass@1, media ± sd de 4 ejecuciones (sgl-eval, max effort, temperatura 0,5, 128K) | 91,67 % ± 0,87 | 91,41 % ± 0,71 |
| Recuperacion needle en prompt largo (64 casos) | 64/64 | 64/64 |

El run de GPQA usó las tablas 2-bit en los workers de decode y las FP8 en prefill. El de needle usó las tablas 2-bit en todos los workers. No hay más resultados de benchmark en la información proporcionada.

## Requisitos de hardware

- Tamaño del repo: 358,2 GB (checkpoint completo).
- Tablas Engram: 50,7 GB en CP2 (vs 202,7 GB en FP8), almacenadas en GPU en la configuración de referencia.
- Configuración de despliegue documentada: `dsv41-b300-4x-ced-1214-cp2` sobre GPUs B300 con `confidential-sglang`.
- Opciones de despliegue: `confidential-sglang` (soporte CP2 en PR #113), flag `--engram-cp2`; el resto de motores requeriría un kernel fusionado de gather-and-decode de las tablas.
- Latencia y throughput: la ficha indica que la lectura por NVLink hace la decodificación más rápida que el checkpoint oficial, pero no da cifras.
- Requisitos de VRAM fuera de la configuración B300: no disponibles.
- No cabe en GPUs de consumo de forma completa dado el tamaño del checkpoint; no hay datos de cuantizaciones GGUF/int4 en esta ficha.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (oficial, FP8) | no disponible | no disponible | GPQA Diamond 91,67 % ± 0,87 | no disponible | Hugging Face, checkpoint completo (~510 GB) |
| DeepSeek-V4.1-Flash-1214-Engram-CP2bit (este) | no disponible | no disponible | GPQA Diamond 91,41 % ± 0,71; needle 64/64 | MIT | Hugging Face, ~358 GB |
| Otras cuantizaciones del base | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación se limita al par oficial/cuantizado porque no hay otro modelo de la misma categoría descrito en la información proporcionada.

## Limitaciones y advertencias

- El método aplica sólo a las tablas Engram; el resto del checkpoint depende del modelo base y de su licencia (MIT, `LICENSE` copiado del release oficial).
- El error de reconstrucción de las filas (7,14 % de error cuadrático relativo) puede afectar a tareas muy sensibles a los embeddings de tabla; la validación aportada cubre GPQA Diamond y recuperación needle.
- Requiere `confidential-sglang` (PR #113) o un kernel propio para funcionar; no es compatible directamente con vLLM, llama.cpp o TGI según la información disponible.
- La versión cuantizada del checkpoint está vinculada a la revisión `8108c1f4` del modelo base; revisiones posteriores no se cubren.
- No se han documentado sesgos, riesgos de alucinación, idiomas ni restricciones adicionales de licencia para uso comercial; hereda los del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214.
- El número de descargas y likes es bajo (291 descargas, 0 likes) y la ficha es de terceros (Confidentialai), no del desarrollador original; verificar los hashes con `reproduce/verify.py` antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/Confidentialai/DeepSeek-V4.1-Flash-1214-Engram-CP2bit
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214 (revisión `8108c1f4`)
- Paper del método: arXiv:2610.21810 (*N-Gram Memories at Two Bits*)
- Motor de inferencia: https://github.com/confidential-dot-ai/confidential-sglang (soporte CP2 en PR #113)
