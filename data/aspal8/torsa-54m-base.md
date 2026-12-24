# ASPal8/torsa-54m-base

## Resumen

torsa-54m-base es un modelo de lenguaje causal de 54,54 millones de parámetros desarrollado por ASPal8, entrenado desde cero (inicialización aleatoria) con enfoque en bengalí. Forma parte de la serie Nadi de BanglaLLM y utiliza la arquitectura `Qwen3ForCausalLM` (12 capas, 512 de dimensión oculta, GQA con 8 cabezas de query y 4 de key/value, QK-Norm, SwiGLU, RoPE y embeddings atados). Se entrenó sobre 1.310 millones de tokens con un esquema WSD (Warmup–Stable–Decay) en dos fases y annealing de alta calidad.

Su relevancia radica en ser un experimento de preentrenamiento completamente abierto para un idioma de bajos recursos como el bengalí: el 95 % de la mezcla es bengalí (Wikipedia, FineWeb-2 `ben_Beng` y Sangraha `verified/ben`) y solo el 5 % es inglés limpio. Emplea un tokenizador SentencePiece Unigram propio de 32.768 tokens diseñado para bengalí, seguro frente a ZWJ y con tokens ChatML reservados. Con una ventana de contexto de 1.024 tokens y licencia Apache-2.0, es un modelo pensado para investigación y experimentación ligera en NLP en bengalí, no para tareas de producción con requisitos factuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only transformer (`Qwen3ForCausalLM`): 12 capas, 512 hidden, GQA 8Q/4KV, QK-Norm, SwiGLU, RoPE, embeddings atados |
| Parametros totales | 54.540.288 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible de forma explícita; pesos en safetensors y exportación ONNX; soporta cuantización estándar (bfloat16/float16/8 bits/4 bits) vía el stack de transformers |
| Idiomas soportados | bengalí (bn) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

Modelo causal decoder-only denso con configuración `Qwen3ForCausalLM`: 12 capas, dimensión oculta de 512, atención con grouped-query attention (8 cabezas de query y 4 de key/value), normalización QK-Norm, activación SwiGLU, embeddings posicionales rotatorios (RoPE) y matriz de embeddings atada con la de salida. El tokenizador es un SentencePiece Unigram propio de 32.768 tokens, con una fertilidad de 1,233 tokens por palabra en bengalí, manejo seguro de ZWJ (preserva formas como `র‍্যাব`) y tokens ChatML reservados para futuras fases de ajuste.

El entrenamiento se realizó desde cero con inicialización aleatoria sobre 1.310 millones de tokens usando un calendario Warmup–Stable–Decay (WSD) en dos fases con annealing de alta calidad. La mezcla de datos es 95 % bengalí (Wikimedia Wikipedia, FineWeb-2 `ben_Beng` y Sangraha `verified/ben`) y 5 % inglés limpio (FineWeb-Edu y Wikipedia). Las salvaguardas de limpieza incluyen NFC seguro para bengalí preservando ZWJ/ZWNJ, eliminación explícita de caracteres asamés (`ৰ`, `ৱ`), filtrado de repeticiones y deduplicación entre fuentes. No se informa de RLHF ni DPO en la model card.

## Capacidades

- Generación de texto en bengalí con gramática fluida, matras y conjunciones correctas; también genera inglés limpio por la porción del 5 % de la mezcla.
- Code-switching técnico y mezcla bengalí–inglés en la misma salida.
- Generación continuada de texto tipo enciclopédico (geografía, cultura, literatura bengalí) con salidas coherentes a corto plazo.
- Aprendizaje de morfología y ortografía bengalí gracias al tokenizador Unigram específico y al manejo de ZWJ.
- Tokens ChatML reservados en el vocabulario, lo que facilita una futura fase de instrucción.
- No soporta tool calling, function calling, uso de agentes ni modo thinking; no es multimodal.
- Capacidad de contexto corta (1.024 tokens), limitando conversaciones multi-turno largas.

## Casos de uso

- Investigación en preentrenamiento de idiomas de bajos recursos: sirve como línea base reproducible para comparar arquitecturas y mezclas de datos en bengalí, dado que el esquema WSD, la mezcla 95/5 y las salvaguardas de limpieza están documentados.
- Estudio del tokenizador SentencePiece en bengalí: analizar la fertilidad de 1,233 tokens/por palabra, el tratamiento seguro de ZWJ y la cobertura de conjunciones en un vocabulario de 32.768 piezas.
- Generación de texto de dominio enciclopédico en bengalí: continuar entradas sobre geografía, festividades o literatura bengalí, donde el modelo produce fragmentos coherentes de una o dos frases.
- Experimentación con ajuste fino (SFT) sobre las etiquetas ChatML reservadas: es un punto de partida pequeño (54,54 M de parámetros, 0,2 GB de checkpoint) para probar pipelines de SFT en bengalí con recursos muy limitados.
- Educación y demostraciones en clase: el modelo se puede ejecutar en CPU o en una GPU de gama baja, facilitando talleres sobre modelos de lenguaje y NLP en bengalí sin infraestructura costosa.
- Evaluación comparativa de benchmarks en bengalí de forma local: útil para reproducir métricas como `belebele_bn` en pipelines de investigación que comparan modelos pequeños de bengalí.
- Aplicaciones ligeras de autocompletado o sugerencia de texto en bengalí dentro de herramientas de escritura, asumiendo revisión humana por su tendencia a alucinar datos.

## Benchmarks y rendimiento

### Perplejidad en dominios retenidos

| Split | Loss | Perplexity | Bits/Token |
|---|---|---|---|
| `val_wiki` | 3,1928 | 24,36 | 4,606 |
| `val_web` | 3,6471 | 38,36 | 5,262 |
| `val_en` | 3,3151 | 27,52 | 4,783 |
| `sft_val_answer` | 4,2128 | 67,54 | 6,078 |

### Benchmarks estándar en bengalí (zero-shot)

| Benchmark | Metrica | Puntuación | Baseline aleatorio | Muestras |
|---|---|---|---|---|
| `belebele_bn` | acc_norm | 26,00 % | 25,0 % | 300 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,11 GB en bfloat16/float16 (54,54 M de parámetros × 2 bytes), ~0,055 GB en int8 y ~0,03 GB en int4, más KV cache y overhead del runtime.
- GPU recomendadas: cualquier GPU consumer, incluidas RTX 4090, RTX 3060 o incluso iGPU; también funciona en CPU sin GPU con latencia aceptable para un modelo de 54 M.
- Cabe holgadamente en cualquier GPU consumer y en Raspberry Pi o portátiles modestos.
- Opciones de despliegue: transformers (referencia en la model card), text-generation-inference y endpoints compatibles (según los tags del Hub), llama.cpp/Ollama mediante conversión a GGUF (no incluida en el repo), y ONNX Runtime para la exportación ONNX presente en el repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| torsa-54m-base | 54,54 M | 1.024 | bn, en (95/5) | Apache-2.0 | Entrenado desde cero en bengalí, arquitectura Qwen3 |
| no disponible | no disponible | no disponible | no disponible | no disponible | No hay alternativas equivalentes documentadas en la información proporcionada |

## Limitaciones y advertencias

- Con 54,54 M de parámetros, el modelo aprende gramática, matras y conjunciones bengalíes, pero no memoriza de forma fiable hechos del mundo: puede alucinar fechas, geografía y detalles técnicos.
- La puntuación en `belebele_bn` (26,00 %) es prácticamente igual al baseline aleatorio (25,0 %), por lo que no es fiable en tareas de razonamiento o comprensión lectora.
- La perplejidad en `sft_val_answer` (67,54) es notablemente peor que en dominios wiki/web, lo que indica que el modelo no está preparado para chat o instrucciones sin una fase de SFT previa.
- Ventana de contexto limitada a 1.024 tokens: no es adecuada para conversaciones multi-turno largas ni documentos extensos.
- Uso previsto por el autor: investigación abierta, educación y experimentación ligera en NLP bengalí; no apto para tareas factuales o de producción de alto riesgo.
- Licencia Apache-2.0 para pesos y código, pero sujeta a los términos de las fuentes de entrenamiento: Wikipedia (CC BY-SA 4.0), FineWeb-2 y FineWeb-Edu (ODC-By 1.0), Sangraha (bengalí verificado) y Aya (Apache-2.0); conviene revisar las obligaciones de atribución en despliegues comerciales.
- Sin datos publicados sobre sesgos específicos; al entrenarse mayoritariamente con Wikipedia y web bengalí puede heredar sesgos de esas fuentes.
- El modelo no dispone de tool calling, agentes ni multimodalidad; no debe asumirse soporte ChatML completo sin un ajuste fino adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ASPal8/torsa-54m-base
- Wikimedia Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Sangraha (AI4Bharat): https://huggingface.co/datasets/ai4bharat/sangraha
