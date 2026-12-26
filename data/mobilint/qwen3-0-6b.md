# mobilint/Qwen3-0.6B

## Resumen

`mobilint/Qwen3-0.6B` es una compilación del modelo Qwen3-0.6B de Qwen para la NPU aries-rb de Mobilint, no un modelo entrenado desde cero. El repositorio empaqueta el checkpoint upstream (`Qwen/Qwen3-0.6B@c1899de2`) compilado en el formato propietario `decoder.mxq` junto con los ficheros que carga el runtime de Mobilint, de modo que cualquier desarrollador pueda desplegar el modelo sobre ese acelerador con `transformers-mblt` o `vllm-mblt`.

El problema que resuelve es acercar un modelo de lenguaje pequeño (155,6 millones de parámetros en los pesos reportados por el Hub) a un hardware específico de borde con cuantización mixta W8A8/W8A16 por proyección, sin perder calidad apreciable: la evaluación publicada muestra una retención del 99,16 % frente al modelo en punto flotante en MMLU (0,4624 frente a 0,4664 sobre 1531 muestras, protocolo 5-shot). La ventana de contexto compilada es de 1024 tokens con una caché máxima de 16384 tokens y longitudes de prefills de 4096, 8192 y 12288.

Es relevante ahora porque el repositorio se actualizó el 25 de diciembre de 2026 e incorpora tres modos de núcleo (`single`, `global4`, `global8`) compilados en el mismo artefacto, lo que permite elegir el paralelismo en tiempo de carga mediante `config.json` sin recompilar. La licencia sigue siendo Apache 2.0 heredada del modelo base.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer causal) compilado para NPU aries-rb |
| Parametros totales | 155.582.464 (según metadatos del Hub); 622.329.992 bytes en `model.safetensors` |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens en compilación (`maxSequenceLength`); `maxCacheLength` 16384 |
| Tipos de cuantizacion | W8A16 en `ffn.down`, `ffn.gate`, `ffn.up` y `output`; W8A8 en `head`, `key`, `query`, `router` y `value`; sin override por capa |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de `Qwen/Qwen3-0.6B`) |
| Formato de pesos | `safetensors` (peso de referencia), `decoder.mxq` (binario compilado para la NPU), `HF_RUNTIME_MANIFEST.json` |

Datos adicionales de compilación: variante `w8-s1024-c16k-cut3-all`, ejecución `20261219T101114Z-18eac9be`, `maxCoreDataLength` 256, tamaño de lote en runtime 1, `core_mode` por defecto `global8`, y tamaños de chunk de prefill por modo: 128 (`single`), 256 (`global4`) y 512 (`global8`).

## Arquitectura y entrenamiento

El modelo subyacente es la familia Qwen3 en su variante de 0,6 mil millones de parámetros, de arquitectura transformer causal con decoder. Este repositorio no entrena ni ajusta el modelo: parte del checkpoint upstream identificado por hash (`c1899de289a04d12100db370d81485cdf75e47ca`) y lo compila para el acelerador aries-rb de Mobilint. La calibración para la cuantización se realizó con el dataset `mobilint/Qwen3-0.6B_CalibrationDataset` (revisión `5554f0a5`), y el resultado se empaqueta en el fichero `decoder.mxq` junto con un proxy Python (`proxy_qwen3.py`) que adapta la interfaz de `transformers`.

No se documenta en la información disponible el volumen de tokens de entrenamiento, la composición del dataset original, ni si hubo etapas de RLHF o DPO: esos datos corresponden a la model card upstream de Qwen y no se reproducen aquí. La innovación técnica destacable de esta release es la compilación multi-modo de núcleos con cuantización mixta por proyección y bit-exactitud entre las celdas `w8-s1024-c16k-cut3-all` y `w8-b16-s1024-c4k-cut3-global8`, lo que permite reutilizar la misma puntuación de evaluación en ambas configuraciones. Se evaluó con `transformers-mblt` 0.8.0 y `vllm-mblt` 0.11.0.

## Capacidades

- Generación de texto autorregresiva en un único flujo conversacional (lote de runtime fijo a 1).
- Razonamiento de cadena de pensamiento heredado de Qwen3; la model card upstream menciona etiquetas think para separar el razonamiento de la respuesta final.
- Generación de código, matemáticas y tareas de comprensión lectora propias del modelo base Qwen3-0.6B.
- Soporte de uso conversacional con plantilla de chat de Qwen3 (tokenizer y `generation_config.json` incluidos).
- Ejecución en la NPU aries-rb mediante `transformers-mblt` o `vllm-mblt`, con selección de modo de núcleo (`single`, `global4`, `global8`) en tiempo de carga.
- Prefills segmentados de 4096, 8192 y 12288 tokens para gestionar entradas de mayor longitud que la ventana de 1024.
- Tool calling y comportamiento de agente: no documentados explícitamente en esta compilación; dependen de lo que soporte el checkpoint Qwen3-0.6B original.
- Capacidades de visión o audio: no disponibles en este repositorio.

## Casos de uso

- Inferencia de bajo coste en el borde sobre hardware Mobilint: el binario `decoder.mxq` está compilado específicamente para aries-rb, con lo que se evita el coste de portar el modelo a un runtime de propósito general y se saca partido a los modos `global4` y `global8` según el número de núcleos disponibles.
- Clasificación y etiquetado de textos cortos en producción: con una ventana de 1024 tokens y un modelo de 0,6B, encaja en tareas de enrutado de tickets, categorización de consultas o extracción de entidades donde la latencia importa más que la profundidad de razonamiento.
- Asistentes conversacionales de un solo turno o de contexto reducido en dispositivos integrados: el lote 1 y la caché de 16384 tokens permiten mantener historiales moderados sin salir del presupuesto de memoria del acelerador.
- Generación de código asistida en entornos con NPU dedicada: el modelo base Qwen3-0.6B es capaz de completar fragmentos y responder preguntas de programación; se usaría como autocompletado local o borrador de snippets, no como sustituto de modelos mayores.
- Evaluación comparativa de cuantización en pipelines de I+D: la release incluye métricas NPU frente a float con el mismo conjunto (MMLU 5-shot, 1531 muestras), lo que sirve como plantilla para medir la degradación de otras compilaciones propias.
- Sustitución de referencia en pruebas de integración: al ser bit-exacta con la celda de lote 16, la celda de despliegue sirve para validar resultados deterministas en CI frente a la configuración de producción.
- Prototipado educativo o demostraciones offline: al ser un modelo de 0,6B con licencia Apache 2.0, se puede redistribuir y desplegar en talleres o demos sin dependencias de API externas.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto de evaluación | Muestras | Métrica | NPU | Float | Retención |
|---|---|---|---|---|---|---|---|
| mmlu_validation | mmlu_validation/mmlu-validation-5shot-accuracy@1 | mmlu_validation/validation/all-1531 | 1531 | Acc | 0,4624 | 0,4664 | 99,16 % |

La model card indica que las celdas `w8-s1024-c16k-cut3-all` y `w8-b16-s1024-c4k-cut3-global8` se compilan desde el mismo NDE y producen salidas bit-exactas, por lo que comparten la puntuación anterior. No se publican otros benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint aries-rb. El repositorio no está pensado para ejecutarse en GPU convencional; la ruta soportada es `transformers-mblt` o `vllm-mblt` con `trust_remote_code=True`.
- Tamaño de artefactos: `decoder.mxq` ocupa 742.687.291 bytes y `model.safetensors` 622.329.992 bytes; el repositorio completo son 7,8 GB.
- VRAM estimada: no disponible para GPU, puesto que la compilación es específica de la NPU; como referencia, el checkpoint upstream Qwen3-0.6B en cuantizaciones de 16 bits ronda 1,2-1,5 GB de memoria de inferencia, pero no es la ruta soportada por este repositorio.
- GPUs recomendadas: no disponible; el autor no documenta despliegue en A100, H100, RTX 4090 ni similares para esta release.
- Cabe en GPU de consumo: no hay soporte documentado para GPUs de consumo en esta compilación; para eso habría que usar el repositorio upstream `Qwen/Qwen3-0.6B`.
- Opciones de despliegue: `transformers-mblt` 0.8.0 (transformers) y `vllm-mblt` 0.11.0 (vLLM). Con parámetros de compilación: `maxSequenceLength` 1024, `maxCacheLength` 16384, `maxCoreDataLength` 256, lote 1 en runtime y `core_mode` seleccionable entre `single`, `global4` y `global8`.
- Latencia y throughput: no disponibles. La model card sólo documenta el tamaño de chunk de prefill por modo (128, 256 y 512 tokens), sin cifras de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/Qwen3-0.6B (este) | 155.582.464 | 1024 en compilación (caché 16384) | 0,4624 (5-shot, 1531 muestras, NPU) | Apache 2.0 | Hugging Face, compilación NPU aries-rb |
| Qwen/Qwen3-0.6B (upstream) | 155.582.464 (aprox., mismo checkpoint) | No especificado en la información disponible | 0,4664 (float, mismo conjunto) | Apache 2.0 | Hugging Face, pesos safetensors estándar |
| Qwen3-1.7B | no disponible en la información proporcionada | no disponible | no disponible | Apache 2.0 (según el ecosistema Qwen3) | Hugging Face |
| Otros compilados para NPU de 0,6B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa más útil es frente al propio upstream: el compilado para aries-rb pierde 0,44 puntos porcentuales de accuracy en MMLU con respecto al float, a cambio de un binario ejecutable en la NPU y de una ventana de contexto fijada a 1024 tokens.

## Limitaciones y advertencias

- Sesgos: el modelo hereda los sesgos del checkpoint Qwen3-0.6B upstream; no han sido evaluados ni mitigados en esta compilación y no se documentan análisis al respecto.
- Alucinación: con 0,6B de parámetros y una accuracy de 0,4624 en MMLU 5-shot, la fiabilidad en tareas factuales o de razonamiento complejo es limitada; conviene restringir su uso a tareas acotadas y verificar salidas en contextos críticos.
- Contexto efectivo: la compilación limita `maxSequenceLength` a 1024 tokens, muy por debajo de otras configuraciones del modelo base; entradas más largas requieren gestionar prefill por segmentos (4096, 8192, 12288) sin ampliar la ventana real.
- Dependencia de hardware: el artefacto `decoder.mxq` está acoplado a la NPU aries-rb; no se puede ejecutar en GPU ni CPU sin recurrir al repositorio upstream.
- Ejecución de código remoto: la carga requiere `trust_remote_code=True`, lo que implica auditoría previa de `proxy_qwen3.py` y del manifiesto `HF_RUNTIME_MANIFEST.json` antes de usarlo en producción.
- Licencia: Apache 2.0 heredada del upstream, con atribución y aviso de licencia; el repositorio declara explícitamente que no concede derechos adicionales más allá del upstream.
- Lote fijo a 1 en runtime: la celda documentada con batching (`w8-b16-s1024-c4k-cut3-global8`) apenas modifica la caché a 4k; no hay evidencia de un alto throughput por batching en este repositorio.
- Idiomas: no disponibles en los metadatos; la cobertura multilingüe efectiva dependerá del tokenizer y del checkpoint Qwen3-0.6B, sin garantías documentadas aquí.
- Idiomas y tokenizer: no se especifica en la release la lista de idiomas soportados ni si el tokenizer fue modificado; debe validarse empíricamente por dominio de uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/Qwen3-0.6B
- Modelo base upstream: https://huggingface.co/Qwen/Qwen3-0.6B
- Checkpoint upstream concreto: https://huggingface.co/Qwen/Qwen3-0.6B@c1899de289a04d12100db370d81485cdf75e47ca
- Dataset de calibración: https://huggingface.co/datasets/mobilint/Qwen3-0.6B_CalibrationDataset/tree/5554f0a58de4a62b89997d77a0ef2be42fe029be
- Licencia upstream: https://huggingface.co/Qwen/Qwen3-0.6B (referencia de licencia Apache 2.0 utilizada por el autor)
