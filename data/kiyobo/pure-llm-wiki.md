# Kiyobo/pure-llm-wiki

## Resumen

pure-llm-wiki es un modelo de lenguaje en japonés de aproximadamente 62 millones de parámetros desarrollado por Kiyobo, entrenado desde cero (sin modelo profesor ni destilación) sobre 96.335 artículos de la Wikipedia japonesa (configuración `20231101.ja` del dataset `wikimedia/wikipedia`). Emplea una arquitectura transformer tipo Llama (`LlamaForCausalLM`) con RMSNorm, RoPE, GQA, SwiGLU y pesos compartidos entre entrada y salida, con una longitud de contexto de 1.024 tokens y un vocabulario propio de 32.001 tokens construido con KotobaCore y mapeado a SentencePiece Unigram.

El modelo nace como material comparativo del libro «AI Kyokasho: 1 kara Pure na LLM wo Tsukuru» de Eto Kiyoshi, donde se usa como contrapunto a un modelo entrenado sobre textos legales (pure-llm-law) para ilustrar qué ocurre al entrenar con texto general y qué límites impone la cantidad de datos. Su interés radica en ser completamente auditable: datos, vocabulario y pesos son trazables, y su licencia CC BY-SA 4.0 refleja la licencia del texto de entrenamiento.

Es un modelo base de continuación de texto, no ajustado para seguir instrucciones. Produce texto con forma de japonés, pero el contenido es a menudo incorrecto o incoherente. Su propósito es didáctico y de comparación, no de uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (RMSNorm Pre-Norm, RoPE con θ=10.000, GQA, SwiGLU, pesos de entrada y salida compartidos) |
| Parámetros totales | 62.010.368 (de ellos 16.384.512 en embeddings y salida) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantización | 32-bit (safetensors) y Q4_K_M (GGUF, 4 bits) |
| Idiomas soportados | Japonés (ja) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors, GGUF |

Detalles de arquitectura: 12 capas, `d_model` de 512, 8 cabezas de atención, 2 cabezas KV (GQA), FFN de 2.048, longitud de cabeza de 64. Vocabulario de 32.001 tokens (0 = `<eos>`, 1-256 = bytes `<0x00>`-`<0xFF>`, después caracteres y palabras, y al final `<unk>`); sin token `<bos>`.

## Arquitectura y entrenamiento

La arquitectura sigue el diseño estándar de Llama: transformer decoder-only con RMSNorm en pre-norm, RoPE con θ=10.000, atención con query grouping (GQA, 8 cabezas de consulta y 2 de clave/valor), FFN SwiGLU y pesos compartidos entre embedding de entrada y proyección de salida. Todos los componentes son diseños publicados en la literatura, no invenciones del autor. El modelo se carga como `LlamaForCausalLM`.

El entrenamiento se realizó desde inicialización aleatoria, sin modelo profesor ni destilación, con objetivo de predicción del siguiente token (entropía cruzada) y una sola pasada sobre los datos. Se usaron 96.335 artículos de la Wikipedia japonesa de más de 200 caracteres (239.744.175 tokens), con 233 artículos reservados para validación separados a nivel de documento. La configuración fue de 16.384 tokens por paso, 14.633 pasos, tasa de aprendizaje 1e-3 con 100 pasos de calentamiento y decaimiento coseno hasta 1e-4, optimizador AdamW con weight decay 0,1 y semilla 20261126. El entrenamiento se ejecutó en un Mac mini (Apple M6, 24 GB, PyTorch MPS) en 9 horas y 3 minutos, a unos 7.350 tokens por segundo.

El vocabulario se construyó específicamente para este modelo: segmentación con KotobaCore 1.1.0 (`granularity="fine"`), vocabulario de 32.000 entradas más `<unk>` formado por `<eos>`, 256 bytes, caracteres con al menos 3 apariciones en el corpus y palabras ordenadas por frecuencia, y conversión a formato Unigram de SentencePiece con puntuaciones logarítmicas de frecuencia. No se reutilizó el tokenizador de ningún otro modelo.

## Capacidades

- Generación de texto en japonés por continuación de contexto (modelo base, sin ajuste de instrucciones).
- Producción de texto con forma plausible de japonés y coherencia de estilo local (por ejemplo, continúa un inicio de frase con el registro adecuado).
- Modelado de lenguaje general sobre texto enciclopédico japonés.
- No dispone de soporte de tool calling ni de function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de modo de pensamiento (thinking), visión ni audio.
- Capacidad multilingüe limitada al japonés; no se declara soporte de otros idiomas.
- No responde preguntas ni garantiza la veracidad de los hechos: el contenido generado es a menudo incorrecto o incoherente.

## Casos de uso

- Material didáctico para cursos de LLM: sirve para mostrar el ciclo completo de construcción de un modelo (datos, vocabulario, pesos) con trazabilidad total, usando el código del libro para reproducir el entrenamiento.
- Estudio de tokenización en japonés: permite analizar el efecto de un vocabulario construido con KotobaCore frente a tokenizadores de terceros, midiendo la cobertura de piezas y la longitud de los tokens en texto japonés.
- Experimento de escalado de datos: como referencia para comparar cómo evoluciona el BPC al pasar de 23.345 a 96.335 artículos (de 3,061 a 2,683), útil en investigaciones sobre ley de escalado con datos limitados.
- Evaluación de cuantización: el par safetensors (32 bits) y GGUF Q4_K_M permite medir la degradación por cuantización en un modelo pequeño (PPL 14,3942 en f16 frente a 14,4767 en Q4_K_M).
- Pruebas de despliegue ligero: con 40 MiB en Q4_K_M y 98 MiB de memoria máxima en `llama-completion`, es adecuado para validar flujos de llama.cpp u Ollama en hardware modesto.
- Comparación de modelos con y sin destilación: sirve como línea base sin profesor frente a modelos destilados o entrenados con tokenizadores ajenos en experimentos controlados.
- Demostración de los límites de los modelos base: ilustra por qué un modelo entrenado solo con predicción del siguiente token no es apto para atención al cliente ni para tareas de instrucciones.

## Benchmarks y rendimiento

El autor publica una comparación en bits por carácter (BPC, menor es mejor) sobre 204 artículos de Wikipedia no usados en entrenamiento (777.449 caracteres), en texto original:

| Modelo | Vocabulario | Profesor | Artículos de entrenamiento | BPC |
|---|---|---|---:|---:|
| llm-jp-3-440m (oficial) | LLM-jp | — | — | 2,223 |
| llm-jp-3-150m (oficial) | LLM-jp | — | — | 2,559 |
| Destilado con Wikipedia (alumno del vol. 15) | LLM-jp | llm-jp-3-3.7b | 96.335 | 2,595 |
| **Este modelo** | **Propio** | **Ninguno** | 96.335 | **2,683** |
| Desde cero con Wikipedia (comparación del libro) | LLM-jp | Ninguno | 96.335 | 2,706 |
| Desde cero con Wikipedia y vocabulario propio (versión de 23.345 artículos) | Propio | Ninguno | 23.345 | 3,061 |

Otras métricas publicadas:

| Métrica | Valor |
|---|---|
| Diferencia de salida entre formato Llama y modelo original | 0,00 |
| Coincidencia de segmentación entre `tokenizer.json` y SentencePiece | 233 de 236 documentos |
| PPL (llama-perplexity, ventana 1.024, 100 ventanas, artículos de validación) | 14,3942 en f16; 14,4767 en Q4_K_M |
| Velocidad de carga (llama-bench, 128 tokens, Windows) | 2.675 tokens/s |
| Velocidad de generación (llama-bench, 64 tokens, Windows) | 453 tokens/s |
| Memoria máxima (llama-completion, 60 tokens, Windows) | 98 MiB |

Mediciones en Windows con Core i5-1240P, CPU de 8 hilos, llama.cpp b13043, el 15 de diciembre de 2026. El autor advierte de que los valores pueden variar entre ejecuciones y que el PPL de `llama-perplexity` no es comparable con la tabla de BPC.

## Requisitos de hardware

- VRAM estimada: aproximadamente 237 MiB con pesos en 32 bits (safetensors de 248.053.664 bytes); unos 40 MiB con Q4_K_M (41.589.408 bytes).
- GPU recomendadas: cualquier GPU con más de 1 GB de memoria es suficiente; el modelo cabe en GPUs de gama baja y en iGPU. El autor lo entrenó en un Mac mini con Apple M6 (MPS).
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual y en CPU; el consumo máximo medido en CPU con `llama-completion` es de 98 MiB.
- Opciones de despliegue: transformers (`LlamaForCausalLM`), llama.cpp, Ollama (incluye `Modelfile`), y es compatible con text-generation-inference y endpoints según las etiquetas del Hub.
- Latencia y throughput: 2.675 tokens/s de carga y 453 tokens/s de generación en CPU (Core i5-1240P, 8 hilos, llama-bench, Windows); entrenamiento a unos 7.350 tokens/s en Apple M6.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | BPC (Wikipedia ja) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pure-llm-wiki | 62M | 1.024 | 2,683 | CC BY-SA 4.0 | Hugging Face (Kiyobo/pure-llm-wiki) |
| llm-jp-3-150m | 150M | no disponible en esta ficha | 2,559 | no disponible en esta ficha | Oficial (LLM-jp) |
| llm-jp-3-440m | 440M | no disponible en esta ficha | 2,223 | no disponible en esta ficha | Oficial (LLM-jp) |
| Alumno destilado del vol. 15 (Wikipedia) | no disponible | no disponible | 2,595 | no disponible | Material del libro |

El modelo se sitúa entre los modelos pequeños de japonés en cuanto a calidad de modelado del lenguaje: mejora en un 12 % el BPC de su propia versión entrenada con 23.345 artículos y queda a un 4,9 % del llm-jp-3-150m oficial, que fue entrenado con 2,1 billones de tokens frente a los 240 millones de este modelo. La diferencia de escala de datos (tres órdenes de magnitud) explica la brecha restante.

## Limitaciones y advertencias

- El contenido generado es frecuentemente incorrecto o incoherente; no es un modelo de preguntas y respuestas ni garantiza la veracidad de los hechos.
- No está ajustado para seguir instrucciones: solo continúa texto.
- Contexto muy corto (1.024 tokens), insuficiente para tareas que requieran documentos largos o conversaciones extensas.
- Entrenado únicamente con japonés; no se declara capacidad en otros idiomas.
- Sesgos heredados de la Wikipedia japonesa: sesgo de cobertura temática y de estilo enciclopédico, además de los sesgos propios de los artículos de la fuente.
- Licencia CC BY-SA 4.0: el uso comercial está permitido, pero impone obligaciones de atribución a los contribuyentes de Wikipedia y de compartir bajo la misma licencia las obras derivadas. No es una licencia permisiva tipo Apache o MIT.
- El vocabulario propio tiene menor cobertura en texto general que en texto legal (92,36 % frente a 99,07 % en la versión legal), lo que alarga la tokenización de nombres propios en katakana y términos poco frecuentes.
- Los datos de entrenamiento no se distribuyen; deben reconstruirse desde el volcado público con el código del libro.
- El modelo se publica como comparación didáctica; el autor no lo recomienda para producción.
- Las métricas de velocidad y PPL se midieron en un entorno concreto (Windows, CPU, llama.cpp b13043) y pueden variar.

## Enlaces

- Hugging Face: https://huggingface.co/Kiyobo/pure-llm-wiki
- Modelo hermano (dominio legal): https://huggingface.co/Kiyobo/pure-llm-law
- Página de soporte del libro con el código: https://ai-books.jp/purellm/
- Dataset de entrenamiento: https://huggingface.co/datasets/wikimedia/wikipedia (configuración `20231101.ja`, revisión `b04c8d1ceb2f5cd4588862100d08de323dccfbaa`)
- KotobaCore (segmentador japonés): no disponible
- llama.cpp: no disponible
- SentencePiece: no disponible
