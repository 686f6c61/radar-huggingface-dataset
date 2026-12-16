# Kiyobo/pure-llm-law

## Resumen

pure-llm-law es un modelo de lenguaje en japonés de aproximadamente 62 millones de parámetros, entrenado desde cero por Kiyobo sin destilación ni modelo profesor. Su propósito es imitar el estilo de continuación de texto de los estatutos legales japoneses, utilizando como único corpus el texto extraído del volcado XML masivo de e-Gov (datos de leyes japonesas, consulta a 3 de diciembre de 2026). El modelo forma parte del libro «AI Kyokasho: 1 kara Pure na LLM wo Tsukuru» (Eto Kiyoshi) y su nombre «pure» alude a que datos, vocabulario y pesos son completamente trazables.

La arquitectura sigue el diseño estándar de Llama (RMSNorm con Pre-Norm, RoPE con θ=10 000, GQA, SwiGLU y pesos de entrada/salida compartidos), con 12 capas, dimensión de modelo 512, 8 cabezas de atención, 2 cabezas KV y FFN de 2 048. El vocabulario de 32 001 tokens se construyó mediante segmentación KotobaCore sobre el propio corpus y se mapeó a SentencePiece Unigram, sin reutilizar el tokenizador de ningún otro modelo. La longitud de contexto es de 1 024 tokens.

Es relevante como ejemplo de entrenamiento reproducible y de bajo coste (128 minutos en un Mac mini con Apple M6 y 24 GB), y por su enfoque de transparencia total: el autor publica la procedencia de los datos, la construcción del vocabulario y las métricas de evaluación. No es un modelo de instrucciones ni un asistente legal: es un modelo base de continuación de texto especializado en el dominio legal japonés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (RMSNorm Pre-Norm, RoPE θ=10 000, GQA, SwiGLU, pesos de entrada/salida compartidos) |
| Parámetros totales | 62 010 368 (de ellos, 16 384 512 corresponden a embeddings y salida) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1 024 tokens |
| Tipos de cuantización | 32 bits (safetensors) y Q4_K_M (4 bits, GGUF) |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (248 053 664 bytes), GGUF (Q4_K_M, 40 MiB) |
| Capas / d_model / cabezas / cabezas KV / FFN | 12 / 512 / 8 / 2 / 2 048 |
| Longitud de cabeza | 64 |
| Vocabulario | 32 001 tokens (0 = `<eos>`, 1–256 = bytes `<0x00>`–`<0xFF>`, caracteres y palabras, `<unk>` al final; sin `<bos>`) |
| Tokenizador | SentencePiece Unigram (`tokenizer.model`, `tokenizer.json`) |
| Tamaño del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo emplea un transformer decoder-only con la misma estructura que Llama, por lo que puede cargarse con `LlamaForCausalLM`. Los componentes son RMSNorm con Pre-Norm, RoPE con θ=10 000, atención con query grouping (GQA) de 8 cabezas de consulta y 2 de clave/valor, activación SwiGLU con FFN de 2 048 y pesos de embedding y de salida compartidos. No incorpora innovaciones propias: todas las piezas provienen de diseños publicados.

El entrenamiento se realizó desde inicialización aleatoria, sin destilación ni modelo profesor, con el único objetivo de predicción del siguiente token (entropía cruzada). El corpus son 8 335 leyes (97,46 millones de caracteres, 55 752 944 tokens) extraídas del volcado XML de e-Gov (all_xml.zip, 3 de diciembre de 2026), con 81 leyes reservadas para validación separadas a nivel de documento. La configuración fue de 16 384 tokens por paso, 3 403 pasos, tasa de aprendizaje 1e-3 con 100 pasos de calentamiento y decaimiento coseno hasta 1e-4, AdamW con weight decay 0,1 y semilla 20261126. El entrenamiento completo consumió 127,8 minutos en un Mac mini (Apple M6, 24 GB, PyTorch MPS), a unos 7 268 tokens por segundo.

El vocabulario se construyó segmentando el corpus con KotobaCore 1.1.0 (`granularity="fine"`), seleccionando 32 000 piezas (más `<eos>`) y asignando a cada una la log-frecuencia de aparición en el corpus. Sobre 81 leyes de validación, el 98,1 % de las fronteras de segmentación Unigram coinciden con las de KotobaCore y el número de tokens se reduce un 11 % (de 617 395 a 551 139), con reconstrucción exacta del texto original en las 81 leyes.

## Capacidades

- Generación de texto por continuación (modelo base, sin ajuste por instrucciones): completa fragmentos con el estilo y la sintaxis de los estatutos legales japoneses.
- Dominio especializado en derecho japonés: artículos, numeración de leyes, estructuras «第一条», «この法律は», etc.
- Manejo de vocabulario legal japonés con tokenizador Unigram propio y cobertura de bytes UTF-8 para caracteres fuera del vocabulario.
- No soporta tool calling ni function calling (no se ha entrenado para ello).
- No soporta agentes ni razonamiento multi-paso (es un modelo de continuación pura).
- Capacidad multilingüe limitada al japonés; no se ha entrenado con otros idiomas.
- No dispone de modo de razonamiento (etiquetas think), visión, audio ni otras modalidades.
- No es un modelo de chat: no responde preguntas ni sigue instrucciones.

## Casos de uso

- Generación de texto legal sintético para aumento de datos: el modelo puede producir continuaciones con la estructura de artículos de ley japoneses (por ejemplo, a partir de «第一条　この法律は、») que sirvan como datos de preentrenamiento o para probar pipelines de procesamiento legal, dado que imita la sintaxis y el formato del corpus de e-Gov.
- Evaluación de tokenizadores especializados: al incluir un vocabulario Unigram construido sobre el dominio legal, sirve para comparar la eficiencia de segmentación (BPC) frente a tokenizadores generalistas como LLM-jp en tareas de derecho japonés.
- Experimentos educativos y de reproducibilidad: el modelo está pensado para que estudiantes e investigadores reproduzcan el pipeline completo (extracción de e-Gov, construcción de vocabulario con KotobaCore, entrenamiento con PyTorch) en hardware de consumo, como demuestra su entrenamiento en un Mac mini.
- Prototipado de autocompletado en editores de documentos legales: con 1 024 tokens de contexto y una latencia de 330 tokens/s en CPU (llama.cpp, Core i5-1240P, 8 hilos), puede integrarse en herramientas de borrador que sugieran continuaciones de cláusulas.
- Benchmark de referencia para modelos pequeños en japonés legal: por su trazabilidad total (datos, vocabulario y pesos), es útil como línea base controlada en estudios sobre especialización de dominio frente a modelos generalistas como llm-jp-3-150m.
- Despliegue ligero en entornos con recursos muy limitados: con la cuantización Q4_K_M (40 MiB) y un pico de memoria de 107 MiB en llama-completion, puede ejecutarse en dispositivos de borde o en contenedores pequeños para tareas de continuación de texto legal sin requisitos de GPU.
- Investigación sobre sesgos y alucinación en modelos de dominio: al conocer exactamente el corpus de entrenamiento, permite analizar cómo un modelo pequeño reproduce (y distorsiona) el lenguaje normativo.

## Benchmarks y rendimiento

Evaluación en 81 leyes no vistas durante el entrenamiento, medida en bits por carácter (BPC, menor es mejor) para permitir comparación entre vocabularios distintos:

| Modelo | Vocabulario | Profesor | Parámetros | BPC |
|---|---|---|---:|---:|
| llm-jp-3-440m (oficial) | LLM-jp | — | ~440 M | 1,134 |
| Mismo corpus con vocabulario LLM-jp, desde cero (comparativa del libro) | LLM-jp | Ninguno | ~100 M | 1,167 |
| **pure-llm-law (este modelo)** | **Propio** | **Ninguno** | **~62 M** | **1,241** |
| llm-jp-3-150m (oficial) | LLM-jp | — | ~150 M | 1,371 |

Métricas con llama.cpp (Windows, Core i5-1240P, CPU 8 hilos, llama.cpp b13043, 15 de diciembre de 2026):

| Métrica | Valor |
|---|---|
| PPL (llama-perplexity, ventana 1 024, 100 ventanas, leyes de validación) | 5,08 en el modelo original; 5,09 en Q4_K_M |
| Velocidad de carga (llama-bench, 128 tokens) | 2 847 tokens/s |
| Velocidad de generación (llama-bench, 64 tokens) | 330 tokens/s |
| Memoria máxima (llama-completion, 60 tokens) | 107 MiB |

Nota del autor: la PPL de llama-perplexity no es directamente comparable con la tabla de BPC.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo en 32 bits ocupa 248 MB de pesos; en Q4_K_M, 40 MiB. Con 1 024 tokens de contexto, el consumo es inferior a 1 GB en cualquier configuración.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (RTX 3060, RTX 4090, etc.) puede ejecutarlo con holgura, aunque el cuello de botella no será la memoria.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM, y también en CPU y dispositivos de borde.
- Opciones de despliegue: transformers (`AutoModelForCausalLM`), llama.cpp (`llama-completion`), Ollama (incluye `Modelfile`), y en general cualquier runtime compatible con GGUF o safetensors.
- Latencia y throughput estimados: 330 tokens/s de generación y 2 847 tokens/s de carga en un Core i5-1240P con 8 hilos (llama.cpp b13043); 7 268 tokens/s durante el entrenamiento en Apple M6 con MPS (referencia, no inferencia).
- Advertencia de tokenizador: en GGUF, el tipo de tokenizador debe ser `t5` (UGM de llama.cpp); con el tipo `llama` (SPM) resultante de `convert_hf_to_gguf.py`, la PPL empeora de 5,08 a 11,75. En transformers, no cargar `tokenizer.model` con `LlamaTokenizer` (se convertiría a BPE y desalinearía la segmentación).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | BPC en leyes japonesas | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| pure-llm-law | ~62 M | 1 024 | 1,241 | Apache 2.0 | Hugging Face (safetensors, GGUF) |
| llm-jp-3-150m | ~150 M | No disponible en la información | 1,371 | No disponible en la información | Hugging Face |
| llm-jp-3-440m | ~440 M | No disponible en la información | 1,134 | No disponible en la información | Hugging Face |
| Versión comparativa del libro (vocabulario LLM-jp, desde cero) | ~100 M | No disponible en la información | 1,167 | No disponible en la información | No disponible |

El modelo supera a llm-jp-3-150m en BPC sobre leyes japonesas pese a tener menos de la mitad de parámetros, pero queda por detrás de llm-jp-3-440m y de la versión comparativa de ~100 M entrenada con el vocabulario de LLM-jp. El autor señala que los modelos oficiales de LLM-jp se entrenaron con texto general, por lo que la comparación en dominio legal favorece a pure-llm-law, mientras que en texto general este modelo apenas es utilizable.

## Limitaciones y advertencias

- Modelo base de continuación: no ha recibido ajuste por instrucciones ni RLHF/DPO; no responde preguntas ni sigue órdenes.
- Riesgo alto de alucinación legal: el autor advierte explícitamente de que la salida suele ser jurídicamente incorrecta y no debe usarse como asesoramiento legal.
- Dominio muy restringido: entrenado solo con el cuerpo principal de leyes de e-Gov; apenas maneja texto general.
- Contexto corto: 1 024 tokens, insuficiente para documentos legales completos o conversaciones multi-turno largas.
- Monolingüe: solo japonés; no se ha entrenado con otros idiomas.
- Tokenizador delicado: usar `LlamaTokenizer` con `tokenizer.model` o convertir a GGUF con tipo `llama` (SPM) degrada gravemente el rendimiento (PPL de 5,08 a 11,75). En llama.cpp/Ollama con UGM, los caracteres fuera del vocabulario se mapean a `<unk>`, un token que nunca apareció en el entrenamiento.
- Sesgos: al provenir exclusivamente de estatutos japoneses, el modelo reproduce la terminología y las convenciones administrativas de ese corpus, sin cobertura de jurisprudencia, doctrina ni otros ordenamientos.
- Licencia Apache 2.0: permite uso comercial, pero los datos de origen (e-Gov) están sujetos a la Public Data License 1.0, con obligación de atribución y nota de modificación.
- Corpus no distribuido: el autor no publica los textos de entrenamiento; deben regenerarse con el código del libro desde el volcado de e-Gov.
- Rendimiento modesto en comparación con modelos de mayor tamaño: no apto para tareas que requieran precisión factual legal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kiyobo/pure-llm-law
- Versión de contexto ampliado: https://huggingface.co/Kiyobo/pure-llm-law-long
- Página de soporte del libro y código: https://ai-books.jp/purellm/
- Fuente de datos (e-Gov, leyes japonesas): https://laws.e-gov.go.jp/
