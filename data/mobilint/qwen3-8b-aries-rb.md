# mobilint/Qwen3-8B-aries-rb

## Resumen

Qwen3-8B-aries-rb es un artefacto de despliegue publicado por Mobilint que contiene el modelo Qwen3-8B de Qwen compilado y cuantizado para la NPU aries-rb de Mobilint. No es un modelo entrenado desde cero ni un ajuste fino: el checkpoint base es Qwen/Qwen3-8B (commit b968826d9c46dd6066d109eabc6255188de91218) y el repositorio incluye los binarios que el runtime de Mobilint carga en el dispositivo, junto con los pesos en safetensors y el tokenizador.

El interes practico esta en que permite ejecutar un modelo de 8B en hardware de inferencia dedicado con cuantizacion mixta (4 y 8 bits segun la proyeccion) y con la fidelidad documentada frente al modelo en coma flotante: en mmlu_validation la retencion es del 97,96% (0,7204 en NPU frente a 0,7355 en float). El repositorio declara ademas dos celdas de compilacion equivalentes bit a bit, una para despliegue de un solo lote y otra para lotes de 16.

La relevancia es acotada pero clara: sirve para quien tenga una NPU aries-rb y quiera servir Qwen3-8B con transformers-mblt o vllm-mblt sin recompilar. Para el resto de usuarios, el modelo de referencia a utilizar es el Qwen3-8B original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B, compilado para NPU aries-rb) |
| Parametros totales | 8B en el modelo base; el archivo de pesos del repositorio suma 622.329.856 parametros segun metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | maxSequenceLength 1024; maxCacheLength 16384; caches de prefill en 4096, 8192 y 12288 |
| Tipos de cuantizacion | Mixta: 4 bits de peso en ffn.down, ffn.gate, ffn.up, head, key, output y query; 8 bits de peso en router y value. Activaciones de 16 bits en ffn.* y output, de 8 bits en head, key, query, router y value |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (heredada del modelo upstream, sin derechos adicionales) |
| Formato de pesos | safetensors (model.safetensors, 2,49 GB) y binario propietario decoder.mxq (4,14 GB) |

Otros datos de compilacion relevantes: variante `llm-s1024-c16k-cut3-all`, ejecucion `20261219T055720Z-08549df4`, maxCoreDataLength 256, batch de runtime 1, modos de nucleo `single`, `global4` y `global8` (por defecto `global8`), con tamano de chunk de prefill de 128, 256 y 512 respectivamente. Tamano total del repositorio: 36,8 GB.

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-8B, un transformer decoder-only de Qwen. Mobilint no aporta entrenamiento nuevo: el repositorio es una compilacion del checkpoint upstream con un dataset de calibracion propio (mobilint/Qwen3-8B_CalibrationDataset, commit b34c35ac9ed858cdd6f23426b802070433211d10) para fijar los rangos de cuantizacion.

La innovacion tecnica del artefacto es el esquema de cuantizacion por proyeccion: la mayoria de las matrices lineales se llevan a 4 bits de peso con activaciones de 16 bits, mientras que router y value mantienen 8 bits de peso y las proyecciones de atencion (query, key, head) usan activaciones de 8 bits. No hay sobrescritura de bits por capa. El paquete incluye `proxy_qwen3.py` y requiere `trust_remote_code=True`, ademas de las librerias `transformers-mblt` (evaluado con 0.8.0) y `vllm-mblt` (evaluado con 0.11.0).

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas del modelo base (la lista concreta de idiomas no esta documentada en el repositorio).
- Razonamiento y matematicas heredados de Qwen3-8B.
- Generacion de codigo, con el nivel de calidad del modelo base, sujeto a la perdida por cuantizacion.
- Modo de razonamiento de Qwen3 (etiquetas think) y modo sin razonamiento, segun el comportamiento del modelo upstream.
- Soporte de tool calling y function calling heredado del modelo base; no se documenta en este repositorio ninguna capa adicional de plantillas o validacion.
- Capacidades de agente y razonamiento multi-paso limitadas por la ventana efectiva de 1024 tokens de secuencia y 16384 de cache.
- No se documentan capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Inferencia en dispositivo con NPU aries-rb: despliegue de un asistente conversacional local sobre el hardware de Mobilint, cargando el modelo con `transformers-mblt` y `trust_remote_code=True`, sin necesidad de recompilar el grafo.
- Servicio de chat de baja concurrencia: con batch de runtime 1 y modo `global8`, es adecuado para un unico usuario o un flujo secuencial por dispositivo, no para servir a muchos clientes simultaneos.
- Clasificacion y extraccion de informacion en texto corto: con 1024 tokens de secuencia maxima, encaja en tareas de resumen de parrafos, extraccion de campos o respuesta a preguntas sobre documentos breves.
- Evaluacion comparativa de cuantizacion: el repositorio documenta la retencion frente a float (97,96% en MMLU 5-shot), lo que permite usarlo como referencia para medir el impacto de la cuantizacion mixta en tareas propias.
- Prototipado de pipelines con vLLM: la ruta `vllm-mblt` 0.11.0 permite integrar el modelo en un servidor compatible con la API de vLLM para pruebas de integracion antes de pasar a produccion en NPU.
- Generacion de codigo asistida en entornos sin GPU: al ejecutarse en una NPU de bajo consumo, es una alternativa para autocompletado y explicacion de fragmentos de codigo en estaciones de trabajo o dispositivos embebidos.
- Razonamiento de un solo turno con contexto medio: la cache de 16384 tokens permite conversaciones de varios turnos aunque la secuencia de entrada por peticion este limitada a 1024 tokens.

## Benchmarks y rendimiento

Unica metrica publicada en la model card, medida sobre el conjunto completo de validacion de MMLU con protocolo 5-shot y comparada con el modelo en coma flotante sobre el mismo conjunto y seleccion de muestras:

| Benchmark | Protocolo | Muestras | Metrica | NPU | Float | Retencion |
|---|---|---|---|---|---|---|
| mmlu_validation | mmlu-validation-5shot-accuracy@1 | 1531 | Accuracy | 0,7204 | 0,7355 | 97,96% |

La evaluacion se realizo sobre la celda `llm-b16-s1024-c4k-cut3-global8`, que segun el autor produce salidas identicas bit a bit a la celda de despliegue `llm-s1024-c16k-cut3-all`. No se publican resultados de HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint aries-rb. El repositorio no esta pensado para ejecutarse en GPU convencional sin recompilar.
- VRAM en GPU: no disponible. El artefacto incluye un binario `decoder.mxq` de 4,14 GB y un `model.safetensors` de 2,49 GB, pero no se documenta su uso en GPU.
- GPU recomendadas: no disponible para este artefacto. Para el modelo base Qwen3-8B en cuantizacion de 4 bits se suele requerir del orden de 6 a 8 GB de VRAM, dato no confirmado en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible para este repositorio; depende de la ruta de ejecucion que se elija (NPU frente a GPU).
- Opciones de despliegue: `transformers-mblt` 0.8.0 con `AutoModelForCausalLM` y `trust_remote_code=True`; `vllm-mblt` 0.11.0 con `LLM(...)`. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Solo se indica batch de runtime 1 y tamanos de chunk de prefill por modo de nucleo (128 en `single`, 256 en `global4`, 512 en `global8`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/Qwen3-8B-aries-rb | 8B (622M en el archivo de pesos del repo) | 1024 de secuencia, 16384 de cache | MMLU 5-shot: 0,7204 en NPU (retencion 97,96% frente a float) | apache-2.0 | Hugging Face, requiere `transformers-mblt` y NPU aries-rb |
| Qwen/Qwen3-8B | 8B | no disponible en esta ficha | MMLU 5-shot float: 0,7355 segun la evaluacion de Mobilint | apache-2.0 | Hugging Face, ejecutable en GPU |
| Otras compilaciones de Qwen3-8B para aceleradores | 8B | no disponible | no disponible | apache-2.0 (heredada) | no disponible |

La comparativa se limita al modelo base porque la informacion proporcionada no incluye datos de otras compilaciones ni de modelos alternativos de 8B.

## Limitaciones y advertencias

- Dependencia de hardware: el artefacto esta compilado exclusivamente para la NPU aries-rb. Sin ese dispositivo, el binario `decoder.mxq` no es utilizable.
- Dependencia de software propietario: requiere `transformers-mblt` y, para la ruta vLLM, `vllm-mblt`, ademas de `trust_remote_code=True`, lo que implica ejecutar codigo remoto del repositorio.
- Ventana de secuencia reducida: maxSequenceLength de 1024 tokens, muy por debajo del contexto nativo de Qwen3-8B. Las tareas que necesiten entradas largas no son viables en esta compilacion.
- Concurrencia limitada: batch de runtime 1 en la celda de despliegue; la celda de batch 16 existe pero con cache de 4096 y no es la configuracion por defecto.
- Perdida por cuantizacion: la retencion medida es del 97,96% en MMLU 5-shot, lo que implica una degradacion de en torno a 1,5 puntos porcentuales en esa tarea; el impacto en otras tareas no esta documentado.
- Idiomas no documentados: la model card no lista idiomas soportados, por lo que el comportamiento multilingue debe validarse antes de usarlo en produccion.
- Riesgo de alucinacion: no se documenta ninguna mitigacion especifica; el riesgo es el del modelo base Qwen3-8B.
- Licencia: apache-2.0 heredada del upstream; el repositorio no concede derechos adicionales y no se documentan restricciones de uso comercial mas alla de las de la licencia Apache 2.0.
- Sesgos: no se documenta ninguna evaluacion de sesgos ni de seguridad en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mobilint/Qwen3-8B-aries-rb
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Checkpoint upstream: https://huggingface.co/Qwen/Qwen3-8B/tree/b968826d9c46dd6066d109eabc6255188de91218
- Dataset de calibracion: https://huggingface.co/datasets/mobilint/Qwen3-8B_CalibrationDataset/tree/b34c35ac9ed858cdd6f23426b802070433211d10
- Licencia upstream: https://huggingface.co/Qwen/Qwen3-8B
