# Anon170/xenron-50m

## Resumen

Xenron-50M es un modelo de lenguaje de 50,15 millones de parametros con arquitectura Transformer decoder-only de estilo Llama, desarrollado por el usuario Anon170. Se trata de un modelo pequeno (SLM, *small language model*) entrenado desde cero sobre 1.000 millones de tokens del dataset FineWeb-Edu, utilizando el ecosistema JAX/Flax NNX con Optax y Roxxel sobre dos GPUs NVIDIA T4 en FP16. El checkpoint final de Orbax se ha convertido a safetensors y verificado con `transformers.AutoModelForCausalLM`.

El modelo resuelve el problema de disponer de una base Llama minima, reproducible y entrenable en hardware de consumo o en plataformas gratuitas como Kaggle, pensada para experimentacion, docencia e investigacion sobre preentrenamiento. Su relevancia actual radica en que documenta de forma exhaustiva el proceso de entrenamiento (curva de perdida, throughput, MFU, estabilidad numerica) y publica los scripts de entrenamiento y conversion, lo que lo convierte en una referencia practica para quienes quieren entender el ciclo completo de un LLM desde cero.

Con 13 capas, hidden size de 512, 8 cabezas de atencion, MLP SwiGLU de 1408, RMSNorm, RoPE y un vocabulario de 16.384 tokens, el modelo alcanza una perplejidad de validacion de 25,60 tras 1.000 millones de tokens. No es un modelo orientado a produccion, sino una pieza de investigacion y experimentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de estilo Llama, pre-norm, causal |
| Parametros totales | 50.148.864 (embeddings con pesos compartidos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors FP16/FP32) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (convertido desde checkpoint Orbax) |

Detalles adicionales de arquitectura: 13 capas, hidden size 512, 8 cabezas de atencion (head_dim 64), MLP SwiGLU con ff_dim 1408 y `use_bias=False`, RMSNorm con epsilon 1e-6, RoPE con theta 10000.0, tokenizer Byte-Level BPE con vocab_size 16.384. Precision mixta FP16 en computo con pesos maestros FP32 y AdamW con escalado dinamico de perdida.

## Arquitectura y entrenamiento

Xenron-50M es un Transformer causal decoder-only con normalizacion previa (pre-norm), atencion multi-cabeza estandar y MLP SwiGLU sin sesgos. Usa RMSNorm como normalizacion y RoPE como codificacion posicional, siguiendo el diseno de Llama pero a una escala muy reducida. Los embeddings de entrada y la cabeza de salida comparten pesos (weight tying), lo que explica el recuento total de 50.148.864 parametros.

El entrenamiento se realizo sobre 999.997.440 tokens (aproximadamente 1.000 millones) de FineWeb-Edu, un corpus educativo en ingles. Se empleo AdamW con beta1 0.9, beta2 0.95, weight decay 0.1 y recorte de gradiente 1.0, con un schedule de warmup lineal de 1.000 pasos (6e-6 a 6e-4) seguido de decaimiento coseno (6e-4 a 6e-5). El batch efectivo fue de 16 (8 por T4), 16.384 tokens por paso y 61.035 pasos totales. El entrenamiento completo duro 27.572 segundos (unas 7 horas y 39 minutos) con un throughput medio de 36.663,6 tokens por segundo, 14,03 TFLOPS y un MFU del 10,79 por ciento respecto al pico FP16 de las dos T4. Solo se saltaron 4 pasos de 61.035 por inestabilidad numerica (99,993 por ciento finitos).

La mejor validacion se obtuvo en el paso 60.000 (983,04 millones de tokens) con val_loss 3,2412 y val_ppl 25,57; la validacion final en el paso 61.035 fue val_loss 3,2427 y val_ppl 25,60. No se menciona en la informacion disponible ninguna fase de RLHF, DPO o ajuste fino por instrucciones.

## Capacidades

- Generacion de texto autoregresiva en ingles a partir de un prompt, con decodificacion por muestreo (temperature, top_p, repetition_penalty).
- Modelo base de lenguaje: no se documenta ajuste por instrucciones ni modo de razonamiento explicito.
- Capacidad muy limitada de razonamiento, matematicas y codigo, coherente con su tamano y su corpus de entrenamiento (FineWeb-Edu).
- Soporte multilingue practicamente nulo: entrenado solo con datos en ingles.
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso.
- No dispone de vision, audio ni otras modalidades.
- No se menciona modo thinking ni etiquetas think en la model card.

## Casos de uso

- Docencia e investigacion sobre preentrenamiento: sirve como ejemplo reproducible de un pipeline completo en JAX/Flax, con scripts de entrenamiento, conversion a Hugging Face y metricas publicadas, ideal para cursos y talleres.
- Experimentacion con arquitecturas Llama a pequena escala: permite probar variantes de hiperparametros, schedules o tokenizers en hardware modesto (dos T4 o incluso una sola GPU) sin necesidad de grandes presupuestos.
- Generacion de texto de relleno o sintetico en ingles: util para poblar entornos de prueba, maquetas o datasets de demostracion donde la calidad linguistica no es critica.
- Baseline para comparativas de eficiencia: su throughput, MFU y perplejidad documentados permiten usarlo como referencia al evaluar tecnicas de entrenamiento o frameworks alternativos.
- Estudio de escalado y leyes de escalado a escala reducida: con 50M de parametros y 1B de tokens, es un punto de datos util para analizar relaciones entre tokens, parametros y perplejidad.
- Prototipado rapido de aplicaciones de autocompletado en ingles: integrable via `transformers` en entornos con recursos limitados para validar interfaces o flujos antes de migrar a un modelo mayor.
- Fine-tuning experimental: al ser un modelo Llama-compatible en safetensors, puede servir de base para probar tecnicas de ajuste (LoRA, SFT) sobre tareas muy acotadas en ingles.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tokens entrenados | 999.997.440 (~1,00B) |
| Tiempo total de entrenamiento | 27.572,3 s (~7 h 39 min) |
| Tiempo puro de entrenamiento | 27.274,9 s (~7 h 35 min) |
| Throughput medio | 36.663,6 tokens/s |
| Computo alcanzado | 14,03 TFLOPS |
| MFU | 10,79 % (sobre 130,0 TFLOPS de pico FP16 en 2x T4) |
| FLOPs por token | 382,68 M |
| Mejor validacion | val_loss 3,2412 / val_ppl 25,57 (paso 60.000) |
| Validacion final | val_loss 3,2427 / val_ppl 25,60 (paso 61.035) |
| Pasos saltados | 4 de 61.035 (99,993 % finitos) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas metricas de calidad son la perdida y la perplejidad de validacion.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 50,15M de parametros, por lo que en FP16 ocupa aproximadamente 100 MB de pesos; con overhead de activaciones y cache KV para 1024 tokens, el consumo total se mantiene por debajo de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; las T4 usadas en entrenamiento son mas que suficientes para inferencia.
- Cabe holgadamente en GPUs de consumo: GTX 1060 6 GB, RTX 2060, RTX 3050, RTX 4060, RTX 4090, etc. Tambien puede ejecutarse en CPU con latencia aceptable dado su tamano.
- Opciones de despliegue: `transformers` (referencia oficial), y por ser un modelo Llama-compatible en safetensors, es susceptible de conversion a GGUF para llama.cpp u Ollama, aunque no se documenta una version GGUF publicada. Tambien puede servirse con Text Generation Inference (TGI), indicado por el tag `text-generation-inference`.
- Latencia y throughput estimados: no disponibles de forma oficial. Por el tamano, se espera generacion casi instantanea en GPU moderna y varios tokens por segundo en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| Xenron-50M | 50,15M | 1024 | MIT | en | Entrenado en JAX/Flax, 1B tokens FineWeb-Edu, val_ppl 25,60 |
| SmolLM-135M (HuggingFace) | 135M | 2048 | Apache 2.0 | en (multilingue parcial) | Mayor escala y contexto, ajustado por instrucciones en variantes |
| TinyLlama-1.1B | 1,1B | 2048 | Apache 2.0 | en | Mucho mayor, entrenado con 3T tokens, no comparable en escala |
| GPT-2 small | 124M | 1024 | MIT | en | Referencia historica, mayor escala y corpus distinto |

La comparativa con SmolLM-135M y TinyLlama-1.1B es de categoria (SLM), no de escala equivalente. No se dispone de benchmarks comunes publicados para Xenron-50M que permitan una comparacion cuantitativa directa; los datos de perplejidad no son comparables entre tokenizers y corpus distintos.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no sigue instrucciones de forma fiable y puede producir texto incoherente o divagante, como se observa en los ejemplos de la model card.
- Riesgo alto de alucinacion: con 50M de parametros y 1B tokens de entrenamiento, la fidelidad factual es muy limitada.
- Solo ingles: no soporta castellano ni otros idiomas de forma util.
- Contexto muy corto (1024 tokens), insuficiente para tareas de contexto largo o conversaciones multi-turno extensas.
- Entrenado sobre FineWeb-Edu, un corpus filtrado por criterios educativos, lo que puede introducir sesgos de dominio y estilo; no se documenta ninguna evaluacion de sesgos.
- Capacidad de razonamiento, matematicas y codigo muy limitada; no apto para tareas que requieran precision.
- Licencia MIT: permite uso comercial y modificacion sin restricciones significativas, pero el autor no ofrece garantias ni soporte.
- No recomendado para produccion en aplicaciones de cara al usuario sin un modelo mayor o un ajuste especifico previo.
- El modelo fue creado y actualizado en noviembre de 2026 segun los metadatos de Hugging Face; verificar la vigencia del repositorio antes de depender de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Anon170/xenron-50m
- Dataset de entrenamiento (FineWeb-Edu): https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Repositorio JAX: https://github.com/jax-ml/jax
- Flax NNX: https://github.com/google/flax
- Optax: https://github.com/google-deepmind/optax
- Roxxel: no disponible enlace oficial en la informacion proporcionada
- Paper de FineWeb-Edu: no disponible enlace en la informacion proporcionada
- Demo o espacio asociado: no disponible
