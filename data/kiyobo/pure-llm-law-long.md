# Kiyobo/pure-llm-law-long

## Resumen

`Kiyobo/pure-llm-law-long` es un modelo de lenguaje en japonés de aproximadamente 128 millones de parámetros, entrenado desde cero (sin destilación ni modelo profesor) por el autor Kiyobo para el libro "AI Kyokasho: 1 kara Pure na LLM wo Tsukuru". Está especializado en la generación de texto con el estilo de las leyes japonesas, usando como único corpus los estatutos extraídos del volcado XML masivo de e-Gov (a fecha de 2026-12-03).

El modelo emplea una arquitectura tipo Llama (RMSNorm pre-norm, RoPE, GQA, SwiGLU y pesos compartidos entre entrada y salida) con 12 capas, dimensión 768, 12 cabezas de atención y 4 cabezas KV, y una ventana de contexto de 1.024 tokens. Su vocabulario de 32.001 tokens se construyó con segmentación KotobaCore mapeada a un modelo SentencePiece Unigram. Es un modelo de continuación de texto, no ajustado a instrucciones, y su salida imita el registro legal pero no garantiza corrección jurídica.

Su relevancia radica en ser un ejemplo completamente auditable ("white-box") de entrenamiento desde cero: datos, vocabulario y pesos son trazables, y se publica junto a una comparativa en BPC frente a modelos destilados y modelos oficiales como llm-jp-3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (RMSNorm pre-norm, RoPE, GQA, SwiGLU, pesos de entrada/salida compartidos) |
| Parametros totales | 128.404.992 (24.576.768 en embeddings/salida) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | 32-bit (safetensors) y Q4_K_M (GGUF, 4 bits) |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

Capas: 12; d_model: 768; cabezas: 12; cabezas KV: 4; FFN: 3.072. Vocabulario: 32.001 tokens (0 = `<eos>`, 1-256 = bytes `<0x00>`-`<0xFF>`, resto caracteres y palabras, más `<unk>`; sin `<bos>`).

## Arquitectura y entrenamiento

El modelo sigue el diseño de Llama con RMSNorm en configuración pre-norm, RoPE para codificación posicional, atención con query grouping (GQA, 12 cabezas de consulta y 4 de clave/valor) y SwiGLU en la capa feed-forward. Comparte los pesos de la capa de embedding con la de salida. Es compatible con `LlamaForCausalLM` de transformers.

El entrenamiento se realizó desde inicialización aleatoria, sin profesor ni destilación, con objetivo de predicción del siguiente token (entropía cruzada). El corpus proviene del volcado XML de e-Gov (all_xml.zip, 2026-12-03), del que se extrajo el cuerpo principal de las normas: 8.335 leyes de entrenamiento (97,46 millones de caracteres, 55.752.944 tokens) repetidas durante 4 épocas, con 81 leyes reservadas para validación separadas por documento. Se usaron 13.612 pasos de 16.384 tokens (unos 220 millones de tokens), tasa de aprendizaje 0,001 con 100 pasos de warmup y decaimiento hasta 0,1×, weight decay 0,1 y semilla 20261126. El entrenamiento se llevó a cabo en un Mac mini (Apple M6, 24 GB, PyTorch MPS) en 13 horas y 28 minutos (aproximadamente 4.600 tokens/s).

La justificación de las 4 épocas se basa en que el corpus legal (~56 millones de tokens) queda muy por debajo del criterio Chinchilla de ~20 tokens por parámetro, y en la evidencia de que repetir datos hasta ~4 épocas sigue siendo eficaz (Muennighoff et al., 2023). El vocabulario se construyó segmentando con KotobaCore 1.1.0 (granularidad `fine`) y mapeando a SentencePiece Unigram con puntuaciones logarítmicas de frecuencia; en 81 leyes de validación, el 98% de los cortes coinciden con KotobaCore (precisión 0,981) y el número de tokens es un 11% menor.

## Capacidades

- Generación y continuación de texto en japonés con el registro estilístico de las leyes japonesas.
- Modelado de lenguaje autorregresivo puro; no está ajustado a instrucciones ni a diálogo.
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- Capacidad multilingüe limitada al japonés (entrenado solo con textos legales en japonés).
- No dispone de modo de razonamiento explícito, visión ni audio.
- Compatible con el ecosistema Llama (`LlamaForCausalLM`), lo que facilita su carga en transformers y llama.cpp.

## Casos de uso

- Investigación sobre entrenamiento desde cero: el modelo sirve como referencia reproducible para estudiar el efecto del número de épocas y del tamaño de red en un dominio acotado, ya que datos, vocabulario y pesos son trazables.
- Docencia y formación en LLM: adecuado para ilustrar el ciclo completo de construcción (tokenización, entrenamiento, evaluación en BPC) en cursos y libros técnicos.
- Evaluación de tokenizadores: su vocabulario SentencePiece Unigram permite comparar estrategias de segmentación frente a tokenizadores de modelos oficiales en corpus legales japoneses.
- Generación de texto sintético con estilo legal: útil para crear ejemplos de estilo normativo en tareas de aumento de datos, siempre con revisión humana por la falta de corrección jurídica.
- Pruebas de cuantización: al publicarse en safetensors (32 bits) y GGUF Q4_K_M, permite medir el impacto de la cuantización en perplejidad (3,9698 en f16 frente a 3,9847 en Q4_K_M).
- Despliegue ligero en local: con 80 MiB en Q4_K_M y 179 MiB de memoria máxima en llama-completion, es viable en equipos de consumo para experimentación educativa.
- Análisis de dominio estrecho: como baseline para medir cuánto sabe un modelo pequeño entrenado exclusivamente con un corpus especializado frente a modelos generalistas.

## Benchmarks y rendimiento

Evaluación en BPC (bits por carácter, menor es mejor) sobre 81 leyes no vistas durante el entrenamiento:

| Modelo | Vocabulario | Profesor | Parámetros | BPC |
|---|---|---|---:|---:|
| pure-llm-law-long (d768, 4 épocas) | Propio | Ninguno | ~128M | 0,989 |
| Destilado en leyes (d768, vol. 15) | LLM-jp | llm-jp-3-3.7b | ~180M | 1,105 |
| Destilado en leyes (vol. 15) | LLM-jp | llm-jp-3-3.7b | ~100M | 1,133 |
| llm-jp-3-440m (oficial) | LLM-jp | — | ~440M | 1,134 |
| Desde cero con vocabulario LLM-jp | LLM-jp | Ninguno | ~100M | 1,167 |
| pure-llm-law (d512, 1 época) | Propio | Ninguno | ~62M | 1,241 |
| llm-jp-3-150m (oficial) | LLM-jp | — | ~150M | 1,371 |

Métricas adicionales:

| Métrica | Valor |
|---|---|
| Diferencia de salida entre formato Llama y modelo original | 0,00 |
| Coincidencia de tokenización transformers vs SentencePiece | 83 de 84 documentos |
| PPL (llama-perplexity, ventana 1.024, 100 ventanas, f16) | 3,9698 |
| PPL (Q4_K_M) | 3,9847 |
| Carga (llama-bench, 128 tokens, Windows) | 1.330 tokens/s |
| Generación (llama-bench, 64 tokens, Windows) | 193 tokens/s |
| Memoria máxima (llama-completion, 60 tokens, Windows) | 179 MiB |

Las mediciones de llama.cpp se hicieron en un Core i5-1240P con 8 hilos de CPU (llama.cpp b13043, 2026-12-15). El autor advierte de que la comparativa no está equilibrada: el modelo estudia solo leyes durante 4 épocas, mientras que los modelos oficiales aprenden texto general.

## Requisitos de hardware

- VRAM estimada: ~490 MiB en safetensors de 32 bits; ~80 MiB en GGUF Q4_K_M.
- GPU recomendadas: no requiere GPU; el modelo cabe en cualquier GPU de consumo (por ejemplo, RTX 3060 o superior) y funciona en CPU.
- Cabe en GPU de consumo: sí, con amplio margen en cualquier tarjeta actual.
- Opciones de despliegue: transformers (`AutoModelForCausalLM`), llama.cpp, Ollama (incluye `Modelfile`), text-generation-inference y endpoints compatibles.
- Latencia y throughput medidos: carga de 1.330 tokens/s y generación de 193 tokens/s en CPU (Core i5-1240P, 8 hilos); memoria máxima de 179 MiB en llama-completion.
- Entrenamiento original: Mac mini con Apple M6 y 24 GB, PyTorch MPS, ~4.600 tokens/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | BPC (leyes) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| pure-llm-law-long | ~128M | 1.024 | 0,989 | Apache 2.0 | Hugging Face |
| pure-llm-law | ~62M | no disponible | 1,241 | Apache 2.0 | Hugging Face |
| llm-jp-3-150m | ~150M | no disponible | 1,371 | no disponible | Hugging Face |
| llm-jp-3-440m | ~440M | no disponible | 1,134 | no disponible | Hugging Face |
| Destilado en leyes (vol. 15, d768) | ~180M | no disponible | 1,105 | no disponible | no disponible |

El modelo supera en BPC a los modelos oficiales llm-jp-3 de 150M y 440M en el dominio legal, aunque con condiciones de comparación no equivalentes (entrenamiento repetido 4 épocas y corpus exclusivamente legal). Frente a su versión corta (pure-llm-law), mejora el BPC un 20%.

## Limitaciones y advertencias

- El modelo imita el estilo de las leyes japonesas pero su salida es frecuentemente incorrecta desde el punto de vista jurídico; no debe usarse como asesoramiento legal.
- No está ajustado a instrucciones: no responde preguntas ni sigue directrices, solo continúa texto.
- Solo ha aprendido texto legal en japonés; el texto general queda prácticamente fuera de su dominio.
- Ventana de contexto corta (1.024 tokens), insuficiente para documentos legales extensos.
- Riesgo de alucinación alto en cuanto a contenido normativo: puede generar artículos plausibles pero inexistentes.
- Sesgos derivados del corpus de e-Gov y de la fecha de extracción (2026-12-03).
- Licencia Apache 2.0 permite uso comercial, pero el uso responsable recae en el desarrollador dada la naturaleza del dominio.
- El repositorio tiene muy pocas descargas y likes (2 y 0), por lo que no hay validación comunitaria amplia.
- El autor no distribuye los datos de entrenamiento brutos; deben regenerarse desde e-Gov con el código del libro.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kiyobo/pure-llm-law-long
- Modelo base relacionado (pure-llm-law): https://huggingface.co/Kiyobo/pure-llm-law
- Página de soporte del libro y código: https://ai-books.jp/purellm/
- e-Gov 法令検索 (fuente de datos): https://laws.e-gov.go.jp/
- Referencia Chinchilla (Hoffmann et al., 2022): no disponible en la información proporcionada
- Referencia Muennighoff et al., 2023: no disponible en la información proporcionada
