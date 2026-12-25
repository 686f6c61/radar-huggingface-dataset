# mobilint/Qwen3-1.7B-aries-rb

## Resumen

Qwen3-1.7B-aries-rb es una compilacion del modelo Qwen3-1.7B de Qwen (Alibaba) preparada por Mobilint para su acelerador NPU aries-rb. No se trata de un modelo entrenado desde cero, sino de un artefacto de despliegue que empaqueta los pesos cuantizados y compilados junto con el runtime necesario para ejecutar la inferencia sobre ese hardware concreto, a traves de las librerias `transformers-mblt` y `vllm-mblt`.

El checkpoint base Qwen3-1.7B es un transformer decoder-only de aproximadamente 1.700 millones de parametros con contexto nativo de 32K tokens y modo de razonamiento configurable. Esta variante limita la longitud maxima de secuencia a 1.024 tokens y la cache hasta 16.384 tokens, priorizando la ejecucion determinista y el rendimiento en un NPU de bajo consumo frente a la flexibilidad de una GPU generica.

Su relevancia radica en que permite desplegar un LLM moderno en silicio especializado de borde con cuantizacion mixta de 4 y 8 bits por proyeccion y una retencion de precision declarada del 96,56 % en MMLU frente al modelo en coma flotante. Para desarrolladores que evaluan alternativas de inferencia on-device, es un ejemplo documentado de pipeline de compilacion NPU con trazabilidad completa de calibracion y versiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, denso, con proyecciones Q/K/V, gate/up/down y router (base Qwen3-1.7B) |
| Parametros totales | Aproximadamente 1.700 millones en el modelo base; 311.164.928 parametros reportados en metadatos del Hub para los pesos del repo |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens de secuencia maxima (`maxSequenceLength`); cache maxima de 16.384 tokens (`maxCacheLength`); longitudes de cache de prefill 4.096 / 8.192 / 12.288 |
| Tipos de cuantizacion | Mixta compilada: pesos de 4 bits en ffn.down, ffn.gate, ffn.up, head, key, output, query; pesos de 8 bits en router y value; activaciones de 16 bits en ffn y output y de 8 bits en head, key, query, router y value; sin override por capa |
| Idiomas soportados | No disponible en los metadatos del repositorio (el modelo base Qwen3 soporta multitud de idiomas) |
| Licencia | Apache 2.0 (heredada del modelo base, sin derechos adicionales) |
| Formato de pesos | `model.safetensors` (1,24 GB) y `decoder.mxq` (1,05 GB) para el runtime del NPU; tokenizer en `tokenizer.json`, `vocab.json` y `merges.txt`; manifiesto `HF_RUNTIME_MANIFEST.json` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-1.7B: un transformer decoder-only denso con atencion por query, key y value separadas, capas feed-forward con compuerta y un router auxiliar. El repositorio no documenta el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO); esa informacion corresponde a la model card upstream de Qwen, no incluida en esta ficha.

Lo especifico de este artefacto es el proceso de compilacion para el NPU aries-rb. El modelo se calibro con el dataset `mobilint/Qwen3-1.7B_CalibrationDataset` y se compilo en la variante `llm-s1024-c16k-cut3-all`, ejecucion `20261219T052223Z-1f8824e9`. La inferencia se esquematiza como `all`, con tamano de lote de runtime 1 y tres modos de nucleo compilados (`single`, `global4` y `global8`, seleccionables en `config.json` y con `global8` por defecto), con tamanos de bloque de prefill de 128, 256 y 512 tokens respectivamente. La cuantizacion es mixta por proyeccion: 4 bits para la mayoria de matrices de pesos y 8 bits para router y value, con activaciones de 8 o 16 bits segun la proyeccion.

## Capacidades

- Generacion de texto conversacional en un solo turno o en varios, con `pipeline_tag: text-generation` y etiqueta `conversational`.
- Razonamiento y resolucion de problemas del modelo base Qwen3-1.7B, incluyendo modo de razonamiento; el repo no documenta configuracion explicita de las etiquetas think en este artefacto.
- Generacion de codigo y matematicas heredada del checkpoint base.
- Ejecucion determinista en el NPU aries-rb: las celdas de despliegue y de evaluacion se declaran bit-exact entre si.
- Soporte de tool calling y function calling: no documentado en la informacion disponible para esta variante.
- Soporte de agentes multi-paso: no documentado.
- Capacidades multilingues: no documentadas en los metadatos; dependen del modelo base.
- Capacidades de vision o audio: no disponibles (modelo exclusivamente de texto).
- Compatibilidad con `transformers-mblt` 0.8.0 y `vllm-mblt` 0.11.0.

## Casos de uso

- Asistentes conversacionales on-device en dispositivos con NPU aries-rb: el modelo cabe en el runtime de un solo acelerador con lote 1 y un peso compilado de aproximadamente 1,05 GB, adecuado para asistentes embebidos que requieren baja latencia y consumo contenido.
- Procesamiento de documentos cortos en el borde: con 1.024 tokens de secuencia maxima se pueden resumir notas, correos, titulares o fichas de producto sin enviar datos a la nube.
- Clasificacion y extraccion de informacion estructurada en pipelines embebidos: usando el modelo con prompts plantilla y `vllm-mblt` se pueden generar campos JSON o etiquetas a partir de fragmentos cortos, aprovechando la cuantizacion de 4 bits para reducir memoria.
- Prototipado de aplicaciones de IA en hardware Mobilint: la trazabilidad de versiones (checkpoint upstream `70d244cc...`, transformers-mblt 0.8.0, vllm-mblt 0.11.0) permite reproducir resultados y validar regresiones de precision frente al modelo en coma flotante.
- Evaluacion comparativa de cuantizacion NPU frente a GPU: el repositorio publica la retencion de precision (96,56 % en MMLU) frente al modelo flotante, util para decidir si la perdida es aceptable en una aplicacion concreta.
- Sistemas de generacion de texto en entornos con restricciones termicas o de espacio: al compilar para un NPU dedicado con modos `single`, `global4` y `global8`, se puede elegir el equilibrio entre rendimiento y uso de nucleos segun la carga.
- Pruebas de integracion de modelos Qwen3 en servidores de inferencia basados en vLLM, usando el backend `vllm-mblt` como sustituto del backend CUDA en entornos sin GPU.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto de evaluacion | Muestras | Metrica | NPU | Float | Retencion |
|---|---|---|---|---|---|---|---|
| mmlu_validation | mmlu_validation/mmlu-validation-5shot-accuracy@1 | mmlu_validation/validation/all-1531 | 1531 | Accuracy | 0,5676 | 0,5879 | 96,56 % |

La evaluacion se midio en la celda `llm-b16-s1024-c4k-cut3-global8`, compilada desde el mismo NDE que la celda de despliegue `llm-s1024-c16k-cut3-all` y con salidas bit-exact, por lo que ambas comparten la puntuacion. No se publican otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria del acelerador: el peso compilado `decoder.mxq` ocupa 1.053.709.499 bytes (aproximadamente 1,05 GB); el `model.safetensors` ocupa 1.244.659.848 bytes (aproximadamente 1,24 GB). El repositorio completo ocupa 16,9 GB, aunque la mayor parte corresponde a ficheros auxiliares y tokenizer.
- GPU recomendadas: el artefacto esta compilado exclusivamente para el NPU Mobilint aries-rb; no se documenta ejecucion en A100, H100, RTX 4090 ni otras GPU sin recompilar o usar el modelo base original.
- Cabida en GPU de consumo: no aplica a este artefacto compilado; el modelo base Qwen3-1.7B en cuantizacion de 4 bits si cabria en GPU de consumo, pero esta variante no esta pensada para ello.
- Opciones de despliegue: `transformers-mblt` 0.8.0 con `AutoModelForCausalLM` y `trust_remote_code=True`, o `vllm-mblt` 0.11.0 con `LLM(model=..., trust_remote_code=True)`.
- Configuracion de runtime: lote 1, `maxSequenceLength` 1024, `maxCacheLength` 16384, `maxCoreDataLength` 256; modos de nucleo `single`, `global4` y `global8` con bloques de prefill de 128, 256 y 512 tokens.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad | Rendimiento publicado |
|---|---|---|---|---|---|---|
| mobilint/Qwen3-1.7B-aries-rb | Aprox. 1,7 B (base) | 1.024 secuencia / 16.384 cache | Mixta 4 y 8 bits, `decoder.mxq` + safetensors | Apache 2.0 | NPU Mobilint aries-rb | MMLU 5-shot 0,5676 (float 0,5879) |
| Qwen/Qwen3-1.7B | Aprox. 1,7 B | 32.768 nativo (segun modelo base) | BF16 / safetensors, otras cuantizaciones de la comunidad | Apache 2.0 | GPU y CPU genericas | MMLU float 0,5879 segun la evaluacion de este repo |
| Otras variantes Qwen3-1.7B cuantizadas (GGUF, AWQ, GPTQ) | Aprox. 1,7 B | Segun el modelo base | GGUF Q4/Q8, AWQ, GPTQ | Apache 2.0 | llama.cpp, vLLM, Ollama | No disponible en la informacion proporcionada |

La comparativa con otras variantes cuantizadas de Qwen3-1.7B es cualitativa: no se han publicado en la informacion disponible resultados de esos formatos para contrastar.

## Limitaciones y advertencias

- La ventana de secuencia efectiva esta limitada a 1.024 tokens, muy por debajo del contexto nativo del modelo base; tareas que requieran prompts largos o documentos extensos no son adecuadas.
- El artefacto es dependiente del hardware: solo se ejecuta en el NPU aries-rb con las librerias `transformers-mblt` y `vllm-mblt`; no es portable a GPU sin recompilar.
- El tamaño de lote de runtime es 1; no hay soporte de procesamiento por lotes en la celda de despliegue (la celda de evaluacion con lote 16 usa otra configuracion de cache de 4K).
- La cuantizacion de 4 bits en la mayoria de proyecciones puede degradar tareas sensibles a precision numerica; la unica medida publicada es MMLU, con una perdida del 3,44 % relativa frente al modelo flotante.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo, toxicidad ni alucinacion en la informacion proporcionada.
- Idiomas: no se especifican los idiomas soportados por esta variante; cualquier afirmacion sobre multilingueismo debe verificarse con pruebas propias.
- Licencia Apache 2.0 heredada del modelo base, sin derechos adicionales: permite uso comercial, pero exige mantener avisos de atribucion y no otorga garantias.
- Trust remote code: tanto la carga con transformers como con vLLM requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; conviene auditar `proxy_qwen3.py` antes de desplegar en produccion.
- No hay datos publicados de latencia, throughput ni consumo energetico en el NPU.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/Qwen3-1.7B-aries-rb
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Checkpoint exacto usado: https://huggingface.co/Qwen/Qwen3-1.7B/tree/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e
- Dataset de calibracion: https://huggingface.co/datasets/mobilint/Qwen3-1.7B_CalibrationDataset/tree/7a5bcda9132a2491bb0b9822d575970612124426
- Texto de la licencia Apache 2.0: https://huggingface.co/Qwen/Qwen3-1.7B
