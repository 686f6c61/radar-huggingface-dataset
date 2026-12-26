# jdugi5/Qwen3.8-2.4T-A95B

## Resumen

Qwen3.8-2.4T-A95B es un modelo de lenguaje causal de tipo Mixture of Experts (MoE) con 2,4 billones de parametros totales y 95.000 millones activos, publicado por Qwen (Alibaba) en el repositorio de terceros `jdugi5`. Supone la primera vez que la familia Qwen3.8 libera pesos abiertos de una clase equivalente a los modelos Qwen-Max, segun indica la model card. Construido sobre la base arquitectonica de Qwen3.5, incorpora un diseno hibrido que combina capas Gated DeltaNet (atencion lineal) con capas Gated Attention clasica, intercaladas con bloques MoE.

El modelo esta orientado a tareas de codigo, trabajo profesional, investigacion y agentes de largo horizonte, con una ventana de contexto nativa de 262.144 tokens ampliable hasta 1.010.000. Su relevancia actual radica en que traslada capacidades de modelos propietarios de clase Max a un paquete de pesos descargable compatible con vLLM, SGLang y TokenSpeed, aunque con un tamano de repositorio de 4.892 GB que lo situa fuera del alcance de infraestructura convencional. La model card destaca tambien control flexible del razonamiento (parametro `reasoning_effort`) y preservacion del contexto de razonamiento en mensajes historicos (`preserve_thinking`), asi como Multi-Token Prediction entrenado en varios pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM hibrido MoE: 23 x (3 x (Gated DeltaNet -> MoE) -> 1 x (Gated Attention -> MoE)), 92 capas |
| Parametros totales | 2.446.182.725.504 (2,4T) |
| Parametros activos | 95B (10 expertos enrutados + 1 compartido de 512 totales) |
| Longitud de contexto | 262.144 tokens nativo; extensible hasta 1.010.000 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | `other` / `qwen3.8-max` (enlace LICENSE en el repo) |
| Formato de pesos | safetensors (formato Hugging Face Transformers) |

Detalles adicionales de dimensiones: hidden dimension 8192, token embedding 248.320 (padded), LM output 248.320 (padded), expert intermediate dimension 2048. En Gated DeltaNet: 128 cabezas de atencion lineal para V y 16 para QK, head dimension 128. En Gated Attention: 64 cabezas para Q y 4 para KV, head dimension 256, Rotary Position Embedding de dimension 64. Incluye MTP (Multi-Token Prediction) entrenado con multiples pasos.

## Arquitectura y entrenamiento

La arquitectura es un transformer hibrido con atencion lineal y atencion cuadratica intercaladas, agrupadas en 23 bloques de repeticion de patron `Gated DeltaNet -> MoE` (tres repeticiones) y `Gated Attention -> MoE` (una), sumando 92 capas. El bloque MoE emplea 512 expertos con 10 enrutados y 1 compartido activados por token, y dimension intermedia de experto 2048. Este diseno reduce el coste de atencion en secuencias muy largas (la rama Gated DeltaNet opera con 16 cabezas QK y 128 de V en dimension 128) mientras mantiene una rama de atencion clasica con 4 cabezas KV en dimension 256 y RoPE de 64 dimensiones. La modularizacion 3:1 entre atencion lineal y atencion completa es coherente con el contexto nativo de 262.144 tokens y la extension a 1 millon.

El entrenamiento cubre pretraining y post-training, segun la model card. Se menciona explicitamente entrenamiento de MTP en multiples pasos, que habilita decodificacion especulativa propia del modelo. No se publican en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas concretas de RLHF o DPO; la model card se limita a indicar "Pre-training & Post-training" y la existencia de mejoras en tareas agénticas y de ejecucion.

## Capacidades

- Generacion de texto conversacional en formato instruct (tag `conversational`), mediante plantilla de chat propia de la familia Qwen.
- Razonamiento con profundidad configurable mediante el parametro `reasoning_effort`, expuesto como control de esfuerzo de razonamiento.
- Retencion de contexto de razonamiento de mensajes historicos con el flag `preserve_thinking`, util para agentes con memoria de traza de razonamiento.
- Ejecucion de tareas agénticas multi-paso con planificacion autonoma y procesamiento de retroalimentacion del entorno, segun la model card.
- Capacidades de codigo (pipeline `text-generation`, uso en tareas de tipo agentes de codigo).
- Compatibilidad declarada con harnesses y herramientas de desarrollo populares, lo que facilita su integracion en entornos de programacion agéntica.
- Multi-Token Prediction (MTP) entrenado en multiples pasos: soporta decodificacion especulativa nativa.
- Compatibilidad de endpoints (`endpoints_compatible` en tags del Hub), orientado a despliegue como servicio de inferencia compatible con la API de chat.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision: no disponible en los pesos abiertos; segun la model card, la entrada de vision corresponde a la variante Qwen3.8-Max en servicio gestionado.

## Casos de uso

- Diagnostico y correccion automatizada de codigo en repositorios grandes: el modelo puede recibir ficheros y el historial de CI en la misma ventana de contexto (262.144 tokens nativos, ampliables a 1M) y proponer parches coherentes con el entorno, aprovechando la informacion del benchmark SWE-bench Pro en la model card.
- Agentes de terminal o pipeline de desarrollo: con un harness compatible, el modelo puede ejecutar tareas de multiple paso con planificacion autonoma y consume los resultados de comandos o compilaciones (Terminal Bench 2.1 en la model card). La combinacion de `reasoning_effort` y `preserve_thinking` permite mantener trazas de razonamiento entre turnos.
- Investigacion documental de gran volumen: con la extension a 1 millon de tokens, cabe en contexto documentacion tecnica extensa (manuales, contratos, codigo concatenado) sin fragmentacion externa; util para extraccion y sintesis con trazabilidad.
- Orquestacion multi-agente en servidores vLLM o SGLang: el modelo puede actuar como plano de control de otros agentes, delegar subtareas y consolidar resultados, gracias a la compatibilidad con los frameworks de servidor mencionados en la model card.
- Sistemas internos de asistente de programacion para equipos enterprise: desplegado tras endpoint compatible, sustituye al uso de API de modelos Max propietarios manteniendo capacidades de codigo, siempre que exista la infraestructura (multinodo GPU con decenas de TB de VRAM recomendable).
- Evaluacion y benchmarking de decodificacion especulativa: al venir con MTP entrenado, sirve como modelo de referencia para medir ganancias de throughput en infraestructuras vLLM/SGLang con speculative decoding.
- Investigacion sobre arquitecturas hibridas atencion lineal/cuadratica: el patron 3:1 Gated DeltaNet/Gated Attention y el bloque MoE de 512 expertos son un objeto de estudio empirico para comparar con alternativas como DeepSeek o Mixtral en tareas largas.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor y comparan Qwen3.8-Max (version gestionada basada en Qwen3.8-2.4T-A95B) con modelos de terceros; no se publican resultados en la model card para los pesos abiertos de forma separada.

| Benchmark | Opus 4.8 | Fable 5 | GPT 5.6 Sol (max) | Qwen3.7-Max | Qwen3.8-Max |
|---|---|---|---|---|---|
| Terminal Bench 2.1 | 84,6 | 84,6 | 88,8 | 74,5 | 86,6 |
| SWE-bench Pro | 69,2 | 80,0 | 64,6 | 60,6 | (valor no visible en el extracto) |

La informacion disponible solo muestra dos filas; la segunda fila esta truncada y el valor correspondiente a Qwen3.8-Max no aparece en el fragmento. No se detallan MMLU, HumanEval, GSM8K ni otros benchmarks en los datos proporcionados.

## Requisitos de hardware

- VRAM para inferencia: con 2,4T de parametros totales, la carga en BF16 requiere aproximadamente 4,8 TB de pesos (4.892 GB de repo), mas KV cache y estado de atencion lineal. Aun con FP8 o cuantizaciones 4-bit, el peso seguia en el orden de centenares de GB, por lo que no cabe en GPU o nodos convencionales.
- GPU recomendadas: despliegue distribuido en clústeres multi-GPU/multi-nodo (de referencia, H100/H200/B200 en paralelismo de tensor y pipeline). No se indica configuracion exacta en la model card; el extracto no especifica numero minimo de GPUs ni topologias.
- GPU de consumidor: no viable por tamano del modelo, incluso con cuantizacion agresiva.
- Opciones de despliegue: vLLM, SGLang, TokenSpeed, segun la model card. No se menciona soporte explicito de llama.cpp, Ollama o TGI en el extracto disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento (referencia model card) | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| Qwen3.8-2.4T-A95B | 2,4T / 95B | 262.144 nativo; 1,01M extensible | Terminal Bench 2.1: 86,6 en la variante Max | qwen3.8-max (other) | Abierta en Hugging Face |
| Qwen3.7-Max | no disponible | no disponible | Terminal Bench 2.1: 74,5; SWE-bench Pro: 60,6 | propietaria (servicio Max) | no disponible en abierto |
| Opus 4.8 | no disponible | no disponible | Terminal Bench 2.1: 84,6; SWE-bench Pro: 69,2 | propietaria | no disponible |
| Fable 5 | no disponible | no disponible | Terminal Bench 2.1: 84,6; SWE-bench Pro: 80,0 | propietaria | no disponible |

La comparativa solo cubre los modelos presentes en la tabla de benchmarks de la model card. No se dispone de modelos abiertos alternativos con parametros y benchmarks verificables en la informacion proporcionada; por tanto, los datos de parametros y contexto de los modelos comparados se marcan como no disponibles.

## Limitaciones y advertencias

- La model card distingue explicitamente entre los pesos abiertos y la version gestionada Qwen3.8-Max: las capacidades de vision y el contexto de 1M por defecto, ademas de herramientas oficiales integradas, solo se anuncian para el servicio gestionado. Los pesos abiertos llegan con 262.144 tokens nativos y sin entrada de vision documentada.
- Licencia `other` con nombre `qwen3.8-max`: es necesario revisar el fichero LICENSE del repositorio antes de uso comercial. No se ha podido verificar si se permite explotacion comercial sin restricciones.
- El repositorio esta alojado en la cuenta `jdugi5` (no en la cuenta oficial de Qwen), con 0 descargas y 0 likes en el momento de la consulta, lo que impide verificar la procedencia y la integridad de los pesos frente a los publicados por el desarrollador original.
- Tamano de repo de 4.892,4 GB: descarga costosa en ancho de banda y almacenamiento; requiere planificacion de infraestructura antes de intentar su uso.
- Riesgo de alucinacion inherente a modelos de esta clase; no se documentan tasas de alucinacion ni filtros de seguridad en la informacion disponible.
- Idiomas soportados no disponibles: no se puede garantizar calidad en castellano ni en otras lenguas distintas del ingles o el chino sin evaluacion adicional.
- Benchmarks parcialmente truncados: la fila SWE-bench Pro no incluye el valor de Qwen3.8-Max en el extracto recibido, por lo que no se puede afirmar el resultado del modelo abierto en esa tarea.
- Sesgos conocidos y evaluaciones de seguridad: no disponibles.
- El contexto de 1 millon de tokens es una extension declarada, no un valor nativo verificado en los pesos abiertos; su comportamiento efectivo a esa longitud no se documenta en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jdugi5/Qwen3.8-2.4T-A95B
- Fichero de licencia en el repo: https://huggingface.co/jdugi5/Qwen3.8-2.4T-A95B/blob/main/LICENSE
- Blog de Qwen3.8-Max: https://qwen.ai/blog?id=qwen3.8
- Qwen Studio (chat): https://chat.qwen.ai/?models=qwen3.8-max
- Qwen Cloud / overview Qwen3.8-Max: https://www.qwencloud.com/models/qwen3.8-max
- Qwen Cloud (servicio): https://www.qwencloud.com
