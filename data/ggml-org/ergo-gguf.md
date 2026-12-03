# ggml-org/Ergo-GGUF

## Resumen

Ergo es un modelo de lenguaje de gran escala desarrollado por Amazon (bajo la organizacion Amazon-FMR en Hugging Face) y distribuido en formato GGUF por ggml-org. Se trata de un modelo con arquitectura de mezcla de expertos (MoE) de 1,1 billones de parametros totales, de los cuales 55.000 millones se activan por token, y una ventana de contexto de 1 millon de tokens. Esta ficha documenta concretamente la version cuantizada GGUF, convertida a partir de la publicacion original en MXFP4.

La relevancia de esta version radica en que permite ejecutar un modelo de escala frontera (1,1T de parametros) mediante llama.cpp, sin necesidad de disponer de una copia local completa de los pesos en BF16: la conversion se realizo con `convert_hf_to_gguf.py --remote`, transmitiendo los pesos directamente desde el Hub. El repositorio ocupa aproximadamente 622 GB y esta dividido en fragmentos de unos 100 GB.

La licencia es la Amazon Ergo Open-Weights License, que restringe determinados usos de tipo Model-as-a-Service, por lo que conviene revisarla antes de cualquier despliegue comercial. No se dispone de informacion sobre idiomas soportados, datos de entrenamiento ni resultados de benchmarks en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE); detalles de la arquitectura base no disponibles |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55.000 millones por token |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | GGUF con expertos enrutados en MXFP4 y resto de tensores en BF16/F32 (no es un modelo BF16) |
| Idiomas soportados | no disponible |
| Licencia | amazon-ergo-open-weight-license (Amazon Ergo Open-Weights License) |
| Formato de pesos | GGUF (fragmentado en ~100 GB por shard, ~622 GB totales) |

## Arquitectura y entrenamiento

Ergo emplea una arquitectura de mezcla de expertos (MoE) con 1,1 billones de parametros totales y 55.000 millones activos por token, lo que permite un coste de computo por token muy inferior al de un modelo denso del mismo tamano. La ventana de contexto alcanza 1 millon de tokens. Los detalles sobre el tipo de atencion, la composicion del dataset de entrenamiento, el numero de tokens vistos y las etapas de alineacion (RLHF/DPO) no estan disponibles en la informacion proporcionada.

La version GGUF documentada aqui no es una conversion completa a BF16: los expertos enrutados permanecen en MXFP4 y el resto de tensores se almacenan en BF16/F32. La conversion se realizo con `convert_hf_to_gguf.py --remote`, que transmite los pesos desde el Hub sin necesidad de una copia local de los 626 GB del modelo fuente. Para cargarla se requiere una compilacion de llama.cpp que incluya el PR https://github.com/ggml-org/llama.cpp/pull/33485. Al estar dividida en fragmentos, llama.cpp los carga automaticamente a partir de los nombres `-00001-of-000NN`; si se usa `-m`, debe indicarse unicamente el primer fragmento.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de texto de proposito general a escala frontera (1,1T de parametros totales).
- Procesamiento de contexto muy largo: hasta 1 millon de tokens, apto para documentos extensos o conversaciones multi-turno prolongadas.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del repositorio).
- Ejecucion local mediante llama.cpp y el comando `llama serve -hf ggml-org/Ergo-GGUF`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentacion extensa: gracias a su ventana de 1M tokens, el modelo puede ingerir manuales tecnicos, expedientes o bases de codigo completas en una sola pasada sin necesidad de fragmentacion ni recuperacion externa.
- Asistentes conversacionales de largo recorrido: el contexto de 1M tokens permite mantener historiales de conversacion muy prolongados con coherencia, util en soporte tecnico especializado o tutoria.
- Procesamiento por lotes de textos largos en local: con llama.cpp y los shards GGUF, un equipo con suficiente memoria puede ejecutar tareas de resumen o extraccion sobre corpus extensos sin depender de una API externa.
- Investigacion sobre modelos MoE a gran escala: la publicacion GGUF facilita experimentar con un modelo de 1,1T de parametros y 55B activos en entornos de investigacion que dispongan del hardware adecuado.
- Despliegue en infraestructura propia compatible con endpoints: el tag `endpoints_compatible` y el soporte de llama.cpp permiten integrar el modelo en servicios internos de generacion de texto.
- Evaluacion comparativa de tecnicas de cuantizacion: al mantener los expertos en MXFP4 y el resto en BF16/F32, sirve como referencia para estudiar el impacto de la cuantizacion mixta en modelos MoE de gran escala.
- Generacion de codigo y razonamiento: no hay datos especificos publicados que confirmen un rendimiento destacado en estas tareas; su uso requeriria validacion previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio GGUF ocupa aproximadamente 622 GB en disco; la carga en memoria requiere un volumen del mismo orden, ya que los expertos enrutados estan en MXFP4 y el resto en BF16/F32. No se dispone de cifras oficiales de memoria en inferencia.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el volumen de pesos, el despliegue requiere agregados multi-GPU de gran capacidad o configuraciones con memoria unificada/CPU offload.
- GPU de consumo: no cabe en tarjetas consumer individuales (RTX 4090, etc.) dado el tamano de ~622 GB de pesos.
- Opciones de despliegue: llama.cpp (requiere una build con el PR https://github.com/ggml-org/llama.cpp/pull/33485), la app Llama (https://llama.app) y el comando `llama serve -hf ggml-org/Ergo-GGUF`. Soporte de vLLM, TGI u Ollama: no disponible en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada que permitan una comparacion rigurosa. Como referencia estructural, Ergo se situa en la categoria de modelos MoE de escala frontera (1,1T totales, 55B activos, 1M de contexto), pero no se han facilitado alternativas concretas con las que contrastar parametros, contexto, rendimiento o licencia.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Ergo (GGUF) | 1,1T | 55B | 1M | Amazon Ergo Open-Weights License | GGUF |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia restrictiva: la Amazon Ergo Open-Weights License limita algunos usos de tipo Model-as-a-Service; es obligatorio revisar el texto completo antes de un despliegue comercial.
- La version GGUF no es un modelo BF16: los expertos enrutados estan en MXFP4, lo que puede introducir diferencias de calidad respecto a la publicacion original.
- Requiere una build especifica de llama.cpp (PR 33485); versiones sin ese cambio no cargaran el modelo correctamente.
- El repositorio esta fragmentado en shards de ~100 GB; al usar `-m` debe apuntarse solo al primer fragmento.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; como en cualquier modelo generativo, debe validarse la salida en produccion.
- Idiomas soportados: no disponible; no puede garantizarse un rendimiento adecuado en castellano sin evaluacion previa.
- No se han publicado benchmarks que permitan estimar su calidad frente a alternativas.
- El modelo fue convertido automaticamente mediante https://github.com/ggml-org/convert, lo que conviene tener en cuenta al validar la fidelidad de la cuantizacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggml-org/Ergo-GGUF
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- Modelo base en BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Licencia: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md
- App Llama: https://llama.app
- PR de llama.cpp requerido: https://github.com/ggml-org/llama.cpp/pull/33485
- Herramienta de conversion: https://github.com/ggml-org/convert
