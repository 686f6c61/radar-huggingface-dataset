# cheeseman182/cheese-1-flash

## Resumen

cheese-1-flash es un modelo de lenguaje de 99,1 millones de parámetros desarrollado por el usuario cheeseman182 y entrenado desde cero sobre el conjunto de datos TinyStories. Se trata de un proyecto de investigación cuyo objetivo explícito es servir de base para validar decisiones de arquitectura e hiperparámetros antes de escalar a modelos mayores dentro de la línea "Cheese". No está pensado como asistente generalista, sino como banco de pruebas reproducible y ligero.

El modelo adopta una arquitectura de tipo Qwen3: transformer causal con 16 capas, dimensión oculta de 768, 12 cabezas de atención y 4 cabezas KV (atención de consulta agrupada, GQA), SwiGLU con dimensión intermedia de 1920, RMSNorm, QK-norm y RoPE. Emplea un tokenizador BPE a nivel de byte de 4096 entradas y una ventana de contexto de 512 tokens. Los pesos están en float32 y se distribuyen en safetensors compatibles con la clase `Qwen3ForCausalLM` de `transformers>=4.51`.

Su relevancia es metodológica: demuestra que es posible entrenar un modelo coherente de ~100M de parámetros en una única TPU v5e en aproximadamente 7,5 horas (30.000 pasos, 1,97 mil millones de tokens) con pérdida de validación final de 0,953 (perplejidad 2,59), publicando el código y las conclusiones del proceso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen3 (16 capas, d=768, 12 cabezas / 4 KV con GQA, SwiGLU 1920, RMSNorm, QK-norm, RoPE) |
| Parametros totales | 99.117.824 (embeddings atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (float32, compatible con `Qwen3ForCausalLM`) |

## Arquitectura y entrenamiento

El modelo sigue el diseño de Qwen3 en versión reducida: 16 bloques transformer con atención causal, normalización RMSNorm, QK-norm para estabilizar la atención, activación SwiGLU con dimensión intermedia 1920 y embeddings de posición rotatorios (RoPE). La atención usa 12 cabezas de consulta y 4 cabezas de clave/valor (GQA), lo que reduce el coste de memoria de la caché KV. Los embeddings de entrada y salida están atados, lo que explica que el recuento total de parámetros sea de 99,1M. El tokenizador es un BPE a nivel de byte de 4096 entradas, con el token `<|endoftext|>` en el índice 0.

El entrenamiento se realizó desde cero en JAX sobre una única TPU v5e durante aproximadamente 7,5 horas, con 30.000 pasos y 1,97 mil millones de tokens procedentes de TinyStories. Se usó AdamW con tasa de aprendizaje 8e-4, precisión bf16 con pesos maestros en float32. La pérdida de validación final fue de 0,953 (perplejidad 2,59). No se menciona en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa. El autor documenta en `FINDINGS.md` observaciones sobre sobreajuste y un experimento con un modelo n-gram de 1B de parámetros.

## Capacidades

- Generación de texto narrativo breve en inglés, orientado a historias infantiles sencillas.
- Coherencia local en tramas cortas dentro de la ventana de 512 tokens.
- No dispone de modo de razonamiento explícito ni de etiquetas think.
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- Capacidad multilingüe limitada al inglés; no se documenta soporte de otros idiomas.
- No tiene capacidades de visión, audio ni multimodalidad.
- No está alineado como asistente conversacional; el autor remite a `cheese-1-flash-chat` para ese uso.

## Casos de uso

- Investigación en arquitecturas de lenguaje pequeñas: el modelo sirve como referencia reproducible para comparar decisiones de diseño (GQA, QK-norm, SwiGLU) frente a variantes propias, dado que todo el código de entrenamiento está publicado en `code/`.
- Experimentos educativos de entrenamiento desde cero: su coste (una TPU v5e, ~7,5 horas) y su tamaño (99M) permiten reproducir el pipeline completo en entornos académicos o de aficionados con acceso a TPU o GPU equivalente.
- Generación de cuentos infantiles sintéticos: puede producir historias cortas en inglés con estructura narrativa simple (inicio, conflicto, resolución), útil para aumentar datasets de narrativa infantil o para pruebas de calidad de generación.
- Benchmark de tokenizadores y preprocesado: al usar un BPE de 4096 entradas sobre TinyStories, es útil para estudiar el impacto del tamaño de vocabulario en modelos de menos de 100M de parámetros.
- Pruebas de cuantización y despliegue ligero: aunque los pesos se publican en float32, su tamaño reducido (0,4 GB de repositorio) lo convierte en un candidato para validar pipelines de cuantización y servir con llama.cpp u Ollama en hardware muy modesto.
- Estudio de sobreajuste y escalado: el autor documenta en `FINDINGS.md` observaciones sobre sobreajuste y un experimento n-gram de 1B, por lo que el modelo sirve como caso de estudio para analizar curvas de pérdida y generalización en regímenes de datos restringidos.
- Evaluación de infraestructura de inferencia compatible con `transformers` y TGI: al usar la clase `Qwen3ForCausalLM`, permite probar integraciones de text-generation-inference y endpoints compatibles sin necesidad de adaptar código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado es la pérdida de validación final de 0,953 (perplejidad 2,59) sobre TinyStories tras 30.000 pasos y 1,97 mil millones de tokens.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 0,4 GB para los pesos (99,1M de parámetros × 4 bytes), más la caché KV de 512 tokens, que es despreciable en este tamaño.
- En cuantización de 8 bits o 4 bits (no publicada oficialmente, pero aplicable con herramientas estándar), el modelo ocuparía del orden de 100-200 MB, aunque estos valores son estimaciones y no datos del autor.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; también cabe en CPU y en entornos con poca memoria.
- Cabe en GPU consumer sin problema; de hecho, cabe en la mayoría de GPUs integradas y en Raspberry Pi con suficiente RAM.
- Opciones de despliegue: `transformers` (versión >=4.51 por la clase `Qwen3ForCausalLM`), text-generation-inference (el modelo está etiquetado como compatible con endpoints), y potencialmente llama.cpp u Ollama si se convierte a GGUF, aunque no se documenta conversión oficial.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El entrenamiento se realizó en TPU v5e, pero no se reportan métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cheese-1-flash | 99,1M | 512 | inglés | Apache-2.0 | Hugging Face (55 descargas, 0 likes) |
| TinyStories-33M (modelos de referencia del dataset) | ~33M | no disponible | inglés | no disponible | Hugging Face |
| Qwen3-0.6B | ~0,6B | no disponible en esta ficha | multilingüe | Apache-2.0 | Hugging Face |
| SmolLM2-135M | ~135M | no disponible en esta ficha | inglés principalmente | Apache-2.0 | Hugging Face |

La comparación se limita a alternativas de tamaño similar o de la misma familia de tareas (generación de narrativa breve en inglés con modelos pequeños). No se dispone de datos de benchmarks comparativos publicados para cheese-1-flash, por lo que la comparativa se basa únicamente en parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo solo genera historias infantiles en inglés; no es un asistente general y el autor lo describe explícitamente como "un juguete, no un asistente".
- Ventana de contexto muy limitada (512 tokens), insuficiente para documentos largos o conversaciones multi-turno extensas.
- Riesgo alto de alucinación y de afirmaciones sin sentido sobre el mundo real, ya que el entrenamiento se limita a TinyStories.
- No está alineado con instrucciones ni con preferencias humanas; no se documenta RLHF ni DPO.
- Sesgos: al entrenarse solo con TinyStories, hereda los sesgos y estereotipos presentes en ese corpus narrativo infantil.
- Licencia Apache-2.0 permite uso comercial, pero el dataset TinyStories tiene licencia CDLA-Sharing-1.0, lo que conviene revisar si se redistribuyen datos derivados.
- No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K), por lo que no hay evidencia de rendimiento fuera del dominio de TinyStories.
- El modelo tiene 55 descargas y 0 likes en el momento de la consulta; es un proyecto de investigación con poca validación comunitaria.
- No se documenta soporte de cuantización oficial ni conversión a GGUF; cualquier despliegue fuera de `transformers` requiere trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cheeseman182/cheese-1-flash
- Variante conversacional: https://huggingface.co/cheeseman182/cheese-1-flash-chat
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Código de entrenamiento: carpeta `code/` dentro del repositorio del modelo
- Notas de investigación: `FINDINGS.md` dentro del repositorio del modelo
