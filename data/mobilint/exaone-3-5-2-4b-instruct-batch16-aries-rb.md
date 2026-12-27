# mobilint/EXAONE-3.5-2.4B-Instruct-Batch16-aries-rb

## Resumen
Este repositorio contiene EXAONE-3.5-2.4B-Instruct compilado para la NPU Mobilint aries-rb, junto con los ficheros que carga el runtime. El modelo original lo desarrolla LG AI Research y aqui se distribuye una variante cuantizada con las proyecciones del transformer a 4 y 8 bits, calibrada con un conjunto propio del autor (mobilint) y evaluada con las librerias `transformers-mblt` 0.8.0 y `vllm-mblt` 0.11.0.

La relevancia de esta variante no esta en el modelo base, sino en su despliegue en hardware de inferencia dedicado: esquema `global8`, ventana de secuencia maxima de 1024 tokens, cache de hasta 4096 y batch de 16 peticiones por dispositivo. La retencion de precision frente al modelo en coma flotante en MMLU es del 95,62 % (0,5702 frente a 0,5963 en exactitud), un dato que permite cuantificar la perdida de calidad que introduce la cuantizacion por proyeccion.

El licenciamiento es la restriccion mas importante: hereda la licencia EXAONE AI Model License Agreement 1.1 - NC del upstream, que limita el uso a fines no comerciales y no concede derechos adicionales sobre la variante compilada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia EXAONE 3.5), compilado para NPU aries-rb en modo `global8` con core modes mixtos |
| Parametros totales | 2,4 mil millones (metadatos del Hub: 262.144.000 parametros de pesos completos) |
| Parametros activos | no disponible (no es MoE; router cuantizado a 8 bits presente en la tabla de proyecciones) |
| Longitud de contexto | `maxSequenceLength` 1024 y `maxCacheLength` 4096 (longitudes de cache de prefill: 1024, 2048, 3072) |
| Tipos de cuantizacion | Compilacion numerica por proyeccion: pesos 4 bits en ffn.down, ffn.gate, ffn.up, head, key, output, query; pesos 8 bits en router y value. Activaciones 16 bits en ffn.down, ffn.gate, ffn.up y output; 8 bits en head, key, query, router y value. Sin overrides por capa |
| Idiomas soportados | no disponible |
| Licencia | EXAONE AI Model License Agreement 1.1 - NC (`other`, restriccion no comercial) |
| Formato de pesos | Safetensors por un lado (`model.safetensors`, 1.048.576.128 bytes) y `decoder.mxq` (1.624.404.054 bytes) para la NPU; tokenizador en JSON/vocab/merges |

## Arquitectura y entrenamiento
El modelo base es un transformer decoder-only de la familia EXAONE 3.5 (2,4B parametros, variante Instruct). En este repositorio no hay entrenamiento nuevo: el contenido es una compilacion del checkpoint `LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct@ccce25bd39c141fe053e0bc75818a8f5fe962802` hacia el formato ejecutable de la NPU aries-rb, generada en la ejecucion `20261219T050527Z-84f740b2` y con variante `llm-b16-s1024-c4k-cut3-global8`.

La innovacion tecnica es la asignacion diferenciada de precision numerica: las proyecciones FFN y de atencion del bloque principal se cuantizan a 4 bits de peso con activaciones de 16 bits, mientras que router y value mantienen 8 bits para reducir la degradacion. El esquema de compilacion fija un cache de 4096 tokens con prefill troceado en 1024, 2048 y 3072, `maxCoreDataLength` de 256 y un chunk de prefill de 256 por core mode `auto`. El repositorio incluye un `proxy_exaone.py` para la carga con `trust_remote_code=True`. No se documenta en la informacion disponible la composicion del dataset de entrenamiento original ni si hubo RLHF o DPO.

## Capacidades
- Generacion de texto conversacional (la variante es Instruct y hereda el formato de chat del modelo base).
- Razonamiento de un solo turno y multi-turno dentro de un limite de 1024 tokens de secuencia por inferencia, con cache de hasta 4096.
- Ejecucion en paralelo con batch de 16 peticiones por dispositivo aries-rb.
- Ejecucion con `transformers-mblt` 0.8.0 y con `vllm-mblt` 0.11.0 mediante `trust_remote_code=True`.
- Capacidades especificas del modelo base (codigo, matematicas, multilingue) no estan documentadas en esta model card; no disponible.
- Soporte de tool calling, function calling y agentes: no documentado en la informacion disponible.

## Casos de uso
- Inferencia en appliance de NPU: desplegar un asistente conversacional sobre la aries-rb con batch 16, aprovechando el formato `decoder.mxq` y sin depender de GPUs.
- Procesamiento por lotes de prompts cortos: resumen, clasificacion o reescritura de textos de hasta 1024 tokens, agrupando 16 peticiones por ciclo para amortizar el prefill.
- Asistente de soporte en produccion: conversaciones de varios turnos mientras el historial quepa en los 4096 tokens de cache, con la precision MMLU del 95,62 % respecto al modelo en coma flotante como referencia de calidad.
- Generacion de microtextos y plantillas: modulos de mensajeria, respuestas JSON o campos de formulario, tarea adecuada para un modelo de 2,4B en un dispositivo de borde.
- Experimentacion en investigacion: linea base cuantizada en hardware NPU para comparar retencion frente al float con el mismo protocolo (`mmlu-validation-5shot-accuracy@1`).
- Prototipado interno no comercial: evaluacion de pipelines con `vllm-mblt` 0.11.0 antes de decidir si se migra a un modelo con licencia permisiva.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto | Muestras | Metrica | NPU | Float | Retencion |
|---|---|---|---|---|---|---|---|
| mmlu_validation | mmlu_validation/mmlu-validation-5shot-accuracy@1 | mmlu_validation/validation/all-1531 | 1531 | Acc | 0,5702 | 0,5963 | 95,62 % |

Solo se publica la evaluacion MMLU con conjuntos completos y la misma seleccion de muestras para float y NPU. No hay datos de throughput, latencia ni de otros benchmarks (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- Dispositivo objetivo: NPU Mobilint aries-rb (no GPU). Los artefactos `decoder.mxq` (aproximadamente 1,62 GB) y `model.safetensors` (aproximadamente 1,05 GB) conforman un repo de 8,3 GB por las copias intermedios y el tokenizador.
- VRAM de GPU equivalente: no disponible; no se declara soporte de CUDA para esta compilacion.
- GPU recomendadas: no aplica; el modelo esta compilado para aries-rb y depende de `transformers-mblt` y `vllm-mblt`.
- Cabe en GPU consumer: no disponible (no hay ruta de ejecucion documentada fuera de la NPU).
- Opciones de despliegue: `transformers-mblt` 0.8.0 y `vllm-mblt` 0.11.0, ambos con `trust_remote_code=True`; batch de runtime de 16, core mode `auto`, chunk de prefill de 256.
- Latencia y throughput estimados: no disponibles; el unico dato operativo es el batch 16 y el esquema de cache de 4096 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/EXAONE-3.5-2.4B-Instruct-Batch16-aries-rb | 2,4B | 1024 de secuencia / 4096 de cache | 4 y 8 bits por proyeccion (compilacion NPU) | EXAONE 1.1 - NC | Hugging Face, 423 descargas |
| LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct | 2,4B | no disponible en esta ficha (sin cuantizar) | safetensors en coma flotante | EXAONE 1.1 - NC | Hugging Face (upstream) |
| Otros modelos de 2-3B en safetensors/GGUF | no disponible | no disponible | GGUF Q4/Q8, safetensors | variable | no disponible |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada; la unica cifra cuantitativa es la exactitud MMLU de la variante NPU (0,5702) frente al float upstream (0,5963).

## Limitaciones y advertencias
- Licencia EXAONE AI Model License Agreement 1.1 - NC: uso no comercial; el repositorio mantiene la atribucion del upstream y no concede derechos adicionales.
- Dependencia total del runtime propietario (`transformers-mblt`, `vllm-mblt`) y de la NPU aries-rb: no hay portabilidad documentada a GPU o CPU.
- Ventana efectiva de 1024 tokens por inferencia: prompts y conversaciones mas largos no son viables aunque el cache alcance 4096.
- Perdida de calidad medida del 4,38 % de retencion en MMLU; en tareas de codigo, matematicas o razonamiento de varios pasos la degradacion no esta cuantificada.
- Riesgo de alucinacion inherente a un modelo de 2,4B; no se documentan evaluaciones de fidelidad, sesgos ni seguridad.
- Idiomas soportados no declarados; no se garantiza cobertura multilingue distinta del coreano e ingles del modelo base, dato no disponible aqui.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo incluido en el repositorio (`proxy_exaone.py`); auditar antes de usar en produccion.
- Batch 16 y core modes mixtos pueden afectar a la reproducibilidad numerica frente a una ejecucion individual.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/mobilint/EXAONE-3.5-2.4B-Instruct-Batch16-aries-rb
- Modelo base upstream: https://huggingface.co/LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct
- Checkpoint fijado: https://huggingface.co/LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct/tree/ccce25bd39c141fe053e0bc75818a8f5fe962802
- Licencia upstream: https://huggingface.co/LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct/blob/ccce25bd39c141fe053e0bc75818a8f5fe962802/LICENSE
- Dataset de calibracion: https://huggingface.co/datasets/mobilint/EXAONE-3.5-2.4B-Instruct_CalibrationDataset/tree/a5b9f1235cc0dd211865ad6446987d71978075b7
- Peticiones al modelo: https://huggingface.co/mobilint/EXAONE-3.5-2.4B-Instruct-Batch16-aries-rb/discussions
