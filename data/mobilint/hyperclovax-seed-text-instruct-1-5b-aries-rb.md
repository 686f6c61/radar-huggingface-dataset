# mobilint/HyperCLOVAX-SEED-Text-Instruct-1.5B-aries-rb

## Resumen

HyperCLOVAX-SEED-Text-Instruct-1.5B-aries-rb es una compilacion del modelo de lenguaje HyperCLOVAX-SEED-Text-Instruct-1.5B de NAVER Cloud, empaquetada por Mobilint para su acelerador NPU aries-rb. No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de despliegue que contiene pesos cuantizados y compilados junto con el runtime necesario para ejecutar el modelo sobre el hardware de Mobilint. El checkpoint upstream fijado es `naver-hyperclovax/HyperCLOVAX-SEED-Text-Instruct-1.5B@0728a47d632019a8da5f53b663db1c175dc04115`, con una variante de compilacion identificada como `llm-s1024-c16k-cut3-all`.

La relevancia de esta publicacion radica en que permite ejecutar un modelo conversacional de 1.5B parametros en un dispositivo NPU dedicado con cuantizacion mixta de 4 y 8 bits, manteniendo una retencion del 94,67% de la precision del modelo en coma flotante en MMLU (0,5225 frente a 0,5519 en 5-shot sobre 1.531 muestras). El repositorio incluye tanto los binarios para el acelerador (`decoder.mxq`, de unos 950 MB) como los pesos en formato safetensors (`model.safetensors`, de unos 906 MB) y los ficheros de tokenizador y configuracion personalizados.

El modelo esta pensado para cargas de generacion de texto en modo conversacional con ventana de contexto efectiva de hasta 16.384 tokens y longitud maxima de secuencia de 1.024 tokens, aunque con un tamano de lote de runtime igual a 1. Su publicacion esta orientada a desarrolladores que despliegan inferencia en hardware de borde o en aceleradores dedicados de Mobilint y necesitan un runtime compatible con transformers y vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de solo decodificacion (familia HyperCLOVAX-SEED, tipo LLaMA; el repositorio usa `mobilint-llama` y `proxy_llama.py`) |
| Parametros totales | 226.492.416 (metadatos del Hub sobre los pesos publicados; el modelo base se denomina 1.5B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | `maxSequenceLength` 1.024; `maxCacheLength` 16.384; longitudes de cache de prefill [4096, 8192, 12288]; `maxCoreDataLength` 256 |
| Tipos de cuantizacion | Cuantizacion mixta compilada para NPU: pesos de 4 bits en ffn.down, ffn.gate, ffn.up, head, key, output, query; pesos de 8 bits en router y value; activaciones de 16 bits en ffn.* y output, de 8 bits en head, key, query, router y value. Sin sobrescritura por capa. |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | `HyperCLOVA X SEED Model License Agreement` (identificador `other`), heredada del upstream sin derechos adicionales |
| Formato de pesos | `safetensors` (model.safetensors, 905.969.800 bytes) y binario compilado para NPU `decoder.mxq` (949.721.024 bytes) |

Otros parametros del artefacto de despliegue:

| Parametro | Valor |
|---|---|
| Dispositivo objetivo | `aries-rb` (NPU de Mobilint) |
| Esquema de inferencia | `all` |
| Variante de compilacion | `llm-s1024-c16k-cut3-all` |
| Run | `20261219T051411Z-3125b1dd` |
| Modos de nucleo | `single`, `global4`, `global8` (por defecto `global8`) |
| Tamano de chunk de prefill por modo | global4: 256; global8: 512; single: 128 |
| Tamano de lote de runtime | 1 |
| Versiones evaluadas | transformers-mblt 0.8.0, vllm-mblt 0.11.0 |
| Ficheros upstream modificados | `generation_config.json`, `tokenizer_config.json` |
| Tamano del repositorio | 12,8 GB |

## Arquitectura y entrenamiento

El modelo subyacente pertenece a la familia HyperCLOVAX-SEED de NAVER Cloud, con arquitectura transformer de solo decodificacion, tal como reflejan las etiquetas `mobilint-llama` y el modulo `proxy_llama.py` del repositorio. La informacion disponible no detalla el numero de capas, la dimension oculta, el numero de cabezas de atencion ni el vocabulario, ni tampoco el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal en los materiales proporcionados.

Lo que si esta documentado es el proceso de compilacion y cuantizacion realizado por Mobilint. El checkpoint upstream se convierte a una representacion NDE y se compila para el NPU aries-rb con un esquema de cuantizacion mixta post-entrenamiento: la mayoria de las proyecciones (attention query/key y las tres proyecciones FFN, mas head y output) usan pesos de 4 bits, mientras que router y value conservan pesos de 8 bits. Las activaciones se mantienen en 16 bits en las proyecciones FFN y en output, y en 8 bits en el resto. La calibracion se realizo con un dataset publicado por Mobilint (`HyperCLOVAX-SEED-Text-Instruct-1.5B_CalibrationDataset`). No consta entrenamiento adicional ni ajuste fino por parte de Mobilint; los unicos ficheros upstream modificados son `generation_config.json` y `tokenizer_config.json`.

## Capacidades

- Generacion de texto en modo conversacional, segun la etiqueta `conversational` del repositorio y la naturaleza instruct del modelo base.
- Instrucciones en formato de chat, con tokenizador y configuracion adaptados para el runtime de Mobilint.
- Ventana de contexto efectiva de hasta 16.384 tokens en cache, con soporte de prefill por chunks (128, 256 o 512 tokens segun el modo de nucleo).
- Ejecucion en el NPU aries-rb mediante los runtimes `transformers-mblt` y `vllm-mblt`, con seleccion de modo de nucleo (`single`, `global4`, `global8`) en tiempo de carga.
- Salidas identicas bit a bit entre las celdas de despliegue `llm-s1024-c16k-cut3-all` y `llm-b16-s1024-c4k-cut3-global8`, compiladas desde el mismo NDE.
- Razonamiento, generacion de codigo, matematicas, tool calling, capacidades de agente, soporte multilingue y modalidades adicionales (vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional embebido en dispositivos de borde: el modelo puede desplegarse sobre el NPU aries-rb con un lote de 1 y una cache de hasta 16.384 tokens, lo que permite mantener historiales de conversacion largos sin depender de la nube y con una huella de pesos de 4 y 8 bits.
- Atencion al cliente automatizada de baja latencia: gracias al prefill por chunks y a los modos de nucleo `global4` y `global8`, se puede ajustar el rendimiento por token segun la carga, gestionando conversaciones multi-turno con hasta 1.024 tokens por secuencia.
- Generacion de texto en pipelines internos de documentacion: el modelo puede integrarse via `transformers-mblt` para resumir o redactar fragmentos de hasta 1.024 tokens de salida, aprovechando la retencion del 94,67% en MMLU respecto al modelo en coma flotante.
- Clasificacion y extraccion de informacion estructurada: con prompts de tipo instruct y ventana de contexto de 16.384 tokens en cache, puede procesar documentos largos divididos en chunks para extraer campos o etiquetas.
- Evaluacion comparativa de cuantizacion en hardware NPU: el repositorio publica el protocolo y los resultados de MMLU frente al modelo flotante, por lo que sirve como referencia reproducible para medir el impacto de la cuantizacion mixta 4/8 bits.
- Prototipado de asistentes con vLLM sobre aceleradores dedicados: la compatibilidad con `vllm-mblt` 0.11.0 permite servir el modelo con una API compatible con vLLM en entornos donde no hay GPU disponible.
- Investigacion sobre despliegue de LLM en NPU: el artefacto documenta configuracion de compilacion, hashes SHA-256 de cada fichero y modos de nucleo, lo que facilita estudios de reproducibilidad en inferencia de borde.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible corresponden a MMLU en validacion, comparando la version compilada para NPU con el modelo en coma flotante sobre el mismo conjunto, protocolo y seleccion de muestras:

| Benchmark | Protocolo | Conjunto de evaluacion | Muestras | Metrica | NPU | Float | Retencion |
|---|---|---|---|---|---|---|---|
| mmlu_validation | mmlu-validation-5shot-accuracy@1 | validation/all-1531 | 1531 | Accuracy | 0,5225 | 0,5519 | 94,67% |

La evaluacion se realizo con la celda `llm-b16-s1024-c4k-cut3-global8`, que comparte puntuacion con la celda de despliegue `llm-s1024-c16k-cut3-all` por ser compilaciones del mismo NDE con salidas identicas bit a bit. No se han publicado resultados de HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- Dispositivo objetivo: NPU Mobilint `aries-rb`, con esquema de inferencia `all` y tamaño de lote de runtime 1.
- Huella de pesos compilados: `decoder.mxq` ocupa aproximadamente 949,7 MB; `model.safetensors` ocupa aproximadamente 906 MB.
- Memoria de cache: `maxCacheLength` de 16.384 tokens, con longitudes de cache de prefill de 4.096, 8.192 y 12.288 tokens; `maxCoreDataLength` de 256.
- Modos de nucleo disponibles: `single` (chunk de prefill 128), `global4` (chunk 256) y `global8` (chunk 512, valor por defecto en `config.json`).
- GPU recomendadas: no disponible; el artefacto esta compilado especificamente para NPU aries-rb y no se documenta ejecucion sobre GPU.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: `transformers-mblt` 0.8.0 con `AutoModelForCausalLM.from_pretrained(..., trust_remote_code=True)` y `vllm-mblt` 0.11.0 con `LLM(model=..., trust_remote_code=True)`. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.
- Tamaño total del repositorio: 12,8 GB, que incluye los binarios, tokenizador, configuraciones y hashes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/HyperCLOVAX-SEED-Text-Instruct-1.5B-aries-rb | 226.492.416 (pesos publicados) | 1.024 de secuencia / 16.384 de cache | MMLU 5-shot 0,5225 (NPU) frente a 0,5519 (float) | HyperCLOVA X SEED Model License Agreement | Hugging Face, 731 descargas |
| naver-hyperclovax/HyperCLOVAX-SEED-Text-Instruct-1.5B | No disponible | No disponible | 0,5519 en MMLU 5-shot (referencia flotante del mismo conjunto) | HyperCLOVA X SEED Model License Agreement | Hugging Face, modelo upstream |
| Otros modelos de ~1,5B | No disponible | No disponible | No disponible | No disponible | No disponible |

El unico comparable directo documentado es el checkpoint upstream de NAVER Cloud, del que este repositorio deriva. La informacion disponible no incluye datos de otros modelos de tamaño o tarea similares, por lo que no se puede establecer una comparativa con alternativas externas.

## Limitaciones y advertencias

- El artefacto esta compilado exclusivamente para el NPU aries-rb; no hay garantia de que los ficheros `decoder.mxq` y el proxy funcionen en otros aceleradores o en GPU sin soporte de Mobilint.
- La licencia `HyperCLOVA X SEED Model License Agreement` incluye una politica de usos prohibidos en la seccion 2.3; es obligatorio revisarla antes de cualquier uso comercial o redistribucion. El repositorio no concede derechos adicionales a los del upstream.
- La cuantizacion mixta 4/8 bits reduce la precision: en MMLU 5-shot se pierde un 5,33% respecto al modelo en coma flotante (0,5225 frente a 0,5519).
- El tamaño de lote de runtime es 1, lo que limita el throughput en escenarios de alto volumen concurrente.
- La longitud maxima de secuencia es de 1.024 tokens, aunque la cache admita hasta 16.384; no es un modelo adecuado para generar respuestas muy largas en una sola pasada.
- No se documentan sesgos conocidos, idiomas soportados ni comportamiento multilingue; no disponible en la informacion proporcionada.
- No se documentan riesgos especificos de alucinacion del modelo base ni resultados en tareas de codigo, matematicas o razonamiento fuera de MMLU.
- El repositorio modifica `generation_config.json` y `tokenizer_config.json` respecto al upstream, por lo que el comportamiento de generacion puede diferir del modelo original.
- Las puntuaciones se han medido en un unico conjunto de 1.531 muestras de MMLU; no hay evidencia publicada en otros benchmarks.
- Se requiere `trust_remote_code=True` para cargar el modelo, lo que implica ejecutar codigo del repositorio; conviene auditar `proxy_llama.py` antes de usarlo en produccion.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/mobilint/HyperCLOVAX-SEED-Text-Instruct-1.5B-aries-rb
- Modelo upstream: https://huggingface.co/naver-hyperclovax/HyperCLOVAX-SEED-Text-Instruct-1.5B
- Checkpoint upstream fijado: https://huggingface.co/naver-hyperclovax/HyperCLOVAX-SEED-Text-Instruct-1.5B/tree/0728a47d632019a8da5f53b663db1c175dc04115
- Licencia upstream: https://huggingface.co/naver-hyperclovax/HyperCLOVAX-SEED-Text-Instruct-1.5B/blob/0728a47d632019a8da5f53b663db1c175dc04115/LICENSE
- Dataset de calibracion: https://huggingface.co/datasets/mobilint/HyperCLOVAX-SEED-Text-Instruct-1.5B_CalibrationDataset/tree/963c18710d014737d368d8cb71cfe0a77ad856af
