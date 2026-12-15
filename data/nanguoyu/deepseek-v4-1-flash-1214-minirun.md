# nanguoyu/DeepSeek-V4.1-Flash-1214-minirun

## Resumen

DeepSeek-V4.1-Flash-1214-minirun es un reempaquetado byte a byte del checkpoint `deepseek-ai/DeepSeek-V4.1-Flash-1214` (revisión `1589ebaad349c28fa53ee02584ff0b48c1728522`) en el formato de contenedor que lee la aplicación Minirun, orientada a Apple Silicon (macOS e iOS). Lo publica el usuario `nanguoyu` y no introduce ninguna recuantización, reentrenamiento ni cambio numérico: los pesos de expertos enrutados en FP4, las matrices FP8 `e4m3` con escalas `ue8m0` por bloques 32x32, las tablas de memoria condicional y los tensores BF16/F32 se copian literalmente y solo se reordenan para que cada fila y sus escalas queden dentro de una misma lectura alineada de 4096 bytes.

El repositorio ocupa 517,3 GB repartidos en 44 directorios y 557 ficheros de datos (`.mxfp4tile`, `.fp8tile` y `.engrampage`), acompañados de un `manifest.json` por directorio con formas, anchos de elemento y desplazamientos. La relevancia es de infraestructura más que de modelado: demuestra un formato de almacenamiento que permite cargar y ejecutar un modelo de escala DeepSeek-V4.1 en hardware Apple sin convertir pesos, con lectura alineada por página para las tablas de memoria condicional. La licencia declarada es MIT, heredada del repositorio de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base DeepSeek-V4.1-Flash-1214; este repositorio solo contiene el reempaquetado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo base usa expertos enrutados, pero no se publica el recuento) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP4 empaquetado (expertos enrutados, con escalas `ue8m0`), FP8 `e4m3` con escalas `ue8m0` por bloques 32x32, BF16/F32 para el resto de tensores |
| Idiomas soportados | no disponible |
| Licencia | MIT (Copyright (c) 2023 DeepSeek) |
| Formato de pesos | Contenedor Minirun: `.mxfp4tile`, `.fp8tile`, `.engrampage`, con `manifest.json` por directorio e `index.json` raíz |

## Arquitectura y entrenamiento

Este repositorio no entrena ni modifica el modelo: es un reempaquetado que preserva los bytes del checkpoint de origen. El modelo base emplea expertos enrutados cuyos pesos llegan en FP4 empaquetado con escalas `ue8m0`; el resto de matrices cuantizadas están en FP8 `e4m3` con escalas `ue8m0` por bloques de 32x32, y el resto de tensores en BF16/F32. Todos esos bytes se copian literalmente y solo se reordenan; los únicos bytes que no provienen del checkpoint son cabeceras de contenedor y relleno a cero en las regiones de escalas y al final de cada página de filas.

La innovación técnica está en el formato de almacenamiento. Los ficheros `.mxfp4tile` agrupan dos expertos por tile y usan `expert_order` para mapear un identificador de experto a su tile y mitad. Los `.fp8tile` contienen una matriz FP8 y su rejilla de escalas 32x32. Los `.engrampage` almacenan las dos tablas de memoria condicional (768.022.850 filas en total) como páginas fijas de 4096 bytes con 15 filas cada una: primero los 256 bytes de valor de cada fila, después los 8 bytes de escala de cada fila y luego relleno a cero. Así, una fila y sus escalas caen siempre dentro de una única lectura alineada, algo que los dos bloques separados del formato original no permitían. La dirección de una fila se calcula aritméticamente a partir de `row_base`, `rows_per_page`, `page_bytes`, `scale_offset_in_page`, `row_weight_bytes` y `row_scale_bytes` del manifiesto. Según el autor, el código de DeepSeek ejecutado sobre estos contenedores responde a una pregunta de prueba con los mismos dieciocho tokens que sobre DeepSeek-V4.1-Flash-1017.

## Capacidades

- Ejecución de inferencia del modelo base DeepSeek-V4.1-Flash-1214 mediante la aplicación Minirun en Apple Silicon (macOS e iOS).
- Carga de pesos sin conversión ni recuantización: el lector consume directamente FP4, FP8 y BF16/F32 desde el contenedor.
- Acceso alineado por página a las dos tablas de memoria condicional (768.022.850 filas, 15 filas por página de 4096 bytes).
- Mapeo determinista de identificadores de experto a tiles mediante `expert_order`.
- Verificación de integridad y procedencia: `index.json` registra tamaños en bytes, SHA-256 y rutas originales de los ficheros de origen (configuración, tokenizador, código de normalización con vectores de prueba, plantilla de chat y model card).
- Capacidades del modelo base (generación de texto, razonamiento, código, tool calling, multilingüismo, visión o audio): no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: cargar el checkpoint reempaquetado con Minirun para ejecutar DeepSeek-V4.1-Flash-1214 en macOS sin pasar por una conversión de pesos ni por un servidor remoto, aprovechando que el lector entiende directamente FP4 y FP8.
- Distribución de modelos en dispositivos iOS: el formato de contenedor y el lector abierto permiten empaquetar un modelo grande para su consumo en aplicaciones iOS, con direccionamiento aritmético de filas en lugar de índices pesados.
- Investigación sobre formatos de almacenamiento de pesos: usar los `.engrampage` como referencia para diseñar lecturas alineadas de fila más escalas en tablas de memoria condicional, comparando el esquema de página de 4096 bytes con el formato original de dos bloques separados.
- Auditoría de procedencia de checkpoints: el `index.json` con SHA-256 y rutas de origen permite verificar que un despliegue utiliza exactamente los bytes del checkpoint de DeepSeek en la revisión fijada.
- Integración en pipelines de CI que validan reempaquetados: comprobar que un contenedor Minirun reproduce la misma salida (por ejemplo, los mismos dieciocho tokens en la pregunta de prueba del autor) que el checkpoint de referencia.
- Desarrollo de lectores alternativos: el código del lector es abierto en `Sources/StorageCore/Container/` del repositorio `nanguoyu/minirun-app`, por lo que sirve como especificación ejecutable para implementar el formato en otros lenguajes o plataformas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de comportamiento reportado por el autor es cualitativo: el código de DeepSeek sobre estos contenedores responde a una pregunta de prueba con los mismos dieciocho tokens que sobre DeepSeek-V4.1-Flash-1017.

## Requisitos de hardware

- Almacenamiento: 517,3 GB para el repositorio completo (44 directorios, 557 ficheros de datos más manifiestos). No se indica si la carga es completa o por páginas bajo demanda.
- VRAM o memoria unificada estimada para inferencia: no disponible.
- GPU recomendadas: no disponible; el formato está orientado a Apple Silicon (macOS e iOS), según las etiquetas del repositorio.
- Compatibilidad con GPU de consumo: no disponible; no se documenta soporte para CUDA ni para GPUs NVIDIA.
- Opciones de despliegue: la aplicación Minirun y su lector abierto (`nanguoyu/minirun-app`, directorio `Sources/StorageCore/Container/`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Relación | Tamano del repo | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | Checkpoint de origen | no disponible | Pesos originales de DeepSeek (FP4 y FP8 con escalas `ue8m0`) | MIT | Revisión fijada `1589ebaad349c28fa53ee02584ff0b48c1728522`; este repositorio es un reempaquetado byte a byte |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 | Modelo de la misma familia citado por el autor | no disponible | no disponible | no disponible | El autor indica que la salida de la pregunta de prueba coincide con la de este modelo |
| nanguoyu/DeepSeek-V4.1-Flash-1214-minirun | Este repositorio | 517,3 GB | Contenedor Minirun (`.mxfp4tile`, `.fp8tile`, `.engrampage`) | MIT | Sin recuantización; lectura alineada de filas y escalas |

No se dispone de datos de parámetros, contexto ni rendimiento de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene el modelo base en un formato estándar: solo es utilizable con un lector que entienda el contenedor Minirun; no se documenta compatibilidad con safetensors, GGUF ni otras herramientas.
- El tamaño de 517,3 GB exige un almacenamiento muy grande y, presumiblemente, memoria unificada elevada en Apple Silicon; no se publican requisitos mínimos de memoria ni de disco para la carga.
- No hay datos de benchmarks, parámetros, contexto ni idiomas del modelo base en esta ficha; cualquier evaluación de calidad debe remitirse al repositorio de DeepSeek.
- La licencia MIT se hereda del repositorio de origen y se reproduce literalmente, pero el autor advierte de que los pesos se proporcionan "tal cual", sin garantía de ningún tipo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado y actualizado el 15 de diciembre de 2026; no hay evidencia de uso en producción ni de mantenimiento continuado.
- La única verificación de corrección reportada es la coincidencia de dieciocho tokens en una pregunta de prueba; no se documenta una batería de pruebas numéricas exhaustiva.
- No se especifican sesgos conocidos, riesgo de alucinación ni limitaciones de idioma del modelo base en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nanguoyu/DeepSeek-V4.1-Flash-1214-minirun
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Sitio de Minirun: https://minirun.dev
- Documentación de Minirun: https://minirun.dev/docs
- Repositorio de la aplicación Minirun: https://github.com/nanguoyu/minirun-app
- Lector del contenedor: https://github.com/nanguoyu/minirun-app/tree/main/Sources/StorageCore/Container
- Fichero de configuración de inferencia: https://huggingface.co/nanguoyu/DeepSeek-V4.1-Flash-1214-minirun/blob/main/inference-config.json
