# lmstudio-community/NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Mistral AI, distribuido en formato GGUF por lmstudio-community como parte del programa Community Model de LM Studio. El nombre indica una arquitectura con aproximadamente 95.000 millones de parametros totales y unos 7.000 millones activos por token (A7B), lo que lo situa en la categoria de modelos MoE de gran capacidad pero coste de inferencia reducido.

El repositorio contiene unicamente cuantizaciones GGUF generadas con llama.cpp a partir del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, con un total de 98.492.739.727 parametros segun los metadatos del Hub y un tamano de repositorio de 176,5 GB, lo que refleja multiples variantes de cuantizacion. Esta pensado para ejecutarse en LM Studio, llama.cpp y otros runtimes compatibles con GGUF, facilitando el despliegue local de un modelo MoE de gran escala.

La relevancia actual radica en que permite acceder a un modelo MoE de ~98B parametros con solo ~7B activos en hardware de consumo o estaciones de trabajo, algo impracticable con modelos densos del mismo tamano. No obstante, al tratarse de una version "Preview" y de un modelo comunitario sin model card tecnica detallada, la informacion disponible sobre entrenamiento, contexto y benchmarks es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer (inferido del sufijo A7B) |
| Parametros totales | 98.492.739.727 (~98,5B) |
| Parametros activos | ~7B (segun el sufijo A7B del nombre; no confirmado en model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (multiples variantes; cuantizaciones concretas no listadas en la informacion proporcionada) |
| Idiomas soportados | no disponible |
| Licencia | other (licencia personalizada del modelo base; terminos no detallados) |
| Formato de pesos | GGUF (generado con llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura es de tipo Mixture of Experts, segun se deduce del nombre del modelo (95B-A7B) y de los metadatos de parametros (~98,5B totales). En un MoE, cada token activa solo una fraccion de los expertos, de modo que el coste computacional por token se aproxima al de un modelo denso de ~7B mientras la capacidad total de parametros es de ~98B. No se dispone de informacion detallada sobre el numero de expertos, el mecanismo de enrutamiento, la dimension del modelo ni la atencion utilizada (estandar, GQA, sliding window, etc.).

Tampoco hay datos publicados en la informacion proporcionada sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO, ni innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). El repositorio es una conversion a GGUF del modelo base de Mistral AI, realizada por el equipo de LM Studio con llama.cpp; no incluye informacion de entrenamiento propia.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational` en el Hub).
- Razonamiento y generacion de codigo: capacidades esperables en un modelo Mistral de esta familia, aunque no confirmadas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no listados).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Compatibilidad con endpoints: etiqueta `endpoints_compatible`, lo que indica que puede servirse mediante APIs compatibles con OpenAI en LM Studio.

## Casos de uso

- Inferencia local en estacion de trabajo: al ser MoE con ~7B activos, puede ejecutarse en una GPU de consumo de gama alta (por ejemplo, RTX 4090 con 24 GB) usando cuantizaciones bajas, manteniendo la capacidad de un modelo de ~98B en tareas de generacion y razonamiento.
- Asistente de codigo en IDE: integrado via LM Studio o llama.cpp con API compatible OpenAI, sirve para autocompletado y explicacion de codigo en local sin enviar datos a la nube.
- Prototipado de agentes conversacionales: la etiqueta `conversational` y la compatibilidad con endpoints permiten montar chatbots multi-turno en entornos de desarrollo antes de pasar a produccion.
- Evaluacion comparativa de cuantizaciones GGUF: el repositorio con multiples variantes (176,5 GB en total) permite medir el impacto de la cuantizacion en calidad y velocidad para un MoE de ~98B.
- Procesamiento de documentos en local para entornos con requisitos de privacidad: al ejecutarse en hardware propio, evita el envio de datos sensibles a servicios externos.
- Investigacion sobre eficiencia de MoE: util como referencia practica para estudiar el rendimiento de un modelo con ~7B activos frente a modelos densos de tamano similar en tareas de generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta. Como referencia, un modelo de ~98,5B parametros en GGUF ocupa aproximadamente 2 GB por cada 1000 millones de parametros en FP16 (~197 GB), ~1 GB por cada 1000 millones en cuantizacion de 8 bits (~98 GB) y ~0,5-0,6 GB por cada 1000 millones en cuantizaciones de 4 bits (~50-60 GB). El repositorio completo ocupa 176,5 GB, lo que sugiere varias variantes de cuantizacion.
- GPU recomendadas: para cuantizaciones de 4 bits, se necesita un minimo de ~50-60 GB de VRAM, lo que exige configuraciones multi-GPU (por ejemplo, 2x RTX 4090, 2x A6000, A100 80 GB o H100 80 GB). Para cuantizaciones de 8 bits, ~98 GB, lo que requiere al menos 2x A100/H100 de 80 GB.
- GPU de consumo: no cabe en una unica RTX 4090 (24 GB) ni en GPUs de 32 GB en cuantizaciones estandar; seria necesario el offload parcial a RAM del sistema o configuraciones multi-GPU.
- Opciones de despliegue: LM Studio, llama.cpp, y cualquier runtime compatible con GGUF (Ollama, entre otros). La etiqueta `endpoints_compatible` indica soporte de API compatible con OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al tratarse de un MoE con ~7B activos, el throughput por token deberia ser sustancialmente mayor que el de un modelo denso de ~98B, pero no hay mediciones publicadas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (GGUF) | ~98,5B | ~7B | no disponible | other | GGUF en HF (lmstudio-community) |
| Modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview | ~98,5B | ~7B | no disponible | other | HF (mistralai) |
| Alternativas MoE comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Modelo en estado "Preview": no es una version final y puede contener comportamientos no pulidos o cambios en futuras revisiones.
- Model card muy escasa: no se documentan contexto, idiomas, datos de entrenamiento ni benchmarks, lo que dificulta evaluar su idoneidad para produccion.
- Licencia "other": los terminos exactos no estan detallados en la informacion proporcionada; es imprescindible revisar la licencia del modelo base de Mistral AI antes de cualquier uso comercial.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; sin benchmarks publicados no es posible cuantificarlo.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto e idioma: no disponibles; al no listarse idiomas soportados, no se puede garantizar un rendimiento multilingue.
- Requisitos de hardware elevados: incluso con ~7B activos, los ~98,5B de parametros totales exigen ~50-60 GB de VRAM en cuantizacion de 4 bits, lo que limita su despliegue a configuraciones multi-GPU o estaciones de trabajo.
- Es una cuantizacion comunitaria: la calidad puede variar respecto al modelo base original; se recomienda validar frente al modelo de Mistral AI antes de usarlo en produccion.
- Descargas y likes en el Hub: 0 descargas y 0 likes en el momento de la consulta, lo que indica un modelo muy reciente y sin validacion comunitaria extendida.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/lmstudio-community/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base en Hugging Face: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- LM Studio: https://lmstudio.ai
- Discord de LM Studio: https://discord.gg/aPQfnNkxGC
- llama.cpp: https://github.com/ggerganov/llama.cpp/
