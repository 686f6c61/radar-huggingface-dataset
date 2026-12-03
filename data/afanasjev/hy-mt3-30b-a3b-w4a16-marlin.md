# afanasjev/Hy-MT3-30B-A3B-W4A16-Marlin

## Resumen

Hy-MT3-30B-A3B-W4A16-Marlin es una cuantizacion GPTQ de 4 bits (pesos W4, activaciones A16) del modelo de traduccion tencent/Hy-MT3-30B-A3B, el miembro insignia de la tercera generacion de la familia Hy de Tencent. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 30.064.725.888 parametros totales y aproximadamente 3.000 millones activos por token, disenado especificamente para traduccion automatica y distribuido bajo licencia Apache 2.0. La cuantizacion la firma el usuario afanasjev mediante llmcompressor y el wrapper vllm-quant, y su objetivo es reducir el peso del checkpoint hasta 16,3 GB para que quepa en GPUs de consumo de 24 GB como la RTX 3090 o la RTX 4090.

La relevancia de esta ficha es doble: por un lado, documenta un modelo de traduccion MoE de gran calidad (102 idiomas segun la model card) y, por otro, demuestra una ruta de despliegue practica para servir un modelo de 30B en hardware asequible usando los kernels Marlin de vLLM. El checkpoint se distribuye en formato `compressed-tensors`, con los gates del router MoE y la cabeza `lm_head` en precision original para preservar la estabilidad del enrutamiento.

Es importante notar que esta ficha describe la version cuantizada, no el modelo original de Tencent: las capacidades y benchmarks del modelo base no se reproducen necesariamente al 100 % tras la cuantizacion, y el autor no publica evaluaciones comparativas en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (`hy_v3`, 128 + 1 expertos compartidos) |
| Parametros totales | 30.064.725.888 |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible en la model card (el ejemplo de despliegue usa `--max-model-len=32768`) |
| Tipos de cuantizacion | W4A16 GPTQ (group size 128), formato compressed-tensors para kernels Marlin |
| Idiomas soportados | 102 idiomas (segun la model card del checkpoint) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base `tencent/Hy-MT3-30B-A3B` emplea una arquitectura MoE denominada `hy_v3` con 128 expertos enrutados mas 1 experto compartido. Con 30B parametros totales y solo ~3B activos por token, el coste computacional por token es comparable al de un modelo denso de 3B, lo que explica su viabilidad en GPUs de 24 GB una vez cuantizado. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden a la documentacion del modelo original de Tencent, que no se incluye en la informacion disponible.

La cuantizacion se realizo con GPTQ W4A16 y group size 128 mediante `llmcompressor`, con carga secuencial capa por capa. Se excluyeron de la cuantizacion `lm_head` y las capas `mlp.gate` (los gates del router MoE) para preservar la estabilidad del enrutamiento. El conjunto de calibracion consistio en 6144 pares de frases multilingues de Helsinki-NLP/opus-100 (12 pares / 24 direcciones) formateados como intercambios completos en el chat template del modelo, con `max_seq_length=2048` y enrutamiento de todos los expertos durante la calibracion (`moe_calibrate_all_experts`). La calibracion cubre lenguas germanicas, romances, eslavas y turquicas, CJK, arabe, devanagari, thai y vietnamita.

## Capacidades

- Traduccion automatica multilingue en 102 idiomas, con especial cobertura de pares europeos, CJK, arabe, devanagari, thai y vietnamita.
- Generacion de texto condicionada por instrucciones de traduccion en formato chat.
- Manejo de conversaciones de traduccion con contexto largo (hasta 32K tokens en la configuracion de vLLM de ejemplo).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo esta orientado a traduccion.
- Capacidades de vision o audio: no disponibles.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Traduccion de documentacion tecnica: el modelo puede procesar fragmentos largos (hasta 32K tokens en el despliegue de ejemplo) manteniendo coherencia terminologica en pares como ingles-espanol o aleman-frances, gracias a su ventana de contexto y a la calibracion sobre pares de opus-100.
- Localizacion de interfaces y textos de producto: con 102 idiomas y formato chat, se puede integrar en pipelines de localizacion que envían lotes de cadenas con una instruccion de traduccion y reciben la version traducida, reduciendo el coste frente a APIs propietarias.
- Atencion al cliente multilingue: el modelo puede traducir mensajes entrantes de usuarios en tiempo real en un sistema de soporte; su tamano activo de ~3B permite latencias bajas en una RTX 4090 con vLLM y batching continuo.
- Traduccion de articulos y contenidos editoriales: la ventana de 32K tokens permite procesar secciones completas sin truncar, preservando el contexto discursivo entre parrafos.
- Subtitulado y transcripcion multilingue: combinado con un ASR, el modelo puede traducir segmentos de subtitulos manteniendo consistencia de nombres propios y terminologia a lo largo de un video.
- Investigacion en traduccion automatica: al ser Apache 2.0 y estar disponible en formato comprimido, sirve como baseline reproducible para experimentos de cuantizacion, evaluacion de calidad por idioma o comparacion de estrategias de decodificacion.
- Despliegue en infraestructura propia: organizaciones con requisitos de soberania de datos pueden servir el modelo en una unica RTX 3090 sin depender de servicios externos, usando la receta de vLLM documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del checkpoint cuantizado no incluye tablas de MMLU, HumanEval, GSM8K, BLEU, COMET ni comparaciones con otros modelos de traduccion.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 16,3 GB en disco; con overhead de KV cache y activaciones, el autor valida el despliegue en una RTX 3090 de 24 GB con `--gpu-memory-utilization=0.97`.
- GPU recomendadas: RTX 3090 y RTX 4090 (24 GB) para inferencia en una sola tarjeta; A100, H100 y L40S para mayor throughput y contexto.
- Cabe en GPU de consumo: si, en RTX 3090 y RTX 4090 de 24 GB; no se garantiza en tarjetas de 16 GB o menos.
- Opciones de despliegue: vLLM con kernels Marlin (recomendado por el autor), con `transformers>=5.6.0` para soporte nativo de `hy_v3`. Otros motores como llama.cpp, Ollama o TGI no estan documentados para este checkpoint.
- Latencia y throughput estimados: no disponibles; la model card solo incluye la configuracion de vLLM con `--max-num-seqs=32`, `--max-num-batched-tokens=8192`, chunked prefill, prefix caching y KV cache en `int8_per_token_head`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hy-MT3-30B-A3B-W4A16-Marlin (esta ficha) | 30B totales / ~3B activos | no disponible (32K en ejemplo) | Apache 2.0 | Hugging Face, vLLM |
| tencent/Hy-MT3-30B-A3B (modelo base) | 30B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de traduccion de ~30B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa con alternativas como NLLB, M2M-100 o modelos propietarios de traduccion.

## Limitaciones y advertencias

- La cuantizacion W4A16 puede degradar la calidad de traduccion respecto al modelo base, especialmente en idiomas de bajos recursos o scripts no cubiertos por el conjunto de calibracion; el autor no publica evaluaciones de la perdida de calidad.
- El conjunto de calibracion cubre 12 pares de idiomas y 24 direcciones; aunque la model card declara 102 idiomas, la calibracion no cubre todos ellos, lo que puede introducir sesgos en el rendimiento por idioma.
- Riesgo de alucinacion y de omision de contenido en textos largos o con terminologia especializada; no se documentan mitigaciones.
- Requiere `transformers>=5.6.0` para el soporte nativo de `hy_v3`; versiones anteriores no cargaran el modelo.
- El checkpoint esta pensado para vLLM con kernels Marlin; otros motores de inferencia no estan validados y pueden no soportar el formato `compressed-tensors`.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los terminos del modelo base de Tencent y las condiciones de los datos de calibracion (opus-100).
- El modelo esta especializado en traduccion; no debe usarse como modelo generalista de razonamiento o codigo sin validacion previa.
- La model card no documenta sesgos conocidos, evaluaciones de seguridad ni comportamiento en dominios sensibles.

## Enlaces

- Hugging Face del checkpoint cuantizado: https://huggingface.co/afanasjev/Hy-MT3-30B-A3B-W4A16-Marlin
- Modelo base en Hugging Face: https://huggingface.co/tencent/Hy-MT3-30B-A3B
- Repositorio de la receta de cuantizacion: https://github.com/afanasjev82/vllm-quant
- Dataset de calibracion: https://huggingface.co/datasets/Helsinki-NLP/opus-100
