# Lego-X/LegoReview-35B-A3B

## Resumen

LegoReview-35B-A3B es un modelo especializado en revision de codigo a nivel de repositorio, obtenido mediante ajuste fino supervisado de Qwen3.5-35B-A3B-Base. Lo desarrolla Lego-X y su proposito es generar revisiones de pull requests con hallazgos priorizados y una decision estructurada de revision, usando herramientas sobre el repositorio en lugar de limitarse a leer el diff. La arquitectura subyacente es un transformer de mezcla de expertos (MoE) con 35.107.181.936 parametros totales en pesos, segun los metadatos del Hub.

Su relevancia actual radica en el metodo de entrenamiento: la verificacion se realiza a nivel de hallazgo individual, apoyandose en el historial de PRs para comprobar si cada defecto reportado por un revisor es real. Con ello se seleccionan trayectorias informativas y se construyen 168.000 tareas en 12.891 repositorios y ocho lenguajes, de las que 59.338 trayectorias verificadas se emplean para el ajuste. El modelo reporta 56,1 de F1 en LegoReview-Bench frente a 5,7 del modelo base, y 43,1 de F1 en Martian Code Review Bench.

El checkpoint se distribuye en formato safetensors bajo licencia Apache 2.0, con un tamano de repositorio de 70,2 GB y compatibilidad declarada con endpoints. Esta pensado para ejecutarse dentro de un andamiaje de agentes (OpenHands) con acceso a herramientas de repositorio, no como un generador de texto generico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), clase `Qwen3_5MoeForConditionalGeneration` |
| Parametros totales | 35.107.181.936 |
| Parametros activos | no disponible |
| Longitud de contexto | 196.608 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-35B-A3B-Base, un transformer de mezcla de expertos de la familia Qwen 3.5, y se ajusta con supervision de parametros completos (full-parameter SFT) en precision bfloat16. El entrenamiento usa 59.338 trayectorias verificadas (45.775 con defecto y 13.563 limpias), durante 3 epocas, con un tamano de batch global de 64, learning rate de 5e-5 con decaimiento coseno y una ratio de calentamiento de 0,1. El contexto de entrenamiento alcanza 196.608 tokens, lo que permite manejar repositorios y diffs de gran tamano en una sola ventana.

La innovacion principal no esta en la arquitectura sino en el pipeline de datos: la verificacion a nivel de hallazgo utiliza el historial de PRs para comprobar defectos individuales reportados por el revisor, lo que permite filtrar trayectorias ruidosas antes del ajuste. El escalado de datos verificados de 1.000 a 60.000 trayectorias eleva el F1 de 43,1 a 56,1, lo que indica que la senal de verificacion es el factor dominante en la mejora. El modelo se evalua y ejecuta con el andamiaje OpenHands y herramientas de repositorio, y la model card menciona el uso de etiquetas think en el formato conversacional.

## Capacidades

- Revision de codigo a nivel de repositorio con generacion de hallazgos priorizados y decision estructurada de revision.
- Uso de herramientas de repositorio (lectura de ficheros, busqueda, ejecucion) dentro de un bucle de agente.
- Razonamiento multi-paso orientado a tareas agenticas de revision (tag `agentic`).
- Generacion de texto conversacional y modo de pensamiento mediante etiquetas think.
- Capacidad multimodal de entrada imagen-texto declarada en los tags del Hub (`image-text-to-text`), aunque no se detalla su uso en el flujo de revision.
- Soporte de function calling y tool calling implicito en el andamiaje OpenHands.
- Cobertura de ocho lenguajes de programacion en el conjunto de datos de entrenamiento (no se enumeran en la informacion disponible).

## Casos de uso

- Revision automatica de pull requests en CI/CD: el modelo se integra como paso previo al merge, consume el contexto del repositorio mediante herramientas y emite hallazgos priorizados junto con una decision de revision, aprovechando la ventana de 196.608 tokens para incluir ficheros relacionados y no solo el diff.
- Triaje de revisiones en proyectos grandes: con 168.000 tareas construidas sobre 12.891 repositorios, el modelo puede clasificar PRs en limpios o con defectos de alta prioridad (90,9% de Clean Rate en tareas limpias), reduciendo el trabajo manual de los mantenedores.
- Deteccion de regresiones en refactorizaciones: al operar con herramientas de repositorio y contexto largo, puede rastrear llamadas afectadas por un cambio de firma o de contrato entre modulos.
- Auditoria de codigo de terceros: el modelo puede revisar contribuciones externas o dependencias vendorizadas y producir un informe estructurado con hallazgos verificables.
- Generacion de datos de entrenamiento para revisores: las trayectorias verificadas del modelo y del conjunto LegoReview-Traj sirven para destilar un revisor mas pequeno o para aumentar datos de revision en dominios propios.
- Asistente de revision para desarrolladores individuales: desplegado con OpenHands en local o en un endpoint, el modelo revisa ramas antes de abrir el PR y sugiere correcciones con prioridad.
- Evaluacion comparativa de politicas de revision: el modelo puede usarse como revisor de referencia en experimentos con LegoReview-Bench (75 tareas, 11 limpias, 430 hallazgos de referencia) para medir cambios en procesos de revision.

## Benchmarks y rendimiento

| Benchmark | Precision | Recall | F1 | Clean Rate |
|---|---:|---:|---:|---:|
| LegoReview-Bench | 62,5 | 50,9 | 56,1 | 90,9 |
| Martian Code Review Bench | 37,2 | 51,1 | 43,1 | no disponible |

Las puntuaciones agregan tres ejecuciones por tarea con el mismo prompt y las mismas herramientas de OpenHands. La Clean Rate es la proporcion de ejecuciones en tareas limpias con informe valido y sin hallazgos de alta prioridad. Como referencia interna del autor, el modelo base obtiene 5,7 de F1 en LegoReview-Bench, y el escalado de datos verificados de 1.000 a 60.000 trayectorias lleva el F1 de 43,1 a 56,1.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 70 GB solo para pesos, mas overhead de activaciones y cache KV; el repositorio completo ocupa 70,2 GB.
- GPU recomendadas para bfloat16: H100 80 GB, A100 80 GB o configuraciones multi-GPU (2x A100 40 GB o 2x RTX 4090 24 GB) con reparto de tensores.
- En GPU de consumo: no cabe en una RTX 4090 de 24 GB en bfloat16; requeriria cuantizacion a 4 bits (no publicada por el autor) o descarga en CPU, con la consecuente perdida de rendimiento.
- Opciones de despliegue: runtime compatible con `Qwen3_5MoeForConditionalGeneration` (transformers), endpoints compatibles segun los tags del Hub; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 LegoReview-Bench | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| LegoReview-35B-A3B | 35,1B (MoE) | 196.608 (entrenamiento) | 56,1 | Apache 2.0 | Hugging Face |
| Qwen3.5-35B-A3B-Base | 35,1B (MoE) | no disponible | 5,7 | no disponible | Hugging Face |
| Revisores generalistas de codigo | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos publicados en la informacion disponible es frente al modelo base, que pasa de 5,7 a 56,1 de F1 en LegoReview-Bench. No se dispone de cifras de otros revisores especializados para establecer una comparativa externa rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al entrenarse sobre PRs reales de 12.891 repositorios, puede heredar los sesgos de estilo y practicas de esas comunidades.
- Riesgo de alucinacion: el modelo puede reportar defectos inexistentes; la precision de 62,5 en LegoReview-Bench indica que aproximadamente un tercio de los hallazgos reportados no coinciden con las referencias.
- Dependencia del andamiaje: el rendimiento reportado se obtiene con OpenHands, herramientas de repositorio y un prompt concreto; fuera de ese entorno las cifras no son extrapolables.
- Limitaciones de contexto e idioma: la ventana de 196.608 tokens es el contexto de entrenamiento, no necesariamente el maximo de inferencia; no se detallan los idiomas naturales soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-35B-A3B-Base tiene su propia licencia, que debe verificarse antes de desplegar en produccion.
- Caveat multimodal: aunque los tags declaran `image-text-to-text`, no hay documentacion sobre el uso de imagenes en el flujo de revision; conviene tratarlo como capacidad no validada para este caso de uso.
- Volumen de descarga: 70,2 GB de repositorio y pesos en bfloat16 hacen inviable el despliegue en una unica GPU de consumo sin cuantizacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lego-X/LegoReview-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B-Base
- Paper: https://arxiv.org/abs/2612.00862
- Blog: https://intellegox.net/blog/legoreview/
- Codigo: https://github.com/LegoX/LegoReview
- Guia de instalacion: https://github.com/LegoX/LegoReview/blob/main/docs/installation.md
- Guia de evaluacion: https://github.com/LegoX/LegoReview/blob/main/docs/evaluation.md
- Guia de datos: https://github.com/LegoX/LegoReview/blob/main/docs/data.md
- Coleccion de datos y modelos: https://huggingface.co/collections/Lego-X/legoreview-6ae3817be62c45404407dfdb
- Dataset LegoReview-Task: https://huggingface.co/datasets/Lego-X/LegoReview-Task
- Dataset LegoReview-Traj: https://huggingface.co/datasets/Lego-X/LegoReview-Traj
- Dataset LegoReview-Bench: https://huggingface.co/datasets/Lego-X/LegoReview-Bench
- Martian Code Review Bench: https://github.com/withmartian/code-review-benchmark
