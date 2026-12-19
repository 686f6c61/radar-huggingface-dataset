# jasonholtdigital/searchlight-e5-small

## Resumen

`searchlight-e5-small` es un paquete de distribucion derivado de `intfloat/multilingual-e5-small`, un modelo de embeddings de frases multilingue desarrollado por Liang Wang et al. (Microsoft) y publicado en 2024. El autor del repositorio, `jasonholtdigital`, no entrena ni modifica los pesos: empaqueta la exportacion ONNX int8 realizada por Xenova en un archivo tar.gz versionado, pensado como espejo de descarga para la libreria `searchlight_semantic` y la aplicacion Tome Keeper.

El problema que resuelve es operativo: las aplicaciones cliente descargan un archivo fijado a un commit concreto cuando el host principal no esta disponible, garantizando que los archivos bajo una ruta de version nunca se reemplacen. La variante v2 separa el grafo (`model.onnx`, 633.292 bytes) de los pesos (`model.onnx.data`, 127.860.736 bytes) como datos externos de ONNX Runtime, de modo que el runtime mapea los pesos en memoria en lugar de copiarlos, reduciendo a la mitad el uso de memoria en telefonos.

La relevancia practica es acotada pero clara: no es un modelo nuevo, sino un artefacto de despliegue reproducible para busqueda semantica en dispositivo con cuantizacion int8 y licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (modelo base de embeddings de frases; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | No disponible (el archivo de pesos int8 pesa 127.860.736 bytes; el modelo base es de la familia small de E5, pero no se declara el numero exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (exportacion ONNX cuantizada de Xenova) |
| Idiomas soportados | Multilingue (etiqueta `multilingual`; lista concreta no disponible) |
| Licencia | MIT |
| Formato de pesos | ONNX (v2: `model.onnx` + `model.onnx.data` como datos externos; v1: `model_quantized.onnx` en un unico archivo) |

## Arquitectura y entrenamiento

El modelo subyacente es `intfloat/multilingual-e5-small`, presentado en el informe tecnico "Multilingual E5 Text Embeddings: A Technical Report" (Liang Wang et al., Microsoft, 2024). La informacion disponible no detalla la arquitectura interna, el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO; se trata de un modelo de embeddings de frases, no de un modelo generativo.

La innovacion de este repositorio es de empaquetado. La variante v2 toma la exportacion int8 de `Xenova/multilingual-e5-small` (revision `761b726dd34fb83930e26aab4e9ac3899aa1fa78`) y la divide en grafo y pesos con `tool/model/split.py`, escribiendo ambos archivos byte a byte desde la exportacion original y alineando cada peso en un limite de 64 KiB. El archivo resultante (`e5-small-v2.tar.gz`, 84.434.332 bytes, SHA-256 `3d383ae6e72d387cbc7a69bbebc198c5487e5bd9df303138d10654428f778c2e`) incluye ademas `tokenizer.e5tk`, un tokenizador compacto construido a partir del tokenizador del mismo modelo, y la licencia MIT. La variante v1 (`e5-small-v1.tar.gz`, 84.440.881 bytes, SHA-256 `1254c0a020932d92281ec9f8dda826cea2e5feb06f921366feec455bddbd4579`) contiene el archivo `model_quantized.onnx` sin dividir y esta destinada a `searchlight_semantic` 0.1.0.

## Capacidades

- Generacion de embeddings de frases para busqueda semantica y recuperacion de informacion.
- Ejecucion en dispositivo mediante ONNX Runtime, con mapeo de pesos en memoria en la variante v2.
- Soporte multilingue segun la etiqueta `multilingual` del modelo base.
- Integracion como espejo de descarga fijado a commits y rutas de version inmutables.
- No es un modelo generativo: no soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes.
- No dispone de modo de pensamiento ni capacidades de audio.

## Casos de uso

- Busqueda semantica en dispositivo movil: la aplicacion cliente descarga el archivo tar.gz de una ruta de version fijada y ejecuta el modelo int8 con ONNX Runtime, aprovechando que los pesos se mapean en memoria y no se copian, lo que reduce a la mitad el consumo de memoria en telefonos.
- Recuperacion de documentos en Tome Keeper: el modelo genera vectores de consulta y de fragmentos de texto para indexar y recuperar contenido local sin conexion.
- Distribucion reproducible de modelos: el repositorio actua como espejo de descarga cuando el host principal falla, con archivos inmutables por version y sumas SHA-256 verificables.
- Indexacion multilingue de contenido: al soportar varios idiomas, permite construir indices semanticos sobre corpus en distintos idiomas con un unico modelo.
- Integracion en aplicaciones de escritorio o movil sin GPU: la cuantizacion int8 y el formato ONNX permiten inferencia en CPU en entornos con recursos limitados.
- Pipelines de busqueda interna: el modelo puede servir como componente de recuperacion densa en un sistema RAG ligero que no requiera un modelo generativo en el mismo dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo esta pensado para inferencia en CPU con ONNX Runtime.
- Tamano en disco: el archivo de pesos int8 ocupa 127.860.736 bytes; el archivo tar.gz completo, 84.434.332 bytes (v2) y 84.440.881 bytes (v1).
- GPU recomendadas: no disponible; no se declara uso de GPU.
- Cabe en hardware consumer: si, orientado a telefonos y equipos sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime; el repositorio esta disenado para `searchlight_semantic` y Tome Keeper.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `jasonholtdigital/searchlight-e5-small` | No disponible | No disponible | ONNX int8 empaquetado | MIT | Espejo de descarga versionado de `intfloat/multilingual-e5-small` |
| `intfloat/multilingual-e5-small` | No disponible | No disponible | Pesos originales del modelo base | MIT | Modelo original de Microsoft; mismo rendimiento de embeddings |
| `Xenova/multilingual-e5-small` | No disponible | No disponible | ONNX int8 | MIT | Exportacion ONNX de la que deriva este repositorio |

La comparativa se limita a los artefactos citados en la informacion disponible; no se dispone de datos de rendimiento para contrastar.

## Limitaciones y advertencias

- No es un modelo generativo: no puede responder preguntas, generar texto ni ejecutar tareas de razonamiento o codigo.
- La model card no documenta sesgos, tasas de alucinacion ni limitaciones de contexto o de idioma concretas.
- El repositorio es un espejo de descarga, no una mejora del modelo: el rendimiento de embeddings es el del modelo base `intfloat/multilingual-e5-small`.
- Los archivos bajo una ruta de version nunca se reemplazan; cualquier cambio de modelo o formato requiere una nueva ruta.
- La licencia MIT permite uso comercial, pero se recomienda conservar el archivo `LICENSE` incluido en el paquete y la atribucion a Microsoft y a Xenova.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un uso muy limitado y poca validacion externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jasonholtdigital/searchlight-e5-small
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Exportacion ONNX de referencia: https://huggingface.co/Xenova/multilingual-e5-small
- Repositorio de la libreria: https://github.com/Jason-Holt-Digital/searchlight_semantic
- Script de division de pesos: https://github.com/Jason-Holt-Digital/searchlight_semantic/blob/main/tool/model/split.py
- Script de construccion del archivo: https://github.com/Jason-Holt-Digital/searchlight_semantic/blob/main/tool/model/build_archive.py
