# mradermacher/hemma-inkling-2-mini-v0.5-GGUF

## Resumen

`mradermacher/hemma-inkling-2-mini-v0.5-GGUF` es la distribucion en formato GGUF del modelo `naiss-se/hemma-inkling-2-mini-v0.5`, un modelo de lenguaje de arquitectura MoE (Mixture of Experts) desarrollado por NAISS (Suecia) y orientado al sueco y al ingles, con especial enfasis en el idioma sueco. El modelo base cuenta con 26.070.385.152 parametros totales segun los metadatos del Hub y ha sido entrenado con tecnicas de RLVR (Reinforcement Learning with Verifiable Rewards) y GRPO, ademas de usar cuantizacion NVFP4 en su version original.

Esta ficha describe la version cuantizada publicada por mradermacher, que ofrece un abanico de cuantizaciones GGUF (desde Q2_K hasta Q8_0) junto con un modulo multimodal (`mmproj`) que sugiere capacidades de vision. La relevancia de esta publicacion radica en que permite ejecutar un modelo MoE de ~26.000 millones de parametros en hardware de consumo mediante cuantizacion, algo especialmente interesante para la comunidad sueca de IA open source y para desarrolladores que necesitan un modelo bilingue sueco-ingles con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts); detalles internos no disponibles |
| Parametros totales | 26.070.385.152 (~26,1 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (mas mmproj Q8_0 y f16) |
| Idiomas soportados | sueco (sv), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (la version original usa NVFP4) |

## Arquitectura y entrenamiento

El modelo utiliza una arquitectura MoE (Mixture of Experts), segun indican las etiquetas del repositorio. Los metadatos confirman un total de ~26.070 millones de parametros, aunque no se especifica el numero de parametros activos por token ni el numero de expertos. La model card del cuantizador no detalla la arquitectura interna (numero de capas, dimensiones, atencion, etc.).

En cuanto al entrenamiento, las etiquetas indican el uso de RLVR (Reinforcement Learning with Verifiable Rewards) y GRPO (Group Relative Policy Optimization), tecnicas de aprendizaje por refuerzo orientadas a mejorar el razonamiento verificable. La version original del modelo emplea NVFP4 (formato de cuantizacion de 4 bits de NVIDIA) como formato de pesos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de SFT o DPO previas.

## Capacidades

- Generacion de texto conversacional en sueco e ingles (etiqueta `conversational`).
- Razonamiento potenciado mediante RLVR/GRPO, orientado a tareas con recompensa verificable (matematicas, codigo, etc.).
- Capacidades multimodales: la presencia de archivos `mmproj` (Q8_0 y f16) indica soporte de vision en la version GGUF.
- Formato compatible con endpoints (`endpoints_compatible`), lo que facilita su despliegue en infraestructuras de inferencia estandar.
- No se dispone de informacion sobre soporte explicito de tool calling, function calling, agentes o modo thinking.

## Casos de uso

- Atencion al cliente en sueco: el modelo esta orientado al sueco y puede gestionar conversaciones multi-turno en ese idioma, un nicho con pocos modelos open source de calidad.
- Procesamiento de documentos en sueco: extraccion, resumen y clasificacion de textos administrativos o legales suecos, aprovechando el entrenamiento especifico en ese idioma.
- Razonamiento matematico y verificable: gracias al entrenamiento con RLVR/GRPO, puede emplearse en tareas donde la respuesta sea comprobable automaticamente.
- Asistente multimodal: la presencia de `mmproj` permite procesar imagenes junto con texto, util para descripcion de imagenes o extraccion de informacion de capturas.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M (17,6 GB) o Q3_K_M (13,8 GB) permiten ejecutar el modelo en GPUs de gama alta para consumo o en estaciones de trabajo con VRAM limitada.
- Investigacion en IA para lenguas nordicas: base para fine-tuning en sueco o para estudiar el comportamiento de modelos MoE entrenados con RLVR.
- Integracion en pipelines de inferencia locales con llama.cpp u Ollama para aplicaciones de privacidad (datos que no salen del equipo).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion):
  - Q2_K: ~11 GB + overhead de contexto.
  - Q3_K_M: ~13,8 GB.
  - Q4_K_M: ~17,6 GB.
  - Q5_K_M: ~20 GB.
  - Q6_K: ~23,6 GB.
  - Q8_0: ~27,9 GB.
  - Sumar ~0,4-0,7 GB si se usa el modulo multimodal `mmproj`.
- GPU recomendadas: para Q4_K_M, una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente; para Q8_0 se necesita una GPU de 32 GB o superior (A100 40 GB, H100, RTX 6000 Ada).
- Cabe en GPU de consumo: si, en cuantizaciones Q2_K a Q4_K_M en GPUs de 16-24 GB; las cuantizaciones Q5+ requieren 24 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; la version original (NVFP4) es para transformers/vLLM con soporte NVFP4.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de modelos comparables directos en la informacion proporcionada. Como referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| hemma-inkling-2-mini-v0.5 | ~26,1 B (MoE) | no disponible | Apache 2.0 | GGUF / NVFP4 |
| Alternativas MoE ~20-30 B | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion disponible modelos comparables de la misma categoria (MoE ~26 B orientado al sueco) con datos verificables.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al estar entrenado principalmente en sueco e ingles, el rendimiento en otros idiomas sera previsiblemente inferior.
- Riesgo de alucinacion: no cuantificado; como todo modelo de lenguaje, puede generar contenido incorrecto, especialmente fuera de sus idiomas de entrenamiento.
- Limitaciones de contexto: la longitud de contexto no esta documentada en la informacion disponible, lo que impide garantizar el rendimiento en tareas de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; revisar los terminos de la version original (`naiss-se/hemma-inkling-2-mini-v0.5`) por si hubiera condiciones adicionales.
- Caveat para produccion: las cuantizaciones Q2_K y Q3_K_S pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso en produccion. La informacion sobre parametros activos, contexto y benchmarks es escasa, por lo que se recomienda evaluar el modelo en el caso de uso concreto antes de desplegarlo.
- El repositorio ocupa 190,5 GB en total por incluir todas las cuantizaciones; descargar solo el archivo necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/hemma-inkling-2-mini-v0.5-GGUF
- Modelo base: https://huggingface.co/naiss-se/hemma-inkling-2-mini-v0.5
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/hemma-inkling-2-mini-v0.5-i1-GGUF
- Pagina de descarga del cuantizador: https://hf.tst.eu/model#hemma-inkling-2-mini-v0.5-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
