# afanasjev/Hy-MT2-30B-A3B-W4A16-Marlin

## Resumen

Hy-MT2-30B-A3B-W4A16-Marlin es una cuantizacion GPTQ de 4 bits en pesos (W4A16) del modelo de traduccion tencent/Hy-MT2-30B-A3B, publicada por el usuario afanasjev. El modelo base es un transformer de tipo mezcla de expertos (MoE) con arquitectura `hy_v3`, 30.064.725.888 parametros totales y aproximadamente 3.000 millones de parametros activos por token, especializado en traduccion automatica multilingue. Esta version cuantizada reduce el peso del repositorio a 32,5 GB, lo que permite ejecutar el modelo en GPUs de consumo con 24 GB de VRAM como la RTX 3090 o la RTX 4090 mediante los kernels Marlin de vLLM.

La relevancia practica de esta ficha radica en que traslada un modelo de traduccion de 30B al terreno de hardware asequible sin reentrenar: el proceso de cuantizacion excluye el `lm_head` y las compuertas del enrutador MoE (`mlp.gate`) para preservar la estabilidad del enrutamiento, y calibra con 6144 pares de frases multilingues del corpus opus-100 en 24 direcciones de traduccion. La licencia Apache 2.0 heredada del modelo base permite uso comercial sin restricciones adicionales.

Se trata, por tanto, de un checkpoint de inferencia optimizado, no de un modelo nuevo: quien lo despliegue obtiene el comportamiento del modelo base de Tencent con menor huella de memoria, a cambio de la perdida de precision inherente a la cuantizacion de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`hy_v3`), 30B totales con ~3B activos por token |
| Parametros totales | 30.064.725.888 |
| Parametros activos | ~3.000 millones por token (aproximado, segun model card) |
| Longitud de contexto | 32.768 tokens en la configuracion de despliegue recomendada (`--max-model-len=32768`); el maximo nativo del modelo base no se especifica |
| Tipos de cuantizacion | W4A16 (pesos INT4, activaciones FP16), GPTQ con group size 128, formato `compressed-tensors`, kernels Marlin |
| Idiomas soportados | No disponible de forma explicita; la calibracion cubre lenguas germanicas, romances, eslavas y turquicas, CJK, arabe, devanagari, tailandes y vietnamita |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (`hy_v3`) de 30B parametros totales y unos 3B activos por token, disenado especificamente para traduccion automatica. La model card de esta cuantizacion no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO; esos datos corresponden a la documentacion de tencent/Hy-MT2-30B-A3B y no se reproducen aqui.

La innovacion tecnica de este checkpoint es el procedimiento de cuantizacion. Se aplica GPTQ W4A16 con tamano de grupo 128 mediante `llmcompressor`, con carga secuencial capa por capa para limitar el pico de memoria. Se mantienen en precision original el `lm_head` y todas las compuertas del enrutador MoE (`re:.*mlp\.gate$`), decision critica porque cuantizar el router degradaria la seleccion de expertos. La calibracion usa 6144 pares de frases de Helsinki-NLP/opus-100 en 12 pares de idiomas y 24 direcciones, con `max_seq_length=2048` y empaquetado, y activa `moe_calibrate_all_experts` para que todos los expertos reciban senal durante el proceso. Cada par se formatea como un intercambio completo en el chat template del modelo (instruccion de traduccion mas traduccion de referencia), de modo que las estadisticas cubren tanto la lectura de la peticion como la generacion de la salida en los alfabetos de uso real.

## Capacidades

- Traduccion automatica multilingue en 24 direcciones sobre 12 pares de idiomas, incluyendo combinaciones entre lenguas germanicas, romances, eslavas y turquicas.
- Cobertura de escrituras no latinas: CJK, arabe, devanagari, tailandes y vietnamita, segun la composicion del conjunto de calibracion.
- Generacion de texto condicionada por instrucciones en formato chat, ya que el modelo base se invoca mediante un template conversacional.
- Enrutamiento MoE con aproximadamente 3B parametros activos por token, lo que reduce el coste de computo frente a un denso de 30B.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, razonamiento multi-paso, vision, audio ni modo thinking.
- No se documenta soporte explicito de agentes ni de razonamiento encadenado.

## Casos de uso

- Traduccion de documentacion tecnica: el modelo procesa entradas de hasta 32768 tokens en la configuracion recomendada, suficiente para manuales y articulos largos en una sola pasada sin truncar el contexto.
- Localizacion de productos software: al cubrir 24 direcciones y alfabetos CJK, arabe y devanagari, permite generar cadenas de interfaz y textos de ayuda para mercados multiples desde un unico checkpoint desplegado en una RTX 4090.
- Traduccion de atencion al cliente en tiempo real: con `--max-num-seqs=32` y prefix caching habilitado, vLLM puede atender varias conversaciones concurrentes con baja latencia en 24 GB de VRAM.
- Procesamiento por lotes de corpus paralelos: la configuracion con chunked prefill y empaquetado permite traducir grandes volumenes de frases en pipelines offline, usando el modelo como motor de traduccion masiva.
- Subtitulado y transcripcion multilingue: la ventana de contexto amplia admite segmentos extensos de dialogo, y la calibracion sobre pares de frases favorece la coherencia en unidades cortas tipicas de subtitulos.
- Despliegue en infraestructura de gama media: al caber en una unica GPU de 24 GB con cuantizacion W4A16, sirve como alternativa a APIs de traduccion externas para equipos que necesitan mantener los datos en su propia infraestructura.
- Investigacion en cuantizacion de MoE: el checkpoint y el recetario publico en vllm-quant permiten reproducir el proceso y estudiar el impacto de excluir las compuertas del router de la cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas BLEU, COMET, MMLU ni comparaciones cuantitativas con el modelo base sin cuantizar.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 32,5 GB, pero la ejecucion con vLLM y `--gpu-memory-utilization=0.97` en una RTX 3090 de 24 GB es la configuracion validada por el autor, gracias a la carga con `--safetensors-load-strategy=prefetch` y a la cache KV en `int8_per_token_head`.
- GPU recomendadas: RTX 3090 y RTX 4090 (24 GB) segun la model card; para mayor margen de contexto y concurrencia, A100 40/80 GB o H100.
- Cabe en GPU de consumo: si, en RTX 3090 y RTX 4090 con 24 GB, con la configuracion de vLLM indicada.
- Opciones de despliegue: vLLM con kernels Marlin es la via documentada. El formato compressed-tensors es compatible con transformers, pero no se documenta despliegue con llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La configuracion recomendada fija `--max-num-seqs=32`, `--max-num-batched-tokens=8192` y captura de CUDA graphs de hasta 32 peticiones, lo que sugiere un objetivo de servicio interactivo mas que de maximo rendimiento por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy-MT2-30B-A3B-W4A16-Marlin (esta ficha) | 30B totales, ~3B activos | 32768 en config. vLLM | W4A16 GPTQ, Marlin | Apache 2.0 | Hugging Face, 85 descargas |
| tencent/Hy-MT2-30B-A3B (base) | 30B totales, ~3B activos | No disponible | FP16/BF16 original | Apache 2.0 | Hugging Face |
| Alternativas de traduccion de 30B comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la informacion proporcionada que permitan una comparacion cuantitativa rigurosa. La unica comparacion documentada es frente al modelo base, del que este checkpoint es una version cuantizada con perdida de precision no medida.

## Limitaciones y advertencias

- La cuantizacion W4A16 introduce perdida de precision respecto al modelo base; no se han publicado metricas que cuantifiquen la degradacion en calidad de traduccion.
- Los sesgos del modelo base se heredan sin cambios; la model card no documenta evaluaciones de sesgo.
- Riesgo de alucinacion en traduccion no evaluado: no hay datos sobre fidelidad en textos largos ni en dominios especializados.
- El conjunto de calibracion cubre 12 pares de idiomas y 24 direcciones; el rendimiento fuera de esas combinaciones no esta validado y puede degradarse mas que en el modelo sin cuantizar.
- El maximo de contexto nativo del modelo base no se especifica; los 32768 tokens corresponden a la configuracion de despliegue recomendada, no necesariamente al limite arquitectonico.
- El despliegue documentado depende de vLLM con `--trust-remote-code` y del formato compressed-tensors; no se garantiza funcionamiento en otros motores de inferencia.
- La licencia Apache 2.0 permite uso comercial, pero el checkpoint no incluye garantias ni soporte del autor de la cuantizacion.
- El modelo esta orientado a traduccion; su uso como modelo generalista de razonamiento o codigo no esta documentado ni validado.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/afanasjev/Hy-MT2-30B-A3B-W4A16-Marlin
- Modelo base: https://huggingface.co/tencent/Hy-MT2-30B-A3B
- Herramienta de cuantizacion llm-compressor: https://github.com/vllm-project/llm-compressor
- Recetario de cuantizacion vllm-quant: https://github.com/afanasjev82/vllm-quant
- Dataset de calibracion: Helsinki-NLP/opus-100 (https://huggingface.co/datasets/Helsinki-NLP/opus-100)
