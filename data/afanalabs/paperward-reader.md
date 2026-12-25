# afanalabs/paperward-reader

## Resumen

Paperward reader es una distribucion empaquetada del modelo Qwen3.5-4B de Alibaba Cloud, publicada por afanalabs como GGUF cuantizado en Q4_K_M. El objetivo es servir como motor de lectura local de la aplicacion Paperward, que descarga y ejecuta el modelo directamente en el ordenador del usuario sin depender de una API externa. El repositorio contiene una copia sin modificar de los archivos publicados en la biblioteca de Ollama como `qwen3.5:4b-q4_K_M`.

El modelo base es Qwen3.5-4B, un transformer denso de 4.205.751.296 parametros en pesos completos, con licencia Apache 2.0 y soporte de conversacion. El repositorio incluye dos ficheros: `model.gguf` con los pesos del lenguaje (2.648.593.216 bytes) y `mmproj.gguf` con la parte de imagen o proyeccion multimodal (675.569.120 bytes), lo que indica capacidad de procesamiento de imagenes junto con texto.

No hay ficha tecnica detallada del autor, ni descargas ni likes en el momento de la consulta, ni datos publicados de evaluacion especificos de esta distribucion. La relevancia de esta ficha radica en documentar el empaquetado concreto para despliegue local, sus hashes de integridad y sus requisitos de hardware para ejecucion en equipos de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5-4B); metadatos no detallados en la model card |
| Parametros totales | 4.205.751.296 (pesos completos del modelo base) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (Q4_K_M, segun referencia a Ollama `qwen3.5:4b-q4_K_M`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (Copyright 2026 Alibaba Cloud) |
| Formato de pesos | GGUF (model.gguf + mmproj.gguf) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion en Q4_K_M del modelo base Qwen3.5-4B publicado por Alibaba Cloud. Al tratarse de una copia empaquetada sin modificaciones, la arquitectura corresponde a la del Qwen3.5-4B original: un transformer denso de 4B parametros con soporte de conversacion y una proyeccion multimodal de imagen en fichero separado (`mmproj.gguf`, 675 MB).

No se publican en la informacion disponible detalles sobre el volumen de tokens de entrenamiento, la composicion del dataset, si hubo etapas de RLHF o DPO, ni innovaciones tecnicas especificas. Los hashes SHA-256 de integridad son: `model.gguf` = `a9d0a3e1d8c91732a3812becd31f8d4a8ff57414903f226306069f0437e2ac50` y `mmproj.gguf` = `e56a899b1540860385465756dd308c84417410b94dbc1c380adffd20a921ca60`.

## Capacidades

- Generacion de texto conversacional en modo charla multi-turno.
- Procesamiento de imagenes junto con texto, mediante el fichero `mmproj.gguf` de proyeccion multimodal.
- Ejecucion local en el equipo del usuario sin requisitos de conexion a API externa.
- Compatibilidad con endpoints (tag `endpoints_compatible` en metadatos del Hub).
- Capacidades de razonamiento, codigo, matematicas, tool calling o agentes: no detalladas en la informacion disponible.
- Idiomas: no detallados en la informacion disponible.

## Casos de uso

- Lectura asistida de documentos en local: la aplicacion Paperward descarga el GGUF y lo ejecuta en el equipo del usuario para resumir, responder preguntas y extraer informacion de textos sin enviar datos a la nube, lo que encaja con su proposito declarado de lectura en local.
- Procesamiento de documentos con imagenes: gracias a `mmproj.gguf`, permite el analisis de paginas escaneadas o capturas combinando texto e imagen en el propio dispositivo.
- Privacidad de datos sensibles: al ejecutarse enteramente en el ordenador del usuario, es adecuado para leer contratos, informes medicos o papers academicos que no pueden salir del entorno local.
- Asistencia en investigacion academica: un lector conversacional sobre articulos cientificos permite consultas iterativas y resumenes sin coste de API por consulta.
- Aplicacion de escritorio empaquetada: el formato GGUF Q4_K_M reduce el peso del repositorio a 3,3 GB, viable para distribucion como descarga de aplicacion de escritorio.
- Experimentacion con modelos cuantizados de 4B: util como referencia practica para evaluar despligue local en GPUs de consumo antes de adoptar un modelo o runtime definitivo.
- Integracion en pipelines locales de lectura y transcripcion de documentos: con runtimes GGUF compatibles (llama.cpp/Ollama) puede encadenarse a flujos de indexacion y consulta sobre corpus propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 3,3 GB para el conjunto `model.gguf` + `mmproj.gguf` segun el tamano declarado del repositorio; el fichero de pesos cuantizado ocupa unos 2,65 GB.
- GPUs recomendadas: no disponibles especificaciones del autor; el formato Q4_K_M permite ejecucion en GPUs de consumo de gama media-alta (por ejemplo, RTX 3060 12 GB o superiores), ademas de CPU.
- Cabe en GPU de consumo: si, por el peso en disco/VRAM (~3,3 GB con proyeccion de imagen).
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo original se publica en Ollama biblioteca como `qwen3.5:4b-q4_K_M`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| afanalabs/paperward-reader | 4.205.751.296 (pesos completos, Q4_K_M GGUF) | no disponible | Apache-2.0 | Empaquetado GGUF del Qwen3.5-4B con proyeccion de imagen (`mmproj.gguf`) para la app Paperward |
| Qwen/Qwen3.5-4B | 4B | no disponible en esta ficha | Apache-2.0 | Modelo base original de Alibaba Cloud, en safetensors |
| `qwen3.5:4b-q4_K_M` (biblioteca Ollama) | 4B | no disponible | Apache-2.0 | Distribucion original en Ollama; paperward-reader es copia sin modificar |

Otros modelos comparables no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser una copia sin modificaciones de Qwen3.5-4B en Q4_K_M, la cuantizacion puede introducir perdidas de precision frente al modelo en safetensors o en precisiones mayores.
- No hay datos publicados por el autor sobre contexto maximo, idiomas, rendimiento o evaluacion, por lo que no se puede garantizar su comportamiento en produccion mas alla de la aplicacion Paperward.
- El modelo tiene 4B parametros; para tareas que requieran razonamiento complejo o contexto muy largo conviene valorar modelos de mayor tamano.
- La licencia Apache-2.0 permiten uso comercial, pero el autor declara no estar afiliado a Alibaba Cloud ni a Ollama.
- Aunque la model card no incluye datos de alineacion ni sesgos evaluados, todo modelo generativo puede producir informacion incorrecta o alucinaciones; conviene validacion humana en flujos de lectura critica.
- La fecha de creacion y actualizacion del repositorio (2026-12-25) y la ausencia de descargas y likes implican que se trata de un empaquetado muy reciente y sin validacion comunitaria publica.

## Enlaces

- Modelo: https://huggingface.co/afanalabs/paperward-reader
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
