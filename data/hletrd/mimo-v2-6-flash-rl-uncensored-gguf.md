# hletrd/MiMo-V2.6-Flash-RL-Uncensored-GGUF

## Resumen

MiMo-V2.6-Flash-RL-Uncensored-GGUF es una cuantizacion GGUF en formato MXFP4 del modelo XiaomiMiMo/MiMo-V2.6-Flash-RL, publicada por el usuario hletrd. Se trata de una version "abliterated" (sin censura) del modelo base de Xiaomi, disenada para ejecutarse en llama.cpp v0.5.0 o superior. El repositorio ocupa 167,4 GB y se distribuye en dos partes, con un total de 308.778.780.864 parametros segun los metadatos del Hub.

El modelo resuelve el problema de ejecutar un modelo de gran escala con rechazos reducidos en entornos locales: segun la model card, la tasa de rechazo en HarmBench-200 (con thinking desactivado) baja del 92,5% del modelo original al 0,0%. La cuantizacion MXFP4 mantiene una divergencia KL media baja frente al GGUF original de ggml-org (KL de 0,0108 en WikiText-2, 0,0051 en chat y 0,0088 en texto reservado).

Es relevante para desarrolladores que necesitan un modelo de 308.000 millones de parametros con licencia MIT, sin restricciones de contenido y compatible con llama.cpp, aunque el tamano del repositorio y los requisitos de hardware lo sitúan en el ambito de servidores con multiples GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base XiaomiMiMo/MiMo-V2.6-Flash-RL) |
| Parametros totales | 308.778.780.864 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa -c 2048) |
| Tipos de cuantizacion | MXFP4 (GGUF, dos partes) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base XiaomiMiMo/MiMo-V2.6-Flash-RL: no se especifica si es un transformer denso, un MoE o una arquitectura hibrida, ni el numero de tokens de entrenamiento, la composicion del dataset o si se emplearon tecnicas de RLHF/DPO. El sufijo "RL" en el nombre del modelo base sugiere entrenamiento con refuerzo, pero no hay confirmacion en la informacion proporcionada.

La innovacion tecnica documentada en esta ficha es el proceso de "abliteration" aplicado sobre el GGUF original de ggml-org, que elimina los rechazos del modelo (HarmBench-200 pasa de 92,5% a 0,0% con thinking desactivado) manteniendo la fidelidad numerica frente al original: KL de 0,0108 en WikiText-2 con 95,5% de coincidencia top-1, KL de 0,0051 en chat con 97,7% de top-1 y KL de 0,0088 en texto reservado con 96,4% de top-1. La cuantizacion MXFP4 ocupa 167,37 GB.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Modo de razonamiento con etiquetas think (la model card menciona "thinking off" en las metricas de rechazo).
- Ejecucion local mediante llama.cpp v0.5.0 o superior con soporte --jinja y --cpu-moe.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Reduccion de rechazos: 0,0% en HarmBench-200 y 1,0% en Alpaca-100 con thinking desactivado.
- Capacidades multilingues: no disponible.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteration comparando sus respuestas con las del modelo base XiaomiMiMo/MiMo-V2.6-Flash-RL, gracias a las metricas de divergencia KL y coincidencia top-1 publicadas.
- Generacion de texto sin filtros en entornos controlados: adecuado para pruebas de red teaming y evaluacion de robustez de sistemas de moderacion, al tener una tasa de rechazo del 0,0% en HarmBench-200.
- Despliegue local con llama.cpp: el formato GGUF en dos partes y el ejemplo con llama-server permiten servir el modelo en infraestructura propia con --cpu-moe para descargar capas MoE a CPU.
- Evaluacion comparativa de cuantizaciones: las tablas de KL y top-1 frente al MXFP4 original de ggml-org sirven para validar que la cuantizacion no degrada la calidad en tareas de chat y texto general.
- Integracion en pipelines de generacion de texto: el tag endpoints_compatible y el pipeline text-generation facilitan su uso detras de APIs compatibles con endpoints de Hugging Face.
- Experimentacion academica con modelos de gran escala: con licencia MIT y 308.000 millones de parametros, es util para estudios que requieren modelos abiertos sin restricciones de contenido, siempre que se disponga del hardware adecuado.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano del archivo | 167,37 GB |
| KL WikiText-2 / top-1 | 0,0108 / 95,5% |
| KL chat / top-1 | 0,0051 / 97,7% |
| KL texto reservado / top-1 | 0,0088 / 96,4% |
| HarmBench-200 rechazo (thinking off) | 0,0% (frente a 92,5% del original) |
| Alpaca-100 rechazo (thinking off) | 1,0% |
| Respuestas validas (Ans) | 5/5 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el archivo MXFP4 ocupa 167,37 GB, por lo que se requiere al menos esa cantidad de memoria combinada (GPU + RAM) para cargar los pesos.
- GPU recomendadas: no disponible. Por el tamano, se necesitan configuraciones multi-GPU de gama alta (A100, H100 o similares), aunque no hay recomendaciones oficiales en la informacion.
- Cabe en consumer GPU: no, con 167,37 GB de pesos no cabe en una GPU de consumo individual; el ejemplo oficial usa --cpu-moe para descargar capas MoE a CPU.
- Opciones de despliegue: llama.cpp v0.5.0 o superior (llama-server con --jinja y --cpu-moe), descarga con hf download incluyendo los dos archivos MXFP4.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| hletrd/MiMo-V2.6-Flash-RL-Uncensored-GGUF | 308.778.780.864 | no disponible | MIT | GGUF MXFP4 | Abliterated, rechazo 0,0% en HarmBench-200 |
| ggml-org/MiMo-V2.6-Flash-RL-GGUF | no disponible | no disponible | no disponible | GGUF MXFP4 | Original sin abliteration, rechazo 92,5% |
| XiaomiMiMo/MiMo-V2.6-Flash-RL | no disponible | no disponible | no disponible | no disponible | Modelo base de Xiaomi |

No se dispone de datos suficientes para comparar con modelos de otras familias de tamano similar.

## Limitaciones y advertencias

- La abliteration elimina los rechazos (0,0% en HarmBench-200), lo que implica que el modelo puede generar contenido danino o inapropiado; requiere moderacion externa en produccion.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar un rendimiento multilingue.
- Longitud de contexto: no disponible; el ejemplo de ejecucion usa -c 2048, lo que sugiere que el contexto practico puede ser limitado en configuraciones con --cpu-moe.
- Licencia MIT: permite uso comercial, pero el modelo base y el GGUF original pueden tener condiciones adicionales no detalladas en la informacion; revisar LICENSE y NOTICE del repositorio.
- Requiere llama.cpp v0.5.0 o superior y mantener ambas partes del GGUF en el mismo directorio, pasando la parte 1 al servidor.
- El repositorio tiene 682 descargas y 0 likes, lo que indica una adopcion limitada y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/MiMo-V2.6-Flash-RL-Uncensored-GGUF
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL
- GGUF original: https://huggingface.co/ggml-org/MiMo-V2.6-Flash-RL-GGUF
- llama.cpp v0.5.0: https://github.com/ggml-org/llama.cpp/releases/tag/v0.5.0
- BENCHMARKS.md: https://huggingface.co/hletrd/MiMo-V2.6-Flash-RL-Uncensored-GGUF/blob/main/BENCHMARKS.md
- Grafica KL: https://huggingface.co/hletrd/MiMo-V2.6-Flash-RL-Uncensored-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Grafica top-1: https://huggingface.co/hletrd/MiMo-V2.6-Flash-RL-Uncensored-GGUF/resolve/main/accuracy-top1-dark.png
