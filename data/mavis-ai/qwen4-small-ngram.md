# mavis-ai/Qwen4-Small-NGram

## Resumen

`mavis-ai/Qwen4-Small-NGram` no es un modelo generativo completo, sino un artefacto derivado de `Qwen/Qwen4-35B-A3B`: la tabla de embeddings n-gram del modelo base, extraida tal cual en precision completa (BF16, sin cuantizar ni modificar ningun valor). Contiene exclusivamente esa tabla, con 160.003.584 filas de 128 valores BF16 (256 bytes por registro), empaquetadas en un unico tensor `ngram_records` de 40,96 GB (38,1 GiB).

El artefacto esta disenado para acompanar a los packs cuantizados `Qwen4-Small-MoE-Q3T`, `Qwen4-Small-MoE-Q4T` y `Qwen4-Small-MoE-Q5T` (y a los packs Multilingual-Fix `Qwen4-Small-MLF-Q3T/Q4T/Q5T`), que no incluyen la tabla y requieren exactamente uno de estos repositorios de NGram junto a ellos para funcionar con el runtime Q.E.L.V.A.R.I. de R.E.V.I.S. v1.3.5 o superior. Existe tambien una variante de 8 bits, `mavis-ai/Qwen4-Small-NGram-Q8`, con la que se midieron las cifras publicadas de los packs; esta version full-bit se conserva para poder ejecutar los valores originales del release.

Su relevancia es acotada pero practica: permite reconstruir la tabla n-gram original del modelo Qwen4-35B-A3B en Apple Silicon y otros entornos donde se usan los packs cuantizados, manteniendo la fidelidad bit a bit del release. No se ha aplicado entrenamiento ni fine-tuning alguno; es una redistribucion parcial bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tabla de embeddings n-gram extraida de Qwen4-35B-A3B (no es un modelo completo; el base es un MoE) |
| Parametros totales | No disponible (tabla con 160.003.584 filas x 128 valores BF16 = 20.480.458.752 valores) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (depende del modelo base Qwen4-35B-A3B) |
| Tipos de cuantizacion | Full-bit BF16 (sin cuantizar); existe variante Q8 en `Qwen4-Small-NGram-Q8` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`qelvari-ngram-v2.safetensors`, tensor U8 `ngram_records` [160003584, 256]) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado, sino un recorte byte a byte de las 128 tensores de shard de la embedding n-gram del modelo base: `model.language_model.layers.1.ple.ple_embedding.ngram_embedding.shard_<n>.weight`. Los shards se concatenan en orden en un unico archivo de registros fijos de 256 bytes; cada registro corresponde a una fila de 128 valores BF16 en little-endian, tal como los almacena el release original. El identificador de fila se calcula como `shard_logico * 1.250.028 + fila_en_shard`, con 128 shards logicos de 1.250.028 filas cada uno.

No hubo entrenamiento, cuantizacion ni modificacion de valores. El header del safetensors vincula el artefacto fuente (indice, config y revision `c06f0c19d9411aba77f8d5948f69ae825c7161cb` del release) y declara el digest del payload. Se incluyen ficheros auxiliares: `qelvari-ngram-table.json` (digests que fijan los packs), `qelvari-ngram-lineage.json` (digest BF16 fuente por shard logico y digest de registro, que coinciden), `SHA256SUMS` y `LICENSE`. El runtime Q.E.L.V.A.R.I. localiza la tabla por tamano de fichero y digests de header y payload, no por nombre de carpeta.

## Capacidades

- No es un modelo generativo: no genera texto, codigo, matematicas ni vision por si mismo.
- Proporciona la tabla de embeddings n-gram necesaria para que los packs `Qwen4-Small-MoE-Q3T/Q4T/Q5T` y `Qwen4-Small-MLF-Q3T/Q4T/Q5T` operen con el runtime Q.E.L.V.A.R.I. de R.E.V.I.S. v1.3.5+.
- Compatible con la variante de 8 bits: si ambos repositorios estan junto a un pack, se usa la tabla de 8 bits salvo que la carga indique explicitamente la forma full-bit; el estado de conversacion almacenado se conserva al cambiar de forma.
- Verificacion de integridad mediante digests SHA-256 de header, payload y fichero completo.
- Linaje auditable por shard logico (digest BF16 fuente igual al digest de registro).
- Orientado a Apple Silicon (tag `apple-silicon`) y a despliegue con los packs cuantizados del mismo autor.
- No dispone de tool calling, agentes, modo thinking ni capacidades multilingues propias.

## Casos de uso

- Ejecucion de los packs cuantizados de Qwen4-Small-MoE en Apple Silicon: colocar este directorio junto al del pack (mismo padre) permite a Q.E.L.V.A.R.I. de R.E.V.I.S. v1.3.5+ cargar la tabla n-gram y operar el modelo cuantizado con los valores n-gram originales del release.
- Reproduccion fiel de resultados del release: al conservar los BF16 byte a byte, permite ejecutar los valores originales de Qwen4-35B-A3B cuando se necesita fidelidad bit a bit frente a la variante Q8.
- Auditoria de integridad de artefactos: los ficheros `SHA256SUMS`, `qelvari-ngram-table.json` y `qelvari-ngram-lineage.json` permiten verificar que la tabla coincide con la fuente y con lo que fijan los packs.
- Comparativa de precision full-bit frente a Q8: util para medir diferencias de comportamiento entre ambas formas de tabla en el mismo pack, ya que el runtime permite alternar entre ellas conservando el estado de conversacion.
- Distribucion en entornos con control de procedencia: el header vincula revision, config e indice del release fuente, lo que facilita trazabilidad en pipelines de despliegue internos.
- Uso con los packs Multilingual-Fix: los packs `Qwen4-Small-MLF-Q3T/Q4T/Q5T` aceptan las mismas tablas, por lo que este repositorio sirve tambien para esas variantes.
- Almacenamiento y transporte de la tabla en formato de registros fijos: el empaquetado en un unico tensor U8 de 256 bytes por fila simplifica la carga y el checksum frente a los safetensors completos del release.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se publican cifras de KLD, velocidad ni drafter para la tabla full-bit; solo se ha verificado su carga (en solitario, junto a la tabla de 8 bits y declarada por forma).

## Requisitos de hardware

- Almacenamiento: 40,96 GB (decimal) / 38,1 GiB para el safetensors de la tabla; el repo completo ocupa 41,0 GB.
- VRAM/RAM para inferencia: no disponible como cifra publicada; la tabla debe residir en memoria junto al pack cuantizado correspondiente (Q3T, Q4T o Q5T), cuyo consumo adicional no se detalla en la informacion proporcionada.
- GPU recomendadas: no disponible. El tag `apple-silicon` sugiere uso en equipos Apple Silicon; no se especifican modelos de GPU concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU consumer: no disponible; el tamano de 38,1 GiB de la tabla sola excede la VRAM de la mayoria de GPU consumer, pero no se confirma en la informacion.
- Opciones de despliegue: runtime Q.E.L.V.A.R.I. de R.E.V.I.S. v1.3.5 o superior, con el directorio de la tabla colocado junto al del pack. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; no se publican cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mavis-ai/Qwen4-Small-NGram | Tabla n-gram full-bit BF16 | 40,96 GB | No disponible | Apache 2.0 | Hugging Face, 0 descargas |
| mavis-ai/Qwen4-Small-NGram-Q8 | Tabla n-gram 8 bits | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | Modelo base MoE | 35B totales / A3B activos | No disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada; la unica diferencia documentada es la precision de la tabla (BF16 frente a 8 bits) y que la variante Q8 es la usada para medir las cifras publicadas de los packs.

## Limitaciones y advertencias

- No es un modelo autonomo: sin un pack compatible (Q3T/Q4T/Q5T o MLF) y el runtime Q.E.L.V.A.R.I. de R.E.V.I.S. v1.3.5+, el repositorio no produce inferencia.
- Requiere exactamente una tabla NGram junto al pack; una carpeta de tabla dentro del pack no se lee.
- Si coexisten la tabla full-bit y la Q8 junto a un pack, se selecciona la Q8 salvo que la carga indique explicitamente la forma full-bit.
- No se han publicado cifras de KLD, velocidad ni drafter para esta tabla full-bit; solo se ha verificado su carga.
- El repositorio no incluye el resto de pesos del modelo base; los safetensors originales del release contienen otros pesos y no se distribuyen tal cual.
- Sesgos y riesgo de alucinacion: no disponibles para este artefacto; dependen del modelo base Qwen4-35B-A3B y de los packs con los que se use.
- Idiomas soportados: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0, con atribucion al Qwen Team (Alibaba Group); mavis-ai no reclama propiedad sobre la tabla. Incluye aviso de modificacion (concatenacion byte a byte de los 128 shards en registros de 256 bytes, sin cambios de valores ni entrenamiento).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia publica de adopcion.
- El pipeline no esta disponible en Hugging Face, lo que refleja que no es un modelo de inferencia estandar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mavis-ai/Qwen4-Small-NGram
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante de 8 bits: https://huggingface.co/mavis-ai/Qwen4-Small-NGram-Q8
- Pack Q3T: https://huggingface.co/mavis-ai/Qwen4-Small-MoE-Q3T
- Pack Q4T: https://huggingface.co/mavis-ai/Qwen4-Small-MoE-Q4T
- Pack Q5T: https://huggingface.co/mavis-ai/Qwen4-Small-MoE-Q5T
- Packs Multilingual-Fix: https://huggingface.co/mavis-ai/Qwen4-Small-MLF-Q3T , https://huggingface.co/mavis-ai/Qwen4-Small-MLF-Q4T , https://huggingface.co/mavis-ai/Qwen4-Small-MLF-Q5T
- Revision fuente citada: `c06f0c19d9411aba77f8d5948f69ae825c7161cb` en `Qwen/Qwen4-35B-A3B`
