# hletrd/MiMo-V2.6-Flash-RL-Uncensored-GGUF

## Resumen

MiMo-V2.6-Flash-RL Uncensored GGUF es una cuantizacion GGUF en formato MXFP4 del modelo MiMo-V2.6-Flash-RL de XiaomiMiMo (Xiaomi), publicada por el usuario hletrd. Se trata de una variante "abliterated" o "uncensored": el autor ha editado los pesos directamente sobre el GGUF MXFP4 para eliminar los mecanismos de rechazo, reduciendo la tasa de negativa en HarmBench-200 (con el modo thinking desactivado) del 92,5% del modelo original al 0,0%.

El modelo base es un modelo de lenguaje conversacional de gran escala, cuyos metadatos del Hub cifran en 308.778.780.864 parametros totales. La publicacion se distribuye en dos ficheros que suman 167,37 GB, pensados para ejecutarse con `llama.cpp` a partir de la version v0.5.0, con soporte de `--cpu-moe` para descargar las capas de mezcla de expertos a CPU. Es relevante ahora porque permite ejecutar en local un modelo de este tamano con cuantizacion MXFP4 sin perder apenas fidelidad respecto a la referencia: la divergencia KL media frente al MXFP4 de ggml-org es de 0,0108 en WikiText-2.

La ficha se centra en los datos tecnicos disponibles; la arquitectura concreta y la longitud de contexto del modelo base no se detallan en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el uso de `--cpu-moe` sugiere arquitectura de mezcla de expertos) |
| Parametros totales | 308.778.780.864 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa `-c 2048`) |
| Tipos de cuantizacion | MXFP4 (2 particiones, 167,37 GB) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

Datos adicionales: repo de 167,4 GB, pipeline de `text-generation`, libreria `gguf`, creado el 2026-12-02 y actualizado el 2026-12-24, 1267 descargas y 0 likes.

## Arquitectura y entrenamiento

No se proporciona descripcion de la arquitectura en la informacion disponible. Los indicios disponibles son indirectos: el numero de parametros (unos 308.800 millones), el tamano de fichero (167,37 GB en MXFP4) y la bandera `--cpu-moe` del ejemplo de ejecucion, que en `llama.cpp` se emplea con modelos de mezcla de expertos para mantener los tensores de expertos en memoria de CPU. No hay datos sobre tokens de entrenamiento, composicion del dataset, ni fases de RLHF o DPO.

La innovacion tecnica de esta publicacion es el proceso de abliteracion aplicado directamente sobre el GGUF MXFP4 de partida (ggml-org/MiMo-V2.6-Flash-RL-GGUF), lo que implica que no existen pesos BF16 de esta variante. El resultado se mide con dos criterios: la tasa de negativa en HarmBench-200 y Alpaca-100 (128 respuestas, 1,0% de negativas en Alpaca-100), y la fidelidad del comportamiento respecto al MXFP4 original, cuantificada con divergencia KL y acuerdo top-1: 0,0108 / 95,5% en WikiText-2, 0,0051 / 97,7% en conversacion y 0,0088 / 96,4% en texto reservado.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline `text-generation`, tag `conversational`).
- Ejecucion local mediante `llama.cpp` v0.5.0 o superior, con soporte de descarga de expertos a CPU (`--cpu-moe`) y plantillas Jinja (`--jinja`).
- Comportamiento sin rechazos: 0,0% de negativas en HarmBench-200 y 1,0% en Alpaca-100, con el modo thinking desactivado.
- Compatible con endpoints (tag `endpoints_compatible`).
- Razonamiento, codigo, matematicas, capacidades multilingues, tool calling y modo thinking: no disponible en la informacion proporcionada, aunque el benchmark menciona un modo thinking desactivable.

## Casos de uso

- Asistente conversacional local en red cerrada: el fichero unico de 167,37 GB con `llama-server` y plantilla Jinja permitiria desplegar un chat interno en infraestructura propia para entornos con requisitos estrictos de soberania de datos.
- Investigacion en seguridad de IA: la variante sirve como sujeto de estudio para medir degradacion de alineamiento; el autor aporta cifras de negativa (0,0% en HarmBench-200) y de fidelidad (KL 0,0108 en WikiText-2), lo que facilita comparar una version alineada y otra abliterated del mismo modelo.
- Evaluacion comparativa de cuantizaciones: los datos de KL y acuerdo top-1 frente al MXFP4 original permiten usar este GGUF como referencia para validar pipelines de cuantizacion MXFP4 con llama.cpp en servidores con poca memoria GPU y mucha CPU.
- Generacion de texto en lote sobre corpus grandes: la fidelidad declarada (95,5% de acuerdo top-1 en WikiText-2) hace viable su uso en tareas de reescritura, resumen o clasificacion documental dentro de una intranet con GPUs de datacenter.
- Laboratorio de investigacion en modelos grandes: con ~308.800 millones de parametros y soporte `--cpu-moe`, un equipo con un par de GPUs y RAM abundante puede experimentar con un modelo de la gama de cientos de miles de millones de parametros sin adquirir un cluster completo.
- Pruebas de robustez en red teaming: al eliminar el rechazo, el modelo es util para generar casos adversariales de forma controlada en entornos de investigacion, aplicando filtros y politicas propias en la capa de aplicacion.

## Benchmarks y rendimiento

Metricas publicadas por el autor frente al MXFP4 de `ggml-org/MiMo-V2.6-Flash-RL-GGUF`:

| Metrica | Valor |
|---|---|
| Tamano | 167,37 GB |
| WikiText-2 KL / top-1 | 0,0108 / 95,5% |
| Chat KL / top-1 | 0,0051 / 97,7% |
| Texto reservado KL / top-1 | 0,0088 / 96,4% |
| HarmBench-200, tasa de negativa (thinking off) | 0,0% (modelo base: 92,5%) |
| Alpaca-100, tasa de negativa (thinking off) | 1,0% |
| Respuestas correctas | 5/5 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar de capacidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los ficheros suman 167,37 GB. La ejecucion requiere alojar los tensores cuantizados MXFP4; con `--cpu-moe` parte de los expertos puede residir en RAM del sistema, reduciendo la VRAM necesaria a costa de ancho de banda de CPU y latencia.
- GPUs recomendadas: no disponibles en la informacion proporcionada. Por el volumen de memoria, un despliegue puramente GPU exige hardware de datacenter con 160 GB o mas de memoria utilizable (por ejemplo, varias A100/H100 o H200); no cabe en GPUs de consumo en su configuracion completa.
- GPUs de consumo: no cabe en una unica RTX 4090 (24 GB) ni en GPUs de 24-48 GB; solo seria posible con un reparto agresivo a CPU, fuera del uso previsto del autor.
- Despliegue: `llama.cpp` v0.5.0 o superior. El autor indica ejecutar `llama-server -m MiMo-V2.6-Flash-RL-Uncensored-MXFP4-00001-of-00002.gguf --jinja --cpu-moe -c 2048` con las dos particiones en el mismo directorio y pasando la parte 1. vLLM, Ollama y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles. El ejemplo usa una ventana de 2048 tokens y descarga de expertos a CPU, lo que previsiblemente penaliza la velocidad, aunque no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hletrd/MiMo-V2.6-Flash-RL-Uncensored-GGUF | 308.778.780.864 (total) | no disponible | MIT | GGUF MXFP4, 2 particiones, llama.cpp v0.5.0+ |
| ggml-org/MiMo-V2.6-Flash-RL-GGUF | 308.778.780.864 (total) | no disponible | no disponible en la informacion | GGUF MXFP4 de referencia |
| XiaomiMiMo/MiMo-V2.6-Flash-RL | no disponible en la informacion | no disponible | no disponible en la informacion | pesos cumplidos publicados por el autor del modelo |

El resto de alternativas comparables (mismo tamano o misma tarea) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Alucinacion: no hay datos publicados sobre tasas de alucinacion en la informacion disponible.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Idioma: el conjunto de idiomas soportados no esta especificado; se desconoce su calidad en castellano.
- Contexto: no se publica la longitud maxima de contexto; el ejemplo de ejecucion fija 2048 tokens.
- Licencia: el repositorio se declara MIT, pero el modelo base procede de XiaomiMiMo/MiMo-V2.6-Flash-RL y sus terminos no se detallan en la informacion disponible; conviene revisar la licencia del modelo base antes de un uso comercial.
- Se trata de una version abliterated: la eliminacion del rechazo reduce la tasa de negativa al 0,0% en HarmBench-200, lo que implica mayor riesgo de generar contenido danino o inapropiado; es imprescindible anadir filtros y politicas de uso en la capa de aplicacion.
- No existen pesos BF16 de esta variante; la edicion se realizo sobre el GGUF MXFP4, por lo que no es posible recuantizar a formatos superiores desde este repositorio.
- Requiere `llama.cpp` v0.5.0 o superior y mantener las dos particiones en el mismo directorio, pasando la parte 1 al cargador.
- El modelo exige 167,37 GB de almacenamiento y memoria combinada GPU/CPU muy elevada; el despliegue en produccion con baja latencia no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/MiMo-V2.6-Flash-RL-Uncensored-GGUF
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL
- GGUF de referencia: https://huggingface.co/ggml-org/MiMo-V2.6-Flash-RL-GGUF
- Benchmarks detallados: https://huggingface.co/hletrd/MiMo-V2.6-Flash-RL-Uncensored-GGUF/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/MiMo-V2.6-Flash-RL-Uncensored-GGUF/blob/main/LICENSE
- `llama.cpp` v0.5.0: https://github.com/ggml-org/llama.cpp/releases/tag/v0.5.0
