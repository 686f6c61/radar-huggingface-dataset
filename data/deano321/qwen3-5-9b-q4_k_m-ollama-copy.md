# deano321/qwen3.5-9b-q4_k_m-ollama-copy

## Resumen

`deano321/qwen3.5-9b-q4_k_m-ollama-copy` es un repositorio de Hugging Face que contiene una copia sin modificar de la version cuantizada en Q4_K_M del modelo Qwen 3.5 9B, tal y como se distribuye desde la biblioteca de Ollama bajo la etiqueta `qwen3.5:latest`. El autor del repositorio, `deano321`, declara explicitamente que no es trabajo propio: el modelo original fue desarrollado por el equipo Qwen de Alibaba y el empaquetado procede de Ollama. El objetivo del repositorio es simplemente preservar el archivo exacto que se probo, con sus hashes sha256, para poder verificar posteriormente que la version descargada desde Ollama coincide bit a bit.

El modelo base, Qwen 3.5 9B, tiene 8.953.803.264 parametros segun los metadatos del Hub y se distribuye en formato GGUF con cuantizacion Q4_K_M, lo que reduce el repositorio a 6,6 GB. Incluye ademas un archivo `mmproj-qwen3.5-latest.gguf`, lo que indica soporte de proyeccion multimodal (vision) en la version empaquetada, junto con la plantilla de conversacion y los parametros de Ollama. La licencia declarada es Apache 2.0.

Su relevancia es practica: permite reproducir una evaluacion concreta sobre un artefacto inmutable y verificable, algo util para benchmarks reproducibles o para auditar que la version servida por Ollama no ha cambiado. No es un modelo nuevo ni un fine-tuning, sino un snapshot de distribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla en la informacion disponible; el modelo base es Qwen 3.5 9B) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`qwen3.5-latest.gguf`, `mmproj-qwen3.5-latest.gguf`) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, porque la model card del repositorio es una nota de redistribucion y no incluye esos datos. Lo unico verificable es que el modelo base es Qwen/Qwen3.5-9B, con 8.953.803.264 parametros, y que el artefacto distribuido es una cuantizacion Q4_K_M en formato GGUF generada por Ollama.

El repositorio incluye un archivo `mmproj-qwen3.5-latest.gguf`, que en el ecosistema GGUF/llama.cpp corresponde a la proyeccion multimodal necesaria para procesar imagenes, por lo que la variante empaquetada en Ollama incorpora capacidades de vision. Tambien se incluyen `ollama-template.txt` y `ollama-params.json`, con la plantilla de chat y los parametros de ejecucion usados por Ollama. No hay innovaciones tecnicas atribuibles a este repositorio: es una copia sin cambios.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational` del Hub.
- Procesamiento de imagenes: la presencia de `mmproj-qwen3.5-latest.gguf` indica soporte multimodal de vision en el paquete de Ollama.
- Compatibilidad con endpoints: el Hub etiqueta el repositorio como `endpoints_compatible`.
- Razonamiento, generacion de codigo y matematicas: no hay informacion explicita en la model card; corresponden a capacidades del modelo base Qwen 3.5 9B, no verificadas en esta fuente.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el campo de idiomas del Hub aparece vacio.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Reproducibilidad de evaluaciones: el repositorio fija el sha256 de `qwen3.5-latest.gguf` (`02d45dc1cf451ba2475ac33b301c2dd8f985abe4c182ce04a1f2f5bf0260278d`), lo que permite repetir un benchmark sobre el mismo artefacto aunque Ollama actualice la etiqueta `qwen3.5:latest`.
- Auditoria de cadena de suministro: comparar los hashes del archivo descargado con los publicados aqui para confirmar que el binario servido por la biblioteca de Ollama no ha cambiado antes de desplegarlo.
- Despliegue local con Ollama: el uso previsto es `ollama run qwen3.5:latest`; el repositorio sirve como respaldo si la etiqueta cambia de version.
- Inferencia en hardware de consumo: con 6,6 GB de pesos en Q4_K_M, el modelo es apto para equipos con GPU de consumo y 8-12 GB de VRAM, asi que encaja en prototipos de asistente conversacional local.
- Archivado de artefactos de investigacion: guardar una copia con licencia Apache 2.0 y hashes verificables para citar en publicaciones o informes internos.
- Asistente multimodal en local: gracias al archivo `mmproj`, se puede usar la variante para tareas de descripcion o analisis de imagenes en entornos sin conexion, siempre que el runtime GGUF usado soporte proyeccion multimodal.
- Control de configuracion de agentes: conservar `ollama-template.txt` y `ollama-params.json` permite replicar exactamente la plantilla de chat y los parametros con los que se ejecuto el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 6,6 GB en cuantizacion Q4_K_M; como aproximacion practica se necesita algo mas de 7 GB de VRAM para cargar los pesos completos con contexto corto, y 8-12 GB si se anade el proyector multimodal y una ventana de contexto amplia.
- GPU recomendadas: no hay recomendaciones oficiales en la informacion proporcionada. Por tamano de artefacto, encaja en GPU de consumo con 8 GB o mas (serie RTX 4060 Ti 16 GB, RTX 4070 en adelante, RTX 4090) y en GPUs de datacenter (A100, H100) para servir varias instancias.
- Cabe en consumer GPU: si, en tarjetas con 8 GB o mas de VRAM con Q4_K_M y contexto moderado; el modelo completo requiere dividir capas entre CPU y GPU en tarjetas de 6 GB.
- Opciones de despliegue: Ollama (metodo previsto por el autor), llama.cpp y cualquier runtime compatible con GGUF; el Hub lo marca como `endpoints_compatible` para los Inference Endpoints.
- Latencia y throughput estimados: no disponible; no se han publicado mediciones en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| deano321/qwen3.5-9b-q4_k_m-ollama-copy (Q4_K_M GGUF) | 8.953.803.264 | no disponible | sin benchmarks publicados | apache-2.0 | Hugging Face, tags gguf y ollama |
| Qwen/Qwen3.5-9B (modelo base, pesos completos) | 8.953.803.264 | no disponible | no disponible en esta fuente | apache-2.0 | referenciado como `base_model`, datos no verificados aqui |
| `qwen3.5:latest` en la biblioteca de Ollama (origen del archivo) | 8.953.803.264 | no disponible | no disponible | apache-2.0 segun el archivo LICENSE incluido | Ollama; puede actualizarse con el tiempo |

La unica diferencia relevante entre estas tres entradas es el empaquetado y la cuantizacion: el repositorio de `deano321` fija un artefacto Q4_K_M con hashes verificables, mientras que la etiqueta de Ollama es mutable y el repositorio de Qwen contiene los pesos originales del modelo base. No se dispone de datos de rendimiento para establecer comparaciones numericas con modelos de otros fabricantes.

## Limitaciones y advertencias

- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; es un artefacto de archivo personal sin revision de la comunidad.
- El autor no asume responsabilidad sobre el modelo: cualquier soporte, actualizacion o correccion debe buscarse en Qwen (Alibaba) o en Ollama, no aqui.
- La cuantizacion Q4_K_M introduce perdida de precision respecto a los pesos completos del modelo base; no se han publicado evaluaciones de esa degradacion.
- No hay informacion sobre sesgos, riesgo de alucinacion ni desempeno multilingue en la model card del repositorio.
- La licencia Apache 2.0 se hereda del archivo `LICENSE` que acompanaba al paquete; conviene verificar los terminos del modelo base Qwen/Qwen3.5-9B antes de uso comercial.
- La etiqueta `qwen3.5:latest` de Ollama puede cambiar; el repositorio advierte de comparar el sha256 para asegurar que se usa el mismo archivo.
- La longitud de contexto no esta indicada, por lo que no se puede garantizar el comportamiento en contextos largos sin consultar la ficha del modelo base.
- El soporte multimodal depende de que el runtime GGUF utilice correctamente `mmproj-qwen3.5-latest.gguf`; no se documenta como activarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/deano321/qwen3.5-9b-q4_k_m-ollama-copy
- Modelo base referenciado: https://huggingface.co/Qwen/Qwen3.5-9B
- Biblioteca de Ollama: https://ollama.com/library/qwen3.5
- Hashes de archivos incluidos:
  - `qwen3.5-latest.gguf`: `02d45dc1cf451ba2475ac33b301c2dd8f985abe4c182ce04a1f2f5bf0260278d`
  - `mmproj-qwen3.5-latest.gguf`: `f836f08f921193f4d6b6a6952dba0a6fb116759d26a757bcb395d570d73976ca`
