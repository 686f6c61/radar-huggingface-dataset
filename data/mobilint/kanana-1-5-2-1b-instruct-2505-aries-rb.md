# mobilint/kanana-1.5-2.1b-instruct-2505-aries-rb

## Resumen

kanana-1.5-2.1b-instruct-2505-aries-rb es una version compilada y cuantizada del modelo kakaocorp/kanana-1.5-2.1b-instruct-2505 (desarrollado originalmente por Kakao) preparada por Mobilint para ejecutarse sobre su NPU aries-rb. El repositorio no contiene un modelo nuevo, sino el artefacto compilado (`decoder.mxq`) junto con los pesos en safetensors, el tokenizador y un proxy en Python (`proxy_llama.py`) que permite cargarlo via transformers-mblt o vllm-mblt.

El modelo base es un transformer causal de ~2.1 mil millones de parametros con capacidad conversacional e instrucciones, orientado a generacion de texto en coreano e ingles. La variante aqui publicada esta configurada para inferencia en aries-rb con una longitud maxima de secuencia de 1024 tokens y una cache maxima de 16384 tokens, con pesos cuantizados a 4 y 8 bits segun la proyeccion.

Su relevancia radica en que muestra el flujo de despliegue de un LLM de 2B en hardware NPU propietario manteniendo una retencion del 96,56% en MMLU respecto al modelo en precision flotante, lo que lo convierte en referencia para integraciones edge/on-device con vLLM y transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo llama (config `mobilint-llama`), base `kakaocorp/kanana-1.5-2.1b-instruct-2505` |
| Parametros totales | 229.840.128 (metadatos de pesos completos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens de secuencia maxima; cache maxima 16384 tokens (prefill cachea longitudes 4096, 8192, 12288) |
| Tipos de cuantizacion | Pesos 4 bits en ffn.down/gate/up, head, key, output, query; 8 bits en router y value. Activaciones 16 bits (ffn.*, output) y 8 bits (head, key, query, router, value) |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 919 MB) + artefacto compilado `decoder.mxq` (1,25 GB) para NPU aries-rb |
| Tamano del repositorio | 5.6 GB |
| Libreria / runtime | transformers (`transformers-mblt` 0.8.0), vLLM (`vllm-mblt` 0.11.0) |
| Variante de compilacion | `llm-s1024-c16k-cut3-all` (run `20261219T060146Z-7af7112a`) |
| Modos de nucleo | single, global4, global8 (por defecto global8); chunk de prefill 128/256/512 |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base Kanana 1.5 2.1B Instruct de Kakao, un transformer causal con atencion estandar, normalizacion y cabezales de atencion multi-query/grouped en funcion de la configuracion original (`mobilint-llama`). El checkpoint del que deriva esta fijado en `kakaocorp/kanana-1.5-2.1b-instruct-2505@7df4bc35ccd610e451809d7106e1c3cf82bfd44c`.

Sobre el proceso de adaptacion, Mobilint ha realizado cuantizacion post-entrenamiento consciente del hardware usando un dataset de calibracion propio (`mobilint/kanana-1.5-2.1b-instruct-2505_CalibrationDataset`), con anchos de bit diferenciados por proyeccion (4 bits para la mayoria de proyecciones lineales, 8 bits para router y value) y activaciones de 8 o 16 bits. El resultado es un binario compilado para la NPU aries-rb mas un proxy Python que emula la interfaz de transformers/vLLM para cargar los pesos.

No se dispone de informacion publica en esta ficha sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset, ni si se aplico RLHF/DPO durante su alineamiento; esos datos pertenecen a la model card de Kakao y no se han incluido en este repositorio derivado.

## Capacidades

- Generacion de texto conversacional en coreano e ingles con formato de instrucciones.
- Razonamiento basico y respuesta a preguntas de conocimiento general (evaluado en MMLU 5-shot).
- Soporte de inferencia por lotes en modo compilado `llm-b16-s1024-c4k-cut3-global8` (hasta batch 16 con secuencia 1024 y cache 4096).
- Ejecucion sobre NPU aries-rb con modos de nucleo single, global4 y global8, seleccionables en `config.json`.
- Compatibilidad con transformers y vLLM mediante las librerias `transformers-mblt` y `vllm-mblt`.
- No se documenta tool calling, function calling, capacidades de agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistentes conversacionales en coreano o ingles sobre dispositivos con NPU aries-rb: el modelo cabe en el hardware con cuantizacion 4/8 bits y ofrece respuestas de chat con hasta 1024 tokens por turno, adecuado para interfaces de voz o texto embebidas.
- Clasificacion y respuesta a preguntas de conocimiento general en entornos on-premise: con MMLU 5-shot del 51,27% en NPU, puede resolver preguntas cerradas de opcion multiple sin enviar datos a la nube.
- Generacion de texto en aplicaciones de bajo consumo: al ejecutarse en NPU, el consumo energetico es menor que el de una GPU equivalente, util para dispositivos autonomos o kioscos.
- Servicio de chatbot con vLLM en modo batch 16: la variante `llm-b16-s1024-c4k-cut3-global8` permite atender hasta 16 peticiones concurrentes con contextos de 4K tokens en cache, para backends de atencion al cliente con moderado trafico.
- Prototipado de pipelines LLM en entornos edge: la integracion con `transformers-mblt` permite sustituir el modelo en scripts existentes de transformers sin reescribir el codigo de carga.
- Evaluaciones de cuantizacion y precision numerica: util como referencia para medir la retencion de calidad de una compilacion NPU frente al modelo en flotante (96,56% en MMLU).
- Generacion de contenido corto en coreano (resumenes, respuestas FAQ, reescritura): la ventana de 1024 tokens y el entrenamiento mixto ko/en lo hacen apto para tareas de texto breve.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Muestras | Metrica | NPU (aries-rb) | Float | Retencion |
|---|---|---|---|---|---|---|
| mmlu_validation | mmlu-validation-5shot-accuracy@1 | 1531 | Accuracy | 0.5127 | 0.5310 | 96.56% |

El resto de resultados de evaluacion no se ha publicado en la informacion disponible.

## Requisitos de hardware

- Dispositivo objetivo: NPU Mobilint aries-rb (unico soportado por el artefacto compilado `decoder.mxq`).
- Tamano en disco del repositorio: 5,6 GB; pesos safetensors 919 MB y binario compilado `decoder.mxq` 1,25 GB.
- En una GPU consumer, el modelo solo podria ejecutarse cargando `model.safetensors` a traves de transformers-mblt y como modelo en precision completa o recortada, sin el camino de ejecucion optimizado de la NPU; no se documenta un modulo de cuantizacion GGUF/AWQ para llama.cpp o Ollama.
- Opciones de despliegue: `transformers-mblt` 0.8.0 con `AutoModelForCausalLM.from_pretrained(..., trust_remote_code=True)` y `vllm-mblt` 0.11.0 con `vllm.LLM`.
- Tamano de batch: 1 en runtime estandar, hasta 16 en la celda compilada `llm-b16-s1024-c4k-cut3-global8`.
- Latencia y throughput no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/kanana-1.5-2.1b-instruct-2505-aries-rb | ~2.1B | 1024 (cache hasta 16K) | ko, en | Apache 2.0 | Hugging Face |
| kakaocorp/kanana-1.5-2.1b-instruct-2505 | ~2.1B | no disponible en esta ficha | ko, en | Apache 2.0 | Hugging Face |
| Otros LLM ~2B (p. ej. Qwen2.5-1.5B-Instruct, Gemma-2-2B) | 1,5B–2B | no disponible en esta ficha | multilingue | Apache 2.0 / Gemma Terms | Hugging Face |

No se dispone de benchmarks comparativos publicados en la informacion disponible frente a esos modelos; la unica comparacion documentada es contra el propio modelo base en precision flotante (MMLU 51,27% vs 53,10%).

## Limitaciones y advertencias

- Capacidad conversacional y de razonamiento limitada por el tamano (~2.1B) y por la cuantizacion a 4 bits en la mayoria de proyecciones lineales; MMLU 5-shot del 51,27% indica margen de mejora en tareas de conocimiento.
- La ventana de contexto efectiva en esta compilacion esta recortada a 1024 tokens por secuencia, muy por debajo de lo habitual en LLMs actuales; la cache de 16K sirve para estados internos, no amplia el prompt.
- Solo soporta coreano e ingles; no apta para produccion en castellano u otros idiomas.
- Riesgo de alucinacion propio de un modelo de 2B sin datos de RLHF publicos en este repositorio.
- Requiere hardware Mobilint aries-rb o, en su defecto, `transformers-mblt`/`vllm-mblt` con `trust_remote_code=True`; no hay soporte documentado en llama.cpp, Ollama, TGI u otros servidores.
- El binario `decoder.mxq` y el proxy `proxy_llama.py` estan atados al runtime de Mobilint; la portabilidad fuera de esa plataforma no esta garantizada.
- Aunque la licencia Apache 2.0 permite uso comercial, se mantiene la atribucion y las condiciones del modelo upstream Kakao.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/kanana-1.5-2.1b-instruct-2505-aries-rb
- Modelo base upstream: https://huggingface.co/kakaocorp/kanana-1.5-2.1b-instruct-2505
- Commit del checkpoint base: kakaocorp/kanana-1.5-2.1b-instruct-2505@7df4bc35ccd610e451809d7106e1c3cf82bfd44c
- Dataset de calibracion: https://huggingface.co/datasets/mobilint/kanana-1.5-2.1b-instruct-2505_CalibrationDataset
- Licencia (texto en la model card upstream): https://huggingface.co/kakaocorp/kanana-1.5-2.1b-instruct-2505
- Papers, blogs o demos adicionales: no disponibles en la informacion proporcionada.
