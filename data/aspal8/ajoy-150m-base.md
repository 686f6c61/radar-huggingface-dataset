# ASPal8/ajoy-150m-base

## Resumen

ajoy-150m-base es un modelo de lenguaje causal (decoder-only) de 149,06 millones de parámetros desarrollado por ASPal8 dentro de la serie Nadi, orientado principalmente al bengalí (95 % bengalí / 5 % inglés). Está entrenado completamente desde cero, con inicialización aleatoria, sobre 3,30 mil millones de tokens, lo que lo convierte en un caso interesante de modelo pequeño de código abierto para un idioma de bajos recursos como el bengalí.

Utiliza la arquitectura Qwen3ForCausalLM (18 capas, dimensión oculta 768, atención GQA con 12 cabezas de consulta y 4 de clave/valor, QK-Norm, SwiGLU, RoPE y embeddings atados) con una ventana de contexto de 2048 tokens y un tokenizador SentencePiece Unigram propio de 32.768 entradas diseñado específicamente para bengalí (fertilidad de 1,233 tokens por palabra, seguro con ZWJ). Su relevancia actual radica en que demuestra que un modelo de 150 M de parámetros entrenado con un presupuesto de cómputo reducido puede generar bengalí gramaticalmente fluido, con matras y conjunciones correctas, y servir como base para investigación y experimentación ligera en NLP bengalí.

No obstante, por su escala no memoriza de forma fiable hechos del mundo y sus resultados en benchmarks estándar en zero-shot son cercanos a la línea base aleatoria, por lo que debe considerarse una base de investigación y no un modelo listo para tareas factuales de producción.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3ForCausalLM): 18 capas, 768 de dimensión oculta, GQA 12Q/4KV, QK-Norm, SwiGLU, RoPE, embeddings atados |
| Parámetros totales | 149.059.584 (149,06 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors bfloat16 y exportación ONNX) |
| Idiomas soportados | Bengalí (bn) e inglés (en); mezcla de entrenamiento 95 % bn / 5 % en |
| Licencia | Apache-2.0 (sujeta a las condiciones de los datos de entrenamiento) |
| Formato de pesos | safetensors, ONNX; tokenizador SentencePiece (`spm.model`) y `tokenizer.json` |
| Tokenizador | SentencePiece Unigram propio de 32.768 tokens, con `byte_fallback=True` y tokens ChatML reservados |
| Tamaño del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3ForCausalLM en configuración compacta: 18 capas con dimensión oculta de 768, atención con agrupación de consultas (12 cabezas de consulta y 4 de clave/valor), normalización QK-Norm, activación SwiGLU, codificación posicional rotatoria (RoPE) y embeddings de entrada/salida atados. El tokenizador es un SentencePiece Unigram personalizado de 32.768 entradas con fertilidad de 1,233 tokens por palabra en bengalí, seguro frente a ZWJ y con tokens ChatML reservados para futuros ajustes por instrucciones.

El entrenamiento se realizó desde cero sobre 3,30 mil millones de tokens con un esquema en dos fases de tipo Warmup–Stable–Decay (WSD) e incluye una fase final de annealing con datos de alta calidad. La mezcla de datos es 95 % bengalí (Wikipedia, FineWeb-2 `ben_Beng`, Sangraha `verified/ben`) y 5 % inglés limpio (FineWeb-Edu, Wikipedia). Se aplicaron salvaguardas de limpieza específicas para bengalí: normalización NFC preservando ZWJ/ZWNJ, eliminación explícita de caracteres asameses (`ৰ`, `ৱ`), filtrado de repeticiones y deduplicación entre fuentes. No se menciona en la información disponible el uso de RLHF, DPO ni ajuste por instrucciones para esta variante base.

## Capacidades

- Generación de texto en bengalí e inglés con coherencia gramatical: matras, conjunciones y code-switching técnico.
- Modelado de lenguaje causal y continuación de texto; la model card muestra ejemplos sin editar de geografía, cultura y literatura en bengalí.
- Capacidad bilingüe limitada (95 % bengalí / 5 % inglés), con inglés funcional pero no prioritario.
- Tokenizador optimizado para bengalí con preservación de ZWJ/ZWNJ y reserva de tokens con formato ChatML, lo que facilita un posterior ajuste por instrucciones.
- Compatibilidad con `AutoTokenizer.from_pretrained` y `Transformers.js` mediante `tokenizer.json` con `byte_fallback=True`.
- Exportación ONNX incluida en el repositorio, apta para inferencia en entornos sin PyTorch.
- No dispone de tool calling, modo de razonamiento explícito, visión, audio ni capacidades de agente; es un modelo base sin ajuste por instrucciones.

## Casos de uso

- Continuación de texto y autocompletado en bengalí: el modelo genera texto fluido a partir de un prefijo gracias a su tokenizador específico para bengalí; útil para autocompletar en editores o herramientas de escritura.
- Investigación en NLP de bajos recursos: sirve como línea base reproducible de 149 M de parámetros entrenada desde cero, con mezcla de datos y esquema de entrenamiento documentados, para comparar estrategias de tokenización o currículos de datos en bengalí.
- Educación y experimentación académica: su tamaño permite entrenar y hacer fine-tuning en una única GPU de consumo, ideal para cursos y proyectos de tesis sobre modelado de lenguaje en lenguas índicas.
- Punto de partida para ajuste por instrucciones: los tokens ChatML reservados en el tokenizador y el formato de prompt con etiqueta de idioma (`<|bn|>`) facilitan un SFT posterior sobre el modelo base.
- Pruebas de tokenización y evaluación de fertilidad: el tokenizador SentencePiece permite medir la eficiencia de codificación en bengalí (1,233 tokens por palabra) y comparar con otros tokenizadores.
- Despliegue ligero en procesos de CI/entorno de pruebas: con 149 M de parámetros y exportación ONNX, puede ejecutarse en contenedores pequeños para validar pipelines de inferencia antes de escalar a modelos mayores.
- Generación de texto de dominio literario o cultural en bengalí: los ejemplos de la model card muestran continuaciones coherentes en temas como poesía de Tagore o tradiciones de Calcuta, aunque sin garantía factual.

## Benchmarks y rendimiento

Perplejidad en dominios reservados (held-out):

| Split | Loss | Perplejidad | Bits/token |
|---|---|---|---|
| val_wiki | 3,2086 | 24,74 | 4,629 |
| val_web | 3,2325 | 25,34 | 4,664 |
| val_en | 3,0282 | 20,66 | 4,369 |
| sft_val_answer | 3,8157 | 45,41 | 5,505 |

Benchmarks estándar en bengalí (zero-shot):

| Benchmark | Métrica | Resultado | Línea base aleatoria | Muestras |
|---|---|---|---|---|
| belebele_bn | acc_norm | 27,67 % | 25,0 % | 300 |
| global_mmlu_bn | acc_norm | 30,00 % | 25,0 % | 300 |

No se han publicado resultados de comparación con otros modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, aproximadamente 300 MB de pesos (0,3 GB) más KV cache y activaciones, cabe holgadamente en cualquier GPU con 2 GB de VRAM; en cuantizaciones de 4-8 bits (no publicadas oficialmente), el modelo bajaría de 100-150 MB.
- GPU recomendadas: cualquier GPU moderna con 4 GB o más, incluidas RTX 3050, RTX 3060, RTX 4090; también puede ejecutarse en CPU con latencia aceptable dado el tamaño.
- Cabe en GPU de consumo: sí, en prácticamente todas las GPU de consumo actuales e incluso en hardware integrado; también en CPU y dispositivos móviles con ONNX.
- Opciones de despliegue: transformers (PyTorch/ONNX), text-generation-inference y endpoints compatibles (según los tags del repositorio), llama.cpp/Ollama solo si se convierte a GGUF (no se proporcionan pesos GGUF); Transformers.js para navegador.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño (149 M) se espera generación en tiempo real en GPU y unos pocos tokens por segundo en CPU, pero no hay mediciones publicadas.
- Contexto máximo de 2048 tokens, lo que limita la memoria KV cache a unos pocos MB.

## Comparativa con modelos similares

No se han encontrado datos de comparación con modelos alternativos de la misma categoría en la información disponible. Como referencia cualitativa, los únicos datos propios del modelo son su configuración (149 M de parámetros, contexto de 2048, mezcla 95 % bengalí / 5 % inglés, licencia Apache-2.0) y sus resultados de perplejidad y zero-shot; no hay cifras de otros modelos comparables publicadas en la información.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ajoy-150m-base | 149,06 M | 2048 | Apache-2.0 | Hugging Face (safetensors, ONNX) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Capacidad factual limitada: con 149,06 M de parámetros aprende gramática y estilo, pero no memoriza de forma fiable hechos del mundo y puede alucinar fechas, geografía o detalles técnicos, como advierte la propia model card.
- Rendimiento cercano a la línea base en benchmarks de conocimiento (27,67 % en belebele_bn y 30,00 % en global_mmlu_bn frente a 25 % aleatorio), insuficiente para tareas de razonamiento o respuesta factual.
- Es un modelo base sin ajuste por instrucciones: no sigue instrucciones de forma fiable ni soporta tool calling; para aplicaciones de chat o agentes requeriría SFT/RLHF.
- Sesgos potenciales derivados de las fuentes de entrenamiento (Wikipedia, FineWeb, Sangraha) en cuanto a cobertura temática y geográfica; no se han publicado análisis de sesgos.
- Limitación de idioma: el inglés es secundario (5 % de la mezcla) y el modelo no está pensado para otros idiomas; además se eliminaron caracteres asameses, por lo que no es adecuado para asamés.
- Ventana de contexto de solo 2048 tokens, que restringe conversaciones largas, documentos extensos y recuperación de contexto.
- Restricciones de licencia: los pesos y el código son Apache-2.0, pero el uso debe respetar las condiciones de los datos de entrenamiento (Wikipedia/Wikisource CC BY-SA 4.0, FineWeb ODC-By 1.0, Sangraha).
- No es adecuado para producción de alto riesgo ni tareas de decisión factual sin verificación humana.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/ASPal8/ajoy-150m-base
- Datasets referenciados en la model card:
  - https://huggingface.co/datasets/wikimedia/wikisource
  - https://huggingface.co/datasets/wikimedia/wikipedia
  - https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
  - https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
  - https://huggingface.co/datasets/ai4bharat/sangraha
- Paper, blog, repositorio y demos adicionales: no disponibles en la información proporcionada.
