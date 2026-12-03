# liodon-ai/I-Deleted-Linux-ZeroApp-2B-imatrix-GGUF

## Resumen

I-Deleted-Linux-ZeroApp-2B-imatrix-GGUF es una coleccion de cuantizaciones GGUF del modelo base alesha-pro/I-Deleted-Linux-ZeroApp-2B, un modelo de lenguaje de aproximadamente 2.516 millones de parametros (2B) orientado a generacion de texto conversacional. La publica liodon-ai (Liodon AI), un perfil que se dedica a producir cuantizaciones optimizadas con la tecnica iMatrix para su uso en entornos locales. No se trata de un modelo original, sino de una distribucion de pesos comprimidos pensada para ejecutarse en hardware de consumo mediante llama.cpp, Ollama, LM Studio o Jan.

El interes practico de esta publicacion es que reduce el modelo a ficheros de entre 0,97 GB y 2,68 GB segun la cuantizacion, con lo que un transformer de 2B puede correr en GPUs consumer modestas o incluso en CPU. La cuantizacion iMatrix anade una capa de calibracion sobre WikiText-103 (2 millones de tokens) para preservar la coherencia en regimenes sub-4-bit, donde la cuantizacion estandar degrada mas la calidad.

La relevancia es limitada pero clara para el publico de blog: es un ejemplo de como empaquetar un modelo pequeno para inferencia local, con tabla de quants, instrucciones de arranque rapido para llama.cpp y Ollama, y una licencia "other" que hay que revisar antes de usarlo en produccion. La informacion sobre el modelo base (arquitectura, datos de entrenamiento, benchmarks) no esta disponible en la ficha proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base es un transformer de tipo llama, segun el tag "llama") |
| Parametros totales | 2.516.756.480 (~2,5B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_M, IQ3_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La ficha no documenta la arquitectura del modelo base alesha-pro/I-Deleted-Linux-ZeroApp-2B. El tag "llama" sugiere una familia de transformer decoder-only, pero no se confirma en la informacion disponible. Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

Lo que si se documenta es el proceso de cuantizacion: Liodon AI aplica cuantizacion con iMatrix, un metodo que ejecuta 128 fragmentos de calibracion a traves del modelo en precision completa para identificar que pesos son mas sensibles, y asigna mas precision a esos pesos. La calibracion usa 2 millones de tokens de WikiText-103. Segun el autor, esto mejora la coherencia y el seguimiento de instrucciones en Q2, Q3 y Q4 manteniendo el mismo tamano de fichero. Se ofrece tambien una variante sin iMatrix en liodon-ai/I-Deleted-Linux-ZeroApp-2B-GGUF.

## Capacidades

- Generacion de texto conversacional (pipeline_tag: text-generation, tag "conversational").
- Inferencia local en llama.cpp, Ollama, LM Studio y Jan.
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Capacidades de razonamiento, codigo, matematicas, vision o audio: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Prototipado local de chatbots: al pesar entre 0,97 GB y 2,68 GB, el modelo se puede cargar en un portatil con GPU integrada o CPU para iterar sobre prompts y flujos conversacionales sin depender de la nube.
- Pruebas de pipelines RAG en maquinas de desarrollo: usar Q4_K_M (~1,56 GB, ~2 GB de VRAM) como modelo de sustitucion barato para validar la logica de recuperacion antes de pasar a un modelo mayor en produccion.
- Evaluacion de tecnicas de cuantizacion: comparar IQ2_M, IQ3_M, IQ4_XS y Q4_K_M sobre el mismo modelo permite medir la perdida de calidad por bit en tareas concretas del usuario, algo util para decidir el quant definitivo.
- Despliegue en dispositivos con recursos muy limitados: IQ2_M (~1 GB de VRAM) permite ejecutar un 2B en equipos con poca memoria, util para demos offline o entornos embebidos.
- Generacion de texto asistida en herramientas de escritorio: integracion via LM Studio o Jan para autocompletado, resumen o reescritura en local, sin enviar datos a terceros.
- Base para fine-tuning ligero o experimentacion: al ser un modelo de 2,5B con pesos GGUF y safetensors disponibles en el modelo base, sirve como punto de partida para experimentos de adaptacion de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye tamanos de fichero y estimaciones de VRAM por cuantizacion; no hay MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada por cuantizacion (segun la model card):
  - IQ2_M: ~1 GB (fichero 0,97 GB).
  - IQ3_M: ~1 GB (fichero 1,23 GB).
  - IQ4_XS: ~2 GB (fichero 1,42 GB).
  - Q4_K_M: ~2 GB (fichero 1,56 GB, recomendado).
  - Q5_K_M: ~2 GB (fichero 1,81 GB).
  - Q6_K: ~2 GB (fichero 2,07 GB).
  - Q8_0: ~3 GB (fichero 2,68 GB).
- GPU recomendadas: no especificadas. Por tamano, cualquier GPU consumer con 2-3 GB de VRAM libre es suficiente para Q4_K_M o Q5_K_M; Q8_0 requiere unos 3 GB.
- Cabe en GPU consumer: si, en practicamente cualquier GPU dedicada moderna (GTX 1650, RTX 3050, RTX 4060, etc.) y en muchas iGPU con memoria compartida suficiente.
- Opciones de despliegue: llama.cpp (llama-cli), Ollama, LM Studio, Jan. Compatible con endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni de modelos comparables de la misma categoria, por lo que no es posible establecer una comparativa rigurosa con alternativas de 2B.

## Limitaciones y advertencias

- La licencia es "other": hay que consultar los terminos del modelo base alesha-pro/I-Deleted-Linux-ZeroApp-2B antes de cualquier uso comercial. No se especifica si permite uso comercial.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad del modelo base.
- Riesgo de alucinacion: no cuantificado; en un modelo de 2,5B es esperable un riesgo alto en tareas factuales, aunque no hay datos que lo confirmen.
- Las cuantizaciones sub-4-bit (IQ2_M, IQ3_M) degradan la calidad respecto a Q4_K_M o superiores; la model card no aporta metricas de esa degradacion.
- No se documentan idiomas soportados ni longitud de contexto, lo que impide garantizar un comportamiento multilingue o conversaciones largas.
- El nombre del modelo ("I-Deleted-Linux-ZeroApp") y la falta de documentacion del autor original no aportan informacion sobre su proposito real; conviene validar el comportamiento antes de integrarlo.
- La fecha de creacion del repo (2026-11-30) es posterior a la fecha actual de referencia habitual; verificar la vigencia y procedencia del artefacto antes de desplegarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/liodon-ai/I-Deleted-Linux-ZeroApp-2B-imatrix-GGUF
- Modelo base: https://huggingface.co/alesha-pro/I-Deleted-Linux-ZeroApp-2B
- Variante sin iMatrix: https://huggingface.co/liodon-ai/I-Deleted-Linux-ZeroApp-2B-GGUF
- Perfil del cuantizador: https://huggingface.co/liodon-ai
- Dataset de calibracion: https://huggingface.co/datasets/wikitext
- llama.cpp: no disponible en la informacion proporcionada
- Ollama: no disponible en la informacion proporcionada
