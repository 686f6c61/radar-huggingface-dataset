# mobilint/Qwen2.5-0.5B-Instruct-aries-rb

## Resumen

Qwen2.5-0.5B-Instruct-aries-rb es una compilacion del modelo Qwen2.5-0.5B-Instruct optimizada por Mobilint para ejecutarse en su NPU aries-rb. El modelo original, desarrollado por Qwen (Alibaba), es un transformer causal de 0,5 mil millones de parametros orientado a generacion de texto y conversacion, con una ventana de contexto nativa de hasta 32.000 tokens en su version original.

Esta variante no es un modelo nuevo, sino una version cuantizada y compilada para hardware especifico: los pesos se transforman a formatos de baja precision (4 y 8 bits segun la proyeccion) y se acompanan de artefactos de ejecucion propietarios (`decoder.mxq`, `HF_RUNTIME_MANIFEST.json`) que permiten desplegar el modelo en el acelerador aries-rb mediante las librerias `transformers-mblt` y `vllm-mblt`. La evaluacion publicada mide la retencion de precision frente al modelo en punto flotante: un 93,68% en MMLU (0,4259 en NPU frente a 0,4546 en float).

La relevancia de este lanzamiento radica en que demuestra un flujo de cuantizacion y compilacion reproducible para llevar un LLM de tamano pequeno a un NPU dedicado, con artefactos de trazabilidad completos (hash SHA-256 por fichero, configuracion de compilacion efectiva y protocolo de evaluacion). Es util para quienes despliegan inferencia de bajo consumo en hardware edge o embebido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2, compilada para NPU aries-rb) |
| Parametros totales | 136.134.656 (metadatos del Hub) |
| Parametros activos | No es MoE |
| Longitud de contexto | maxSequenceLength 1024; maxCacheLength 16384; prefill cache lengths [4096, 8192, 12288] |
| Tipos de cuantizacion | Pesos 4 bits y 8 bits segun proyeccion; activaciones 8 y 16 bits (ver detalle) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (5,0 MB) y `decoder.mxq` (357,5 MB) para el runtime NPU |

Detalle de precision por proyeccion en la configuracion de compilacion efectiva:

| Proyeccion | Bits de peso | Bits de activacion |
|---|---|---|
| ffn.down | 4 | 16 |
| ffn.gate | 4 | 16 |
| ffn.up | 4 | 16 |
| head | 4 | 8 |
| key | 4 | 8 |
| output | 4 | 16 |
| query | 4 | 8 |
| router | 8 | 8 |
| value | 8 | 8 |

No existen sobreescrituras de precision por capa.

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-0.5B-Instruct, un transformer causal denso de aproximadamente 0,5 mil millones de parametros con atencion de tipo grouped-query y tokenizador BPE (vocabulario de 151.936 tokens en la familia Qwen2.5). El checkpoint exacto de partida es `Qwen/Qwen2.5-0.5B-Instruct@7ae557604adf67be50417f59c2c2f167def9a775`. La cuantizacion y compilacion se realizaron sobre una variante denominada `llm-s1024-c16k-cut3-all`, ejecutada en el run `20261219T051816Z-58029680`, utilizando el dataset de calibracion `mobilint/Qwen2.5-0.5B-Instruct_CalibrationDataset`.

En cuanto a la innovacion tecnica de esta variante, el despliegue usa un esquema de inferencia denominado `all` con tres modos de nucleo (`single`, `global4`, `global8`) compilados conjuntamente; `config.json` selecciona uno al cargar, por defecto `global8`. Los tamanos de chunk de prefill por modo son 128, 256 y 512 respectivamente, con tamano de lote de runtime fijado a 1 y `maxCoreDataLength` de 256. El repositorio incluye un `proxy_qwen2.py` que adapta la interfaz de Qwen2 al runtime de Mobilint. No se dispone de datos sobre el proceso de entrenamiento original (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles, con formato instruct (heredado de Qwen2.5-0.5B-Instruct).
- Razonamiento basico y tareas de respuesta a preguntas de opcion multiple (evaluado en MMLU con 5-shot).
- Capacidad multilingue muy limitada: la ficha declara unicamente `en` como idioma soportado, aunque el modelo base Qwen2.5 tiene cobertura multilingue que no esta garantizada tras la compilacion.
- No se documentan capacidades de tool calling, function calling, agentes, modos de razonamiento extendido, vision ni audio en la informacion proporcionada.
- Soporte de ejecucion via `transformers-mblt` y `vllm-mblt` con `trust_remote_code=True`.

## Casos de uso

- **Inferencia en edge con NPU dedicado**: el modelo esta compilado para el acelerador aries-rb de Mobilint, lo que permite ejecutar generacion de texto de 0,5B con lote 1 en un dispositivo de bajo consumo sin GPU x86. Es adecuado cuando el objetivo es reducir consumo energetico y latencia en hardware especifico.
- **Asistentes de texto locales en ingles**: con contexto efectivo de 1.024 tokens configurado por defecto (`maxSequenceLength`), sirve para responder preguntas cortas y mantener dialogos breves en aplicaciones embebidas (paneles de control, kioscos, dispositivos domesticos).
- **Clasificacion y extraccion de informacion**: la precision retenida en MMLU (93,68% respecto al float) sugiere que el modelo conserva capacidades de comprension y seleccion de respuestas sobre textos cortos, utilizables en tareas de etiquetado o triage de consultas.
- **Prototipado y validacion de pipelines de cuantizacion**: el repositorio expone el manifiesto, la configuracion de precision por proyeccion y los hashes SHA-256, lo que lo convierte en referencia reproducible para ingenieros que quieran validar su propio flujo de compilacion NPU.
- **Servicio de inferencia via vLLM-mblt**: la evaluacion se ejecuto con `vllm-mblt 0.11.0`, de modo que el modelo puede servirse en un endpoint interno compatible con la API de vLLM para integraciones de backend en ingles.
- **Benchmark de retencion de precision en hardware**: util para comparar el impacto de la cuantizacion mixta 4/8 bits en un checkpoint concreto frente a la version float (0,4259 frente a 0,4546 en MMLU).

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto de evaluacion | Muestras | Metrica | NPU | Float | Retencion |
|---|---|---|---|---|---|---|---|
| mmlu_validation | mmlu-validation-5shot-accuracy@1 | validation/all-1531 | 1531 | Acc | 0.4259 | 0.4546 | 93.68% |

Notas sobre la evaluacion: la celda de despliegue (`llm-s1024-c16k-cut3-all`) y la celda de batch (`llm-b16-s1024-c4k-cut3-global8`) se compilan desde el mismo NDE y producen salidas identicas bit a bit, por lo que comparten la puntuacion. El modelo en float se puntuo sobre el mismo conjunto, protocolo y seleccion de muestras. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **Acelerador objetivo**: NPU aries-rb de Mobilint, con inferencia en esquema `all` y lote de runtime 1.
- **VRAM estimada para inferencia en GPU**: no disponible en la informacion proporcionada. A modo orientativo por tamano de pesos (0,5B) cabria en GPUs consumer de 4-8 GB, pero no hay mediciones publicadas para esta compilacion.
- **GPU recomendadas**: no disponibles. El proposito del artefacto es ejecutar en NPU aries-rb, no en GPU.
- **Opciones de despliegue**: `transformers-mblt` (0.8.0 evaluado) o `vllm-mblt` (0.11.0 evaluado), ambos con `trust_remote_code=True`. No se documenta soporte de llama.cpp, Ollama ni TGI para este repositorio.
- **Latencia y throughput**: no disponibles. El repositorio solo indocumenta configuracion de compilacion (chunk de prefill por modo de nucleo, tamano de lote 1) sin cifras de rendimiento medidas.
- **Tamano del repositorio**: 6,4 GB en total, con `decoder.mxq` de 357,5 MB y `model.safetensors` de 544,5 MB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/Qwen2.5-0.5B-Instruct-aries-rb | ~0,5B (136M segun metadatos) | 1024 maxSequenceLength, cache hasta 16384 | en | Apache 2.0 | Hugging Face (815 descargas, 0 likes) |
| Qwen/Qwen2.5-0.5B-Instruct | ~0,5B | Hasta 32.000 tokens en la version original | Multilingue | Apache 2.0 | Hugging Face, upstream |
| Otras variantes cuantizadas de Qwen2.5-0.5B-Instruct (GGUF, AWQ, etc.) | ~0,5B | Depende del runtime | Multilingue | Apache 2.0 | Amplia disponibilidad en el Hub |

La principal diferencia frente al modelo original es el hardware objetivo: la version de Mobilint esta compilada para NPU aries-rb y no es portable a GPU sin reconstruir los artefactos. Frente a cuantizaciones GGUF/AWQ, esta variante ofrece trazabilidad de calibracion y evaluacion de retencion, a cambio de una dependencia fuerte de librerias propietarias (`transformers-mblt`, `vllm-mblt`).

## Limitaciones y advertencias

- **Idioma**: solo se declara ingles (`en`); no hay garantia de calidad en castellano ni en otros idiomas pese a las capacidades multilingues del modelo base.
- **Contexto reducido**: `maxSequenceLength` de 1024 frente a los 32.000 del Qwen2.5 original; las tareas que requieran contexto largo no estan soportadas en esta configuracion.
- **Riesgo de alucinacion**: inherente a un modelo de 0,5B parametros, agravado por la cuantizacion 4 bits en la mayoria de proyecciones (pierde un 6,32% de precision en MMLU respecto al float).
- **Vulnerabilidad del codigo remoto**: el uso requiere `trust_remote_code=True` y la instalacion de librerias de terceros (`transformers-mblt`, `vllm-mblt`), con los riesgos de seguridad que implica en produccion.
- **Dependencia de hardware**: sin NPU aries-rb, el modelo no es utilizable directamente mediante las rutas documentadas.
- **Licencia**: Apache 2.0, sin derechos adicionales otorgados por el repositorio; el aviso de licencia remite a la model card de Qwen.
- **Madurez del repositorio**: 815 descargas y 0 likes; ultima actualizacion el 2026-12-24 y creacion el 2025-12-09, sin evidencia de uso extendido en produccion.
- **Ausencia de datos de rendimiento**: no hay cifras de latencia, throughput ni consumo energetico publicadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/Qwen2.5-0.5B-Instruct-aries-rb
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Checkpoint exacto del base: `Qwen/Qwen2.5-0.5B-Instruct@7ae557604adf67be50417f59c2c2f167def9a775`
- Dataset de calibracion: https://huggingface.co/datasets/mobilint/Qwen2.5-0.5B-Instruct_CalibrationDataset/tree/14dbad3717b6d04a241474bc09ec5b754cbc091c
