# adrianrob/qwen3-300m-muon

## Resumen

Qwen3-300M (Muon Polar Express) es un modelo de lenguaje de 321 millones de parámetros perteneciente a la familia Qwen3, entrenado desde cero por el usuario adrianrob. Se trata de un checkpoint de investigación cuyo interés principal no es el modelo en sí, sino la receta de entrenamiento: utiliza el optimizador Muon con la variante Polar Express en lugar del habitual AdamW, sobre el corpus FineWeb-Edu 350BT durante 80 tokens por parámetro. El objetivo declarado es comparar el rendimiento de Muon frente a AdamW a la misma escala de cómputo.

El modelo sigue la arquitectura transformer de Qwen3 a escala reducida y se ha entrenado con Megatron-LM (a través del fork `evon-megatron`), con longitud de secuencia de 512 tokens y un schedule WSD con un 30 % de fracción de decaimiento. El checkpoint se publica en formato bruto de Megatron-LM (`model.safetensors` más estados de optimizador y RNG), no en un formato listo para inferencia con `transformers`, lo que condiciona su uso práctico.

Es relevante ahora como evidencia empírica reproducible sobre optimizadores alternativos a AdamW en el preentrenamiento de LLMs pequeños: el autor reporta mejoras de en torno a un 1 % en precisión macro en el benchmark MARS-M frente a un equivalente entrenado con AdamW. No obstante, no es un modelo destinado a producción: no hay pipeline declarado, cero descargas y los idiomas soportados no están documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Qwen3 (Megatron-LM) |
| Parametros totales | 321.059.712 (325,0M segun model card) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible (solo safetensors en precision de entrenamiento) |
| Idiomas soportados | no disponible (entrenado sobre FineWeb-Edu, predominantemente ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (checkpoint bruto Megatron-LM) + optimizer.pt, training_state.json, rng_state_rank*.json; tokenizer en subcarpeta `tokenizer/` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso con la configuración de Qwen3 a escala de 300M parámetros. No se especifican en la información disponible el número de capas, dimensión oculta ni cabezas de atención. El entrenamiento se realizó con Megatron-LM mediante el repositorio `team-approx-bayes/evon-megatron`, con `sequence_length=512` y un batch total de 2048.

La innovación central es el optimizador: Muon en su variante Polar Express (`muon_polar`), con learning rate 0,005084, momento 0,9422 y weight decay 0,075. Se entrenó durante 80 tokens por parámetro (TPP) sobre FineWeb-Edu 350BT, es decir, aproximadamente 26.000 millones de tokens, con un schedule Warmup-Stable-Decay y un 30 % de fracción de decaimiento. No se menciona RLHF, DPO ni ajuste por instrucciones: es un modelo exclusivamente preentrenado. El tokenizador es `HuggingFaceTB/cosmo2-tokenizer`.

## Capacidades

- Modelo base de preentrenamiento: genera texto por continuación, sin ajuste instructivo ni formato de chat.
- Razonamiento y conocimiento general limitados por su escala (325M parámetros) y por el corpus de entrenamiento (FineWeb-Edu, material educativo filtrado).
- Capacidad de modelado de lenguaje en inglés derivada de FineWeb-Edu; el multilingüismo no está documentado ni garantizado.
- Sin soporte declarado de tool calling ni function calling.
- Sin capacidades de agente ni razonamiento multi-paso entrenadas.
- Sin visión, audio ni modo de razonamiento extendido (thinking mode).
- Utilidad principal como modelo de referencia para experimentación con optimizadores y como base para fine-tuning.

## Casos de uso

- Investigación sobre optimizadores: reproducir o extender la comparación Muon frente a AdamW a escala 300M usando el checkpoint y los estados de entrenamiento publicados, que permiten reanudar el entrenamiento.
- Fine-tuning educativo: partir de un modelo preentrenado en FineWeb-Edu para tareas de clasificación o generación en dominios académicos, con coste de cómputo muy bajo.
- Experimentos de destilación: usar el modelo como alumno de 300M para destilar modelos mayores, aprovechando su licencia Apache 2.0 y su pequeño tamaño.
- Prototipado rápido en CPU: con 321M parámetros, una conversión a GGUF permitiría inferencia en CPU para pruebas de concepto, aunque dicha conversión no está publicada.
- Estudio de schedules de entrenamiento: el checkpoint incluye `training_state.json` y estados RNG, lo que facilita analizar el efecto del schedule WSD con 30 % de decaimiento.
- Base para ablaciones controladas: al ser un checkpoint bruto de Megatron-LM con hiperparámetros documentados, sirve como punto de partida reproducible en estudios sobre batch size, learning rate o composición de datos.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (evaluación a 80 TPP):

| Metrica | Valor | Comparacion |
|---|---:|---|
| FineWeb-Edu validation loss (T80) | 2,6365 | no disponible frente a AdamW |
| MARS-M 8 tareas, precision macro two-shot | 49,84 % | +1,17 % vs 300M AdamW |
| MARS-M 6 tareas, precision normalizada | 56,66 % | +0,80 % vs 300M AdamW |
| MARS-M 8 tareas, NLL medio de elección | 4,3931 | -0,1387 vs 300M AdamW |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia en fp16/bf16: aproximadamente 0,65 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica cabe holgadamente en cualquier GPU consumer.
- VRAM en fp32: en torno a 1,3 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090); también A100/H100 para entrenamiento o fine-tuning a mayor throughput.
- Cabe en GPU consumer: sí, en todas las GPU modernas de NVIDIA, AMD o Apple Silicon.
- Opciones de despliegue: el checkpoint es bruto de Megatron-LM y no es directamente cargable con `transformers`, vLLM ni TGI sin conversión previa; sería necesaria una herramienta de conversión a formato Hugging Face y, opcionalmente, a GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Qwen3-300M Muon (este) | 321M | 512 | 80 TPP, FineWeb-Edu, Muon | Apache 2.0 | Checkpoint bruto Megatron-LM |
| Qwen3-0.6B | 596M | 32.768 | Preentrenamiento + post-entrenamiento | Apache 2.0 | Pesos Hugging Face, listo para transformers/vLLM |
| SmolLM2-360M | 362M | 8.192 | Preentrenamiento + post-entrenamiento | Apache 2.0 | Pesos Hugging Face, GGUF disponibles |
| Pythia-410M | 410M | 2.048 | The Pile | Apache 2.0 | Pesos Hugging Face |

La comparación con Qwen3-0.6B, SmolLM2-360M y Pythia-410M es orientativa por escala; este checkpoint no incluye post-entrenamiento ni ventana de contexto extendida, por lo que no es directamente comparable en tareas de instrucción.

## Limitaciones y advertencias

- Modelo exclusivamente preentrenado: no sigue instrucciones ni mantiene formato de chat sin fine-tuning adicional.
- Contexto muy corto (512 tokens), insuficiente para la mayoría de aplicaciones de producción con documentos largos o conversaciones multi-turno.
- Riesgo elevado de alucinación y de generación incoherente por su escala reducida y la ausencia de alineación.
- Sesgos no evaluados: el corpus FineWeb-Edu tiene sesgos de dominio y de idioma (predominantemente inglés) que se trasladan al modelo.
- Idiomas soportados no documentados; no debe asumirse competencia en castellano.
- Formato de pesos no estándar: requiere conversión desde Megatron-LM antes de poder usarse con el ecosistema Hugging Face, lo que añade fricción y riesgo de error.
- Sin pipeline declarado, cero descargas y cero likes: no hay evidencia de validación por parte de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero el modelo carece de las garantías de calidad necesarias para producción.
- El repo incluye `optimizer.pt` y estados RNG, lo que eleva el tamaño a 3,4 GB; conviene descargar solo los ficheros necesarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adrianrob/qwen3-300m-muon
- Repositorio de entrenamiento (evon-megatron): https://github.com/team-approx-bayes/evon-megatron
- Tokenizador (cosmo2): https://huggingface.co/HuggingFaceTB/cosmo2-tokenizer
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
