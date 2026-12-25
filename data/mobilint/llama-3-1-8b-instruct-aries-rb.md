# mobilint/Llama-3.1-8B-Instruct-aries-rb

## Resumen

Llama-3.1-8B-Instruct-aries-rb es la compilacion del modelo meta-llama/Llama-3.1-8B-Instruct realizada por Mobilint para su acelerador NPU aries-rb. No se trata de un modelo nuevo ni de un ajuste fino: es el mismo checkpoint de Meta, convertido al formato propietario `.mxq` con cuantizacion mixta de 4 y 8 bits y empaquetado junto a los artefactos de su runtime (transformers-mblt y vllm-mblt). El repositorio pesa 54,6 GB y contiene tanto el binario compilado para NPU (`decoder.mxq`, unos 4,08 GB) como un `model.safetensors` de 2,10 GB que actua como proxy dentro del grafo de ejecucion.

La variante compilada se identifica como `llm-s1024-c16k-cut3-all`, con longitud maxima de secuencia de 1024 tokens y cache de hasta 16.384 tokens. Incluye tres modos de nucleo (`single`, `global4`, `global8`), siendo `global8` el modo por defecto al cargar. Es relevante ahora porque permite ejecutar un modelo de 8.000 millones de parametros con calidad apenas degradada (95,05 % de retencion en MMLU frente al modelo en coma flotante) sobre hardware NPU de borde, sin depender de GPUs dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1, base meta-llama/Llama-3.1-8B-Instruct), compilado para NPU aries-rb |
| Parametros totales | 8B (modelo base); el checkpoint cuantizado declara 525.336.576 parametros en metadatos del Hub |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | maxSequenceLength 1024 tokens; maxCacheLength 16.384 tokens; longitudes de cache de prefill [4096, 8192, 12288] |
| Tipos de cuantizacion | Peso a 4 bits (ffn.down, ffn.gate, ffn.up, head, key, output, query) y 8 bits (router, value); activaciones a 16 bits (ffn.*, output) y 8 bits (head, key, query, router, value); sin sobreescritura por capa |
| Idiomas soportados | No disponible (heredados del modelo base Llama 3.1: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes, segun la model card de Meta) |
| Licencia | llama3.1 (licencia comunitaria de Llama 3.1 de Meta) |
| Formato de pesos | safetensors (model.safetensors) y formato propietario MXQ (decoder.mxq) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B Instruct: un transformer decoder-only denso con 8.000 millones de parametros, checkpoint `0e9e39f249a16976918f6564b8830bc894c89659`. Mobilint no ha reentrenado el modelo: ha tomado el checkpoint oficial de Meta y lo ha compilado para su NPU aries-rb mediante un proceso de cuantizacion post-entrenamiento (PTQ) con un conjunto de calibracion propio, `mobilint/Llama-3.1-8B-Instruct_CalibrationDataset` (revision `e5fdbff692261bf31864090932ed239fb72c6ff3`).

La compilacion aplica precision mixta: la mayoria de las proyecciones de la FFN y la atencion usan 4 bits de peso, mientras que `router` y `value` mantienen 8 bits, y las activaciones quedan en 16 bits en las capas FFN y en `output`, y en 8 bits en el resto. El despliegue soporta tres modos de nucleo con tamaños de chunk de prefill distintos: `global8` con chunks de 512 tokens (modo por defecto), `global4` con 256 y `single` con 128. El runtime trabaja con batch size 1.

## Capacidades

- Generacion de texto conversacional en formato instruct (heredado de Llama 3.1 8B Instruct).
- Razonamiento y comprension de lenguaje natural.
- Generacion de codigo y capacidad de seguir instrucciones estructuradas.
- Soporte multilingue segun el modelo base (ingles, aleman, frances, italiano, portugues, hindi, espanol, tailandes).
- Ejecucion en NPU aries-rb mediante transformers-mblt (0.8.0) y vllm-mblt (0.11.0).
- Seleccion de modo de nucleo (`single`, `global4`, `global8`) configurable en `config.json` al cargar.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Asistente conversacional en dispositivo de borde: el modelo corre en NPU aries-rb con 1024 tokens de secuencia y cache de hasta 16.384 tokens, apto para turnos multi-turno locales sin GPU ni nube.
- Generacion de codigo asistida en entornos aislados: la herencia instruct de Llama 3.1 permite completar y explicar codigo en una NPU de bajo consumo, util en entornos sin accelerador grafico.
- Atencion al cliente automatizada: los 16.384 tokens de cache permiten mantener historial de conversacion extenso; el modo `global8` con chunks de 512 reduce la latencia de prefill.
- Procesamiento de documentos en local: clasificacion, resumen y extraccion de datos de textos de hasta 1024 tokens de salida con confidencialidad total al no enviar datos a terceros.
- Evaluacion de pipelines de cuantizacion: el repositorio publica retencion frente al modelo float (95,05 % en MMLU), lo que sirve como referencia reproducible para validar despliegues PTQ en NPU.
- Prototipado con vLLM: la integracion con vllm-mblt permite reutilizar la API de vLLM para servir el modelo compilado en servidores con NPU aries-rb.
- Traduccion y redaccion multilingue: el modelo base soporta varios idiomas, aunque la ficha no documenta evaluacion especifica por idioma.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto | Muestras | Metrica | NPU | Float | Retencion |
|---|---|---|---|---|---|---|---|
| mmlu_validation | mmlu-validation-5shot-accuracy@1 | validation/all-1531 | 1531 | Accuracy | 0.6401 | 0.6734 | 95.05% |

La evaluacion se realizo sobre el conjunto completo de validacion con protocolo de 5 disparos, comparando la salida del modelo compilado para NPU frente al modelo en coma flotante con el mismo protocolo y seleccion de muestras. Las celdas `llm-s1024-c16k-cut3-all` y `llm-b16-s1024-c4k-cut3-global8` producen salidas identicas bit a bit, por lo que comparten puntuacion. No constan mas benchmarks publicados en la informacion disponible.

## Requisitos de hardware

- NPU aries-rb de Mobilint como dispositivo objetivo obligatorio; no se documenta ejecucion en GPU estandar sin el runtime mblt.
- Peso compilado `decoder.mxq` de ~4,08 GB junto a `model.safetensors` de ~2,10 GB; el repositorio completo ocupa 54,6 GB.
- Cuantizacion mixta intensiva (4 bits en la mayoria de proyecciones), lo que reduce sustancialmente la huella frente a los ~16 GB en bf16 del modelo original.
- Runtime batch size 1; no hay modo batch documentado para esta celda de despliegue (la celda batch `llm-b16-s1024-c4k-cut3-global8` es la usada para medir precision).
- Modos de nucleo disponibles: `single` (chunk 128), `global4` (chunk 256), `global8` (chunk 512, por defecto).
- Despliegue mediante `transformers-mblt` 0.8.0 o `vllm-mblt` 0.11.0; no se menciona soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct-aries-rb (este) | 8B (denso) | 1024 seq. / 16.384 cache | Mixta 4-8 bits en MXQ | llama3.1 | Hugging Face (mobilint), requiere NPU aries-rb |
| meta-llama/Llama-3.1-8B-Instruct | 8B (denso) | 128K tokens | bf16/fp16 | llama3.1 | Hugging Face (Meta), requiere GPU |
| Otros despliegues cuantizados de Llama 3.1 8B | 8B (denso) | Posiblemente reducido | GGUF/AWQ/GPTQ (no verificado) | llama3.1 | No disponible en esta informacion |

La ventaja diferencial del modelo de Mobilint es la compilacion especifica para su NPU con retencion de calidad documentada; su limitacion es la dependencia total del hardware aries-rb.

## Limitaciones y advertencias

- Sesgos y alucinaciones heredados del modelo base Llama 3.1 8B Instruct; no se documentan mitigaciones adicionales.
- Contexto funcional reducido a 1024 tokens de generacion en esta compilacion; la cache de 16.384 tokens no implica una ventana de contexto completa equivalente a la del modelo original.
- La cuantizacion a 4 bits provoca una perdida medible: 3,33 puntos porcentuales en MMLU (64,01 frente a 67,34).
- Restricciones de licencia Llama 3.1: uso comercial condicionado a los terminos de la licencia comunitaria de Meta; el repositorio no concede derechos adicionales.
- Requiere `trust_remote_code=True` y paquetes propietarios (transformers-mblt, vllm-mblt), lo que supone ejecutar codigo remoto en produccion.
- Solo funciona sobre NPU aries-rb; no hay ruta de inferencia documentada en GPUs convencionales.
- Batch size 1 en la celda de despliegue, lo que limita el throughput en cargas concurrentes.
- No se han documentado evaluaciones multilingues, de codigo ni de seguridad especificas para esta compilacion.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/Llama-3.1-8B-Instruct-aries-rb
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Checkpoint upstream: `meta-llama/Llama-3.1-8B-Instruct@0e9e39f249a16976918f6564b8830bc894c89659`
- Dataset de calibracion: https://huggingface.co/datasets/mobilint/Llama-3.1-8B-Instruct_CalibrationDataset/tree/e5fdbff692261bf31864090932ed239fb72c6ff3
- Licencia Llama 3.1: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
