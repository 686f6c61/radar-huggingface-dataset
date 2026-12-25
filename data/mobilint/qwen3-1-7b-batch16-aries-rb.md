# mobilint/Qwen3-1.7B-Batch16-aries-rb

## Resumen

`mobilint/Qwen3-1.7B-Batch16-aries-rb` es una compilación del modelo Qwen3-1.7B de Alibaba Qwen para la NPU aries-rb de Mobilint, publicada por Mobilint el 20 de abril de 2026. No es un modelo entrenado desde cero: es un artefacto de despliegue que contiene los pesos cuantizados (mayoritariamente a 4 bits en pesos y 16 bits en activaciones), el grafo compilado (`decoder.mxq`) y los ficheros de runtime (`proxy_qwen3.py`, `HF_RUNTIME_MANIFEST.json`) necesarios para ejecutar el modelo sobre ese acelerador.

El interés practico del repositorio es que incluye una evaluación reproducible frente al modelo en coma flotante con el mismo conjunto de datos y protocolo, de modo que se puede medir la perdida de precisión introducida por la cuantización. En MMLU (5-shot, conjunto de validación completo de 1531 muestras), la versión NPU obtiene 0.5676 frente a 0.5879 del modelo float, es decir, una retención del 96.56 %.

El modelo base, Qwen3-1.7B, es un transformer causal denso de 1.700 millones de parámetros con modo de razonamiento ("thinking") y soporte de tool calling. Esta variante esta configurada con lote de ejecución 16, secuencia máxima de 1024 tokens y caché máxima de 4096 tokens, lo que condiciona su uso a escenarios de servicio concurrente de contexto medio-corto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), compilado para NPU aries-rb |
| Parametros totales | 1.700 M en el modelo base; 311.164.928 parametros en los pesos cuantizados del repositorio |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1024 tokens de secuencia máxima; longitud máxima de caché de 4096 tokens; prefills de 1024, 2048 y 3072 tokens |
| Tipos de cuantizacion | Kernel con pesos de 4 bits y activaciones de 16 bits en ffn.down, ffn.gate, ffn.up y output; pesos de 4 bits y activaciones de 8 bits en head, key y query; pesos de 8 bits y activaciones de 8 bits en router y value; sin sobrescritura por capa |
| Idiomas soportados | No disponible (la model card no lo enumera; Qwen3 base es multilingue) |
| Licencia | Apache 2.0 (heredada del modelo upstream, sin derechos adicionales) |
| Formato de pesos | safetensors (`model.safetensors`, 1,24 GB), grafo compilado `decoder.mxq` (1,10 GB), tokenizador BPE (`tokenizer.json`, `vocab.json`, `merges.txt`) |
| Tamano del repositorio | 8,2 GB |
| Modo de ejecucion | Lote 16, esquema de inferencia `global8`, modos de core mixtos con `core_mode: auto`, chunk de prefill 256 |
| Librerias | `transformers-mblt` 0.8.0, `vllm-mblt` 0.11.0; requiere `trust_remote_code=True` |
| Variante de compilacion | `llm-b16-s1024-c4k-cut3-global8` (run `20261219T052223Z-1f8824e9`) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-1.7B, un transformer decoder-only con la arquitectura estándar de la familia Qwen3: atención completa más capas con query/key normalizadas, embeddings rotatorios y voting de pesos. Esta publicación no entrena el modelo; lo que hace es cuantizarlo y compilarlo para el acelerador aries-rb mediante la cadena de herramientas de Mobilint, usando un conjunto de calibración propio (`mobilint/Qwen3-1.7B_CalibrationDataset`, revisión `7a5bcda9`).

La innovación técnica destacable es la asignación heterogénea de precisiones: las proyecciones FFN (gate, up, down) y la proyección de salida usan pesos de 4 bits con activaciones de 16 bits, mientras que `key`, `query` y `head` usan activaciones de 8 bits y `router`/`value` trabajan a 8 bits en ambos operandos. El grafo se compila con modos de core mixtos (esquema `global8`) y un chunk de prefill de 256 tokens por modo de core. El checkpoint upstream fijado es `Qwen/Qwen3-1.7B@70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`. No se proporcionan datos sobre volumen de tokens, composición del dataset ni procesos de RLHF o DPO en la información disponible.

## Capacidades

- Generación de texto conversacional y de un solo turno, con tokenizador BPE propio del modelo base.
- Razonamiento en modo "thinking": el modelo base Qwen3 expone etiquetas think para razonamiento en cadena antes de responder; su comportamiento en esta compilación depende de que el runtime las preserve.
- Generación de código, matemáticas y tareas de conocimiento general heredadas del modelo base.
- Soporte de tool calling / function calling a nivel de formato de prompt del modelo base (no se documenta integración específica en el runtime `mblt`).
- Capacidades multilingües del modelo base, aunque la model card de esta compilación no enumera idiomas.
- Ejecución en lote de hasta 16 peticiones concurrentes en la NPU aries-rb.
- No se documentan capacidades de visión, audio ni entrada multimodal.

## Casos de uso

- Atención al cliente con alta concurrencia: el lote 16 permite atender hasta 16 conversaciones simultáneas por instancia de NPU, con ventana de 1024 tokens por secuencia y caché de hasta 4096 tokens, adecuado para chats de soporte con historial moderado.
- Clasificación y enrutamiento de tickets: ejecutar prompt único + etiqueta de salida sobre lote 16 reduce el coste por petición en cargas de inferencia masiva donde no se necesita razonamiento largo.
- Generación de resúmenes cortos de documentos: con secuencia máxima de 1024 tokens, encaja en resúmenes de correos, noticias o incidencias por debajo de ~700 palabras de entrada.
- Relleno y normalización de datos estructurados: extracción de campos o reformateo JSON en pipelines de ETL, aprovechando la baja precisión de pesos de 4 bits para despliegue en hardware dedicado de bajo consumo.
- Autocompletado y asistencia a la escritura en herramientas internas: latencia reducida al ejecutar en NPU local, con prompts cortos y sin necesidad de tool calling.
- Evaluación comparativa de cuantización: usar este repositorio como referencia frente a la versión float de Qwen3-1.7B en el mismo conjunto MMLU para decidir si la retención del 96.56 % es suficiente en una aplicación concreta.
- Despliegue en entornos sin GPU: el paquete compilado permite servir Qwen3-1.7B sobre aries-rb mediante `vllm-mblt`, útil donde no hay acceso a GPUs NVIDIA.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto de evaluación | Muestras | Metrica | NPU (esta version) | Float (Qwen3-1.7B) | Retencion |
|---|---|---|---|---|---|---|---|
| mmlu_validation | `mmlu-validation-5shot-accuracy@1` | `validation/all-1531` | 1531 | Exactitud | 0.5676 | 0.5879 | 96.56 % |

No se han publicado más resultados de benchmarks en la información disponible. La comparativa se realizó sobre el conjunto completo de evaluación, con el modelo float puntuado en el mismo conjunto, protocolo y selección de muestras.

## Requisitos de hardware

- Hardware objetivo: NPU aries-rb de Mobilint; el repositorio no ejecuta el modelo en GPU estándar sin recompilar.
- Huella de pesos: `model.safetensors` ocupa 1,24 GB y `decoder.mxq` 1,10 GB; el repositorio completo son 8,2 GB principalmente por tokenizadores, manifiesto y artefactos auxiliares.
- Memoria necesaria: no disponible en cifras oficiales; por la longitud de caché (4096 tokens) y el lote de 16 hay que presupuestar memoria de caché KV multicabecera aparte de los pesos.
- GPU recomendadas: no aplica directamente; para ejecutar el modelo base float o en otras cuantizaciones se necesitan GPUs NVIDIA (RTX 3060 12 GB o superior para 4/8 bits; una RTX 4090 24 GB o A100/H100 para float16 y contextos largos, estimacion orientativa no incluida en la ficha del autor).
- Cabe en GPU de consumo si se usa el modelo base con cuantización GGUF o AWQ, no con este artefacto compilado para NPU.
- Opciones de despliegue documentadas: `transformers` con `transformers-mblt` 0.8.0 y `vllm` con `vllm-mblt` 0.11.0, ambas con `trust_remote_code=True`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor solo indica el lote configurado (16) y la variante de compilación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Despliegue |
|---|---|---|---|---|---|
| mobilint/Qwen3-1.7B-Batch16-aries-rb | 1,7 B (311 M cuantizados) | 1024 por secuencia, 4096 de cache | MMLU 5-shot: 0.5676 (float: 0.5879) | Apache 2.0 | NPU aries-rb |
| Qwen/Qwen3-1.7B (upstream) | 1,7 B | 32.768 nativos (contexto ampliable por el usuario) | MMLU 5-shot: 0.5879 en el mismo conjunto | Apache 2.0 | GPU/CPU, transformers, vLLM |
| Otras cuantizaciones comunitarias de Qwen3-1.7B (GGUF, AWQ, GPTQ) | ~1-1,7 B efectivos | Depende del runtime, normalmente el contexto nativo del modelo | No disponible en la informacion suministrada | Heredada Apache 2.0 | llama.cpp, vLLM, Ollama |

La diferencia clave frente a otras variantes es que este artefacto no es portable: solo funciona sobre el acelerador de Mobilint y con las librerías `transformers-mblt` o `vllm-mblt`. A cambio, ofrece un dato de retención de precisión medido frente al modelo float que la mayoría de cuantizaciones comunitarias no publica.

## Limitaciones y advertencias

- Artefacto ligado al hardware: los pesos y el grafo (`decoder.mxq`) están compilados para la NPU aries-rb de Mobilint; no se pueden cargar en GPU o CPU salvo que el runtime `transformers-mblt` lo permita en modo emulado, algo no documentado.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código Python del repositorio (`proxy_qwen3.py`) y del paquete `mblt`; hay que auditar ambos antes de desplegar.
- Contexto limitado a 1024 tokens por secuencia en esta configuración (frente a los 32.768 tokens del Qwen3-1.7B original). Tareas de contexto largo no son viables sin recompilar con otra variante.
- Retención de precisión del 96.56 % en MMLU: implica perder aproximadamente 2 puntos absolutos de exactitud frente al float; en tareas más sensibles a precisión numérica (matemáticas, código) las pérdidas pueden ser mayores y no se han publicado mediciones.
- El repositorio ocupa 8,2 GB para un modelo de 1,7 B; el motivo principal es la duplicación de artefactos (safetensors + mxq + tokenizador), hay que revisar los ficheros realmente necesarios en producción.
- No se documentan idiomas soportados ni sesgos conocidos en la ficha del autor; las limitaciones del modelo base Qwen3-1.7B (alucinaciones, sesgos de datos de entrenamiento) se heredan.
- Licencia Apache 2.0 heredada sin derechos adicionales: el uso comercial está permitido, pero se deben mantener la atribución y el aviso de licencia del proyecto Qwen.
- No hay datos de licencia o condiciones de uso del conjunto de calibración (`mobilint/Qwen3-1.7B_CalibrationDataset`) más allá de lo indicado por su autor.
- Cero "likes" y 350 descargas en el momento de la consulta: el artefacto es reciente y poco validado por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mobilint/Qwen3-1.7B-Batch16-aries-rb
- Modelo base upstream: https://huggingface.co/Qwen/Qwen3-1.7B (checkpoint `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`)
- Conjunto de calibración: https://huggingface.co/datasets/mobilint/Qwen3-1.7B_CalibrationDataset/tree/7a5bcda9132a2491bb0b9822d575970612124426
- Referencia a licencia upstream: https://huggingface.co/Qwen/Qwen3-1.7B
- No se encontraron papers, blogs, repositorios de código ni demos adicionales en la búsqueda web suministrada.
