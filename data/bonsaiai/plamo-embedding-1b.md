# bonsaiai/plamo-embedding-1b

## Resumen

`bonsaiai/plamo-embedding-1b` es una conversión cuantizada del modelo de embeddings de frases en japonés `pfnet/plamo-embedding-1b` de Preferred Networks, preparada por el proyecto bonsaiai para ejecutarse directamente en NPUs (unidades de procesamiento neuronal) de AMD, Apple y Qualcomm. El modelo original produce representaciones vectoriales de 2048 dimensiones orientadas a búsqueda semántica, clustering y clasificación de texto en japonés.

La relevancia de este repositorio no está en el modelo en sí, sino en el formato: no es un modelo de transformers, llama.cpp ni ONNX, sino un paquete específico para el runtime `bonsaiai`, con exportaciones precompiladas por arquitectura de NPU (XDNA2 de AMD, Neural Engine de Apple, Hexagon de Qualcomm). Esto permite inferencia local de un modelo de 1.050 millones de parámetros en equipos con 8 GB de memoria sin necesidad de convertir pesos ni compilar kernels.

El repositorio ocupa 12,1 GB porque contiene múltiples exportaciones por plataforma; cada máquina descarga solo la carpeta correspondiente a su NPU (entre 1,1 y 4,0 GB según arquitectura). La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base de embeddings de frases; detalles en la ficha de `pfnet/plamo-embedding-1b`) |
| Parametros totales | 1.050.644.480 (metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | exportaciones cuantizadas para NPU: IRON (AMD XDNA2), Core AI (Apple Neural Engine), QNN (Qualcomm Hexagon v73 y v81), ggml-hexagon (GGUF para HTP) |
| Idiomas soportados | no disponible en los metadatos; la model card describe el modelo base como embeddings de frases en japones |
| Licencia | Apache 2.0 |
| Formato de pesos | formatos propietarios de bonsaiai por NPU (`amd-xdna2`, `coreai`, `qnn-v73`, `qnn-v81`, `ggml-hexagon` con GGUF) mas tablas en `safetensors` (`any/tables.safetensors`) |

## Arquitectura y entrenamiento

No se dispone de detalles de arquitectura ni de entrenamiento en la informacion proporcionada para este repositorio. Se trata de una conversión cuantizada del checkpoint `pfnet/plamo-embedding-1b` (commit `51507f82e5884f7a9f2306038cfd4104b56748de`), por lo que la arquitectura subyacente, los datos de entrenamiento y el proceso de ajuste corresponden al modelo original de Preferred Networks, documentados en su propia model card.

La innovación técnica de este repositorio es el empaquetado multiplataforma para NPUs: exportaciones precompiladas para AMD XDNA2 (Strix Point y posteriores), Apple Neural Engine (macOS 27 o superior, con carpetas específicas por chip `coreai-h13g` a `coreai-h17g` para M1 a M5), Qualcomm Hexagon v73 y v81 (Snapdragon X y X2 en Windows on Arm) y una ruta ggml-hexagon en formato GGUF para cualquier HTP. Las exportaciones QNN incluyen los contextos compilados por el driver del HTP, de modo que el equipo no compila nada en tiempo de ejecución.

## Capacidades

- Generacion de embeddings de frases de 2048 dimensiones para tareas de recuperacion y similitud semantica.
- Busqueda semantica y recuperacion de informacion (pipeline `feature-extraction`).
- Clustering de documentos y agrupacion de textos por similitud.
- Clasificacion de texto mediante representaciones vectoriales.
- Ejecucion en NPU local sin GPU dedicada, con huella de memoria de 1,2 a 2,1 GB segun plataforma.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- No se documentan capacidades multilingues en la informacion disponible; el modelo base se describe como orientado al japones.

## Casos de uso

- Busqueda semantica local en aplicaciones de escritorio: el modelo genera embeddings de 2048 dimensiones en la NPU del equipo, permitiendo indexar y consultar documentacion personal o corporativa sin enviar datos a la nube.
- Clasificacion de tickets o correos en japones: se calculan embeddings de cada mensaje y se agrupan o etiquetan mediante un clasificador ligero sobre los vectores, aprovechando la inferencia local en portatiles con NPU.
- Deduplicacion de contenidos en pipelines de datos: comparar similitud coseno entre embeddings para detectar documentos duplicados o casi duplicados antes de entrenar otros modelos.
- Sistemas de recomendacion basados en contenido: representar articulos o productos como vectores y recuperar los mas similares para un usuario a partir de su historial.
- RAG en dispositivos con recursos limitados: usar el modelo como codificador de consultas y pasajes en un pipeline de recuperacion que corre integramente en Windows on Arm o macOS con Neural Engine.
- Agrupacion de feedback de usuarios: clustering de respuestas abiertas en japones para detectar temas recurrentes sin depender de servicios externos.
- Filtrado previo en pipelines de anotacion: preclasificar grandes volumenes de texto por similitud con prototipos etiquetados antes de una revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de este repositorio remite explicitamente a la ficha del modelo original (`pfnet/plamo-embedding-1b`) para conocer su rendimiento.

## Requisitos de hardware

- Memoria en ejecucion: 2,1 GB en AMD Ryzen AI NPU (XDNA2), 1,4 GB en Apple Neural Engine, 1,2 GB en Qualcomm Hexagon (QNN o ggml).
- Memoria minima de la maquina: 8 GB en todas las plataformas soportadas.
- Descarga por plataforma: 2,14 GB (AMD XDNA2), 1,17 GB (Apple Core AI), 1,12 GB (Qualcomm QNN y ggml-hexagon).
- AMD: Ryzen AI NPU XDNA2 (Strix Point y posteriores); Linux verificado, Windows mediante XRT sin verificar.
- Apple: cualquier Mac con Core AI (macOS 27 o superior); carpetas precompiladas para chips M1 a M5 y sus variantes c/s/d.
- Qualcomm: Snapdragon X (qnn-v73) y Snapdragon X2 (qnn-v81) en Windows on Arm; ruta GGUF para cualquier HTP.
- Despliegue: exclusivamente mediante el runtime `bonsaiai` (`bonsaiai-chat -m plamo-embedding-1b`); no es compatible con vLLM, llama.cpp, Ollama, TGI ni transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bonsaiai/plamo-embedding-1b` | 1.050 M | no disponible | Paquetes NPU para bonsaiai | Apache 2.0 | Hugging Face (83 descargas) |
| `pfnet/plamo-embedding-1b` | 1.050 M | no disponible | Pesos originales (transformers) | Apache 2.0 | Hugging Face |
| Otros modelos de embeddings de ~1B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada. La diferencia principal frente al modelo base es el formato de despliegue: este repositorio solo funciona con `bonsaiai` en NPUs, mientras que el original se usa con librerias estandar.

## Limitaciones y advertencias

- El repositorio no funciona con transformers, llama.cpp ni ONNX: solo con el runtime `bonsaiai`, lo que limita su portabilidad.
- El `config.json` del repositorio no es una configuracion de transformers, sino la lista de contenidos de bonsaiai; herramientas estandar fallaran al cargarlo.
- Es un modelo de embeddings, no generativo: no sirve para chat, generacion de texto, codigo ni razonamiento.
- El modelo base esta orientado al japones; el rendimiento en castellano u otros idiomas no esta documentado.
- Los pesos estan cuantizados, por lo que puede haber una perdida de calidad frente al checkpoint original no cuantizado.
- La ruta de AMD en Windows mediante XRT no estaba verificada en el momento de publicar la model card.
- El repositorio completo ocupa 12,1 GB; hay que descargar solo la carpeta de la plataforma correspondiente.
- No se documentan sesgos conocidos ni tasas de alucinacion en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo derivado mantiene las obligaciones de atribucion de dicha licencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bonsaiai/plamo-embedding-1b
- Modelo base: https://huggingface.co/pfnet/plamo-embedding-1b
- Licencia del modelo base: https://huggingface.co/pfnet/plamo-embedding-1b/blob/main/LICENSE.txt
- Runtime bonsaiai: https://github.com/shibukawa/bonsaiai
