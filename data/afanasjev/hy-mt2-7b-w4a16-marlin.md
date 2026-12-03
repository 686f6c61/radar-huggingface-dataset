# afanasjev/Hy-MT2-7B-W4A16-Marlin

## Resumen

Hy-MT2-7B-W4A16-Marlin es una cuantizacion GPTQ de 4 bits en pesos con activaciones de 16 bits (W4A16) del modelo de traduccion tencent/Hy-MT2-7B, desarrollado por Tencent y publicado bajo licencia Apache 2.0. La cuantizacion la ha realizado el usuario afanasjev mediante llm-compressor en el formato compressed-tensors, optimizada para ejecutar los kernels Marlin en GPUs NVIDIA, lo que permite servir un modelo de traduccion de 7.500 millones de parametros en tarjetas consumer de 24 GB de VRAM como la RTX 3090 o la RTX 4090.

El modelo base emplea la arquitectura HunYuanDenseV1 en variante densa, con 7.504.568.320 parametros totales segun los pesos safetensors del repositorio (14,0 GB). La cuantizacion mantiene la capa lm_head en precision original y utiliza un tamano de grupo de 128, lo que reduce el peso del checkpoint a aproximadamente la mitad respecto al modelo en bf16/fp16. El contexto declarado en la receta de despliegue de vLLM asciende a 32.768 tokens, configurable mediante max-model-len.

Su relevancia practica es doble: por un lado, permite desplegar un modelo especializado en traduccion multilingue en hardware asequible con vLLM y kernels Marlin; por otro, el proceso de calibracion se ha disenado especificamente para el formato de chat del modelo, cubriendo pares de frases paralelas en idiomas germanicos, romanicos, eslavos, turquicos, CJK, arabe, devanagari, tailandes y vietnamita. Es, por tanto, una pieza orientada a produccion para pipelines de traduccion automatica, no un modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HunYuanDenseV1 (transformer denso) |
| Parametros totales | 7.504.568.320 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (segun receta de vLLM del autor) |
| Tipos de cuantizacion | W4A16 GPTQ (4 bits pesos, 16 bits activaciones), group size 128, formato compressed-tensors; lm_head sin cuantizar |
| Idiomas soportados | no disponibles de forma exhaustiva; la calibracion cubre idiomas germanicos, romanicos, eslavos, turcos, CJK, arabe, devanagari, tailandes y vietnamita |
| Licencia | Apache 2.0 (heredada de tencent/Hy-MT2-7B) |
| Formato de pesos | safetensors (compressed-tensors), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion, no un entrenamiento desde cero. La arquitectura subyacente es HunYuanDenseV1 en variante densa, un transformer de 7.500 millones de parametros orientado a traduccion automatica. La cuantizacion se realizo con GPTQ en esquema W4A16 (pesos de 4 bits enteros, activaciones de 16 bits) con group size 128, usando llm-compressor y exportando en compressed-tensors para que vLLM pueda aplicar los kernels Marlin. La capa de salida (lm_head) se mantiene en su precision original para preservar la calidad del vocabulario de salida.

El conjunto de calibracion consta de 6.144 pares de frases multilingues extraidos de Helsinki-NLP/opus-100 (particion train), abarcando 12 pares de idiomas y 24 direcciones de traduccion, con max_seq_length de 2048 y empaquetado. Cada muestra se renderiza como un intercambio completo en el formato de chat propio del modelo: instruccion de traduccion seguida de la traduccion de referencia como turno del asistente. Este diseno hace que las estadisticas de cuantizacion cubran tanto la lectura de la peticion como la escritura de la traduccion, en los alfabetos con los que el modelo se usa realmente. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion de su dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Traduccion automatica multilingue en 24 direcciones sobre 12 pares de idiomas segun la calibracion, con cobertura de alfabetos latino, cirilico, CJK, arabe, devanagari, tailandes y vietnamita.
- Generacion de texto condicionada por instrucciones en formato de chat (el modelo base es de tipo text-generation con pipeline de traduccion).
- Seguimiento de instrucciones de traduccion con referencia de estilo o contexto, gracias al formato de intercambio instruccion-respuesta usado en calibracion.
- Procesamiento de entradas largas de hasta 32.768 tokens, util para documentos completos o conversaciones multi-turno.
- Compatibilidad con tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o modo thinking: no disponibles en la informacion proporcionada.
- Despliegue eficiente en vLLM con kernels Marlin, incluyendo prefix caching, chunked prefill y KV cache en int8 por token y cabeza.

## Casos de uso

- Traduccion de documentacion tecnica en produccion: el modelo puede procesar secciones de hasta 32.768 tokens en una sola pasada, lo que permite traducir manuales o referencias de API manteniendo coherencia terminologica dentro del mismo documento.
- Localizacion de interfaces y contenidos web: con un checkpoint de 14 GB que cabe en una RTX 4090, se puede montar un servicio interno de traduccion con vLLM y atender peticiones concurrentes (hasta 64 secuencias simultaneas en la receta del autor) sin depender de APIs externas.
- Traduccion de soporte al cliente multi-turno: el modelo se ha calibrado con intercambios completos en formato chat, por lo que mantiene el contexto de conversaciones largas y puede traducir hilos de tickets o correos encadenados.
- Pipelines de subtitulado y transcripcion: la ventana de 32.768 tokens y el soporte de chunked prefill permiten traducir transcripciones extensas por bloques, con prefix caching para reutilizar contexto entre segmentos.
- Investigacion en traduccion automatica de bajo recurso: los pares de opus-100 usados en calibracion incluyen idiomas eslavos, turcos y del sudeste asiatico, lo que facilita experimentos comparativos sobre un mismo checkpoint cuantizado.
- Despliegue en entornos con GPU consumer: al ejecutarse con vLLM en RTX 3090 o 4090 de 24 GB, es viable para equipos pequenos, laboratorios o prototipos que no disponen de A100/H100.
- Evaluacion de tecnicas de cuantizacion: al publicar el autor la receta reproducible en vllm-quant, sirve como referencia para medir el impacto de W4A16 Marlin frente al modelo en bf16 en tareas de traduccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de calidad de traduccion (BLEU, COMET, chrF) ni comparaciones con el modelo base sin cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 14,0 GB en disco; en vLLM con dtype half y KV cache en int8 por token y cabeza, la receta del autor asume un unico GPU de 24 GB con gpu-memory-utilization 0,95.
- GPU recomendadas: RTX 3090 y RTX 4090 (24 GB) son el objetivo explicito del autor por la disponibilidad de kernels Marlin. Para mayor concurrencia o contexto completo de 32.768 tokens con lotes grandes, se recomienda A100 40/80 GB o H100.
- Cabe en GPU consumer: si, en RTX 3090, RTX 4090 y, previsiblemente, en cualquier GPU con 24 GB o mas que soporte Marlin y compressed-tensors.
- Opciones de despliegue: vLLM es la via soportada y documentada (con tensor-parallel-size 1, max-model-len 32768, max-num-seqs 64, max-num-batched-tokens 16384, enable-chunked-prefill, enable-prefix-caching, async-scheduling y kv-cache-dtype int8_per_token_head). El formato compressed-tensors tambien es consumible desde transformers con trust-remote-code. Soporte en llama.cpp, Ollama o TGI: no disponible en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles; la model card no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy-MT2-7B-W4A16-Marlin (este) | 7.504.568.320 | 32.768 | W4A16 GPTQ, group 128, Marlin | Apache 2.0 | Hugging Face, 71 descargas |
| tencent/Hy-MT2-7B (base) | 7B | no disponible | bf16/fp16 original | Apache 2.0 | Hugging Face |
| Alternativas de traduccion de ~7B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a la ausencia de alternativas documentadas.

## Limitaciones y advertencias

- Al ser una cuantizacion de 4 bits, puede producirse una degradacion de calidad frente al modelo base en idiomas de bajos recursos o alfabetos poco representados en la calibracion; no se han publicado metricas que lo cuantifiquen.
- La calibracion cubre 12 pares de idiomas y 24 direcciones; el rendimiento fuera de ese conjunto no esta garantizado y la lista completa de idiomas soportados no esta disponible.
- Riesgo de alucinacion inherente a los modelos generativos: en traduccion puede introducir contenido no presente en el texto origen, especialmente con entradas muy largas o ambiguas.
- Sesgos: no se documenta ninguna evaluacion de sesgos del modelo base ni del checkpoint cuantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base tencent/Hy-MT2-7B y de los datos de calibracion (opus-100) en el contexto de despliegue.
- El checkpoint depende de kernels Marlin y del formato compressed-tensors; en hardware no NVIDIA o en versiones antiguas de vLLM el soporte puede ser limitado.
- La receta de vLLM usa trust-remote-code, lo que implica ejecutar codigo del repositorio del modelo; conviene auditar el codigo antes de desplegarlo en produccion.
- No hay informacion sobre tool calling, agentes ni capacidades multimodales; no debe asumirse que las tiene.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/afanasjev/Hy-MT2-7B-W4A16-Marlin
- Modelo base: https://huggingface.co/tencent/Hy-MT2-7B
- llm-compressor: https://github.com/vllm-project/llm-compressor
- vllm-quant (receta de cuantizacion): https://github.com/afanasjev82/vllm-quant
- Dataset de calibracion: Helsinki-NLP/opus-100 (https://huggingface.co/datasets/Helsinki-NLP/opus-100)
