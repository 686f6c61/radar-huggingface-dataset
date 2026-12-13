# BH-Language-AI/bs-base-1.2b-t20b

## Resumen

bs-base-1.2b-t20b es un modelo de lenguaje de tipo base (sin ajuste fino por instrucciones) desarrollado por BH-Language-AI, entrenado desde cero para el idioma bosnio. Se trata de un transformer decoder-only de 1.234 millones de parametros (1.385 millones contando embeddings segun los pesos en safetensors) con 17 capas, dimension de modelo 2304 y una ventana de contexto de 1024 tokens. Fue preentrenado sobre 20.000 millones de tokens durante 305.175 pasos, con un coste de 97,9 horas en 8 GPU NVIDIA L40S.

El modelo es relevante como ejemplo de entrenamiento from-scratch en un idioma de bajos recursos como el bosnio, con tokenizer propio (bs-65k, ByteLevel BPE de 65.536 entradas). No obstante, su propia model card documenta limitaciones severas: el corpus de entrenamiento es un 93 por ciento ekavica (variante serbia), por lo que el modelo rinde mejor en serbio que en bosnio, y al no haber pasado por SFT no sigue instrucciones.

En la actualidad el modelo se distribuye en formato estandar de Hugging Face con config.json, tokenizer.json y auto_map, lo que permite cargarlo con transformers, vLLM o cualquier cliente HF mediante trust_remote_code=True. Esta pensado como punto de partida para ajuste fino supervisado (SFT) posterior, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (custom architecture, bs_llm), 17 capas, d_model 2304, 18 cabezas, FFN 6144, embeddings atados (tied embeddings) |
| Parametros totales | 1.234 millones (1.384.987.392 segun safetensors, incluyendo embeddings); 1.083 millones sin embeddings |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (seq 1024) |
| Tipos de cuantizacion | no disponible (el repo distribuye pesos en bfloat16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | bosnio (bs); el corpus es 93 por ciento ekavica, con mejor rendimiento observado en serbio |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con config.json, tokenizer.json y auto_map para carga estandar |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de arquitectura propia (tag custom-architecture, modulo bs_llm) con 17 capas, dimension de modelo 2304, 18 cabezas de atencion, capa feed-forward de 6144 y embeddings atados, con una longitud de secuencia de 1024 tokens. El tokenizer es propio (bs-65k), un ByteLevel BPE con vocabulario de 65.536 entradas entrenado especificamente para bosnio.

El preentrenamiento cubre 20.000 millones de tokens en 305.175 pasos, completados en 97,9 horas sobre 8 GPU L40S, con un valor final de val_bpb de 0,9323. No se ha aplicado SFT ni RLHF/DPO: es un modelo estrictamente base. La model card advierte que el corpus de entrenamiento es un 93 por ciento ekavica (medido como ratio ijekavica/ekavica de 0,14 sobre 20.000 parrafos), lo que sesga el modelo hacia el serbio y penaliza la variante ijekavica del bosnio.

## Capacidades

- Generacion de texto autoregresiva en bosnio/serbio (continuacion de texto, no instrucciones).
- Prediccion de siguiente token y modelado de lenguaje puro.
- Cobertura lexica del bosnio y del serbio ekavico gracias al tokenizer bs-65k.
- Capacidad limitada de clasificacion de texto (14,0 en el subtest de classification de BosnianBench v3, practicamente a nivel de azar).
- No soporta tool calling de forma fiable en estado base (0,0 en tool_call sin SFT).
- No soporta agentes, razonamiento multi-paso ni thinking mode.
- No dispone de vision, audio ni capacidades multimodales.
- No sigue instrucciones: requiere SFT para uso conversacional.

## Casos de uso

- Punto de partida para SFT en bosnio: el modelo sirve como base para ajuste fino supervisado; la propia model card documenta que un SFT de 1.2B alcanza 50,52 en BosnianBench v3 frente al 3,89 del base, lo que lo convierte en la razon principal de su publicacion.
- Investigacion en entrenamiento from-scratch de idiomas de bajos recursos: permite reproducir y estudiar el pipeline de preentrenamiento (20B tokens, tokenizer propio, 8xL40S) como referencia metodologica.
- Generacion de texto y completado en corpus bosnios/serbios: util para tareas de continuacion de texto o aumento de datos donde no se requiere seguir instrucciones.
- Experimentos de tokenizacion: el tokenizer bs-65k puede evaluarse de forma aislada para medir eficiencia de compresion en bosnio frente a tokenizers multilingues.
- Baseline academico: sirve como referencia de comparacion para modelos bosnios de tamano similar en trabajos de evaluacion linguistica.
- Fine-tuning para tareas especificas de clasificacion o etiquetado: partiendo del base y con un dataset supervisado, puede adaptarse a clasificacion de texto o etiquetado morfologico, dado que el base por si solo rinde a nivel de azar en esa tarea.
- Estudio de sesgo dialectal: el desequilibrio ekavica/ijekavica documentado lo hace util para investigar el impacto del sesgo de corpus en modelos de idiomas con variantes dialectales.

## Benchmarks y rendimiento

Resultados en BosnianBench v3 (2.704 items, greedy, max_new=128), segun la model card:

| Modelo | overall | tool_call | classification | ijekavica | reading | topic_sib200 | diacritics |
|---|---|---|---|---|---|---|---|
| bs-sft-375m-v4 | 48,32 | 53,7 | 89,6 | 74,8 | 0,4 | 77,0 | 34,1 |
| bs-sft-1.2b-v4 (1 epoca) | 50,52 | 81,7 | 79,4 | 56,5 | 0,8 | 77,0 | 48,0 |
| bs-sft-1.2b-v4-4ep (4 epocas, solo predicciones) | 48,56 | 81,7 | 75,4 | 55,8 | 3,5 | 83,8 | 39,4 |
| bs-base-1.2b-t20b (sin SFT) | 3,89 | 0,0 | 14,0 | 8,0 | 0,2 | 0,0 | 0,3 |

La model card advierte que no es un benchmark limpio para modelos de terceros: usa su propio tokenizer y su propio mix de SFT. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 2,8 GB de pesos, mas overhead de activaciones y cache KV; en la practica unos 4-6 GB para contexto de 1024 tokens.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas (RTX 3060 8GB, RTX 4060, RTX 4070, RTX 4090). En cuantizacion de 8 bits o 4 bits cabria en GPUs de 4-6 GB, aunque no se distribuyen pesos GGUF oficiales.
- GPU recomendadas para produccion: L40S (la usada en entrenamiento), A100, H100 para mayor throughput; para desarrollo, cualquier RTX con 8 GB o mas.
- Opciones de despliegue: transformers (con trust_remote_code=True), vLLM (soportado segun la model card), cualquier cliente HF compatible con auto_map. No se documenta soporte oficial de llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bs-base-1.2b-t20b | 1,23B | 1024 | Base from-scratch en bosnio | Apache 2.0 | Hugging Face |
| bs-sft-1.2b-v4 | 1,2B (misma base) | 1024 | SFT sobre esta misma base | no disponible | Hugging Face (BH-Language-AI) |
| bs-sft-375m-v4 | 375M | no disponible | SFT, modelo mas pequeno de la misma familia | no disponible | Hugging Face (BH-Language-AI) |

No se dispone de datos de benchmarks de modelos externos comparables en la informacion proporcionada, por lo que la comparativa con alternativas de otros desarrolladores queda como no disponible.

## Limitaciones y advertencias

- El corpus es un 93 por ciento ekavica: el modelo habla mejor serbio que bosnio, y la variante ijekavica es su tarea mas debil (8,0 frente a 74,8 de un SFT de 375M).
- Es un modelo base sin SFT: no sigue instrucciones y obtiene 3,89 overall en BosnianBench v3, por debajo de modelos SFT mucho mas pequenos.
- Riesgo alto de alucinacion y de generacion incoherente en tareas de instruccion o razonamiento.
- El subtest de reading rinde entre 0 y 3 por ciento, probablemente por ser demasiado dificil para este tamano.
- El buen resultado en tool_call de los modelos SFT de la familia no generaliza necesariamente: depende del mix de SFT.
- El benchmark BosnianBench v3 no es limpio para modelos de terceros (tokenizer y mix de SFT propios).
- Ventana de contexto corta (1024 tokens), insuficiente para tareas de contexto largo.
- Licencia Apache 2.0 permite uso comercial, pero el estado base hace necesario un SFT previo para cualquier aplicacion en produccion.
- Requiere trust_remote_code=True, lo que implica ejecutar codigo del autor del modelo; conviene auditar el codigo antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bs-base-1.2b-t20b
- Benchmark BosnianBench (dataset): https://huggingface.co/datasets/BH-Language-AI/bosnianbench-retrieval
- Predicciones del modelo base: https://huggingface.co/datasets/BH-Language-AI/bosnianbench-retrieval/blob/main/predictions/1p2b-base.jsonl
