# 1bit-MONSTER/granite-4.1-3b-GGUF

## Resumen

`1bit-MONSTER/granite-4.1-3b-GGUF` es un repositorio espejo del cuantizado oficial Q4_K_M de IBM para el modelo `granite-4.1-3b`, publicado por el usuario 1bit-MONSTER. No se trata de un modelo nuevo ni de una cuantizacion propia: el autor declara explicitamente que re-aloja los bytes de `ibm-granite/granite-4.1-3b-GGUF` sin modificarlos, en la revision `ab4701481089b58a082ef63cc1cee738887293ff`. El interes del repositorio es que anade mediciones de rendimiento y de divergencia respecto al BF16 original, ademas de instrucciones para el motor de inferencia propio del autor.

El modelo subyacente es un transformer denso de aproximadamente 3.400 millones de parametros (3.402.836.480 exactos segun safetensors del modelo base), orientado a conversacion y tareas de lenguaje general. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

La relevancia practica de este repositorio es doble: por un lado, ofrece un GGUF Q4_K_M listo para consumir en hardware de consumo; por otro, incluye una advertencia de calidad relevante, ya que el propio autor mide un 84,2 % de coincidencia top-1 frente al BF16, por debajo de su umbral interno del 95 % para cuantizaciones recomendadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base IBM Granite 4.1) |
| Parametros totales | 3.402.836.480 (3,4 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico fichero incluido) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base `ibm-granite/granite-4.1-3b` de IBM, un transformer denso de 3,4 mil millones de parametros. Este repositorio no aporta informacion sobre la composicion del dataset de entrenamiento, el numero de tokens vistos, ni si hubo etapas de RLHF o DPO; esos detalles corresponden a la model card original de IBM, no incluida en la informacion disponible.

La unica innovacion tecnica documentada en este repositorio es de naturaleza operativa, no arquitectonica: el autor publica mediciones de divergencia (same top-1 y KLD medio) frente al BF16 del modelo base, realizadas sobre 16 fragmentos de 512 tokens de wikitext-2 en CPU el 2026-11-29. Tambien documenta throughput en su propio motor de inferencia (Vulkan sobre Strix Halo en 2026-09, backend posteriormente retirado), con pp512 de 2688 tok/s y tg128 de 74,5 tok/s.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` del repositorio indica uso previsto para dialogos multi-turno.
- Razonamiento y tareas de lenguaje general: capacidades heredadas del modelo base Granite 4.1 de IBM; el repositorio no detalla cuales estan soportadas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada (el campo de idiomas no esta relleno).
- Capacidades especiales (vision, audio, modo thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en hardware de consumo: el fichero Q4_K_M ocupa aproximadamente 2,1 GB, por lo que cabe en GPUs consumer con 4-6 GB de VRAM o incluso en CPU con llama.cpp, lo que permite prototipar asistentes conversacionales en portatiles.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye metricas de divergencia (84,2 % same top-1, KLD 0,1526) que permiten decidir si Q4_K_M es suficiente para una tarea o si conviene subir a Q8_0 o BF16.
- Chatbot local de bajo coste: con 3,4 B de parametros y licencia Apache 2.0, es adecuado para asistentes internos en entornos sin GPU dedicada, usando llama.cpp u Ollama.
- Pruebas de integracion con el motor 1bit: el repositorio documenta el comando `1bit serve -m granite-4.1-3b-Q4_K_M.gguf --device hrx`, util para validar el pipeline de inferencia del autor en GPUs HRX o Strix Halo.
- Generacion de texto en pipelines por lotes: el throughput medido (tg128 de 74,5 tok/s en Strix Halo con Vulkan) permite estimar costes de generacion en tareas de resumen o clasificacion a gran escala.
- Base para fine-tuning ligero o destilacion: al ser un modelo pequeno con licencia permisiva, sirve como punto de partida para adaptaciones de dominio, aunque para entrenamiento conviene partir del BF16 original en lugar del GGUF.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Same top-1 vs BF16 | 84,2 % | 16 x 512 tokens de wikitext-2, CPU, 2026-11-29 |
| KLD medio vs BF16 | 0,1526 | Mismo experimento |
| pp512 (prefill) | 2688 tok/s | Strix Halo, backend Vulkan (retirado), 2026-09 |
| tg128 (generacion) | 74,5 tok/s | Strix Halo, backend Vulkan (retirado), 2026-09 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores miden fidelidad de la cuantizacion y throughput, no capacidad del modelo.

## Requisitos de hardware

- VRAM estimada: el fichero Q4_K_M ocupa unos 2,1 GB; con overhead de contexto y cache KV, entre 3 y 5 GB segun longitud de contexto.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM; el autor documenta ejecucion en Strix Halo (GPU integrada AMD) y en la ruta HRX de su motor.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o equivalentes con 6 GB o mas; tambien en CPU pura con llama.cpp.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y el motor propietario `1bit serve` del autor con `--device hrx`. Compatibilidad con vLLM o TGI no esta confirmada para GGUF en la informacion disponible.
- Latencia y throughput: 2688 tok/s de prefill y 74,5 tok/s de generacion en Strix Halo con Vulkan (medicion de 2026-09, backend retirado). El autor indica que las cifras en la ruta HRX estan pendientes de re-medicion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| granite-4.1-3b-GGUF (este repo, Q4_K_M) | 3,4 B | no disponible | Apache 2.0 | GGUF | Espejo con metricas de divergencia; 84,2 % same top-1 |
| ibm-granite/granite-4.1-3b-GGUF (oficial) | 3,4 B | no disponible | Apache 2.0 | GGUF | Fuente original de los bytes; cuantizaciones oficiales de IBM |
| ibm-granite/granite-4.1-3b (BF16) | 3,4 B | no disponible | Apache 2.0 | safetensors | Referencia de calidad para las metricas de divergencia |

No se dispone de datos de benchmarks de calidad para establecer comparaciones de rendimiento con alternativas de la misma categoria (por ejemplo, Llama 3.2 3B o Qwen2.5 3B); la informacion proporcionada no los incluye.

## Limitaciones y advertencias

- Calidad de cuantizacion por debajo del umbral del autor: 84,2 % same top-1 y KLD 0,1526 frente al BF16, cuando su criterio para recomendar una cuantizacion es del 95 %. El propio autor sugiere usar Q8_0 o superior si se prioriza calidad.
- No es una cuantizacion propia: el autor re-aloja bytes de IBM sin modificarlos, por lo que cualquier problema del GGUF oficial se hereda.
- Metricas de rendimiento obsoletas: las cifras de throughput se midieron con un backend Vulkan que ya no existe en el motor; las cifras en la ruta HRX estan pendientes de re-medicion.
- Sesgos conocidos: no disponible en la informacion proporcionada; dependen del modelo base de IBM.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es un modelo de 3,4 B, con la tasa de error factico esperable en esa escala.
- Limitaciones de contexto e idioma: no disponible; el repositorio no declara ventana de contexto ni lista de idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin regalias, pero conviene revisar la model card original de IBM para condiciones adicionales de atribucion.
- Repositorio con muy poca traccion (247 descargas, 0 likes) y sin pipeline declarado; no hay garantia de mantenimiento ni de soporte.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/granite-4.1-3b-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-3b
- GGUF oficial de IBM: https://huggingface.co/ibm-granite/granite-4.1-3b-GGUF
- Motor de inferencia del autor: https://github.com/1bit-MONSTER/engine
- Familias del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del autor: https://huggingface.co/1bit-MONSTER#start-here
