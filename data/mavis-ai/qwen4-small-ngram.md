# mavis-ai/Qwen4-Small-NGram

## Resumen

mavis-ai/Qwen4-Small-NGram no es un modelo entrenado, sino un artefacto derivado: la tabla de embeddings n-gram del modelo Qwen4-35B-A3B (desarrollado por el Qwen Team de Alibaba) extraida y reempaquetada en un unico fichero de registros de 256 bytes. El repositorio contiene exclusivamente esta tabla, copiada bit a bit desde los pesos BF16 originales del release, sin cuantizacion ni modificacion de valores. Su proposito es servir de componente auxiliar para los packs cuantizados Qwen4-Small-MoE-Q3T, Q4T y Q5T publicados por el mismo autor, que no incluyen la tabla y requieren colocarla junto a ellos.

El artefacto esta pensado para el motor R.E.V.I.S. v1.3.5 o posterior, que localiza la tabla junto al pack por tamano y digests, y para su uso en Apple Silicon. La tabla contiene 160.003.584 filas de 128 valores BF16 (40,96 GB en decimal), distribuidas en 128 shards logicos de 1.250.028 filas cada uno. Existe una variante de 8 bits (Qwen4-Small-NGram-Q8) con la que se midieron todas las cifras publicadas; esta version full-bits se conserva para quien necesite los valores exactos del release original.

La relevancia de este repositorio es operativa: quien quiera ejecutar los packs cuantizados del autor necesita una de las dos tablas n-gram disponibles, y esta es la que preserva los valores originales sin perdida. La licencia es Apache 2.0, heredada del modelo base, y el autor declara explicitamente no reclamar la propiedad de la tabla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tabla de embeddings n-gram (componente del modelo base Qwen4-35B-A3B, arquitectura no detallada en la informacion disponible) |
| Parametros totales | 160.003.584 filas x 128 valores BF16 = 20.480.458.752 valores (no es un modelo con parametros en el sentido habitual) |
| Parametros activos | no disponible (no es un modelo MoE en si; es una tabla extraida de un modelo MoE) |
| Longitud de contexto | no disponible (depende del modelo base y del pack con el que se use) |
| Tipos de cuantizacion | Full bits (BF16, valores originales sin cuantizar); existe variante Q8 en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (un tensor U8 `ngram_records` [160.003.584, 256], datos desde el byte 4.096) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado ni se le aplico entrenamiento alguno. Se trata de una operacion de extraccion y reempaquetado: los 128 tensores de embedding n-gram del release Qwen4-35B-A3B (`model.language_model.layers.1.ple.ple_embedding.ngram_embedding.shard_<n>.weight`) se copiaron byte a byte, en orden de shard, en un unico fichero de registros fijos de 256 bytes. Cada registro corresponde a una fila de 128 valores BF16 en little-endian, tal como los almacena el release. El id de fila se calcula como shard logico x 1.250.028 + fila dentro del shard.

El fichero `qelvari-ngram-v2.safetensors` incluye una cabecera que vincula el artefacto fuente (indice, config y revision del release) y declara el digest del payload. Se acompanan tres ficheros de verificacion: `qelvari-ngram-table.json` (digests que fijan los packs), `qelvari-ngram-lineage.json` (digest BF16 de origen y digest de registro por shard, que coinciden) y `SHA256SUMS`. Los safetensors originales del release contenian otros pesos ademas de la tabla, por lo que no se distribuyen tal cual. La innovacion tecnica, por tanto, es de empaquetado y verificabilidad, no de modelado.

## Capacidades

- No es un modelo generativo: no genera texto, no razona, no escribe codigo ni resuelve matematicas por si mismo.
- Proporciona la tabla de embeddings n-gram que los packs Qwen4-Small-MoE-Q3T, Q4T y Q5T necesitan para funcionar en el motor R.E.V.I.S. v1.3.5 o posterior.
- Compatible con los packs Multilingual-Fix (Qwen4-Small-MLF-Q3T, Q4T, Q5T), que aceptan las mismas tablas.
- Verificabilidad criptografica: digests SHA256 de cabecera, payload y fichero completo, mas lineage por shard.
- Deteccion automatica por parte del motor mediante tamano de fichero y digests, independientemente del nombre de la carpeta.
- Coexistencia con la tabla Q8: si ambas estan presentes, se usa la de 8 bits salvo que la carga indique explicitamente la forma full-bits; el estado de conversacion almacenado se conserva al cambiar de forma.
- Orientado a Apple Silicon (tag `apple-silicon`), aunque la informacion no detalla requisitos especificos de plataforma.

## Casos de uso

- Ejecucion de packs cuantizados en Apple Silicon: colocar esta carpeta junto al pack Qwen4-Small-MoE-Q4T en el mismo directorio padre permite al motor R.E.V.I.S. cargar la tabla y arrancar el modelo cuantizado con los valores n-gram exactos del release.
- Reproducibilidad de resultados: investigadores que necesiten replicar exactamente las salidas del release original pueden usar la tabla full-bits en lugar de la Q8, eliminando la perdida por cuantizacion del componente n-gram.
- Verificacion de integridad en pipelines: los digests de `qelvari-ngram-table.json` y `SHA256SUMS` permiten validar en CI que la tabla desplegada corresponde al release fuente antes de servir el modelo.
- Auditoria de procedencia: `qelvari-ngram-lineage.json` documenta por shard el digest del BF16 de origen y el del registro, facilitando la trazabilidad en entornos con requisitos de compliance.
- Despliegue de inferencia local en estaciones de trabajo con memoria unificada: al tratarse de un componente de 40,96 GB que se combina con packs cuantizados, encaja en equipos Apple Silicon de gama alta con RAM suficiente.
- Migracion entre formas de tabla: un flujo que cambie de Q8 a full-bits (o al reves) puede hacerlo conservando el estado de conversacion almacenado, util para comparar calidad entre ambas variantes en produccion.
- Distribucion controlada de artefactos: equipos que no pueden descargar el release completo de Qwen4-35B-A3B pueden obtener solo la tabla necesaria para sus packs, con licencia Apache 2.0 y atribucion clara.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se publica ninguna cifra de KLD, velocidad ni drafter para la tabla full-bits; solo se documenta que su carga (sola, junto a la tabla de 8 bits y declarada por forma) esta probada.

## Requisitos de hardware

- VRAM/RAM: la tabla ocupa 40,96 GB en decimal (38,1 GiB) y debe residir en memoria junto al pack cuantizado correspondiente, por lo que el requisito total depende del pack elegido (Q3T, Q4T o Q5T).
- El tag `apple-silicon` sugiere que el destino principal son equipos Apple con memoria unificada; la informacion no detalla modelos concretos ni cantidades minimas de RAM.
- No cabe en GPUs de consumo con 8-24 GB de VRAM si se combina con el pack; se requiere memoria unificada o GPU profesional con suficiente capacidad agregada.
- Opciones de despliegue: motor R.E.V.I.S. v1.3.5 o posterior. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Contenido | Tamano | Cuantizacion | Licencia | Uso |
|---|---|---|---|---|---|
| mavis-ai/Qwen4-Small-NGram (este) | Tabla n-gram full-bits del release | 40,96 GB | BF16 sin perdida | Apache 2.0 | Valores exactos del release |
| mavis-ai/Qwen4-Small-NGram-Q8 | Tabla n-gram a 8 bits | no disponible | 8 bits | Apache 2.0 (presumible) | Estandar; cifras publicadas medidas con ella |
| Qwen/Qwen4-35B-A3B | Modelo completo (MoE) | no disponible | BF16 | Apache 2.0 | Modelo base completo, no solo la tabla |

No se dispone de datos de rendimiento comparativo entre las dos tablas ni frente al modelo base en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin un pack compatible y el motor R.E.V.I.S. adecuado, el repositorio no produce ninguna funcionalidad de inferencia.
- Requiere colocacion correcta: la carpeta debe situarse junto al pack en el mismo directorio padre; una tabla dentro de la carpeta del pack no se lee.
- Si coexisten las tablas full-bits y Q8, se usa la Q8 por defecto salvo que la carga lo indique; un usuario que espere full-bits podria obtener silenciosamente la variante de 8 bits.
- El autor no reclama propiedad sobre la tabla; todos los derechos pertenecen al Qwen Team. El uso comercial queda sujeto a la Apache 2.0 del release original.
- No hay cifras de calidad (KLD) ni de velocidad publicadas para esta variante, por lo que no puede afirmarse que mejore la Q8 en tareas concretas.
- La informacion sobre idiomas, contexto y capacidades del modelo base no esta disponible en este repositorio; deben consultarse en la model card de Qwen4-35B-A3B.
- Riesgo de alucinacion y sesgos: no aplica directamente a la tabla, pero si al modelo base con el que se combine; no hay documentacion al respecto en esta ficha.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin adopcion verificable por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mavis-ai/Qwen4-Small-NGram
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante de 8 bits: https://huggingface.co/mavis-ai/Qwen4-Small-NGram-Q8
- Pack Q3T: https://huggingface.co/mavis-ai/Qwen4-Small-MoE-Q3T
- Pack Q4T: https://huggingface.co/mavis-ai/Qwen4-Small-MoE-Q4T
- Pack Q5T: https://huggingface.co/mavis-ai/Qwen4-Small-MoE-Q5T
- Packs Multilingual-Fix: https://huggingface.co/mavis-ai/Qwen4-Small-MLF-Q3T, https://huggingface.co/mavis-ai/Qwen4-Small-MLF-Q4T, https://huggingface.co/mavis-ai/Qwen4-Small-MLF-Q5T
- Paper citado (Qwen Team, agosto 2026): no disponible como enlace directo en la informacion proporcionada
