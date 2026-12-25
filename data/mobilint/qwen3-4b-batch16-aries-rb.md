# mobilint/Qwen3-4B-Batch16-aries-rb

## Resumen

Qwen3-4B-Batch16-aries-rb es una compilacion de Qwen3-4B realizada por Mobilint para su acelerador NPU aries-rb, no un modelo entrenado desde cero. El repositorio contiene los artefactos que el runtime de Mobilint carga para ejecutar el modelo en el dispositivo, con una variante de compilacion concreta (`llm-b16-s1024-c4k-cut3-global8`) que fija un tamano de batch de 16, una longitud maxima de secuencia de 1024 tokens y una cache maxima de 4096 tokens.

El modelo subyacente es Qwen3-4B de Qwen, de la familia Qwen3 de 4.000 millones de parametros, redistribuido bajo licencia Apache 2.0. Su interes practico es que permite desplegar Qwen3-4B cuantizado (mayoritariamente a 4 bits con activaciones de 8 y 16 bits) sobre hardware NPU en lugar de GPU convencional, lo que abre la puerta a inferencia en dispositivos de bajo consumo con un throughput por lotes de 16 peticiones simultaneas.

La evaluacion publicada por el autor mide la retencion de precision frente al modelo en coma flotante sobre MMLU: 0,6558 en NPU frente a 0,6878 en float, es decir, un 95,35 % de retencion. Es un dato relevante para decidir si la perdida de calidad por cuantizacion es aceptable en produccion. El repositorio tiene un tamano de 12,2 GB y muy poca traccion (425 descargas, 0 likes) en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3 compilado para NPU Mobilint aries-rb (runtime `transformers-mblt` / `vllm-mblt`) |
| Parametros totales | 3.889.561.160 (4B, segun metadatos del Hub; checkpoint base Qwen3-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens de secuencia maxima; cache maxima 4096 tokens; longitudes de cache de prefill [1024, 2048, 3072] |
| Tipos de cuantizacion | Pesos a 4 bits en FFN (up, gate, down), head, key, query y output; 8 bits en router y value; activaciones a 16 bits en FFN y output, 8 bits en head, key, query, router y value |
| Idiomas soportados | No disponible (el modelo base Qwen3-4B es multilingue, pero la ficha de esta compilacion no declara idiomas) |
| Licencia | Apache 2.0 (heredada del modelo upstream) |
| Formato de pesos | `model.safetensors` (1.555.824.776 bytes) y `decoder.mxq` (2.368.979.993 bytes); codigo custom en `proxy_qwen3.py` |

Otros parametros de despliegue: batch runtime 16, `maxCoreDataLength` 256, chunk de prefill 256 por core mode, core modes mixtos (ejecutar con `core_mode` `auto`).

## Arquitectura y entrenamiento

La arquitectura corresponde a Qwen3-4B, un transformer decoder-only de la familia Qwen3, sobre el que Mobilint aplica una etapa de quantizacion y compilacion para su NPU aries-rb. La cuantizacion es heterogenea por proyeccion: las capas FFN, las proyecciones lineales de atencion y la head operan en 4 bits, mientras que las proyecciones value y router mantienen 8 bits, y las activaciones se mantienen en 16 bits en las proyecciones mas sensibles. No hay overrides de bits por capa.

Los datos de calibracion empleados proceden del dataset `mobilint/Qwen3-4B_CalibrationDataset` (revision `8b2f1a768d261702b41980ae71c97ef9feda13e1`). El checkpoint upstream es `Qwen/Qwen3-4B@1cfa9a7208912126459214e8b04321603b3df60c`. No hay informacion en la ficha sobre el entrenamiento del modelo base, sobre datos adicionales de ajuste o sobre grandes particulares de la compilacion (p. ej. detalles de fusión de capas o reorganizacion de pesos) mas alla de los metadatos de la variante (`llm-b16-s1024-c4k-cut3-global8`). La evaluacion se realizo con `transformers-mblt` 0.8.0 y `vllm-mblt` 0.11.0.

## Capacidades

- Generacion de texto autoregresiva en modo conversacional (`pipeline_tag: text-generation`, etiqueta `conversational`).
- Hereda las capacidades del modelo base Qwen3-4B: razonamiento, generacion de codigo y matematicas, pero no se documentan en la ficha de esta compilacion resultados ni ejemplos de estas capacidades.
- Soporte multilingue: no disponible en esta ficha; el modelo base es multilingue pero no se cuantifica ni verifica aqui.
- Procesamiento por lotes de hasta 16 peticiones simultaneas en el runtime, orientado a throughput.
- Contexto operativo de 1024 tokens de entrada por secuencia y cache de 4096.
- No se documentan en la ficha capacidades de tool calling, uso de agentes, modo pensamiento, vision ni audio para esta compilacion; aunque el modelo base Qwen3-4B puede disponer de algunas de ellas, no estan confirmadas en el artefacto publicado.

## Casos de uso

- Atencion al cliente automatizada en dispositivo: con 1024 tokens de contexto por turno y cache de 4096, el modelo puede sostener conversaciones multi-turno moderadas sobre NPU local, sin depender de GPU dedicada ni de la nube, con un lote de 16 sesiones concurrentes.
- Clasificacion y enrutado de tickets en tiempo real: apropiado para procesar hasta 16 peticiones en paralelo con una precision MMLU de 0,6558 en NPU, suficiente para tareas de clasificacion y respuesta breve en un despliegue edge.
- Asistente de escritura y resumen en aplicaciones de escritorio o quioscos: el artefacto esta compilado para hardware aries-rb y su consumo es adecuado para portatiles o PCs con NPU integrada, generando resumenes y respuestas cortas de hasta 1024 tokens de entrada.
- Extraccion estructurada de informacion de correos y documentos cortos: el modelo, heredado de Qwen3-4B, puede devolver campos clave tipo JSON siempre que el prompt quepa en 1024 tokens, con latencia controlada por el lote de 16.
- Prototipos de IAs conversacionales para domotica y dispositivos embebidos: la combinacion 4 bits en pesos y 8-16 bits en activaciones reduce la huella de memoria, lo que permite empotrar Qwen3-4B en instalaciones donde no cabe un modelo de 4 bits sin cuantizar.
- Pipeline de evaluacion y pruebas de cuantizacion: util para investigadores que quieran medir la degradacion de Qwen3-4B bajo distintos esquemas de cuantizacion, comparando sus resultados con el checkpoint float y con la variante no-batch `llm-s1024-c16k-cut3-all`.
- Generacion de codigo asistida en IDE sobre NPU local: viable para autocompletado y explicaciones breves (hasta 1024 tokens), aunque no se han publicado benchmarks de HumanEval para esta compilacion.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son de MMLU validation:

| Benchmark | Protocolo | Conjunto | Muestras | Metrica | NPU | Float | Retencion |
|---|---|---|---|---|---|---|---|
| mmlu_validation | mmlu-validation-5shot-accuracy@1 | mmlu_validation/validation/all-1531 | 1531 | Acc | 0.6558 | 0.6878 | 95,35 % |

No se han publicado en esta ficha resultados de HumanEval, GSM8K, MT-Bench ni otros benchmarks.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint aries-rb (no GPU estandar). El runtime `vllm-mblt` es el recomendado segun la evaluacion del autor.
- Huella de pesos: `decoder.mxq` ocupa unos 2,37 GB y `model.safetensors` unos 1,56 GB; el repositorio completo suma 12,2 GB, que incluye tokenizer y artefactos auxiliares. No se especifica VRAM/DRAM de trabajo separada de los pesos.
- GPU recomendadas: no disponible; el artefacto esta compilado especificamente para la NPU aries-rb y no se documenta ejecucion en A100, H100, RTX 4090 u otras GPU.
- Cabe en consumer GPU: no documentado; dependera de si el runtime `transformers-mblt` / `vllm-mblt` permite fallback a GPU. En la informacion disponible, la ejecucion se describe exclusivamente sobre aries-rb.
- Opciones de despliegue: `transformers-mblt` (0.8.0) y `vllm-mblt` (0.11.0); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles cifrados; se documenta un batch de 16, cache de prefill [1024, 2048, 3072] y chunk de prefill de 256 tokens, lo que sugiere optimizacion para throughput por lotes en lugar de latencia de una sola peticion.

## Comparativa con modelos similares

No hay datos comparativos en la informacion proporcionada. Los unicos puntos de referencia internos son otras celdas de la misma evaluacion del autor (no-batch `llm-s1024-c16k-cut3-all` y batch `llm-b16-s1024-c4k-cut3-global8`), y el modelo float Qwen3-4B con MMLU 0,6878. Para alternativas de la misma categoria (compilaciones cuantizadas de Qwen3-4B para NPU u otros aceleradores) habria que consultar repositorios similares de Mobilint u otros fabricantes, datos no disponibles en esta ficha.

## Limitaciones y advertencias

- La precision en MMLU cae del 0,6878 (float) al 0,6558 (NPU), una retencion del 95,35 %; en tareas sensibles a errores (razonamiento, codigo, matematicas) la degradacion puede ser mayor y no esta medida en esta ficha.
- La longitud de contexto efectiva es de 1024 tokens por secuencia; peticiones mas largas requeriran truncado o segmentacion manual.
- La cuantizacion es heterogenea y propia del compilador (4 bits en FFN/head/key/query/output, 8 bits en value/router); no es equivalente a un GGUF estandar ni a una cuantizacion uniforme como Q4_K_M, por lo que no se puede comparar directamente con las tablas habituales de cuantizacion de Qwen3-4B.
- Sesgos conocidos: no documentados en esta ficha; hereda los sesgos del checkpoint Qwen3-4B, que no se han caracterizado aqui.
- Riesgo de alucinacion: no documentado; al derivar de un modelo de 4B con 4 bits en pesos, es esperable que aumente respecto al checkpoint float.
- Idiomas: no hay lista declarada de idiomas soportados en la ficha de esta compilacion, por lo que cualquier uso multilingue debe validarse empiricamente.
- Licencia: Apache 2.0, uso comercial permitido; el repositorio hereda la licencia y attribution upstream sin conceder derechos adicionales.
- Dependencia de proveedor: el despliegue exige hardware aries-rb y paquetes `transformers-mblt` / `vllm-mblt`; no se documenta portabilidad a otras plataformas.
- La popularidad publicada es baja (425 descargas, 0 likes), por lo que conviene validar el reproducir resultados antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/Qwen3-4B-Batch16-aries-rb
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Checkpoint upstream: https://huggingface.co/Qwen/Qwen3-4B@1cfa9a7208912126459214e8b04321603b3df60c
- Dataset de calibracion: https://huggingface.co/datasets/mobilint/Qwen3-4B_CalibrationDataset/tree/8b2f1a768d261702b41980ae71c97ef9feda13e1
- Licencia: https://huggingface.co/Qwen/Qwen3-4B
