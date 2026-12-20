# ichibanm/Mistral-Multimodal-Embed-1B-XENO

## Resumen

Este repositorio no contiene un modelo entrenado de forma independiente, sino una redistribución del modelo base `mistralai/Mistral-Multimodal-Embed-1B` de Mistral AI empaquetada con el formato de compresión sin pérdida XENO (`.xnt`), desarrollado por el proyecto `bahira/xeno`. El autor del repositorio, `ichibanm`, publica los pesos en BF16 comprimidos tensor a tensor mediante el códec BF16 de XENO, verificando cada tensor con SHA-256 tras el empaquetado. El objetivo es reducir el espacio en disco y el ancho de banda de descarga sin alterar un solo bit de los pesos originales.

El modelo subyacente es un modelo de embeddings multimodal de aproximadamente 1.000 millones de parámetros de Mistral AI, orientado a tareas de representación vectorial (retrieval, búsqueda semántica, clustering) sobre entradas de texto e imagen. La relevancia de esta ficha radica en que documenta una alternativa de almacenamiento lossless para un modelo de embeddings multimodal, útil en pipelines de RAG y búsqueda vectorial donde el tamaño de los pesos y la integridad bit a bit son críticos.

El repositorio ocupa 1,8 GB e incluye, además del contenedor `.xnt`, los ficheros de configuración, tokenizador y modelado del modelo base para que sea autocontenido. La licencia declarada es Apache-2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de embeddings multimodal; el repositorio solo documenta el empaquetado) |
| Parametros totales | aproximadamente 1.000 millones (según el nombre del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (tensores BF16 comprimidos sin pérdida con códec XENO); otros dtypes como F32 se almacenan en bruto |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.xnt` (contenedor XENO lossless, `model.safetensors.xnt`); reconstruible a safetensors |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base `mistralai/Mistral-Multimodal-Embed-1B`: no se detallan capas, mecanismo de atención, estrategia de fusión multimodal ni datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO). Lo único documentado en este repositorio es el proceso de empaquetado: cada tensor BF16 se comprime de forma lossless con el códec BF16 de XENO y se verifica con SHA-256 tras el empaquetado (`xnt.py pack --verify`), garantizando que la decodificación reproduce exactamente los bytes originales (`memcmp == 0`). Los tensores en otros dtypes (por ejemplo F32) se almacenan sin compresión, con ratio del 100 %.

La innovación técnica destacable de este repositorio es el propio formato `.xnt`: una cabecera autodescriptiva que registra, por tensor, nombre, dtype, forma, método de compresión y longitudes. Esto permite streaming de tensores sin descomprimir a disco mediante `iter_xnt_tensors` (con verificación opcional) o reconstruir el safetensors original con `xnt.py unpack --shards 1`. Los ratios de compresión y las pruebas de bit-exactitud se registran en `docs/VERIFIED.md` del repositorio de XENO.

## Capacidades

- Generación de embeddings vectoriales para texto e imagen (heredadas del modelo base multimodal de embeddings).
- Búsqueda semántica y recuperación de información (retrieval) sobre representaciones densas.
- Procesamiento multimodal: el nombre del modelo base indica soporte de entradas de imagen además de texto, aunque los detalles concretos de la interfaz no están documentados en este repositorio.
- Carga eficiente de pesos mediante streaming tensor a tensor sin necesidad de descomprimir el contenedor completo a disco.
- Verificación de integridad bit a bit de los pesos tras la descompresión.
- No se documenta soporte de tool calling, agentes, modo thinking, audio ni otras capacidades especiales en la información disponible.

## Casos de uso

- Búsqueda semántica en producción con RAG: el modelo genera embeddings densos de documentos y consultas; el contenedor `.xnt` permite almacenar los pesos en 1,8 GB y cargarlos por streaming, reduciendo el tiempo de arranque en nodos de inferencia.
- Indexación vectorial de catálogos de imágenes: al tratarse de un modelo de embeddings multimodal, puede generar vectores de imágenes y texto en el mismo espacio para búsqueda visual por descripción textual.
- Deduplicación y clustering de contenidos: los embeddings permiten agrupar documentos o imágenes similares en pipelines de curación de datos.
- Distribución de pesos en entornos con ancho de banda limitado: el formato XENO comprime los tensores BF16 sin pérdida, lo que reduce el tamaño de descarga frente al safetensors original manteniendo exactitud bit a bit.
- Auditoría de integridad de modelos: la verificación SHA-256 por tensor y el modo `verify=True` en `iter_xnt_tensors` permiten validar que los pesos desplegados coinciden con los publicados, útil en entornos regulados.
- Reconstrucción de artefactos para pipelines existentes: `xnt.py unpack --shards 1` regenera el safetensors original para integrarlo en frameworks que esperan ese formato sin modificar el código de inferencia.
- Almacenamiento en caché de modelos en clústeres: el contenedor autocontenido (config, tokenizador y ficheros de modelado incluidos) simplifica el despliegue en entornos aislados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de aproximadamente 1.000 millones de parámetros en BF16 se requieren del orden de 2 GB solo para pesos, más memoria para activaciones y el codificador multimodal (estimación orientativa, no confirmada en la documentación).
- GPU recomendadas: no disponible. Por tamaño, el modelo debería caber en GPUs consumer con 8 GB o más de VRAM (por ejemplo RTX 3060 Ti, RTX 4070, RTX 4090), aunque no hay datos oficiales que lo confirmen.
- Cabe en GPU consumer: previsiblemente sí, según el tamaño de parámetros, sin confirmación documentada.
- Opciones de despliegue: carga mediante `iter_xnt_tensors` (streaming con XENO) o reconstrucción a safetensors con `xnt.py unpack` para usar con frameworks estándar (vLLM, TGI, llama.cpp u Ollama no están documentados para este modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ichibanm/Mistral-Multimodal-Embed-1B-XENO | ~1B | no disponible | `.xnt` (XENO lossless) | Apache-2.0 | Redistribución comprimida sin pérdida del modelo base |
| mistralai/Mistral-Multimodal-Embed-1B | ~1B | no disponible | safetensors | Apache-2.0 | Modelo base original de Mistral AI |
| Otros modelos de embeddings de ~1B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

La comparativa se limita al modelo base original, ya que no se han proporcionado datos de benchmarks ni especificaciones de alternativas de la misma categoría.

## Limitaciones y advertencias

- Este repositorio no es un modelo nuevo ni un fine-tuning: es una redistribución comprimida del modelo base; cualquier limitación del modelo original aplica íntegramente.
- No se documentan sesgos conocidos, tasas de alucinación ni limitaciones de idioma o contexto en la información disponible.
- El formato `.xnt` requiere el código de XENO (`bahira/xeno`) para cargar los pesos; los frameworks estándar no lo leen directamente y es necesario reconstruir el safetensors con `xnt.py unpack`.
- La compresión sin pérdida solo se aplica a tensores BF16; los tensores en otros dtypes se almacenan en bruto sin reducción de tamaño.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- Aunque la licencia es Apache-2.0, se recomienda conservar el fichero LICENSE y la atribución del modelo base, tal como indica el autor.
- No hay información sobre el pipeline de inferencia ni sobre la interfaz de entrada multimodal, lo que dificulta la integración directa sin consultar la documentación del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ichibanm/Mistral-Multimodal-Embed-1B-XENO
- Modelo base: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B
- Proyecto XENO (código): https://github.com/bahira/xeno
- Verificación de ratios y bit-exactitud: https://github.com/bahira/xeno/blob/main/docs/VERIFIED.md
