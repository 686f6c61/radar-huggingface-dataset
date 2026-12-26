# mobilint/EXAONE-3.5-7.8B-Instruct-aries-rc

## Resumen

EXAONE-3.5-7.8B-Instruct-aries-rc es una compilación y cuantización del modelo EXAONE-3.5-7.8B-Instruct de LG AI Research, publicada por Mobilint para ejecutarse exclusivamente sobre su NPU aries-rc. El repositorio no contiene pesos en formato estándar para GPU o CPU, sino un paquete de compilación (`decoder.mxq`, `model.safetensors` y manifiesto de runtime) que carga el runtime propietario aries-rc, distribuido a través de `transformers-mblt` y `vllm-mblt`.

El modelo es un transformer decoder-only de tipo denso con aproximadamente 7.800 millones de parámetros en el modelo original; los metadatos del Hub declaran 419.430.400 parámetros empaquetados en el archivo `model.safetensors`, coherente con la cuantización a 4 y 8 bits por proyección descrita en la model card. El contexto útil está limitado a `maxSequenceLength: 1024` tokens por llamada, con una caché de hasta 16384 tokens (`maxCacheLength`), y batch size de 1 en el runtime.

La relevancia de esta publicación es sobre todo de integración: demuestra un flujo de compilación de un LLM instructivo de LG AI Research sobre un acelerador NPU dedicado, con modos de núcleo (`single`, `global4`, `global8`) configurables. Su utilidad práctica queda restringida a entornos con hardware Mobilint aries-rc, y hereda del modelo base las restricciones de la licencia EXAONE AI Model License Agreement 1.1 - NC.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (modelo base EXAONE-3.5-7.8B-Instruct); compilado para NPU aries-rc con cuantización mixta 4/8 bits |
| Parametros totales | 7,8 B en el modelo base; 419.430.400 parámetros empaquetados declarados por los metadatos del Hub para este repo |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens por secuencia (`maxSequenceLength`); caché hasta 16384 tokens (`maxCacheLength`) |
| Tipos de cuantizacion | Pesos mixtos 4 y 8 bits por proyección (4 bits en ffn.down, ffn.gate, ffn.up, head, key, output, query; 8 bits en router y value); activaciones 16 bits en ffn y output, 8 bits en head, key, query, router y value; sin overrides por capa |
| Idiomas soportados | no disponible (la model card no enumera idiomas; el modelo base EXAONE-3.5 declara coreano e inglés) |
| Licencia | EXAONE AI Model License Agreement 1.1 - NC (`other`), heredada del upstream sin derechos adicionales |
| Formato de pesos | safetensors (`model.safetensors`) y formato propietario de compilación `decoder.mxq`; tokenizador en JSON; runtime `transformers-mblt` 0.8.0 |

Parámetros adicionales del runtime: `maxCoreDataLength: 256`, batch size 1, modos de núcleo `single`, `global4` y `global8` (por defecto `global8`), con tamaño de chunk de prefill de 128, 256 y 512 tokens respectivamente.

## Arquitectura y entrenamiento

Esta ficha corresponde a una compilación cuantizada del modelo LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct (checkpoint `553ea250b9a5317231459279d5847d6cf955b9aa`), un transformer decoder-only denso con atención causal. El repositorio de Mobilint no ha reentrenado ni ajustado los pesos: aplica cuantización posterior al entrenamiento con anchos de bit diferenciados por proyección (4 bits para las proyecciones de alimentación hacia adelante, query, key, head y output; 8 bits para router y value) y compila el grafo para la NPU aries-rc. No se proporcionan en la información disponible datos sobre el número de tokens de entrenamiento, composición del dataset, ni si el modelo base empleó RLHF o DPO.

La innovación técnica destacable de esta publicación es la integración de compilación: el repositorio incluye `decoder.mxq` (3,9 GB) con los kernels compilados para aries-rc, un `proxy_exaone.py` con código personalizado (`custom_code`) y un manifiesto de runtime (`HF_RUNTIME_MANIFEST.json`). La carga del modelo selecciona el modo de núcleo mediante `core_mode` en `config.json`, ajustando el tamaño de chunk de prefill (128 tokens en modo `single`, 256 en `global4`, 512 en `global8`). El esquema de inferencia declarado es `all`, lo que indica que el conjunto de operaciones se compila de forma completa para el dispositivo.

## Capacidades

- Generación de texto conversacional e instructiva, heredada del modelo base EXAONE-3.5-7.8B-Instruct.
- Razonamiento multi-turno y seguimiento de instrucciones en el contexto de la ventana de 1024 tokens.
- Capacidades técnicas del modelo base no verificadas en este repositorio: código, matemáticas o tool calling. Los metadatos no confirman soporte explícito de function calling ni modo de razonamiento.
- Soporte multilingüe: no disponible en la model card de esta compilación; el upstream de EXAONE-3.5 declara coreano e inglés.
- Capacidades de visión o audio: no disponibles.
- Ejecución restringida a hardware Mobilint aries-rc con runtime `transformers-mblt` 0.8.0 y drivers compatibles.

## Casos de uso

- Asistencia conversacional en dispositivos edge con NPU aries-rc: el modelo puede atender conversaciones de hasta 1024 tokens por turno con caché de hasta 16384 tokens, adecuado para diálogos breves en un entorno embebido.
- Despliegue de un asistente de texto en kioscos o equipos industriales equipados con NPU Mobilint, donde no hay GPU disponible y se requiere inferencia local.
- Pruebas de integración con `vllm-mblt`: sirve como referencia para validar pipelines de serving sobre aries-rc con batch size 1 y los modos `global4`/`global8`.
- Prototipado de aplicaciones que requieren un LLM instructivo en un entorno con hardware aries-rc, como resumen de documentos cortos (menos de 1024 tokens) o clasificación de texto.
- Evaluación de cuantización 4/8 bits en un transformer denso: útil para medir degradación de calidad respecto al modelo base en tareas cortas.
- Generación de respuestas en inglés y coreano si se confirma el soporte multilingüe del modelo base, siempre que el uso encaje con las restricciones de la licencia NC.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta compilación no incluye resultados de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos, y no se ha dispuesto de la ficha del modelo base upstream en esta búsqueda.

## Requisitos de hardware

- Hardware obligatorio: NPU Mobilint aries-rc. El modelo no está previsto para GPU, CPU ni Apple Silicon; la ejecución fuera de aries-rc no está soportada según la model card.
- VRAM estimada: no aplica. El despliegue se realiza sobre la memoria del acelerador aries-rc; el repositorio ocupa 5,6 GB, de los cuales `decoder.mxq` (3,9 GB) y `model.safetensors` (1,67 GB) son los pesos principales.
- GPUs compatibles: no disponible; la compilación está destinada exclusivamente a aries-rc.
- Opciones de despliegue: `transformers-mblt` 0.8.0 con `AutoModelForCausalLM` y `trust_remote_code=True`; `vllm-mblt` para serving con la clase `LLM`.
- Latencia y throughput: no disponible en la información proporcionada; el batch size de runtime es 1, lo que sugiere un perfil de inferencia secuencial.
- Consideraciones de memoria del runtime: `maxCacheLength: 16384`, `maxCoreDataLength: 256` y tres modos de núcleo con chunks de prefill de 128, 256 y 512 tokens; el modo por defecto es `global8`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware |
|---|---|---|---|---|
| EXAONE-3.5-7.8B-Instruct-aries-rc (este) | 7,8 B base; 419 M empaquetados | 1024 (cache 16384) | EXAONE 1.1 - NC | Solo NPU aries-rc |
| LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct | 7,8 B denso | no disponible | EXAONE 1.1 - NC | GPU/CPU genéricas |
| Otros LLM instructivos cuantizados 4 bits disponibles en el Hub | no disponible | no disponible | variable | GPU/CPU genéricas |

La comparativa con alternativas específicas de la misma categoría (compilaciones para NPU aries-rc) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Dependencia de hardware propietario: el modelo solo funciona en la NPU Mobilint aries-rc con drivers y runtime compatibles; no es portable a GPU ni CPU.
- Contexto efectivo limitado a 1024 tokens por secuencia (`maxSequenceLength`), muy inferior a modelos comparables; la caché de 16384 tokens no amplía el prompt procesable por llamada.
- Batch size 1 en el runtime; no está pensado para alto throughput concurrente.
- Licencia EXAONE 1.1 - NC: restringe el uso comercial. El repositorio no concede derechos adicionales más allá del upstream.
- Cuantización mixta 4/8 bits: puede introducir degradación de calidad frente al modelo base de precisión completa; no hay benchmarks que lo cuantifiquen.
- Riesgo de alucinación y sesgos heredados del modelo base; no se documentan medidas de mitigación en esta compilación.
- Idiomas soportados no verificados en la ficha del repositorio.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; soporte comunitario y documentación limitados.
- `custom_code` (`proxy_exaone.py`) requiere `trust_remote_code=True`, lo que implica ejecutar código no revisado de forma estándar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/EXAONE-3.5-7.8B-Instruct-aries-rc
- Modelo base upstream: https://huggingface.co/LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct
- Checkpoint fijado del upstream: https://huggingface.co/LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct/tree/553ea250b9a5317231459279d5847d6cf955b9aa
- Licencia EXAONE: https://huggingface.co/LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct/blob/553ea250b9a5317231459279d5847d6cf955b9aa/LICENSE
- Librería de runtime: `pip install transformers-mblt` (transformers-mblt 0.8.0) y `pip install vllm-mblt`
