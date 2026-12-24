# mobilint/EXAONE-Deep-2.4B-aries-rb

## Resumen

EXAONE-Deep-2.4B-aries-rb es una compilación del modelo EXAONE-Deep-2.4B de LG AI Research preparada por mobilint para su NPU aries-rb. No es un modelo entrenado desde cero, sino la conversión del checkpoint upstream (commit `69d80cdf`) a un formato ejecutable en hardware propietario de mobilint, con cuantización por proyección (4 y 8 bits) y registro de compilación propio. El repositorio combina pesos en `safetensors` con un binario `decoder.mxq` específico del NPU.

El modelo base es un transformer decoder de 2.400 millones de parámetros orientado a generación de texto conversacional y razonamiento, publicado bajo la licencia EXAONE AI Model License Agreement 1.1 - NC (uso no comercial). Esta variante mantiene la licencia upstream sin conceder derechos adicionales y está pensada exclusivamente para despliegue en el acelerador aries-rb, no para GPUs convencionales.

Su relevancia actual radica en que ejemplifica la tendencia a publicar artefactos de inferencia cuantizados y compilados para NPUs propietarias, con métricas de *retention* frente al modelo en coma flotante (98,83% en MMLU validation) que permiten evaluar la pérdida de precisión introducida por la compilación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (EXAONE-Deep); esquema de inferencia `all` compilado para NPU aries-rb |
| Parametros totales | 2.400.000.000 (2,4B; 262.144.000 elementos por tensor de pesos según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | `maxSequenceLength` 1024; `maxCacheLength` 16384; longitudes de caché de prefill 4096, 8192 y 12288 |
| Tipos de cuantizacion | Ponderación 4 bits (ffn.down, ffn.gate, ffn.up, head, key, query, output) y 8 bits (router, value); activaciones 16 bits o 8 bits según proyección; router a 8 bits |
| Idiomas soportados | No disponible |
| Licencia | EXAONE AI Model License Agreement 1.1 - NC (`other`), no comercial |
| Formato de pesos | `safetensors` + `decoder.mxq` (binario de runtime NPU); `transformers` con `transformers-mblt` |

## Arquitectura y entrenamiento

El modelo es la variante Deep de la familia EXAONE 2.4B de LG AI Research: un transformer decoder de 24 capas orientado a razonamiento y conversación. Esta compilación no modifica los pesos del checkpoint upstream (`LGAI-EXAONE/EXAONE-Deep-2.4B@69d80cdf`), pero sí aplica una cuantización agresiva por proyección: la mayoría de las matrices de atención y FFN quedan a 4 bits, el router y los tensores de value a 8 bits, y las activaciones se mantienen a 16 bits en las proyecciones de salida y FFN mientras se bajan a 8 bits en head, key, query y router. No hay anulaciones de bits por capa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO, porque el repositorio documenta solo la procedencia y la compilación. El calibrado para cuantizar se realizó con el dataset `mobilint/EXAONE-Deep-2.4B_CalibrationDataset` y la variante de compilación `llm-s1024-c16k-cut3-all` (lote 1, caché máxima 16k, secuencia máxima 1k). Los modos de core `single`, `global4` y `global8` están compilados conjuntamente, con `global8` como predeterminado.

## Capacidades

- Generación de texto conversacional en estilo chat (pipeline `text-generation`).
- Modo de razonamiento tipo *thinking*: el modelo base EXAONE-Deep está orientado a cadenas de razonamiento internas (etiquetas think documentadas en el modelo upstream).
- Razonamiento multi-paso y matemáticas en el modelo base, aunque sin cifras verificadas en esta compilación.
- Soporte de llamadas a herramientas y agentes: capacidades del modelo base, no verificadas en esta variante cuantizada.
- Multilingüismo: el modelo base soporta coreano e inglés; la compilación no documenta idiomas.
- Inferencia exclusiva sobre NPU aries-rb mediante los runtimes `transformers-mblt==0.8.0` y `vllm-mblt==0.11.0`.
- Procesamiento secuencial (lote = 1 en el despliegue documentado).

## Casos de uso

- Asistentes conversacionales en dispositivo (edge): el modelo se ejecuta en una NPU aries-rb con 25,8 GB de repositorio y un binario de 1,5 GB, adecuado para terminales con acelerador aries-rb que necesiten un LLM de 2,4B en produccción con contexto de hasta 16 000 tokens.
- Razonamiento guiado en local: gracias al modo de razonamiento interno del modelo base, puede usarse en tareas de varios pasos (descomposición de problemas, resúmenes con inferencia) siempre que la secuencia de entrada no supere 1024 tokens.
- Sistemas de atención al cliente multi-turno: el runtime permite concatenar hasta 16 384 tokens de caché, de modo que conversaciones largas pueden reutilizar contexto de turnos previos en el NPU.
- Clasificación y enrutado de consultas: el router se mantiene en 8 bits, así que es viable usar el modelo para tareas de decisión de bajo coste energético en dispositivos embebidos.
- Prototipos de investigación sobre cuantización en NPU: el repositorio permite reproducir la evaluación de *retention* MMLU (98,83%) y comparar artefactos compilados `all` frente a `global8` con distinto grosor de chunk de prefill (128/256/512 por core).
- Validación de cadenas de compilación vLLM-mblt: el modelo se usó con `vllm-mblt==0.11.0` y el checkpoint exacto del upstream, lo que permite reproducir el pipeline de compilación completo para modelos EXAONE-Deep.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto | Muestras | Métrica | NPU | Float | Retention |
|---|---|---|---|---|---|---|---|
| mmlu_validation | mmlu-validation-5shot-accuracy@1 | validation/all-1531 | 1531 | Acc | 0,4396 | 0,4448 | 98,83% |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la información disponible. La evaluación documentada mide retención frente a la versión en coma flotante sobre el mismo conjunto de 1531 ejemplos.

## Requisitos de hardware

- Inferencia: exclusiva sobre NPU aries-rb de mobilint. El runtime indicado es `transformers-mblt==0.8.0` y `vllm-mblt==0.11.0`.
- VRAM estimada en GPU: no disponible, porque el artefacto compilado no está diseñado para ejecutarse en CUDA/ROCm.
- GPU recomendadas: no aplica; la compilación tiene como destino el acelerador aries-rb.
- Compatibilidad con consumer GPU: no documentada; el modelo usa formatos `decoder.mxq` que no son ejecutables por `llama.cpp` ni Ollama.
- Opciones de despliegue: `vllm-mblt` (usado en la evaluación), `transformers-mblt` y runtime nativo de mobilint.
- Latencia y throughput: no disponibles. Se documenta lote = 1, chunk de prefill 128/256/512 según modo de core y caches de prefill a 4096/8192/12288.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Soporte |
|---|---|---|---|---|
| EXAONE-Deep-2.4B (LG AI Research) | 2,4B | 32k (upstream) | EXAONE 1.1 - NC | GPU, `transformers` |
| EXAONE-Deep-2.4B-aries-rb (mobilint) | 2,4B | 1024 de secuencia, 16k de caché | EXAONE 1.1 - NC | Solo NPU aries-rb |
| Gemma 2 2B / Llama 3.2 3B / Qwen2.5 3B | 2–3B | 8k–128k | Licencias abiertas o permisivas | GPU, edge, GGUF |

La principal diferencia frente al modelo base es la compilación específica para aries-rb y la cuantización 4/8 bits, con una retención de precisión del 98,83% en MMLU. Frente a alternativas como Gemma 2 2B, Llama 3.2 3B o Qwen2.5 3B, este artefacto ofrece un formato propietario (`decoder.mxq`) que no es portable a otra infraestructura, a cambio de un camino de ejecución optimizado en NPU.

## Limitaciones y advertencias

- Licencia EXAONE AI Model License Agreement 1.1 - NC: uso comercial restringido; este repositorio no otorga derechos adicionales.
- El modelo no es portable: solo funciona en hardware aries-rb; no se puede desplegar en GPU con `vLLM` estándar, `llama.cpp`, Ollama o TGI.
- Contexto efectivo de 1024 tokens por secuencia; aunque la caché llega a 16 384 tokens, la longitud máxima de secuencia declarada en la compilación es 1024, lo que limita los casos de uso con entradas largas.
- Idiomas soportados no documentados en esta compilación (el base está orientado a coreano e inglés).
- La cuantización 4-bit en varias proyecciones introduce degradación de precisión (la retención MMLU es 98,83%), no cuantificada en otras tareas.
- No se dispone de información sobre sesgos, seguridad, RLHF o filtrado de contenidos en la compilación; al tratarse de un artefacto compilado, no incorpora medidas de seguridad adicionales.
- El tamaño del repositorio (25,8 GB) incluye artefactos intermedios que no son necesarios en tiempo de ejecución; es necesario filtrar por los archivos del runtime efectivo.
- La evaluación se ha realizado con un lote de 1 en despliegue real y un celda `global8` de evaluación; el comportamiento de concurrencia no está medido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/EXAONE-Deep-2.4B-aries-rb
- Modelo upstream: https://huggingface.co/LGAI-EXAONE/EXAONE-Deep-2.4B
- Checkpoint exacto: https://huggingface.co/LGAI-EXAONE/EXAONE-Deep-2.4B/tree/69d80cdf4784e2c182854d83e9b2d02494626a3e
- Licencia: https://huggingface.co/LGAI-EXAONE/EXAONE-Deep-2.4B/blob/69d80cdf4784e2c182854d83e9b2d02494626a3e/LICENSE
- Calibration dataset: https://huggingface.co/datasets/mobilint/EXAONE-Deep-2.4B_CalibrationDataset
- Runtime Python (PyPI): `transformers-mblt==0.8.0`
- Runtime vLLM (PyPI): `vllm-mblt==0.11.0`
