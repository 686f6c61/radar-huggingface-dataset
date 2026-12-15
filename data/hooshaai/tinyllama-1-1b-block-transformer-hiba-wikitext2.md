# Hooshaai/tinyllama-1.1b-block-transformer-hiba-wikitext2

## Resumen

`Hooshaai/tinyllama-1.1b-block-transformer-hiba-wikitext2` es un checkpoint experimental de la serie NeuralOps "LLaMA Attention Surgery Zoo", derivado de `TinyLlama/TinyLlama_v1.1` mediante la sustitucion quirurgica de las capas de atencion cuadratica por un operador de atencion jerarquica por bloques denominado `BlockTransformerHIBA`. El objetivo es reducir el coste computacional de la atencion (de O(n^2) a un esquema subcuadratico con atencion densa intra-bloque y atencion dispersa top-k inter-bloque) manteniendo la calidad de modelado del lenguaje, medida como perplejidad en WikiText-2.

El modelo conserva la arquitectura base de TinyLlama-1.1B (decoder LLaMA de 22 capas, hidden_size 2048, GQA 32Q:4KV) pero solo modifica 17 de las 22 capas de atencion, dejando 5 capas cuadraticas "ancla" en los indices [3, 7, 11, 15, 19] como mecanismo de estabilidad. Los MLPs, embeddings y `lm_head` permanecen congelados. El autor reporta una perplejidad final de 22.01 en la validacion de WikiText-2 tras dos etapas de destilacion de conocimiento (221 pasos de optimizacion, 150.4 s en una RTX 3090).

Su relevancia es principalmente metodologica: demuestra que es posible aplicar "cirugia de atencion" sobre un modelo preentrenado y recuperar calidad mediante destilacion, empaquetando unicamente los pesos delta modificados (310.80 MB frente a los 2.05 GB del base en FP16, una reduccion del 85.2%). No obstante, la perplejidad final (22.01) sigue siendo muy superior a la del profesor (8.73), por lo que se trata de un artefacto de investigacion mas que de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder LLaMA con atencion hibrida: 17/22 capas sustituidas por `BlockTransformerHIBA` (intra-bloque densa + inter-bloque dispersa top-k, softmax unico sobre `[intra_scores \| inter_scores]`); 5 capas cuadraticas ancla en [3, 7, 11, 15, 19] |
| Parametros totales | 1.1B (base TinyLlama_v1.1); delta guardado de 265 tensores en FP16 (310.80 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos delta en FP16 safetensors) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (`attention_weights.safetensors`, solo atencion + layernorms entrenados); requiere cargar el base TinyLlama_v1.1 y aplicar el delta |

## Arquitectura y entrenamiento

El modelo parte de `TinyLlama/TinyLlama_v1.1`: un decoder LLaMA de 22 capas con hidden_size=2048, atencion GQA con 32 cabezas de query y 4 de key/value (ratio 8:1), head_dim=64 y sin sesgos. Sobre esa base se aplica una "cirugia" que reemplaza la atencion cuadratica en 17 de las 22 capas por el operador `BlockTransformerHIBA` (familia `adaptive`). Este operador combina atencion densa dentro de cada bloque con atencion dispersa top-k hacia bloques no locales, integrando ambas puntuaciones en un unico softmax. El esquema de capas modificadas sigue el patron `hybrid_3_1`, con capas cuadraticas ancla cada cuatro capas para preservar capacidad de modelado global.

El entrenamiento se realizo en dos etapas de destilacion de conocimiento (Stage 1: 66 pasos; Stage 2: 155 pasos; total 221 pasos, 150.4 s, pico de 18381 MB de VRAM en una RTX 3090 de 24 GB). Solo se entrenaron las atenciones modificadas y los layernorms del decoder; MLPs, `embed_tokens` y `lm_head` quedaron congelados. La evaluacion se hizo sobre WikiText-2 (`wikitext-2-raw-v1`, split validation). El checkpoint empaqueta unicamente los pesos delta (`attention_weights.safetensors`, 310.80 MB) mas un `surgical_manifest.json` (schema `neuralops.surgery/v2`, 265 tensores guardados, formato `attention_only_fp16`).

## Capacidades

- Generacion de texto autoregresiva en ingles (pipeline `text-generation`).
- Modelado de lenguaje causal (Causal Language Modeling), evaluado con perplejidad en WikiText-2.
- Atencion subcuadratica jerarquica por bloques en 17 de las 22 capas, orientada a reducir el coste de la atencion en secuencias largas.
- Compatibilidad con el ecosistema TinyLlama/LLaMA (tokenizer fast, special tokens, config LLaMA) mediante la API `neuralops.hub.load_surgeried_model`.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo "thinking" en la informacion proporcionada.
- Capacidad multilingue: no disponible; solo se declara ingles.

## Casos de uso

- Investigacion en atencion subcuadratica: usar el checkpoint como referencia reproducible para comparar `BlockTransformerHIBA` frente a atencion cuadratica completa en WikiText-2, partiendo de la perplejidad reportada de 22.01 y del baseline del profesor de 8.73.
- Experimentos de "attention surgery" sobre modelos preentrenados: el repo sirve como plantilla para sustituir capas de atencion en otros modelos LLaMA y medir el impacto de la destilacion de recuperacion (aqui, de 231.91 a 22.01 de perplejidad en 221 pasos).
- Estudio de compresion de artefactos: el delta de 310.80 MB frente a los 2.05 GB del base FP16 (-85.2%) permite analizar estrategias de empaquetado y distribucion de pesos quirurgicos en repositorios pequenos.
- Benchmarking de perplejidad en entornos de recursos limitados: el entrenamiento completo cabe en una RTX 3090 (pico 18381 MB) en 150.4 s, lo que facilita reproducir la evaluacion en hardware consumer.
- Docencia y formacion en arquitecturas de atencion: el codigo del operador (`neuralops/layers/adaptive/block_transformer_hiba.py`) y el manifiesto quirurgico permiten ilustrar atencion hibrida densa+dispersa con un caso real y medido.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni tareas de agentes: la perplejidad de 22.01 (frente a 8.73 del profesor) y la ausencia de evaluaciones de instrucciones, tool calling o seguridad lo desaconsejan para esos escenarios.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`):

| Metrica | Profesor (TinyLlama_v1.1) | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Perplejidad WikiText-2 (validation) | 8.73 | 231.91 | 22.01 | -209.90 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento uso un pico de 18381 MB en una RTX 3090 (24 GB). Al cargar el base TinyLlama_v1.1 en FP16 (~2.05 GB) mas el delta de 310.80 MB, la inferencia deberia caber en GPUs consumer de 8 GB o superiores, aunque el dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: RTX 3090 (24 GB) para entrenamiento/reproduccion; para inferencia, cualquier GPU con al menos ~4-6 GB de VRAM en FP16 (estimacion no confirmada).
- Cabe en consumer GPU: si, previsiblemente en RTX 3060/4060 (8-12 GB) y superiores; no confirmado por el autor.
- Opciones de despliegue: la model card solo documenta la carga mediante `neuralops.hub.load_surgeried_model` (libreria `neuralops`). No se mencionan vLLM, llama.cpp, Ollama ni TGI; al requerir aplicar un delta sobre el base TinyLlama_v1.1, el despliegue con esas herramientas no esta soportado de forma directa.
- Latencia y throughput: no disponibles. Unico dato de telemetria: 221 pasos de optimizacion en 150.4 s sobre RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/tinyllama-1.1b-block-transformer-hiba-wikitext2` | 1.1B (delta 310.80 MB) | No disponible | 22.01 (post-KD) | MIT | Hugging Face, libreria `neuralops` |
| `TinyLlama/TinyLlama_v1.1` (profesor) | 1.1B | No disponible | 8.73 (segun el autor) | Apache 2.0 (no confirmado en la informacion) | Hugging Face, ecosistema transformers |
| Otros checkpoints del zoo NeuralOps | No disponible | No disponible | No disponible | MIT | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas fuera del zoo NeuralOps (por ejemplo, otros modelos de ~1B con atencion subcuadratica). El unico punto de comparacion documentado es el modelo profesor, con una perplejidad de 8.73 frente a 22.01 del checkpoint quirurgico.

## Limitaciones y advertencias

- Degradacion de calidad: la perplejidad final (22.01) es 2.5 veces la del profesor (8.73); el modelo no iguala al base TinyLlama_v1.1 en modelado de lenguaje.
- Solo ingles: el modelo declara unicamente `en`; no hay evaluacion multilingue.
- Dependencia del base: el repo contiene solo pesos delta de atencion; es imprescindible cargar `TinyLlama/TinyLlama_v1.1` y aplicar el delta con la libreria `neuralops`, lo que limita la portabilidad a herramientas estandar (vLLM, llama.cpp, Ollama).
- Evaluacion limitada: el unico benchmark es la perplejidad en WikiText-2 validation, marcada como no verificada (`verified: false`); no hay evaluaciones de instrucciones, codigo, matematicas, seguridad ni sesgos.
- Longitud de contexto no documentada: no se especifica la ventana de contexto soportada ni si el operador `BlockTransformerHIBA` requiere configuracion especifica de tamano de bloque en inferencia.
- Riesgo de alucinacion: no evaluado; dado el nivel de perplejidad, la generacion libre puede ser incoherente en dominios fuera de WikiText-2.
- Uso comercial: la licencia MIT lo permite tecnicamente, pero el estado experimental y la falta de evaluaciones desaconsejan su uso en produccion.
- Sesgos: no documentados; al derivar de TinyLlama_v1.1 y entrenarse solo en WikiText-2, hereda los sesgos del corpus y del modelo base.
- Reproducibilidad: el entrenamiento uso 221 pasos y 150.4 s en una RTX 3090; no se detallan hiperparametros completos ni el dataset de destilacion, lo que dificulta la replicacion exacta.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/tinyllama-1.1b-block-transformer-hiba-wikitext2
- Modelo base: https://huggingface.co/TinyLlama/TinyLlama_v1.1
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/adaptive/block_transformer_hiba.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Politica de uso de IA (TM-AIP v1.1): https://tahamajlesi.me/ai-policy/
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
