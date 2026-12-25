# mokou7891/Qwen4-35B-A3B-Agentic387-Heretic-PolyStrata-GGUF

## Resumen

Qwen4-35B-A3B-Agentic387-Heretic-PolyStrata-GGUF es una cuantizacion GGUF de un modelo de la familia Qwen4 con arquitectura Mixture of Experts (MoE), publicado por el usuario mokou7891. Deriva de la fusion de dos modelos de la comunidad: nerkyor/Qwen4-35B-A3B-Agentic387 (modelo base orientado a agentes) y UnderTides/Qwen4-35B-A3B-Heretic-LoRA (un adaptador LoRA destinado a reducir las tasas de rechazo, conocido en la comunidad como "desbloqueo" o jailbreak ligero). El resultado es un unico archivo GGUF autocontenido que incorpora correcciones de compatibilidad para el backend PolyStrata de KVMem.

El modelo tiene 35.000 millones de parametros totales con 3.000 millones activos por token (de ahi la nomenclatura A3B), lo que permite inferencia eficiente en GPU de consumo. La cuantizacion de origen es UD-IQ4_XS y el archivo pesa entre 31,54 GB (version sin LoRA) y 31,88 GB (version con Heretic fusionado a intensidad 1.0). El contexto configurado en las pruebas del autor alcanza 262.144 tokens, con soporte de MTP (multi-token prediction) integrado y capacidad de vision mediante un proyector multimodal separado.

Su relevancia radica en que ofrece una alternativa practica para despliegue local de un modelo MoE grande con contexto muy largo y capacidades agenticas, empaquetada para cargarse directamente en KVMem con el backend PolyStrata, sin necesidad de aplicar adaptadores por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), familia Qwen4 |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 262.144 tokens (configuracion de prueba del autor) |
| Tipos de cuantizacion | UD-IQ4_XS (origen); Q8_0 para KV cache en las pruebas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con PLE y MTP integrados en el archivo) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts de la familia Qwen4, con 35B parametros totales y 3B activos por token. El archivo GGUF conserva los componentes PLE y MTP (multi-token prediction) en un unico fichero, lo que permite decodificacion especulativa con el modelo como propio borrador sin necesidad de un modelo draft externo. La variante PolyStrata ha sido modificada para corregir la compatibilidad de carga: se eliminaron 912 tensores con una dimension singleton sobrante al final, segun la nota de compatibilidad de ywthegod, para ajustarse a la forma esperada por el backend PolyStrata de KVMem.

La version Heretic fusiona el adaptador UnderTides/Qwen4-35B-A3B-Heretic-LoRA a intensidad 1.0 (rango 3, alpha 3). De las 80 matrices objetivo, 49 tuvieron actualizacion no nula y se guardan en FP16; el resto conserva los datos originales del modelo base. El modelo base Agentic387 esta orientado a tareas agenticas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto y razonamiento general en un modelo MoE de 35B con 3B activos.
- Capacidades agenticas y de razonamiento multi-paso, heredadas del modelo base Agentic387.
- Decodificacion especulativa mediante MTP integrado, sin modelo borrador externo.
- Capacidad de vision con un proyector multimodal compatible (probado con mmproj-BF16.gguf).
- Contexto muy largo: configuracion de 262.144 tokens verificada en arranque y pruebas cortas.
- Version Heretic fusionada orientada a reducir rechazos en respuestas.
- No se dispone de informacion sobre soporte de tool calling, function calling ni capacidades multilingues especificas.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 262.144 tokens) gracias a su ventana extendida, lo que permite mantener historial completo de interacciones sin truncar.
- Generacion de codigo asistida en local: con 3B parametros activos y cuantizacion IQ4_XS, puede ejecutarse en GPU de consumo para autocompletado y generacion de codigo en entornos de desarrollo sin conexion.
- Agentes autonomos multi-paso: el modelo base Agentic387 esta orientado a tareas agenticas, y el soporte de MTP acelera la generacion en bucles de razonamiento iterativo.
- Analisis de documentos extensos: la ventana de 262.144 tokens permite procesar informes, contratos o bases de codigo completas en una sola pasada sin fragmentacion.
- Procesamiento de imagenes con texto: mediante el proyector multimodal (mmproj-BF16.gguf), puede realizar tareas de descripcion de imagenes o extraccion de informacion visual combinada con texto.
- Despliegue en estaciones de trabajo con GPU de consumo: la cuantizacion IQ4_XS y la arquitectura MoE permiten ejecutar el modelo en equipos con 8 GB de VRAM (verificado en RTX 4060 Laptop), facilitando prototipado local de aplicaciones agenticas.
- Investigacion sobre comportamiento de rechazo: la version Heretic fusionada permite estudiar el efecto de adaptadores LoRA de reduccion de rechazos en modelos MoE grandes, comparando con la version sin LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se han realizado evaluaciones de cambio de comportamiento ni de capacidad integral, y que las puntuaciones del modelo original solo aplican al modelo original.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF pesa 31,54 GB (sin LoRA) o 31,88 GB (con Heretic), por lo que la carga completa requiere al menos esa cantidad de memoria, ya sea en VRAM o en memoria del sistema con offloading.
- GPU recomendadas: no disponible en la informacion proporcionada. El autor verifico el arranque en una RTX 4060 Laptop con 8 GB de VRAM usando KVMem v0.20.poly2 y KV cache Q8_0, lo que implica offloading parcial o uso de memoria del sistema.
- Cabe en GPU de consumo: si, con cuantizacion IQ4_XS y gestion de memoria mediante KVMem; verificado en RTX 4060 Laptop 8 GB con contexto de 262.144 tokens configurado (solo pruebas cortas de arranque y reconocimiento de imagen).
- Opciones de despliegue: KVMem con backend PolyStrata (verificado por el autor). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible. El uso de MTP integrado sugiere aceleracion por decodificacion especulativa, pero no se proporcionan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Agentic387-Heretic-PolyStrata-GGUF (este) | 35B totales / 3B activos | 262.144 tokens (config. de prueba) | Apache 2.0 | GGUF en Hugging Face |
| nerkyor/Qwen4-35B-A3B-Agentic387 | 35B totales / 3B activos | no disponible | no disponible | GGUF en Hugging Face |
| UnderTides/Qwen4-35B-A3B-Heretic-LoRA | Adaptador LoRA (rango 3, alpha 3) | no disponible | no disponible | GGUF en Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes ni con modelos de otras familias, ya que el autor no ha publicado benchmarks.

## Limitaciones y advertencias

- No se han realizado evaluaciones de cambio de comportamiento ni de capacidad integral tras la fusion del LoRA Heretic; el efecto real sobre la tasa de rechazo varia segun modelo, cuantizacion y prompt, y no ha sido medido por el autor.
- Las pruebas del autor se limitaron a arranque, una pregunta aritmetica corta y reconocimiento de una imagen simple; no se ha verificado el funcionamiento a longitud completa de contexto (262.144 tokens).
- La cuantizacion IQ4_XS introduce perdida de precision respecto al modelo en FP16/BF16; el impacto en calidad no esta cuantificado.
- El modelo es una modificacion comunitaria no oficial de Qwen4; no hay garantia de soporte ni mantenimiento.
- El uso de la version Heretic (reduccion de rechazos) puede tener implicaciones eticas y legales segun el caso de uso; se recomienda evaluar el cumplimiento normativo antes de desplegarlo en produccion.
- No se dispone de informacion sobre sesgos, idiomas soportados ni restricciones adicionales de licencia mas alla de Apache 2.0.
- La carga requiere KVMem con backend PolyStrata; no se documenta compatibilidad con otros runtimes GGUF.
- El reconocimiento de imagenes requiere un proyector multimodal compatible externo (mmproj-BF16.gguf), no incluido en el archivo principal.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mokou7891/Qwen4-35B-A3B-Agentic387-Heretic-PolyStrata-GGUF
- Modelo base Agentic387: https://huggingface.co/nerkyor/Qwen4-35B-A3B-Agentic387
- Directorio GGUF del modelo base: https://huggingface.co/nerkyor/Qwen4-35B-A3B-Agentic387/tree/main/GGUF
- Discusion sobre compatibilidad Strata: https://huggingface.co/nerkyor/Qwen4-35B-A3B-Agentic387/discussions/2
- Adaptador Heretic LoRA: https://huggingface.co/UnderTides/Qwen4-35B-A3B-Heretic-LoRA
