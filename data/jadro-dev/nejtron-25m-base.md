# jadro-dev/Nejtron-25M-Base

## Resumen

Nejtron-25M-Base es un modelo de lenguaje de tipo base (solo continuación de texto) de 24,6 millones de parámetros, entrenado desde cero por Jadro ML sobre el conjunto de datos TinyStories, una colección de cuentos infantiles sencillos en inglés. Su propósito no es competir con modelos de gran escala, sino servir como referencia reproducible de un modelo pequeño entrenado de principio a fin con recursos de consumo: el autor lo entrenó en una única GPU AMD Radeon RX 6800 en 2,9 horas.

Arquitectónicamente sigue el layout de Llama (`LlamaForCausalLM`), con 6 capas, dimensión oculta de 512, 8 cabezas de atención, feed-forward de 1536, RMSNorm, RoPE, SwiGLU y embeddings de entrada y salida atados. La longitud de contexto es de 512 tokens y emplea un tokenizador SentencePiece BPE propio de 8.192 tokens entrenado específicamente sobre TinyStories.

Es relevante como pieza didáctica y de investigación: demuestra que un modelo con ~20 tokens por parámetro y 500M tokens vistos alcanza una pérdida de validación de 1,192 (perplejidad 3,3) en el split de validación de TinyStoriesV2-GPT4. No obstante, su alcance es muy limitado: solo genera cuentos infantiles en inglés y no sigue instrucciones ni responde preguntas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (`LlamaForCausalLM`) |
| Parametros totales | 24.648.192 (24,6M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | fp32 en safetensors; GGUF disponible en repo aparte (cuantizaciones concretas no especificadas) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (fp32, ~99 MB) y GGUF |

Otras especificaciones: 6 capas, 512 de dimensión oculta, 8 cabezas de atención, 1536 de tamaño feed-forward, RMSNorm, RoPE, SwiGLU, embeddings de entrada/salida atados. Tokenizador SentencePiece BPE de 8.192 tokens. Tamaño del repo: 0,1 GB.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only que replica el layout de Llama (Touvron et al., 2023) a pequeña escala: 6 capas, 512 de dimensión oculta, 8 cabezas de atención, feed-forward de 1536, normalización RMSNorm, embeddings posicionales rotatorios (RoPE), activación SwiGLU y pesos de embedding de entrada y salida compartidos. El tokenizador es un SentencePiece BPE propio de 8.192 tokens, entrenado sobre el mismo corpus. La secuencia de contexto máxima es de 512 tokens.

El entrenamiento se realizó sobre el split de train de TinyStoriesV2-GPT4 (2,7 millones de cuentos, 532M tokens), con 500M tokens vistos (aproximadamente una pasada completa, unos 20 tokens por parámetro). Se ejecutaron 61.035 pasos con batch de 16 × 512 tokens, optimizador AdamW (weight decay 0,1), learning rate 5e-4 con 600 pasos de warm-up y decaimiento coseno hasta 5e-5, clipping de gradiente 1,0 y precisión mixta fp16. Todo el entrenamiento se completó en una AMD Radeon RX 6800 con ROCm en 2,9 horas. No se menciona RLHF, DPO ni ajuste por instrucciones: es un modelo estrictamente base. La pérdida de validación final fue de 1,192 (perplejidad 3,3).

## Capacidades

- Generación de texto por continuación: dado un inicio de cuento, escribe el resto de forma coherente dentro del dominio de TinyStories.
- Cierre autónomo de la generación mediante el token `<|endoftext|>` (id 3 en el tokenizador).
- Manejo de vocabulario sencillo: objetos cotidianos, animales, emociones y acciones simples.
- Generación con muestreo configurable (temperatura, top-k) según el ejemplo de la model card.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es multilingüe: solo inglés.
- No dispone de modo thinking, visión ni audio.
- No responde preguntas ni sigue instrucciones: únicamente continúa texto.

## Casos de uso

- Docencia y divulgación sobre entrenamiento de LLM: sirve como ejemplo completo y reproducible de un pipeline de entrenamiento desde cero (tokenizador, dataset, hiperparámetros y evaluación) en hardware de consumo, con un coste de 2,9 horas en una RX 6800.
- Generación de cuentos infantiles sintéticos: se puede usar para producir corpus de cuentos sencillos en inglés, útiles para aumentar datos de entrenamiento de modelos mayores o para experimentos de destilación.
- Pruebas de infraestructura de inferencia: su tamaño (99 MB en fp32) permite validar despliegues en vLLM, llama.cpp, Ollama o TGI con requisitos mínimos, antes de pasar a modelos mayores.
- Investigación en modelos pequeños: línea base para comparar arquitecturas, tokenizadores o estrategias de entrenamiento en el régimen de decenas de millones de parámetros.
- Experimentos de currículum y tokenización: al tener tokenizador propio entrenado sobre el corpus, permite estudiar el impacto del vocabulario en la perplejidad y la calidad de generación.
- Generación de texto creativo de dominio restringido: continuación de historias simples para prototipos de aplicaciones lúdicas o demos interactivas donde no se requiere precisión factual.
- Benchmark de eficiencia en hardware modesto: útil para medir latencia y throughput de referencia en GPUs de gama media o incluso CPU con GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de evaluación proporcionado es la pérdida de validación y la perplejidad sobre TinyStoriesV2-GPT4:

| Metrica | Valor |
|---|---|
| Pérdida de validación (TinyStoriesV2-GPT4) | 1,192 |
| Perplejidad | 3,3 |
| Tokens vistos | 500M |
| Tokens por parámetro | ~20 |
| Tiempo de entrenamiento | 2,9 h en 1× AMD Radeon RX 6800 (ROCm) |

## Requisitos de hardware

- VRAM para inferencia en fp32: aproximadamente 0,1 GB para los pesos (99 MB), más overhead de activaciones y tokenizador; cabe holgadamente en cualquier GPU.
- VRAM en cuantizaciones GGUF: inferior a 100 MB, apta para CPU y dispositivos de baja memoria.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo se entrenó en una AMD Radeon RX 6800 y puede ejecutarse en RTX 3060/4060/4090, A100, H100, etc., sin aprovechar su capacidad.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: `transformers` (con `sentencepiece`), llama.cpp, LM Studio, Ollama y TGI (el repo incluye la etiqueta `text-generation-inference` y `endpoints_compatible`); los ficheros GGUF están en el repo `Jadro-ML/Nejtron-25M-Base-GGUF`.
- Latencia y throughput: no disponibles de forma explícita; por el tamaño (24,6M parámetros, contexto 512) se espera un throughput muy alto y latencia de milisegundos en GPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Notas |
|---|---|---|---|---|---|
| Nejtron-25M-Base | 24,6M | 512 | TinyStoriesV2-GPT4, 500M tokens | Apache-2.0 | Base, solo inglés, solo continuación de cuentos |
| TinyStories-1M/33M (Eldan y Li) | ~1M–33M | ~512 | TinyStories | MIT (según repo original) | Modelos de referencia del paper de TinyStories; comparables en escala y dominio |
| SmolLM-135M | 135M | 2.048 | FineWeb-Edu, Cosmopedia, etc. | Apache-2.0 | Mucho mayor, multiuso, no especializado en cuentos |
| GPT-2 small | 124M | 1.024 | WebText | MIT | Referencia histórica de modelo pequeño; mayor contexto y dominio general |

La comparación cuantitativa de rendimiento con estos modelos no está disponible en la información proporcionada. La diferencia principal frente a alternativas de escala similar es el tokenizador propio y el dominio estrictamente limitado a TinyStories.

## Limitaciones y advertencias

- Dominio muy restringido: solo conoce el mundo de los cuentos infantiles simples; las peticiones sobre hechos, matemáticas, código u otros temas se convierten en un cuento o en texto sin sentido.
- No sigue instrucciones ni responde preguntas: es un modelo base, no un asistente.
- Solo inglés: no soporta otros idiomas.
- Contexto corto: 512 tokens, insuficiente para documentos largos o conversaciones multi-turno.
- Riesgo de alucinación y de incoherencias, especialmente en textos largos, como reconoce la propia model card.
- Sesgos: no se documentan sesgos específicos, pero al entrenarse sobre un corpus sintético de cuentos infantiles puede reproducir estereotipos presentes en ese tipo de texto.
- Licencia: pesos y código bajo Apache-2.0, lo que permite uso comercial; el dataset TinyStories se distribuye bajo CDLA-Sharing-1.0 y no se redistribuye en el repo.
- Caveat de producción: no es adecuado para aplicaciones de usuario final que requieran precisión factual, instrucciones o multilingüismo; su uso realista es educativo, experimental o como generador de cuentos sintéticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jadro-dev/Nejtron-25M-Base
- Repo GGUF: https://huggingface.co/Jadro-ML/Nejtron-25M-Base-GGUF
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Paper TinyStories (Eldan y Li, 2023): https://arxiv.org/abs/2305.07759
- Paper Llama (Touvron et al., 2023): https://arxiv.org/abs/2302.13971
- Repositorio transformers: https://github.com/huggingface/transformers
- Repositorio SentencePiece: https://github.com/google/sentencepiece
