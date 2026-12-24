# larql/tinyllama-1.1b-chat-v1.0

## Resumen

`larql/tinyllama-1.1b-chat-v1.0` es un contenedor VINDEX3 del modelo TinyLlama-1.1B-Chat-v1.0, publicado por el usuario larql. No introduce pesos nuevos: reempaqueta los pesos BF16 originales de TinyLlama sin modificar y los acompaña de la estructura del modelo como un grafo ejecutable e inspeccionable, pensado para su uso dentro de LARQL, la herramienta de analisis e intervencion de modelos del autor.

Su relevancia es instrumental mas que de rendimiento: permite ejecutar generacion de texto e inspeccionar o intervenir representaciones internas (capturas e intervenciones mediante LQL) sobre un modelo de 1.1B en CPU o con Metal en Apple Silicon, con errores de log-probabilidad del orden de 2.4e-05 en CPU y 3.8e-05 en Metal en secuencias de mas de 300 tokens. Requiere LARQL v0.7.0 o superior.

Al tratarse de un reempaquetado, sus capacidades, tamano y licencia heredan de TinyLlama-1.1B-Chat-v1.0: un transformer decoder de 1.1B parametros, licencia Apache 2.0 y foco en chat. La ficha recoge las especificaciones conocidas del contenedor y del modelo base, marcando como no disponibles los datos que no constan en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (heredada de TinyLlama-1.1B-Chat-v1.0); contenedor VINDEX3 con grafo ejecutable e inspeccionable |
| Parametros totales | 1.1B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; el contenedor almacena pesos BF16 sin modificar |
| Idiomas soportados | No disponible en la informacion del repositorio (heredados de TinyLlama) |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor VINDEX3 con pesos BF16 originales; repositorio de 2.2 GB |

## Arquitectura y entrenamiento

El contenedor no entrena ni modifica el modelo: codifica los pesos BF16 de `TinyLlama/TinyLlama-1.1B-Chat-v1.0` en la revision `fe8a4ea1ffedaf415f4da2f062534de366a451e6` dentro de un formato VINDEX3, que representa la estructura del transformer como un grafo ejecutable y analizable por LARQL. La arquitectura subyacente es la de TinyLlama: un transformer decoder de 1.1B parametros.

Los datos de entrenamiento, el volumen de tokens y el proceso de alineacion (RLHF/DPO) no se detallan en la informacion proporcionada para este repositorio; corresponden al modelo base TinyLlama-1.1B-Chat-v1.0. La innovacion tecnica del contenedor es la exposicion de la estructura interna para capturas e intervenciones LQL con errores numericos muy bajos frente a la ejecucion original, tanto en CPU (2.4e-05) como en Metal (3.8e-05).

## Capacidades

- Generacion de texto y conversacion con plantilla de chat aplicada automaticamente por `larql run` y `larql chat`.
- Captura e intervencion de representaciones internas mediante LQL.
- Inspeccion de la estructura del modelo como grafo ejecutable.
- Ejecucion en CPU y en Apple Silicon mediante `larql run --metal`.
- Uso programatico via CLI (por ejemplo, `larql run hf://larql/tinyllama-1.1b-chat-v1.0 "The capital of France is"`).
- Capacidades multilingues, tool calling o agentes: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de mecanismos internos: el contenedor expone la estructura del modelo como grafo, por lo que se puede usar para estudiar activaciones y componentes concretos de TinyLlama mediante capturas LQL sin reescribir el modelo.
- Intervenciones de interpretabilidad: las intervenciones LQL permiten modificar estados internos durante la generacion para experimentos de edicion de comportamiento y estudio de sesgos en un modelo de 1.1B.
- Prototipado de herramientas de interpretabilidad: sirve como banco de pruebas para desarrollar nuevas operaciones LQL antes de aplicarlas a modelos mayores, gracias a su bajo coste de ejecucion en CPU.
- Educacion y demostraciones: un modelo de 1.1B con grafo inspeccionable es adecuado para explicar el funcionamiento interno de un transformer en cursos y talleres sin requerir GPU.
- Ejecucion local en Apple Silicon: con `--metal` se puede generar texto en portatiles Mac aprovechando la GPU, con errores numericos verificados del orden de 1e-05.
- Validacion de reproducibilidad: el repositorio incluye `PROVENANCE.md` con digests, lo que permite verificar que los pesos corresponden exactamente a la revision del modelo base en pipelines de auditoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato numerico de rendimiento es la fidelidad numerica frente al modelo original: error maximo de log-probabilidad de 3.8e-05 en Metal y 2.4e-05 en CPU para secuencias de mas de 300 tokens.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con pesos BF16 de 1.1B el requisito teorico ronda los 2.2 GB de memoria, y el repositorio ocupa 2.2 GB. El contenedor esta pensado para ejecucion en CPU y Apple Silicon con Metal.
- GPU recomendadas: el autor documenta CPU y `larql run --metal` en Apple Silicon; no se mencionan GPU NVIDIA.
- Cabe en hardware de consumo: si, al ejecutarse en CPU y en Apple Silicon; no se detallan modelos concretos de GPU.
- Opciones de despliegue: LARQL v0.7.0 o superior (CLI `larql run` y `larql chat`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| larql/tinyllama-1.1b-chat-v1.0 | 1.1B | No disponible | VINDEX3 (BF16) | Apache 2.0 | Contenedor con grafo ejecutable para LARQL |
| TinyLlama/TinyLlama-1.1B-Chat-v1.0 | 1.1B | No disponible en esta ficha | Pesos HF | Apache 2.0 | Modelo base original; mismo comportamiento |
| Otros modelos de ~1B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la informacion proporcionada |

La comparacion directa mas relevante es con el propio modelo base: el contenedor reproduce los mismos pesos y la misma generacion, anadiendo la representacion VINDEX3 y el soporte de capturas e intervenciones LQL. No se han incluido otros modelos de ~1B porque no hay datos en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia estricta de LARQL: requiere LARQL v0.7.0 o superior; no es utilizable con otros runtimes sin conversion.
- Inherited limitations: al ser un reempaquetado, hereda todas las limitaciones, sesgos y riesgos de alucinacion de TinyLlama-1.1B-Chat-v1.0, no documentadas en este repositorio.
- Idiomas y contexto: no se especifican en la informacion proporcionada; deben consultarse en el modelo base.
- Soporte de plataformas: solo se documenta CPU y Metal en Apple Silicon; no hay informacion sobre CUDA ni otras aceleradoras.
- Metadatos incompletos: el repositorio no indica pipeline, idiomas ni datos de benchmarks, y tiene 0 descargas y 0 likes en el momento de la consulta.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar tambien las condiciones del modelo base y la licencia de LARQL, no detallada aqui.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/larql/tinyllama-1.1b-chat-v1.0
- Modelo base: https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0
- Formato VINDEX3: https://vindex3.org
- LARQL: https://github.com/chrishayuk/larql
