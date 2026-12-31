# Kushal478/flame-rust-30m

## Resumen

FLAME Rust 30M (base) es un modelo de lenguaje pequeño de 29,9 millones de parámetros entrenado desde cero para código Rust e inglés por Kushal478, utilizando FLAME, un framework de entrenamiento en Rust sobre Candle desarrollado por RTensorLabs. Su propósito principal es servir como modelo de investigación y aprendizaje centrado en el ecosistema Rust: no es un asistente conversacional ni un generador de código fiable, sino un modelo base que continúa texto a partir de un prefijo.

Arquitectónicamente es un transformer decoder-only con RMSNorm, RoPE, atención causal, SwiGLU y embeddings ligados, de 8 capas, 512 de anchura y 8 cabezas de atención. Tiene una ventana de contexto de 1024 tokens, tokenizador BPE a nivel de byte de 8.192 tokens y fue entrenado durante aproximadamente 1.310 millones de tokens en dos fases, repartiendo el peso entre código Rust, documentación de Rust, explicaciones de errores de rustc e inglés de FineWeb-Edu.

Su relevancia radica en la propuesta de entrenamiento e inferencia en Rust puro con Candle: los pesos están en el formato propio de FLAME (safetensors fp32) y se ejecutan mediante la CLI homónima, sin compatibilidad con Transformers. El repositorio ocupa 0,1 GB, tiene licencia MIT y, en el momento de la consulta, registra 0 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (RMSNorm, RoPE, atencion causal, SwiGLU, embeddings ligados) |
| Parametros totales | 29.893.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32; no se documentan variantes cuantizadas) |
| Idiomas soportados | ingles y Rust (codigo) |
| Licencia | MIT |
| Formato de pesos | safetensors en formato Candle propio de FLAME (fp32); no compatible con Transformers |
| Capas / anchura / cabezas | 8 / 512 / 8 |
| Tokenizador | BPE a nivel de byte, 8.192 tokens (`rust-en-8k.json`) |
| Repo total | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 29,9 millones de parámetros con 8 capas, dimensión de modelo 512 y 8 cabezas de atención. Emplea RMSNorm en lugar de LayerNorm, RoPE para la codificación posicional, atención causal estándar, SwiGLU como activación de la MLP y embeddings de entrada y salida ligados. El tokenizador es un BPE a nivel de byte de 8.192 tokens (`rust-en-8k.json`), entrenado para el par Rust/inglés.

El entrenamiento se realizó desde cero en una única NVIDIA DGX Spark (GB10) con precisión mixta BF16 y pesos maestros en fp32, en dos fases de 7.500 y 2.500 pasos de optimizador respectivamente, con 131.072 tokens por paso, sumando aproximadamente 1.310 millones de tokens. La mezcla de datos de la fase 1 fue 59 % código Rust, 35 % inglés y 6 % documentación de Rust; la fase 2 continuó desde la anterior con 50 % código Rust, 29,5 % inglés, 20 % documentación de Rust y 0,5 % explicaciones de errores de rustc. Los datos de Rust provienen de `.rs` de unos 37 proyectos grandes de código abierto y unas 100 crates populares con dependencias; la documentación incluye The Rust Book, Rust by Example, Nomicon, Reference, Async book, Edition guide, API guidelines, RFCs, rustc dev guide, Cargo book, Rust design patterns, documentación de Clippy y READMEs; los errores provienen de `rustc --explain` para 518 códigos; el inglés proviene de una muestra de FineWeb-Edu (sample-10BT, unos 1,5 GB). No se documenta uso de RLHF, DPO ni instruction tuning: es un modelo base. Los datos de entrenamiento no se redistribuyen en el repositorio.

## Capacidades

- Generación de texto autoregresiva: continúa prefijos dados, tanto de Rust como de inglés.
- Aprendizaje de sintaxis y estilo de Rust: el modelo escribe código con estructura sintáctica válida de forma frecuente (perplejidad 2,63 en código Rust).
- Familiaridad con el formato de documentación y prosa técnica de Rust.
- Producción de salida con el formato de mensajes de error de rustc (`help:`), aunque con contenido incorrecto.
- No dispone de soporte de instrucciones ni de chat: no es un asistente ni un chatbot.
- No dispone de tool calling, function calling, capacidades de agente ni razonamiento multi-paso.
- Capacidad multilingüe limitada: únicamente inglés y Rust; el inglés es débil (perplejidad 21,06).
- No dispone de visión, audio ni modo de razonamiento (`thinking mode`).
- No dispone de etiquetas think ni de formato de chat.

## Casos de uso

- Investigación sobre entrenamiento en Rust: el modelo y la CLI de FLAME sirven como referencia replicable para entrenar y ejecutar modelos pequeños en el ecosistema Rust con Candle, útil para quienes quieran reproducir el flujo y medir perplejidad en distintas mezclas de datos.
- Experimentos académicos de modelos muy pequeños: con 29,9 M de parámetros y 1,31 B de tokens, permite estudiar curvas de escalado, scaling laws en dominios restringidos o el efecto de la mezcla de datos (código frente a documentación frente a errores) sobre perplejidad.
- Generación de ejemplos de sintaxis Rust: puede usarse como generador de borradores de código para ampliar datasets débiles o para pruebas de herramientas de análisis sintáctico, siempre con revisión manual.
- Evaluación de infraestructura de inferencia en CPU: al ejecutarse en portátiles con la CLI `flame generate`, sirve para benchmarkear pipelines de tokenización, decodificación (temperatura, top-k, seed) y latencia en entornos sin GPU.
- Docencia y divulgación sobre transformers: al tener 8 capas y 512 de anchura con pesos fp32, es un tamaño manejable para inspeccionar activaciones y pesos en cursos o tutoriales sobre arquitecturas decoder-only.
- Pruebas de compatibilidad con formatos de pesos: útil para validar cargadores de safetensors, conversores de pesos o comparaciones entre implementaciones en Rust y Candle.

No es un caso de uso válido como asistente de programación, herramienta de autocompletado de IDE para producción ni atención al cliente automatizada: no sigue instrucciones y rara vez produce código correcto.

## Benchmarks y rendimiento

Evaluación de modelado del lenguaje sobre datos de validación reservados:

| Dataset | Loss | Perplexity |
|---|---:|---:|
| Overall | 1,699 | 5,47 (2,45 bits/token) |
| Rust code | 0,967 | 2,63 |
| rustc error explanations | 1,464 | 4,32 |
| Rust docs | 1,981 | 7,25 |
| English | 3,047 | 21,06 |

Evaluación de tareas con 20 tareas, 3 muestras cada una, temperatura 0,5, 120 tokens y verificación con `rustc` 1.99:

| Tarea | Metrica | Resultado |
|---|---|---|
| Finalización de código (12 funciones pequeñas, p. ej. `add`, `factorial`, `reverse_string`) | compila | 12/36 = 33 % |
| | compila y pasa los tests | 1/36 = 3 % (1 de 12 tareas con alguno de los 3 seeds) |
| Corrección de errores (8 errores reales de rustc, p. ej. E0382, E0384, E0433) | el texto `help:` nombra la corrección conocida | 0/24 = 0 % |

El autor señala que el conjunto de tareas es pequeño y debe tratarse como una línea base aproximada. No se publican benchmark estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con pesos fp32 de 29.893.120 parámetros, el peso del modelo ocupa aproximadamente 120 MB, por lo que la memoria necesaria es mínima.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en una NVIDIA DGX Spark (GB10). Para inferencia, cualquier GPU o incluso CPU es suficiente.
- Cabe en GPU de consumo: sí, con amplio margen en cualquier GPU de consumo; la CLI documentada usa `--cpu` y se ejecuta cómodamente en un portátil.
- Opciones de despliegue: únicamente la CLI de FLAME (`flame generate`), construida con `cargo build --release --locked`; no es compatible con Transformers, vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: el autor indica «a few seconds per sample» en CPU de portátil; no se publican cifras de throughput ni de latencia por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FLAME Rust 30M (este) | 29,9 M | 1024 | Perplejidad 5,47 global; 33 % de funciones Rust compilan | MIT | Hugging Face + CLI FLAME |
| Modelos base de ~30 M en ingles (p. ej. GPT-Neo 125M como referencia de categoria superior) | 125 M | no disponible | no disponible | MIT (GPT-Neo) | no disponible en la informacion proporcionada |

No se dispone en la información proporcionada de modelos comparables de tamaño análogo especializados en Rust; la comparativa cualitativa se limita a lo indicado. Cualquier comparación numérica adicional requeriría datos que no se han suministrado.

## Limitaciones y advertencias

- Es un modelo base sin instruction tuning, sin formato de chat y sin memoria entre prompts; no responde a instrucciones.
- Rara vez produce programas correctos: solo 1 de 36 muestras pasó los tests; la salida nunca debe confiarse ni ejecutarse sin revisión.
- El inglés es débil (perplejidad 21,06) y el modelo tiende a derivar del código hacia texto semejante a documentación.
- En las pruebas de corrección de errores de rustc, el 100 % (0/24) de las sugerencias fueron incorrectas.
- Puede reproducir fragmentos de su conjunto de entrenamiento (código open source y texto web).
- La ventana de contexto está limitada a 1024 tokens.
- Los sesgos específicos no están documentados en la información disponible.
- Licencia MIT permite uso comercial siempre que se conserve el aviso de copyright y permiso; no obstante, las licencias de los datos de entrenamiento no se redistribuyen y deben verificarse si se reutiliza el pipeline con nuevos datos.
- Riesgo de alucinación alto en todo lo relativo a semántica del código y a mensajes de error.
- Los resultados de evaluación provienen de un conjunto de 20 tareas; deben interpretarse como línea base aproximada, no como rendimiento en producción.
- El formato de pesos es propio de FLAME y no carga en Transformers, lo que limita la integración en stacks habituales.

## Enlaces

- Hugging Face: https://huggingface.co/Kushal478/flame-rust-30m
- Repositorio FLAME (RTensorLabs): https://github.com/RTensorLabs/FLAME
- Rustup: https://rustup.rs
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
