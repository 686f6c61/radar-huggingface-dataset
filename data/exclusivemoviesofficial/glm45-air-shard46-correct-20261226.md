# ExclusiveMoviesOfficial/glm45-air-shard46-correct-20261226

## Resumen

`ExclusiveMoviesOfficial/glm45-air-shard46-correct-20261226` no es un modelo de IA, sino un repositorio de un único archivo de pesos: una réplica verificada del shard 46 (de 47) del modelo GLM-4.5-Air de Z.ai, publicado en Hugging Face con licencia MIT. El repositorio lo firma el usuario ExclusiveMoviesOfficial (bajo el sello EXCLUSIVE MOVIES LTD) y pesa 7,2 GB, correspondientes al fichero `model-00046-of-00047.safetensors` de 7.166.072.280 bytes.

El propósito declarado es documentar y restaurar un objeto corrupto: el shard del mismo nombre en el repositorio `ExclusiveMoviesOfficial/GLM-4.5-Air` declara el hash SHA-256 `97c099f9...` pero sirve un contenido distinto (`4b42bbcc...`), con idéntico tamaño declarado y servido. La copia aquí publicada se descargó del repositorio original `zai-org/GLM-4.5-Air` en la revisión `a24ceef6ce4f3536971efe9b778bdaa1bab18daa`, donde su hash coincide exactamente con el declarado.

Es relevante únicamente para quien esté reconstruyendo una descarga de GLM-4.5-Air y haya detectado el shard corrupto: no contiene código de inferencia, tokenizador, configuración ni model card funcional del modelo. La publicación pública se explica en la propia model card por el rechazo de un repositorio privado al superar la cuota de almacenamiento privado de la organización (996,2 GB de 1.000 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio solo contiene un archivo de pesos; el autor no describe arquitectura) |
| Parametros totales | no disponible (el shard pesa 7.166.072.280 bytes en safetensors; el total del modelo no se indica) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada del modelo original, sin términos adicionales) |
| Formato de pesos | safetensors (shard 46 de 47: `model-00046-of-00047.safetensors`) |

Metadatos adicionales del repositorio: tamaño total 7,2 GB, creado el 2026-12-26T07:10:36Z, actualizado el 2026-12-26T07:15:21Z, 0 descargas, 0 likes, pipeline no disponible, etiqueta de región `us`.

## Arquitectura y entrenamiento

No hay información disponible sobre arquitectura ni entrenamiento en la documentación proporcionada. La model card no describe capas, tipo de atención, datos de entrenamiento, número de tokens ni procesos de alineación (RLHF/DPO); solo identifica el archivo como una porción del modelo GLM-4.5-Air de Z.ai descargada de su repositorio original.

La única información técnica verificable es de integridad de ficheros: el shard 46 tiene 7.166.072.280 bytes y el SHA-256 declarado `97c099f9895348a318b2477156a18bd6fceeecdcbab817a2b3a69a0f28579e08`, que coincide con el objeto servido en `zai-org/GLM-4.5-Air` en la revisión `a24ceef6ce4f3536971efe9b778bdaa1bab18daa`. El defecto documentado en el repositorio homónimo previo es de contenido: el tamaño declarado y el servido coinciden, pero el hash servido (`4b42bbcccb6c92c12607a03368ecae5280cebf8e2d12fc290bbc550fb0830bca`) no. El autor señala que este patrón de corrupción es del mismo tipo que el detectado en el UNET de su repositorio de `stable-diffusion-xl-base-1.0`.

## Capacidades

- Distribución de un objeto binario verificado por SHA-256: el repositorio sirve el shard 46 con el contenido exacto que declara el puntero del modelo original.
- Verificación de integridad de descargas: permite comparar el hash del fichero descargado con el hash declarado y detectar la corrupción del shard en el repositorio previo.
- No contiene tokenizador, `config.json`, plantillas de chat, código de inferencia ni documentación de uso.
- No ofrece generación de texto, razonamiento, código, visión, tool calling, agentes ni capacidades multilingües por sí mismo: es un fragmento de pesos y requiere el resto de shards y la configuración del modelo original.
- No dispone de model card de comportamiento del modelo subyacente; las capacidades de GLM-4.5-Air no están documentadas en la información disponible.

## Casos de uso

- Recuperación de una descarga corrupta de GLM-4.5-Air: si una descarga del repositorio previo de ExclusiveMoviesOfficial falla la comprobación SHA-256 en el shard 46, sustituir ese fichero por el de este repositorio restaura la integridad del conjunto de pesos.
- Auditoría de integridad en pipelines de MLOps: incluir el par hash/tamaño declarado (`97c099f9...`, 7.166.072.280 bytes) en un script de verificación post-descarga antes de cargar los pesos en un servidor de inferencia.
- Evidencia forense de corrupción de artefactos: el repositorio sirve como referencia reproducible del contenido correcto frente al contenido defectuoso, con la revisión de origen documentada.
- Archivado de objetos de modelos de código abierto: conservar una copia del shard con su SHA-256 permite reconstruir el modelo aunque el repositorio original cambie o se retire.
- Verificación de réplicas de terceros: cualquier espejo del shard 46 puede contrastarse contra el hash publicado aquí.
- Reproducción de fallos de carga de modelos: útil para depurar errores de carga de safetensors causados por un shard corrupto, comparando el objeto defectuoso con el correcto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio solo contiene un shard de 7.166.072.280 bytes (aproximadamente 6,67 GiB); la VRAM necesaria para ejecutar GLM-4.5-Air depende del conjunto completo de 47 shards y del tipo de cuantización, datos que no se proporcionan.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible; el shard individual cabe en el almacenamiento de cualquier GPU de consumo moderna, pero no es un modelo ejecutable por sí solo.
- Opciones de despliegue: no disponible para este repositorio. Cualquier despliegue requeriría el modelo completo y las herramientas de inferencia del modelo original (no listadas en la información proporcionada).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Aspecto | Este repositorio | `ExclusiveMoviesOfficial/GLM-4.5-Air` (previo) | `zai-org/GLM-4.5-Air` (origen) |
|---|---|---|---|
| Contenido | Un shard (46 de 47) | Conjunto de pesos con shard 46 corrupto | Modelo completo de origen |
| SHA-256 del shard 46 | `97c099f9895348a318b2477156a18bd6fceeecdcbab817a2b3a69a0f28579e08` | Declara `97c099f9...`, sirve `4b42bbcc...` | Coincide con el declarado |
| Tamaño del shard | 7.166.072.280 bytes | 7.166.072.280 bytes | 7.166.072.280 bytes |
| Licencia | MIT | MIT | MIT |
| Utilidad para inferencia directa | Ninguna (fragmento) | Ninguna (corrupto) | Completa |

No se dispone de datos de rendimiento ni de especificaciones del modelo original para comparar con alternativas de la misma categoría.

## Limitaciones y advertencias

- El repositorio no es un modelo ejecutable: falta el resto de shards (1 a 45 y 47), la configuración, el tokenizador y las plantillas de chat.
- No hay model card técnica del modelo subyacente; toda afirmación sobre arquitectura, contexto o capacidades de GLM-4.5-Air queda fuera de la información disponible.
- El autor de la publicación es un usuario no verificado y la model card mezcla la documentación del shard con referencias a otros repositorios de la misma organización; no hay confirmación independiente del defecto descrito.
- La integridad del shard debe verificarse siempre con el SHA-256 antes de su uso en producción; un fichero de este tamaño puede corromperse durante la descarga o el almacenamiento.
- Licencia MIT: permite uso comercial y modificación, pero se recomienda revisar las condiciones de la licencia y de los términos de uso del modelo original de Z.ai, no incluidos en la información proporcionada.
- El repositorio se publicó por un rechazo de cuota de almacenamiento privado; no consta revisión de calidad ni pruebas de carga de los pesos.
- Riesgo de alucinación o sesgos del modelo subyacente: no evaluable con la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/glm45-air-shard46-correct-20261226
- Repositorio con el shard corrupto (referenciado en la model card): https://huggingface.co/ExclusiveMoviesOfficial/GLM-4.5-Air
- Repositorio de origen del modelo: https://huggingface.co/zai-org/GLM-4.5-Air (revisión `a24ceef6ce4f3536971efe9b778bdaa1bab18daa`)
- Repositorio citado como antecedente de corrupción: https://huggingface.co/ExclusiveMoviesOfficial/stable-diffusion-xl-base-1.0
- Contacto indicado en la model card: info@exclusivemoviess.com
