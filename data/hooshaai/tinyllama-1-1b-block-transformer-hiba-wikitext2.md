# Hooshaai/tinyllama-1.1b-block-transformer-hiba-wikitext2

## Resumen

`tinyllama-1.1b-block-transformer-hiba-wikitext2` es un checkpoint experimental publicado por Hooshaai dentro de su "TinyLlama-1.1B LLaMA Attention Surgery Zoo". No es un modelo entrenado desde cero, sino una cirugía de atención sobre el modelo base `TinyLlama/TinyLlama_v1.1`: el autor sustituye el mecanismo de self-attention de 17 de las 22 capas del decoder por un operador jerárquico de bloques denominado BlockTransformerHIBA (familia `adaptive`), manteniendo 5 capas de atención cuadrática como anclas y congelando MLPs, embeddings y `lm_head`.

El problema que aborda es la reducción del coste cuadrático de la atención en modelos LLaMA pequeños mediante atención subcuadrática híbrida, y la validación empírica de que es posible recuperar calidad tras la cirugía mediante destilación de conocimiento (KD) desde el modelo profesor. El resultado declarado es una perplejidad de 22,01 en WikiText-2 (validación), frente a 231,91 en el estado pre-KD y 8,73 del profesor original.

Su relevancia es fundamentalmente metodológica: el repositorio empaqueta únicamente los pesos delta de atención (310,80 MB en FP16, frente a los 2,05 GB del base completo), lo que ilustra una vía de compresión y experimentación con arquitecturas de atención alternativas sobre modelos LLaMA existentes. El modelo está orientado a generación de texto en inglés y su licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder LLaMA (TinyLlama_v1.1) con atención híbrida BlockTransformerHIBA en 17/22 capas |
| Parametros totales | 1,1B (modelo base TinyLlama_v1.1); el artefacto delta de atención ocupa 310,80 MB en FP16 |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos delta se publican en FP16 safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors (`attention_weights.safetensors`, pesos delta de atención en FP16) mas `surgical_manifest.json` |
| Libreria | neuralops |
| Modelo base | TinyLlama/TinyLlama_v1.1 |
| Capas modificadas | 17/22 capas de self-attention (esquema `hybrid_3_1`); 5 capas cuadraticas ancla en indices [3, 7, 11, 15, 19] |
| Componentes congelados | MLPs, `embed_tokens`, `lm_head` y las 5 capas ancla |

## Arquitectura y entrenamiento

El modelo parte de TinyLlama_v1.1, un decoder LLaMA de 22 capas con `hidden_size=2048`, 32 cabezas de query y 4 de key/value (GQA 8:1), `head_dim=64` y sin sesgos. Sobre esa base, el operador BlockTransformerHIBA sustituye la atención densa en 17 capas por una atención jerárquica de bloques: atención densa intra-bloque y atención dispersa top-k entre bloques no locales, combinadas mediante un único softmax sobre la concatenación de puntuaciones intra e inter. Las capas 3, 7, 11, 15 y 19 conservan atención cuadrática completa como anclas, siguiendo el patrón `hybrid_3_1`.

El entrenamiento se realizó en una NVIDIA GeForce RTX 3090 (24 GB) con un pico de VRAM de 18.381 MB, 221 pasos de optimización (66 en la etapa 1 y 155 en la etapa 2) y una duración total de 150,4 segundos. La técnica central es destilación de conocimiento desde el modelo profesor TinyLlama_v1.1: la perplejidad pasa de 231,91 en zero-shot tras la cirugía a 22,01 tras la KD, una reducción de 209,90 puntos. El manifiesto quirúrgico (`schema_version=neuralops.surgery/v2`) registra 265 tensores guardados con formato `attention_only_fp16`.

## Capacidades

- Generacion de texto autoregresiva en ingles, heredada del modelo base TinyLlama_v1.1.
- Modelado de lenguaje causal, evaluado especificamente en WikiText-2 (validacion).
- Atencion jerarquica de bloques con top-k disperso entre bloques no locales en 17 de las 22 capas.
- No se documenta soporte de tool calling, function calling ni modo agente.
- No se documenta soporte multilingue mas alla del ingles.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion sobre atencion subcuadratica: el checkpoint sirve como punto de partida reproducible para medir el impacto de sustituir atención densa por atención jerárquica de bloques en un decoder LLaMA de 1,1B, comparando perplejidad en WikiText-2 frente al profesor.
- Experimentos de destilacion de conocimiento: la telemetria publicada (perplejidad pre-KD de 231,91 y post-KD de 22,01 en 221 pasos) permite replicar y ajustar protocolos de KD sobre modelos quirurgicos.
- Prototipado de compresion de artefactos: el delta de atención de 310,80 MB frente a los 2,05 GB del base (reduccion del 85,2 %) es util para estudiar despliegues parciales de pesos en entornos con almacenamiento limitado.
- Evaluacion de arquitecturas de atencion en pipelines de investigacion: el operador se registra como `block_transformer_hiba` en la familia `adaptive` de NeuralOps, por lo que puede integrarse en comparativas sistematicas de operadores de atención.
- Generacion de texto en ingles de proposito general a pequena escala: con una perplejidad de 22,01 en WikiText-2, es viable para tareas de continuacion de texto en entornos de prueba, no para producción exigente.
- Docencia y formacion: el repositorio incluye manifiesto quirurgico, metricas de entrenamiento y script de carga, lo que lo hace adecuado para explicar cirugia de atención y destilacion en cursos tecnicos.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`):

| Metrica | Profesor (TinyLlama_v1.1) | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Perplejidad WikiText-2 (wikitext-2-raw-v1, validacion) | 8,73 | 231,91 | 22,01 | -209,90 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El entrenamiento consumio un pico de 18.381 MB en una RTX 3090, pero no se publica la huella de inferencia.
- GPU recomendadas: no disponibles. El autor solo documenta la NVIDIA GeForce RTX 3090 (24 GB) usada para el entrenamiento.
- Cabe en GPU de consumo: el modelo base TinyLlama-1.1B es de 1,1B parametros, por lo que en cuantizacion FP16 o inferior es compatible con GPUs de consumo; sin embargo, el artefacto publicado es un delta de atención y no un modelo completo listo para inferencia estandar.
- Opciones de despliegue: el autor proporciona una API propia (`neuralops.hub.load_surgeried_model`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tinyllama-1.1b-block-transformer-hiba-wikitext2 | 1,1B (delta de atencion de 310,80 MB) | No disponible | 22,01 (validacion, no verificado) | MIT | Hugging Face (176 descargas, 1 like) |
| TinyLlama/TinyLlama_v1.1 (profesor) | 1,1B | No disponible | 8,73 (segun el autor) | Apache 2.0 (modelo base) | Hugging Face |
| Otros operadores del zoo NeuralOps | 1,1B | No disponible | No disponible | MIT | No disponible |

No se dispone de datos de benchmarks de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint es un delta de atencion (`attention_only_fp16`) y no un modelo completo: requiere el flujo de carga de NeuralOps con el modelo base TinyLlama_v1.1 para funcionar.
- La perplejidad de 22,01 en WikiText-2 es notablemente peor que la del profesor (8,73), por lo que la calidad de generacion es inferior a la del modelo original.
- Los resultados de benchmark estan marcados como no verificados (`verified: false`) en el model-index.
- Solo soporta ingles; no hay datos de capacidades multilingues.
- No se documenta longitud de contexto, tipos de cuantizacion ni soporte de tool calling o agentes.
- El modelo esta orientado a investigacion en atencion subcuadratica; no hay evidencia de robustez para producción.
- Riesgo de alucinacion y sesgos: no documentados por el autor; al derivar de TinyLlama_v1.1 hereda los sesgos del corpus de entrenamiento del base, no detallados aqui.
- La licencia MIT aplica al artefacto de NeuralOps; el modelo base TinyLlama_v1.1 tiene su propia licencia (Apache 2.0), que debe respetarse al redistribuir o usar comercialmente.
- El repositorio tiene un uso muy bajo (176 descargas, 1 like) y fue creado en noviembre de 2026, por lo que no hay validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/tinyllama-1.1b-block-transformer-hiba-wikitext2
- Modelo base: https://huggingface.co/TinyLlama/TinyLlama_v1.1
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/adaptive/block_transformer_hiba.py
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Politica de uso de IA (TM-AIP v1.1): https://tahamajlesi.me/ai-policy/
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
