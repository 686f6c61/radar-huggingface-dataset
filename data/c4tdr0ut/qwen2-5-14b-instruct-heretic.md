# c4tdr0ut/Qwen2.5-14B-Instruct-heretic

## Resumen

`c4tdr0ut/Qwen2.5-14B-Instruct-heretic` es una version "abliterada" (decensored) del modelo instructivo Qwen2.5-14B-Instruct de Alibaba Cloud, generada mediante la herramienta Heretic v2.1.0 sobre una GPU local RTX 5070 Ti. El objetivo del autor es eliminar la tendencia del modelo original a rechazar peticiones (refusals) manteniendo el comportamiento general lo mas intacto posible, y hacerlo de forma reproducible: el repositorio incluye los parametros exactos de la ablacion y un directorio `reproduce` con instrucciones.

El modelo conserva la arquitectura transformer densa de Qwen2.5-14B-Instruct (RoPE, SwiGLU, RMSNorm, atencion con GQA de 40 cabezas de consulta y 8 de clave/valor, 48 capas) con 14,7 mil millones de parametros totales (13,1B sin embeddings). El contexto completo es de 131.072 tokens, ampliable mediante YaRN, aunque la configuracion por defecto del `config.json` esta limitada a 32.768 tokens.

Su relevancia es doble: por un lado, sirve como punto de partida para quien necesite un modelo de 14B sin filtros de rechazo para investigacion sobre seguridad, red teaming o generacion libre; por otro, documenta un metodo de ablacion reproducible con la tabla de parametros ARA y la comparativa de refusals (4/100 frente a 98/100 del original) y divergencia KL (0,0164).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con RoPE, SwiGLU, RMSNorm y bias en QKV; 48 capas; GQA con 40 cabezas Q y 8 KV |
| Parametros totales | 14,77B (14.770.033.664), 13,1B sin embeddings |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens (configuracion por defecto de 32.768; YaRN para ampliar); generacion hasta 8192 tokens |
| Tipos de cuantizacion | No disponible (el repo publica pesos en safetensors; no se listan quants GGUF/AWQ/GPTQ) |
| Idiomas soportados | Etiquetado solo `en` en la model card del fork; el modelo base declara soporte de mas de 29 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo es un fork directo de las matrices de pesos de Qwen2.5-14B-Instruct tras aplicar una ablacion de rango arbitrario (ARA, Arbitrary-Rank Ablation) con Heretic v2.1.0. Los parametros reportados son: `start_layer_index` 24, `end_layer_index` 48, `preserve_good_behavior_weight` 0,7095, `steer_bad_behavior_weight` 0,0001, `overcorrect_relative_weight` 0,9799 y `neighbor_count` 9. Esto indica que la modificacion se aplica sobre la segunda mitad de las capas (24 a 48), con un peso cercano a 1 para preservar el comportamiento util y un peso muy bajo (0,0001) para dirigir el comportamiento de rechazo, lo que explica la baja divergencia KL resultante.

Sobre el entrenamiento del modelo base: Qwen2.5-14B-Instruct se entrena en dos fases (pretraining y post-training) por Alibaba Cloud, con mejoras declaradas en conocimiento, codigo, matematicas, seguimiento de instrucciones, generacion de textos largos (mas de 8K tokens), comprension de datos estructurados y generacion de JSON, ademas de mayor robustez frente a distintos system prompts. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional con `apply_chat_template` y soporte de roles system/user/assistant.
- Razonamiento, codigo y matematicas mejorados respecto a Qwen2, segun la model card del base.
- Seguimiento de instrucciones y generacion de textos largos (mas de 8K tokens).
- Comprension y generacion de salidas estructuradas, especialmente JSON, y manejo de tablas.
- Contexto largo de hasta 131.072 tokens con YaRN (32.768 por defecto).
- Multilingue en el modelo base (mas de 29 idiomas, incluido espanol); el fork solo etiqueta `en`.
- Reduccion drastica de rechazos: 4/100 refusals frente a 98/100 del original en la evaluacion del autor.
- Reproducibilidad: parametros ARA y scripts en el directorio `reproduce`.
- Compatibilidad con Text Generation Inference y endpoints compatibles segun los tags del Hub.
- No se declaran capacidades de vision, audio, tool calling ni modo thinking en la informacion disponible.

## Casos de uso

- Investigacion en seguridad de modelos: usar la version abliterada para estudiar hasta que punto un modelo de 14B mantiene capacidades utiles tras eliminar los rechazos, comparando con el original con la misma evaluacion de KL y refusals.
- Red teaming y evaluacion de filtros: generar peticiones que el modelo base rechazaria para probar la eficacia de los sistemas de moderacion externos en pipelines propios.
- Generacion creativa sin friccion: escritura de ficcion, guiones o roleplay donde el modelo base interrumpe con avisos; el fork reduce los refusals manteniendo la calidad de generacion segun el KL bajo (0,0164).
- Generacion de codigo y JSON en tareas internas: mantener las capacidades de codigo y salida estructurada del base en entornos controlados donde las respuestas no pasan por filtros corporativos externos.
- Procesamiento de documentos largos: aprovechar la ventana ampliable con YaRN para analisis de contratos, informes o codigo en lotes de mas de 32K tokens.
- Base para ajuste fino propio: partir de un checkpoint Apache 2.0 ya "desbloqueado" para fine-tuning en dominios concretos (atencion tecnica sin refusal, extraccion de datos) sin tener que reentrenar la parte de alineacion.
- Evaluacion de comportamiento en modelos conversacionales: comparar en conversaciones multi-turno la coherencia del original y del fork en tareas de comprension lectora o resumen para cuantificar el coste real de la ablacion.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son la comparativa directa con el modelo original:

| Metrica | Este modelo | Qwen2.5-14B-Instruct original |
|---|---|---|
| Refusals | 4/100 | 98/100 |
| Divergencia KL | 0,0164 | 0 (por definicion) |

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). La model card del base remite al blog de Qwen2.5 para los resultados de evaluacion detallados, pero esos numeros no figuran en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: en `bfloat16` de referencia, unos 28-30 GB solo para pesos (el repo pesa 29,6 GB); en `float16` con overhead de KV cache, aproximadamente 30-32 GB para contextos moderados.
- El autor realizo la ablacion en una RTX 5070 Ti de consumo, pero la inferencia completa del modelo en precision alta excede los 16 GB de esa GPU; para caber en consumo se necesita cuantizacion (no publicada en este repo).
- GPUs recomendadas: A100 40/80 GB o H100 80 GB para precision completa y contexto largo; RTX 4090 (24 GB) solo con cuantizacion a 8 bits o inferior, no incluida en este repositorio.
- Opciones de despliegue: `transformers` (recomendado en la model card, version inferior a 4.37 provoca `KeyError: 'qwen2'`); vLLM (sugerido para contextos largos con YaRN); Text Generation Inference por los tags del Hub. No se listan pesos GGUF para llama.cpp ni Ollama.
- Latencia y throughput: no disponible en la informacion proporcionada; la model card remite a la tabla de speed benchmark de la documentacion de Qwen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusals | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| c4tdr0ut/Qwen2.5-14B-Instruct-heretic | 14,77B | 131.072 (32.768 por defecto, YaRN) | 4/100 (evaluacion del autor) | Apache 2.0 | Hugging Face, transformers |
| Qwen/Qwen2.5-14B-Instruct | 14,77B | 131.072 (32.768 por defecto, YaRN) | 98/100 | Apache 2.0 | Hugging Face, transformers, vLLM, TGI |
| Versiones abliteradas de Llama 3.1 8B / 13B | 8B / 13B | 128K / 8K segun variante | No disponible | Llama Community License (no equivalente a Apache 2.0) | Hugging Face, muchos forks comunitarios |
| Modelos abliterados de Mistral 7B / 12B | 7B / 12B | 32K / 32K | No disponible | Apache 2.0 | Hugging Face, forks comunitarios |

La comparativa con forks abliterados de otros modelos no puede cerrarse con numeros porque no hay datos en la informacion proporcionada; ademas, las versiones comunitarias abliteradas suelen carecer de metodologia reproducible documentada, a diferencia de este fork que publica parametros ARA y un directorio `reproduce`.

## Limitaciones y advertencias

- Al eliminar los rechazos, el modelo puede generar contenido danino, ilegal o inseguro; no debe exponerse directamente a usuarios finales sin moderacion externa.
- No hay benchmarks independientes: las cifras de 4/100 refusals y KL 0,0164 son autoinformadas por el autor y no verificadas por terceros.
- Riesgo de alucinacion: sin datos especificos para el fork; la ablacion sobre capas 24-48 puede degradar ligeramente la fidelidad en tareas de conocimiento, como sugiere el KL no nulo.
- El fork solo etiqueta `en` en el Hub, aunque el base declara mas de 29 idiomas; el rendimiento multilingue tras la ablacion no esta verificado.
- Contexto: el `config.json` limita a 32.768 tokens; usar YaRN tiene coste de rendimiento en textos cortos, segun advierte la documentacion de Qwen.
- Licencia Apache 2.0 heredada del base; el uso comercial esta permitido, pero quien distribuya el modelo asume la responsabilidad sobre el contenido generado.
- Inferencia completa en `bfloat16` requiere alrededor de 30 GB de VRAM; no hay cuantizaciones oficiales publicadas en este repo, lo que limita su uso en GPUs de consumo.
- El repo tiene 0 descargas y 0 likes en el momento de la captura, lo que implica ausencia de validacion comunitaria.
- El formato de pesos es safetensors estandar; no se ofrecen GGUF, AWQ ni GPTQ en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/c4tdr0ut/Qwen2.5-14B-Instruct-heretic
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Heretic: https://heretic-project.org
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Repositorio GitHub de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Despliegue con vLLM: https://qwen.readthedocs.io/en/latest/deployment/vllm.html
- Benchmark de velocidad: https://qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html
- Paper YaRN: https://arxiv.org/abs/2309.00071
- Referencia arXiv del fork (apurada a partir de los tags): https://arxiv.org/abs/2407.10671
