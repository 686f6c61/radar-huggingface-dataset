# flintglass/PrismDocker-4B-GGUF

## Resumen

PrismDocker-4B-GGUF es la version cuantizada en formato GGUF del modelo PrismDocker-4B, desarrollado por el usuario flintglass. Se trata de un modelo de generacion de texto de 4.205.751.296 parametros (aproximadamente 4,2 mil millones), afinado especificamente para tareas de generacion de Dockerfiles y operaciones relacionadas con DevOps. El modelo base fue entrenado sobre el corpus propietario PrismDocker-Hard-Corpus, tambien del mismo autor.

La relevancia de este lanzamiento radica en su enfoque vertical: en lugar de competir en capacidades generales, se especializa en un dominio concreto (Docker y DevOps) y reporta un 97,20 % de All-Pass@1 en su propio corpus de evaluacion, con un 99,60 % en la metrica de seguridad. La distribucion en GGUF permite ejecutarlo con llama.cpp y Ollama en hardware de consumo, lo que facilita su integracion en flujos de desarrollo local.

El modelo se publica bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales, y esta etiquetado como compatible con endpoints conversacionales. Su unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, detalles no publicados) |
| Parametros totales | 4.205.751.296 (aproximadamente 4,2 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en formato no especificado |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base PrismDocker-4B mas alla de su naturaleza de modelo de generacion de texto con 4,2 mil millones de parametros. El modelo fue afinado sobre el dataset flintglass/PrismDocker-Hard-Corpus, un corpus orientado a tareas de Docker y DevOps. La model card reporta una mejora de +11,60 puntos porcentuales en All-Pass@1 respecto al modelo base, lo que sugiere un proceso de ajuste supervisado o de preferencia especifico para el dominio.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas como RLHF o DPO. Tampoco se describen innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La unica cuantizacion publicada es Q4_K_M, con un tamano de archivo de 2,55 GB, lo que reduce el peso del modelo respecto a los pesos completos (repo de 2,7 GB).

## Capacidades

- Generacion de texto en ingles orientada a la creacion y edicion de Dockerfiles.
- Tareas de DevOps: configuracion de contenedores, buenas practicas de seguridad en imagenes Docker y resolucion de problemas relacionados.
- Modo conversacional: el modelo esta etiquetado como compatible con endpoints conversacionales y como tarea de text-generation.
- Razonamiento de dominio especifico: el autor reporta un 97,20 % de All-Pass@1 y un 99,60 % en seguridad sobre su corpus de evaluacion.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Generacion automatica de Dockerfiles en pipelines de CI/CD: el modelo puede producir Dockerfiles a partir de descripciones de proyecto, aprovechando su ajuste especifico en el dominio y su alta tasa de acierto reportada en el corpus del autor.
- Revision de seguridad de imagenes Docker: con un 99,60 % en la metrica de seguridad del corpus, es adecuado para auditar Dockerfiles existentes y proponer correcciones (usuario no root, imagenes base minimas, etc.).
- Asistente local para desarrolladores: al ejecutarse via Ollama o llama.cpp en hardware de consumo, permite consultar buenas practicas de Docker sin enviar codigo a servicios en la nube.
- Educacion y onboarding en DevOps: generacion de ejemplos comentados de Dockerfiles y explicaciones de directivas para equipos que se inician en contenedores.
- Migracion de configuraciones: conversion de scripts de despliegue o configuraciones heredadas a Dockerfiles modernos con el modelo como asistente.
- Integracion en herramientas de IDE o editores: al ser un GGUF ligero (2,55 GB en Q4_K_M), puede incrustarse en extensiones locales para autocompletar y validar Dockerfiles.
- Prototipado rapido de entornos de contenedores: generacion de Dockerfiles para proyectos pequenos en fases iniciales de desarrollo, con validacion humana posterior.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los reportados por el autor sobre su propio corpus de evaluacion:

| Metrica | PrismDocker-4B-GGUF | Modelo base |
|---|---|---|
| All-Pass@1 (PrismDocker-Hard-Corpus) | 97,20 % | 85,60 % (inferido de +11,60 pts) |
| Seguridad | 99,60 % | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las cifras anteriores proceden del corpus propietario del autor y no son directamente comparables con benchmarks publicos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB con la cuantizacion Q4_K_M (archivo de 2,55 GB mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; cabe en RTX 3060, RTX 4060, RTX 4090, A100 y H100. En GPUs de gama alta el modelo queda limitado por memoria de contexto, no por capacidad de computo.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM; tambien puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama (comando `ollama run hf.co/flintglass/PrismDocker-4B-GGUF:Q4_K_M`), y cualquier runtime compatible con GGUF. No se documenta soporte explicito para vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa rigurosa con modelos de la misma categoria. El modelo es un ajuste vertical de 4,2 B orientado a Docker/DevOps, y no se han publicado resultados en benchmarks estandar que permitan compararlo con alternativas generalistas de tamano similar (por ejemplo, modelos de 3-4 B de otras familias). Tampoco se conocen en la informacion disponible otros modelos especializados en Dockerfile con los que contrastarlo.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PrismDocker-4B-GGUF | 4,2 B | no disponible | Apache-2.0 | GGUF en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al estar entrenado sobre un corpus propio de Docker/DevOps, su comportamiento fuera de ese dominio no esta evaluado.
- Riesgo de alucinacion: como todo modelo generativo de 4 B, puede producir Dockerfiles plausibles pero incorrectos o inseguros; las metricas del autor se refieren a su propio corpus y no garantizan correccion en casos fuera de distribucion.
- Limitaciones de contexto e idioma: solo se declara soporte de ingles; la longitud de contexto no esta publicada, lo que impide planificar usos con documentos largos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- Caveats para produccion: las cifras de rendimiento (97,20 % All-Pass@1, 99,60 % seguridad) proceden de un corpus propietario del autor y no han sido verificadas de forma independiente; se recomienda validacion propia antes de desplegar en entornos criticos.
- Unica cuantizacion disponible: solo Q4_K_M; no hay versiones de mayor o menor precision publicadas, lo que limita el ajuste fino de calidad frente a recursos.
- Popularidad nula: 0 descargas y 0 likes en el momento de la consulta; el modelo es muy reciente y carece de validacion comunitaria.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/PrismDocker-4B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismDocker-4B
- Dataset de entrenamiento/evaluacion: https://huggingface.co/datasets/flintglass/PrismDocker-Hard-Corpus
