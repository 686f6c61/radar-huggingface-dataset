# mavis-ai/Qwen4-Small-NGram-Q8

## Resumen

mavis-ai/Qwen4-Small-NGram-Q8 es un artefacto derivado de Qwen4-35B-A3B (Qwen Team, Alibaba Group) que contiene exclusivamente la tabla de embeddings n-gram del modelo base, cuantizada a 8 bits con esquema afín y tamano de grupo 32. No es un modelo ejecutable por sí mismo: es una pieza auxiliar que debe colocarse junto a uno de los packs MoE cuantizados de mavis-ai (Qwen4-Small-MoE-Q3T, Q4T o Q5T) para que el motor R.E.V.I.S. v1.3.5 o superior pueda cargar el modelo completo. Los packs no incluyen la tabla; cada uno requiere exactamente un repositorio NGram colocado en el mismo directorio padre.

El artefacto ocupa 23,04 GB (21,5 GiB) y contiene 160.003.584 filas de 128 valores cada una, organizadas en 128 shards lógicos de 1.250.028 filas. Cada fila se almacena como un registro fijo de 144 bytes: 128 bytes de códigos de 8 bits más 4 escalas BF16 y 4 sesgos BF16 correspondientes a 4 grupos de 32 valores. La cuantización se realizó sin datos de calibración (data-free), ajustando por mínimos cuadrados la escala y el sesgo por grupo a partir de las filas BF16 originales.

La relevancia de este repositorio es operativa: las cifras de KLD y velocidad publicadas en las model cards de los packs MoE de mavis-ai se midieron con esta tabla concreta, lo que la convierte en la referencia estándar para reproducir dichas mediciones. La licencia es Apache 2.0, heredada del modelo base, y mavis-ai no reclama propiedad sobre la tabla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tabla de embeddings n-gram cuantizada (artefacto auxiliar, no modelo completo); el modelo base Qwen4-35B-A3B es un transformer MoE |
| Parametros totales | 160.003.584 filas x 128 valores (tabla n-gram); parametros del modelo base: no disponible |
| Parametros activos | no disponible (corresponde al modelo base Qwen4-35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits afín, group size 32, escalas y sesgos BF16; registros de 144 bytes |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`qelvari-ngram-v2.safetensors`, tensor U8 `ngram_records` [160.003.584, 144]) |

## Arquitectura y entrenamiento

Este repositorio no contiene un modelo entrenado, sino una tabla de embeddings n-gram extraída de Qwen4-35B-A3B y transformada mediante cuantización post-entrenamiento. La conversión es data-free: para cada grupo de 32 valores se calculan por mínimos cuadrados la escala y el sesgo, se redondean a BF16 y cada valor se aproxima al código de 8 bits más cercano del par almacenado. No se aplicó entrenamiento ni ajuste fino alguno.

El fichero principal `qelvari-ngram-v2.safetensors` contiene un único tensor U8 de forma [160.003.584, 144], con los datos a partir del byte 4.096. La disposición es: 128 bytes de códigos de 8 bits empaquetados en palabras U32, seguidos de 4 escalas BF16 y 4 sesgos BF16. El identificador de fila se calcula como shard lógico x 1.250.028 más la fila dentro del shard. El repositorio incluye metadatos de integridad: `qelvari-ngram-table.json` (declaración con digests que los packs fijan), `qelvari-ngram-lineage.json` (digest de la fuente BF16 y de cada registro por shard) y `SHA256SUMS`. Los digests publicados son: payload `d676a03885a49993c493b3519e8d981b5a278b0cae6aa8dff78fbd9e142a9768`, header `98ae699f9006ddbe22db97edd7465538ec73749336163b3e122221b7ceb09639` y sha256 global `07ceef878d78de9d6de406e4bc54ddebf435d04250d878671c27b566641d0844`.

## Capacidades

- Almacenamiento y suministro de la tabla de embeddings n-gram requerida por los packs MoE de mavis-ai para el motor R.E.V.I.S. v1.3.5 y posteriores.
- Detección automática por parte del motor mediante el tamano del fichero y los digests de header y payload listados en `qelvari-ngram-table.json`, independientemente del nombre de la carpeta.
- Coexistencia con la variante de bits completos (`mavis-ai/Qwen4-Small-NGram`): si ambas están presentes, el motor selecciona la tabla de 8 bits salvo que la carga especifique la forma completa.
- Compatibilidad con los packs Qwen4-Small-MoE-Q3T, Q4T y Q5T, y con los packs Multilingual-Fix (Qwen4-Small-MLF-Q3T, Q4T, Q5T), que aceptan las mismas tablas.
- Conservación del estado de conversación almacenado al cambiar entre formas de la tabla.
- No proporciona por sí misma generación de texto, razonamiento, código, visión, tool calling ni capacidades multilingües: estas dependen del pack MoE y del modelo base.

## Casos de uso

- Reproducción de mediciones publicadas: permite replicar las cifras de KLD y velocidad de las model cards de los packs MoE de mavis-ai, ya que dichas mediciones se realizaron con esta tabla concreta.
- Despliegue de Qwen4-Small-MoE en Apple Silicon: se coloca junto al pack Q4T en el mismo directorio padre y el motor R.E.V.I.S. la localiza automáticamente por sus digests.
- Evaluación comparativa de cuantizaciones: al disponer de la variante de 8 bits y la de bits completos, permite medir el impacto de la cuantización de la tabla n-gram sobre la calidad (KLD) y la velocidad de inferencia.
- Integración en pipelines de validación de integridad: los ficheros `SHA256SUMS` y `qelvari-ngram-lineage.json` permiten verificar que la tabla no se ha corrompido ni sustituido antes de cargarla en producción.
- Distribución de packs ligeros: al separar la tabla del pack, los repositorios de cuantización MoE pueden publicarse sin duplicar 23 GB de datos, y el usuario descarga una única tabla reutilizable entre packs Q3T, Q4T y Q5T.
- Migración entre packs sin recargar estado: el motor conserva el estado de conversación almacenado al cambiar de forma de tabla, lo que facilita actualizar de Q3T a Q4T o Q5T sin perder sesiones activas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica únicamente que las cifras de KLD y velocidad de los packs MoE de mavis-ai se midieron con esta tabla, pero no reproduce los valores numéricos.

## Requisitos de hardware

- VRAM/almacenamiento: la tabla ocupa 23,04 GB en disco (21,5 GiB); debe residir en almacenamiento accesible junto al pack MoE.
- Memoria en inferencia: no disponible; depende del pack MoE y del motor R.E.V.I.S., no de este artefacto por separado.
- GPU recomendadas: no disponible para este artefacto; la etiqueta `apple-silicon` sugiere uso previsto en equipos Apple Silicon.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: motor R.E.V.I.S. v1.3.5 o posterior (único runtime documentado). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Artefacto | Forma | Tamano | Filas | Uso | Licencia |
|---|---|---|---|---|---|
| mavis-ai/Qwen4-Small-NGram-Q8 | 8 bits afín, group size 32 | 23,04 GB | 160.003.584 | Tabla estándar para packs MoE | Apache 2.0 |
| mavis-ai/Qwen4-Small-NGram | Bits completos (BF16) | no disponible | 160.003.584 | Tabla de la release original | Apache 2.0 |
| Qwen/Qwen4-35B-A3B | Modelo completo (MoE) | no disponible | no aplica | Modelo base ejecutable | Apache 2.0 |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: sin un pack MoE compatible y el motor R.E.V.I.S. v1.3.5 o superior, el artefacto no produce inferencia alguna.
- Una carpeta de tabla colocada dentro del directorio del pack no se lee; debe situarse en el mismo directorio padre.
- Con ambas formas presentes junto a un pack, se selecciona la de 8 bits salvo que la carga indique explícitamente la forma completa, lo que puede provocar resultados distintos a los esperados si no se controla.
- La cuantización a 8 bits introduce error respecto a las filas BF16 originales; la model card no cuantifica la degradación de calidad de forma independiente.
- Los packs Multilingual-Fix se distribuyen en repositorios separados y no se describen en esta model card; su comportamiento con esta tabla no está detallado.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible (depende del modelo base).
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; mavis-ai no reclama propiedad y los derechos permanecen en el Qwen Team.
- No se han publicado resultados de benchmarks ni métricas de latencia en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mavis-ai/Qwen4-Small-NGram-Q8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante de bits completos: https://huggingface.co/mavis-ai/Qwen4-Small-NGram
- Pack MoE Q3T: https://huggingface.co/mavis-ai/Qwen4-Small-MoE-Q3T
- Pack MoE Q4T: https://huggingface.co/mavis-ai/Qwen4-Small-MoE-Q4T
- Pack MoE Q5T: https://huggingface.co/mavis-ai/Qwen4-Small-MoE-Q5T
- Packs Multilingual-Fix: https://huggingface.co/mavis-ai/Qwen4-Small-MLF-Q3T, https://huggingface.co/mavis-ai/Qwen4-Small-MLF-Q4T, https://huggingface.co/mavis-ai/Qwen4-Small-MLF-Q5T
- Paper citado (Qwen Team, agosto 2026): On the Design of Qwen3.8-Next Architecture: Evaluation, Efficiency, and Training Stability (referencia bibliográfica en la model card; URL no disponible)
