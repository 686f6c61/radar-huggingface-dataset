# Hoedhud/GNNM_tiny_01

## Resumen

GNNM-Tiny-01 (nombre técnico completo `GNNM-Tiny-01-GK-v1.0-20M`) es un modelo de lenguaje decoder-only construido desde cero por el autor independiente Hoedhud dentro del ecosistema GajahMada AI. Se trata de un checkpoint experimental de escala ultrapequeña: 984.192 parámetros exactos, 4 capas, dimensión de modelo 128 y una ventana de contexto máxima de 256 tokens. Su interés no reside en la capacidad bruta, sino en ser una implementación completa y autocontenida de un transformer moderno (Pre-Norm RMSNorm, RoPE, atención multi-cabeza y SwiGLU) con tokenizador BPE a nivel de byte propio, pensada para validar el pipeline de entrenamiento e inferencia de la librería `gajahmada-gnnm`.

El modelo es bilingüe indonesio-inglés y está entrenado sobre `wikimedia/wikipedia` (65% indonesio, 20% inglés) más un corpus curado propio. Acumula 20.138.391 tokens de entrenamiento en 9.677 pasos globales, con una perplejidad de validación de 4,036 en su mejor checkpoint y 15,216 en el benchmark independiente GK Benchmark v1.1. La licencia Apache 2.0 y el tamaño de pesos de 4,3 MB en FP32 lo hacen trivial de desplegar en cualquier máquina.

Es relevante ahora como referencia educativa y como pieza de infraestructura: demuestra cómo montar un stack de entrenamiento completo con tokenizador nativo y evaluación independiente, y sirve como banco de pruebas para técnicas de decodificación, cuantización y RAG en un régimen de cómputo mínimo. No es, en ningún caso, un modelo de propósito general ni un oráculo factual autónomo; el propio autor lo condiciona a un sistema de recuperación (Hybrid RAG) y control de acceso (U-UAAE) en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Pre-Norm RMSNorm + RoPE + MHA + SwiGLU, embeddings atados) |
| Parámetros totales | 984.192 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (`max_seq_len`) |
| Tipos de cuantización | no disponible (pesos publicados en FP32; sin variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | indonesio (id), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.pt` (PyTorch, FP32, 4,3 MB) |

Parámetros arquitectónicos adicionales: `d_model = 128`, `n_layers = 4`, `n_heads = 4`, `d_ff = 384`, `vocab_size = 1.024` (BPE a nivel de byte nativo, `GNNMBPETokenizer`). SHA-256 del modelo: `7e5bc2ea9ca1befa5512ede31bfe1f0536a4b078ce33ef2eac2f011fffe2eda5`. SHA-256 del tokenizador: `8637db8357b5f24f47942c23fbde010e3426ea7e912465cad944f4fab8361d60`.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de 4 capas con normalización previa mediante RMSNorm, codificación posicional rotatoria (RoPE), atención multi-cabeza con 4 cabezas de 32 dimensiones y feed-forward con activación SwiGLU de dimensión 384. Los embeddings de entrada y la cabeza de salida están atados, lo que reduce el recuento de parámetros a los 984.192 reportados. El tokenizador es un BPE a nivel de byte entrenado específicamente para este modelo, con un vocabulario de solo 1.024 tokens, coherente con el régimen ultrapequeño del checkpoint.

El entrenamiento acumula 20.138.391 tokens en 9.677 pasos globales, con una mezcla de datos compuesta por Wikipedia indonesia (`20231101.id`, 65%), Wikipedia inglesa (`20231101.en`, 20%) y un corpus curado de GajahMada (15%). La pérdida de validación descendió de 6,08944 a 1,39521, con una perplejidad de validación de 4,036 en el mejor checkpoint. No se documenta en la información disponible el uso de RLHF, DPO ni ninguna fase de alineación posterior al preentrenamiento; tampoco se detallan hiperparámetros de optimización, schedule de learning rate ni estrategia de empaquetado de secuencias.

La innovación destacable no es algorítmica sino de ingeniería: el modelo se distribuye junto a un runtime de inferencia propio (`BumbleCoreInferenceRuntime`) y una función de descarga de checkpoints desde Hugging Face, de modo que el flujo de uso queda cerrado dentro de la librería `gajahmada-gnnm`. El autor reporta una mejora de 39× en perplejidad sobre el benchmark independiente (594,274 → 15,216) sin regresión, lo que sugiere una comparación contra un checkpoint anterior del mismo linaje más que contra modelos de referencia externos.

## Capacidades

- Generación de texto autoregresiva bilingüe (indonesio e inglés) sobre contextos de hasta 256 tokens.
- Conocimiento factual estático limitado: 20,0% de acierto en la porción `static_knowledge` del GK Benchmark v1.1.
- Respuesta a preguntas simples de conocimiento general cuando se le proporciona contexto recuperado (diseñado para operar tras un pipeline RAG).
- Tokenización a nivel de byte, lo que evita tokens fuera de vocabulario y permite representar cualquier cadena UTF-8, incluidos caracteres no vistos en entrenamiento.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de razonamiento multi-paso ni comportamiento agéntico.
- No dispone de modo thinking, visión, audio ni ninguna modalidad adicional al texto.
- No dispone de capacidades multilingües más allá del par indonesio-inglés declarado.

## Casos de uso

- Docencia y formación en NLP: el modelo sirve para ilustrar de extremo a extremo el ciclo de vida de un transformer (tokenización BPE, RoPE, SwiGLU, entrenamiento, evaluación de perplejidad) con un coste de cómputo que cabe en un portátil y unos pesos de 4,3 MB que se inspeccionan y modifican sin fricción.
- Test de infraestructura de inferencia: al ser un checkpoint mínimo con runtime propio, es útil como caso de prueba unitario para validar integraciones de serving, serialización de pesos y paridad numérica entre entornos antes de desplegar modelos mayores.
- Prototipado de pipelines RAG: el autor lo condiciona explícitamente a Hybrid RAG, de modo que sirve para validar la fontanería de recuperación-aumento (chunking, indexado, construcción de prompt, post-procesado) sin incurrir en costes de GPU.
- Generación de texto de relleno y datos sintéticos a pequeña escala: útil para poblar entornos de desarrollo y pruebas de UI con texto bilingüe plausible en indonesio e inglés, donde la corrección factual no es un requisito.
- Investigación en cuantización extrema: con 984.192 parámetros en FP32 (4,3 MB), es un banco de pruebas ideal para medir el impacto de cuantizaciones agresivas (int8, int4, binario) sobre la perplejidad con una métrica de referencia publicada (PPL 15,216 en GK Benchmark v1.1).
- Evaluación comparativa de tokenizadores: al emplear un vocabulario BPE de solo 1.024 tokens, permite estudiar empíricamente el compromiso entre longitud de secuencia, cobertura de vocabulario y calidad de generación en un régimen controlado.
- Demostración de evaluación independiente: el GK Benchmark v1.1 con 1.000 preguntas y métricas de pérdida, perplejidad y accuracy sirve como plantilla metodológica para proyectos que necesitan evaluar checkpoints propios sin depender de benchmarks públicos.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el GK Benchmark v1.1 (1.000 preguntas, inferencia sobre el checkpoint real):

| Métrica | Checkpoint anterior | Checkpoint actual | Variación |
|---|---|---|---|
| `benchmark_ce_loss` | 6,38734 | 2,72233 | −3,665 |
| `benchmark_perplexity` | 594,274 | 15,216 | 39× mejor |
| `overall_accuracy` (generación) | 0,00% | 2,86% | +2,86 pp |
| `static_knowledge` (accuracy) | no disponible | 20,0% | no disponible |
| Pérdida de validación | 6,08944 | 1,39521 | −4,694 |
| Mejor perplejidad de validación | no disponible | 4,036 | no disponible |

No se han publicado resultados en benchmarks estándar de la industria (MMLU, HumanEval, GSM8K, HellaSwag, ARC) en la información disponible. Las cifras anteriores corresponden exclusivamente al benchmark interno del autor y a la evolución entre dos checkpoints de su propio linaje, por lo que no son comparables con modelos de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en FP32 para los pesos (4,3 MB) más el estado del runtime y el búfer KV; en la práctica, cualquier dispositivo con 64 MB de memoria libre puede ejecutarlo.
- GPU recomendadas: no se requiere GPU. El ejemplo oficial de uso declara `device="cpu"`. Cualquier GPU consumer (GTX 1050, RTX 3050, RTX 4090) lo ejecuta con holgura, pero no aporta ventaja medible frente a CPU.
- Cabe en cualquier GPU consumer y en la mayoría de microcontroladores y SBC con suficiente RAM (p. ej. Raspberry Pi).
- Opciones de despliegue: el runtime nativo `BumbleCoreInferenceRuntime` de la librería `gajahmada-gnnm` es la vía documentada. No se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni transformers de Hugging Face; el formato `model.pt` requeriría conversión manual.
- Latencia y throughput: no disponibles en la información proporcionada. Con 4 capas y contexto de 256 tokens, la latencia esperada es de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de comparaciones publicadas con modelos de la misma categoría en la información proporcionada. A modo de referencia estructural, se contrasta con alternativas de escala ultrapequeña ampliamente conocidas, señalando que las cifras de terceros no han sido verificadas en esta ficha:

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| GNNM-Tiny-01 | 984.192 | 256 | Apache 2.0 | `model.pt` (FP32) | Hugging Face, runtime propio |
| GPT-2 small (referencia) | 124 M | 1.024 | MIT | safetensors, GGUF | Hugging Face, ecosistema amplio |
| TinyLlama-1.1B (referencia) | 1,1 B | 2.048 | Apache 2.0 | safetensors, GGUF | Hugging Face, vLLM, llama.cpp |
| SmolLM-135M (referencia) | 135 M | 2.048 | Apache 2.0 | safetensors, GGUF | Hugging Face, vLLM, llama.cpp |

La diferencia de escala es de dos a tres órdenes de magnitud en parámetros, y la diferencia de ecosistema es igual de marcada: GNNM-Tiny-01 no publica variantes GGUF ni integraciones con frameworks estándar. Los datos de rendimiento de los modelos de referencia no se incluyen aquí por no estar disponibles en la información proporcionada.

## Limitaciones y advertencias

- Escala insuficiente para uso de propósito general: 984.192 parámetros y 20,1 millones de tokens de entrenamiento sitúan al modelo muy por debajo del umbral necesario para mantener coherencia conversacional multi-turno o conocimiento factual fiable. El propio autor lo describe como "no un oráculo factual autónomo".
- Contexto de 256 tokens: cualquier caso de uso que requiera documentos largos, historiales de conversación o few-shot con ejemplos extensos excede la ventana y producirá degradación severa.
- Precisión de generación muy baja: 2,86% de accuracy global en el GK Benchmark v1.1 y 20,0% en conocimiento estático. El riesgo de alucinación es estructural, no un defecto corregible con prompting.
- Sesgos de datos: el corpus es Wikipedia indonesia e inglesa más un corpus curado no descrito en detalle. Es previsible la reproducción de sesgos de cobertura de Wikipedia (sobrerrepresentación de temas anglófonos y de élites editoriales) y de desequilibrio entre los dos idiomas (65% frente a 20%).
- Cobertura lingüística restringida a indonesio e inglés; el rendimiento en castellano no está evaluado y, dada la escala, sería previsiblemente muy deficiente.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero el modelo no incluye cláusulas de uso aceptable ni filtros de seguridad. No hay evaluación de sesgos ni de contenido dañino publicada.
- Dependencia de un runtime propietario: la librería `gajahmada-gnnm` y `BumbleCoreInferenceRuntime` son específicas del proyecto; la ausencia de compatibilidad documentada con transformers, vLLM o llama.cpp limita la portabilidad y añade riesgo de mantenimiento.
- Estado experimental: el autor etiqueta el checkpoint como "experimental" y "activo". No hay garantía de estabilidad de API, de reproducibilidad numérica entre versiones del runtime ni de soporte a largo plazo.
- Ausencia total de benchmarks estándar: no hay resultados de MMLU, HumanEval, GSM8K ni evaluaciones de seguridad, lo que impide situar el modelo frente al estado del arte con rigor.
- Sin fases de alineación documentadas: no consta RLHF, DPO ni instruction tuning, por lo que no debe esperarse adherencia a instrucciones complejas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hoedhud/GNNM_tiny_01
- Repositorio fuente: https://github.com/hoed/gajahmada-ai
- Dataset de entrenamiento principal: https://huggingface.co/datasets/wikimedia/wikipedia
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- No se han encontrado en la información disponible papers, blogs, demos ni espacios asociados al modelo.
