# bonsaiai/plamo-embedding-1b

## Resumen

plamo-embedding-1b es un modelo de embeddings de frases desarrollado originalmente por Preferred Networks (PFNet) para japones, con una dimensionalidad de salida de 2048. Este repositorio concreto, publicado por bonsaiai, no contiene los pesos originales en formato transformers, sino una conversion cuantizada y empaquetada especificamente para ejecutarse en unidades de procesamiento neuronal (NPU): la NPU AMD Ryzen AI con arquitectura XDNA2 (Strix Point y posteriores) y el Apple Neural Engine de los Mac con Core AI.

El modelo resuelve tareas de representacion vectorial de texto: busqueda semantica, clustering y clasificacion. Su relevancia actual radica en que demuestra un flujo de despliegue de embeddings en hardware de inferencia especializado de bajo consumo, en lugar de GPU, lo que reduce el coste energetico y permite ejecutar recuperacion semantica en equipos de sobremesa y portatiles con NPU integrada.

La ficha describe tanto el modelo base (plamo-embedding-1b de PFNet) como las particularidades de esta distribucion para NPU. Los datos tecnicos del modelo base que no aparecen en la informacion proporcionada se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de embeddings de frases; el repositorio solo documenta el empaquetado para NPU) |
| Parametros totales | no disponible (el nombre indica 1B; no confirmado en la informacion) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Dimension de embeddings | 2048 |
| Tipos de cuantizacion | conversion cuantizada propietaria de bonsaiai (LUT de 8 bits en el export Core AI: `embed-r1-lut8-s128-s1024`) |
| Idiomas soportados | japones (modelo base de PFNet); resto no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | formato propietario de bonsaiai (no transformers, no llama.cpp, no ONNX); carpetas `amd-xdna2`, `coreai`, `coreai-<chip>`, `any` |
| Modelo base | pfnet/plamo-embedding-1b (commit `51507f82e5884f7a9f2306038cfd4104b56748de`) |
| Relacion con el base | quantized |
| Tamano del repositorio | 3.3 GB |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base plamo-embedding-1b (tipo de transformer, numero de capas, cabezas de atencion ni funcion de pooling). Lo que si se documenta es que produce embeddings de frases de 2048 dimensiones orientados a busqueda, clustering y clasificacion en japones. Para los detalles de entrenamiento (tokens, composicion del dataset, uso de RLHF o DPO) debe consultarse la model card original de PFNet, que este repositorio referencia pero no reproduce.

La innovacion tecnica de esta distribucion es el empaquetado para NPU. El repositorio contiene tres artefactos: un export IRON para la NPU AMD XDNA2 (2,14 GB), un export Core AI para el Apple Neural Engine (0,96 GB, compilado en el primer uso o precompilado por chip con carpetas `coreai-h13g` a `coreai-h17g` para M1 a M5 y sus variantes c/s/d) y una carpeta `any` con las tablas de embeddings y el tokenizer (0,21 GB) que comparten todas las NPU. El archivo `config.json` es la lista de contenidos de bonsaiai, no una configuracion de transformers.

## Capacidades

- Generacion de embeddings de frases de 2048 dimensiones para texto en japones.
- Busqueda semantica y recuperacion de informacion mediante similitud vectorial.
- Clustering de documentos y agrupamiento semantico.
- Clasificacion de texto a partir de representaciones vectoriales.
- Ejecucion en NPU AMD Ryzen AI (XDNA2) y Apple Neural Engine, sin GPU dedicada.
- No soporta generacion de texto, tool calling, agentes ni vision segun la informacion disponible.
- Capacidades multilingues: solo japones confirmado; resto no disponible.

## Casos de uso

- Busqueda semantica en corpus japoneses: el modelo genera embeddings de 2048 dimensiones que permiten indexar y recuperar documentos por similitud, ejecutandose en la NPU del portatil sin consumir GPU.
- Clustering de documentacion interna: agrupar articulos, tickets o correos en japones por tematica usando los vectores generados, con el modelo corriendo en local sobre un Ryzen AI o un Mac con Neural Engine.
- Clasificacion de texto en produccion: entrenar un clasificador ligero (regresion logistica o similar) sobre los embeddings para categorizar contenido, reduciendo el coste frente a un LLM generativo.
- Deduplicacion y near-duplicate detection: comparar embeddings de registros para detectar contenido repetido en bases de datos japonesas.
- RAG local en dispositivos: usar el modelo como recuperador en un pipeline de generacion aumentada que corre integramente en el equipo del usuario, sin enviar datos a la nube.
- Filtrado de contenido y moderacion: representar textos y compararlos contra vectores de referencia de categorias prohibidas, con inferencia de baja latencia en NPU.
- Sistemas de recomendacion basados en contenido: vectorizar descripciones de productos o articulos en japones para calcular similitud entre elementos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta distribucion remite a la card original de pfnet/plamo-embedding-1b para los datos de calidad del modelo, pero no los reproduce.

## Requisitos de hardware

- NPU AMD Ryzen AI (XDNA2: Strix Point y posteriores), en Linux (verificado) y Windows mediante XRT (no verificado). Memoria de maquina minima: 8 GB. Memoria en ejecucion: 2,1 GB. Descarga: 2,14 GB.
- Apple Neural Engine en cualquier Mac con Core AI, macOS 27 o posterior. Memoria de maquina minima: 8 GB. Memoria en ejecucion: 1,4 GB. Descarga: 1,17 GB.
- Chips Apple soportados por carpeta precompilada: h13g (M1), h14g (M2), h15g (M3), h16g (M4), h17g (M5) y variantes c/s/d. Un Mac sin carpeta para su chip compila `coreai` en el primer uso.
- No requiere GPU dedicada; no se ejecuta con transformers, llama.cpp ni ONNX.
- Despliegue mediante la herramienta bonsaiai: `bonsaiai-chat -m plamo-embedding-1b`. Descarga manual de una parte: `hf download bonsaiai/plamo-embedding-1b --include "amd-xdna2/*"`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de embeddings | Licencia | Ejecucion en NPU |
|---|---|---|---|---|---|
| bonsaiai/plamo-embedding-1b | no disponible (nombre indica 1B) | no disponible | 2048 | apache-2.0 | Si (AMD XDNA2, Apple ANE) |
| pfnet/plamo-embedding-1b | no disponible (nombre indica 1B) | no disponible | 2048 | apache-2.0 | No (formato transformers) |
| Alternativas de embeddings multilingues | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con otros modelos de embeddings queda limitada a la relacion con el modelo base original, del que esta distribucion es una conversion cuantizada. No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio solo funciona con la herramienta bonsaiai; no es compatible con transformers, llama.cpp ni ONNX, y su `config.json` no es una configuracion de transformers.
- Modelo especializado en japones; el rendimiento en otros idiomas no esta documentado.
- Al ser una conversion cuantizada, puede existir una perdida de calidad en los embeddings respecto a los pesos originales en precision completa; no se cuantifica en la informacion disponible.
- El soporte en Windows mediante XRT esta marcado como no verificado por el autor.
- En Mac, la primera ejecucion compila el modelo para el chip si no existe carpeta precompilada, lo que anade latencia inicial.
- Riesgo de sesgos y alucinacion: no documentado en la informacion disponible; al ser un modelo de embeddings, el riesgo principal es la representacion sesgada de textos, no la generacion de contenido falso.
- Licencia apache-2.0, que permite uso comercial; la conversion derivada mantiene la misma licencia.
- La fecha de creacion del repositorio (2026-12-08) y el ecosistema bonsaiai son recientes; la madurez y el mantenimiento del proyecto no se pueden evaluar con la informacion disponible.

## Enlaces

- Repositorio Hugging Face de esta distribucion: https://huggingface.co/bonsaiai/plamo-embedding-1b
- Modelo base: https://huggingface.co/pfnet/plamo-embedding-1b
- Licencia del modelo base: https://huggingface.co/pfnet/plamo-embedding-1b/blob/main/LICENSE.txt
- Repositorio de la herramienta bonsaiai: https://github.com/shibukawa/bonsaiai
