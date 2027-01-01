# Anandjk08/TCA-20M

## Resumen

TCA-20M (Concept-Loop Cortex, versión TCA v6) es un modelo de lenguaje de 19.275.191 parámetros neuronales desarrollado por Anandjk08 y entrenado desde cero en Rust, sin frameworks externos de machine learning ni de autograd. Su propuesta principal es ofrecer un LLM diminuto ejecutable íntegramente en CPU con cuantización Q8_0 (20,79 MB de pesos), pensado para entornos edge, sin GPU y con poca memoria disponible. El autor lo presenta como sucesor de TCA-9M (TCA v5.4).

La arquitectura combina un backbone recurrente con un bucle de registros conceptuales (Concept-Register Loop, CRL) de profundidad adaptativa (hasta 6 iteraciones), un tokenizador BPE propio de 4.096 tokens y una tienda de recuperación (RAG) opcional con 222.679 documentos y 550.000 aristas de grafo de conocimiento que ocupa 158,01 MB en disco. El entrenamiento cubre 600 millones de tokens repartidos en seis dominios (conceptual, chat, matemáticas, código, razonamiento y lectura), seguido de SFT con cadena de pensamiento y fases de RL (SAPO y Dr. GRPO).

Es relevante por ser un experimento de entrenamiento e inferencia completamente desde cero en Rust, con optimización espectral y topológica de pesos que no requiere reentrenamiento, y porque publica comparativas frente a modelos mucho mayores (SmolLM2-135M, Superintelligence-1 de 72,9M) en tareas de lectura, ciencia y sentido común, mostrando rendimiento competitivo a una fracción del coste computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TCA v6 Concept-Loop Cortex (TCACX003): backbone recurrente con bucle de registros conceptuales (CRL), profundidad adaptativa hasta 6 iteraciones, WriteBack con compuerta tanh(alpha_wb) |
| Parametros totales | 19.275.191 (77.100.868 bytes en FP32) |
| Parametros activos | No aplica (no es MoE); profundidad adaptativa via CRL con max_loops = 6 |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (20,79 MB de pesos); checkpoint principal en FP32 (73,5 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | Binarios propios `.bin` (`tca_v6_best.bin`, etc.); tokenizador en JSON (`bpe_4096.json`) |

## Arquitectura y entrenamiento

TCA-20M se basa en un backbone recurrente acoplado a un Concept-Register Loop (CRL) que puede ejecutar hasta 6 iteraciones de profundidad de forma adaptativa, con una escritura de vuelta (WriteBack) controlada por una compuerta tanh(alpha_wb). El tokenizador es un BPE estilo GPT-2 personalizado de 4.096 tokens. Según la model card, el entrenamiento previo consume 600 millones de tokens con un currículo en streaming de seis dominios (`conceptual`, `chat`, `math`, `code`, `reasoning`, `reading`), usando datasets como smollm-corpus, smoltalk, finemath, natural_reasoning, squad_v2, sciq, openbookqa, openstax_paragraphs y Wikipedia.

Tras el preentrenamiento se aplica SFT con cadena de pensamiento y fases de RL (SAPO y Dr. GRPO), seguidas de una optimización de pesos en espacio espectral y topológico sin reentrenamiento (`scripts/spectral_soup_v6.py`): mezcla de profundidades (outer = 0,25), roles de circuito (MLP interno = 0,35; atención interna = 0,75; CRL/wb = 1,00), denoising SVD T_0.80(ΔW) y truncado LASER Q/O del 72 % en capas L1..L5. Según el autor, esto eleva la precisión en un conjunto sintético de 56 prompts de razonamiento, código y lectura del 62,5 % al 74,2 %. El modelo puede combinarse además con una tienda RAG lean de 158,01 MB con 222.679 documentos y 550.000 aristas, con un mecanismo de gap gating de un solo paso (`gate_ret_gap = 0.011`).

## Capacidades

- Generación de texto y respuesta a preguntas con contexto de lectura (BoolQ, SciQ, SQuAD 2.0, OpenBookQA).
- Razonamiento de sentido común y ciencia en formato de opción múltiple (ARC-Easy, ARC-Challenge, WinoGrande, HellaSwag, PIQA).
- Razonamiento matemático elemental con cadena de pensamiento y salida en formato `\boxed{}` (checkpoint opcional `tca_v6_math_sft.bin`).
- Recuperación aumentada (RAG) mediante tienda externa con gap gating para decidir cuándo recuperar (`/rag auto`).
- Capacidades de chat y SFT conversacional a partir de smoltalk.
- Especialización modular: distintos checkpoints para matemáticas pure-neural (`tca_v6_base.bin`), MCQA/lectura (`exp_laser_mid.bin`), TriviaQA con RAG (`tca_v6_soup_050.bin`) y RL (`tca_v6_rl.bin`).
- Inferencia CPU-only con AVX2+FMA en Q8_0 y runtime propio en Rust (tiny-llm-v2).
- No disponible: tool calling / function calling, soporte de agentes, multimodalidad (visión/audio), capacidades de audio.

## Casos de uso

- Asistentes edge en dispositivos sin GPU: el modelo corre en Q8_0 con menos de 1,5 GB de RSS en 6 núcleos CPU, por lo que puede embeberse en portátiles modestos, Raspberry Pi de gama alta o entornos CI sin acelerador.
- Preguntas de comprensión lectora sobre documentos: combinado con la tienda `facts_2b_v6_lean.bin`, sirve para responder preguntas factuales sobre un corpus cerrado con control de cuándo recuperar.
- Clasificación MCQA en pipelines ligeros: adecuado para preguntas de ciencia y sentido común con conjuntos de etiquetas fijas, aprovechando los 48,7 % en ARC-Easy y 80,0 % en SciQ con soporte dorado.
- Experimentación educativa y de investigación en arquitecturas recurrentes: el código y los artefactos permiten reproducir entrenamiento e inferencia desde cero en Rust, útil para docencia de sistemas LLM.
- Generación de explicaciones tipo tutor en dominios científicos: con prompt de chat y contexto de párrafo (openstax/Wikipedia), sirve como diccionario explicativo de baja latencia.
- Prototipado en entornos restringidos por licencias o privacidad: licencia MIT y ejecución local sin dependencias externas, adecuado para prototipos internos que no pueden enviar datos a la nube.
- Comparativa de referencia en papers y blogs sobre destilación/optimización de pesos: el método LASER y la souping espectral son reproducibles en checkpoints de 73,5 MB.

## Benchmarks y rendimiento

Los resultados publicados en la model card se miden en Rust sobre 6 núcleos de CPU, Q8_0. Las cifras de modelos externos provienen de arneses distintos y por tanto no son estrictamente comparables.

| Benchmark | n | TCA-20M (19,3M) | TCA-9M (9,5M) | SuperIntelligence-1 (72,9M) | SmolLM2-135M |
|---|---:|---:|---:|---:|---:|
| BoolQ | 300 | 66,3 % | 63,0 % | 59,48 % | 60,31 % |
| SciQ | 1.000 | 80,0 % | — | 79,40 % | 78,2 % |
| WinoGrande | 300 | 52,3 % | 50,7 % | 51,85 % | 51,3 % |
| GPQA Diamond | 198 | 31,3 % | 24,2 % | — | 20,71 % |
| MMLU-Pro | 300 | 14,3 % | 15,3 % | — | 10,8 % |
| TriviaQA | 300 | 7,8 % F1 | 4,3 % F1 | — | 4,3 % |
| ARC-Easy | 300 | 48,7 % | 38,0 % | 44,91 % | 58,54 % |
| ARC-Challenge | 300 | 29,0 % | 26,3 % | 27,30 % | 29,61 % |
| OBQA | 300 | 31,0 % | 23,7 % | 29,40 % | 32,8 % |
| MATH-500 | 500 | 10,8 % (pass@8) | — | 4,00 % | — |
| GSM8K | 100 | 3,0 % | 2,0 % | 18,95 % | 1,4 % |
| SciQ-Open | 300 | 69,3 % | — | — | — |
| SQuAD 2.0 | 300 | 23,6 % F1 | 16,1 % F1 | — | — |
| SVAMP | 100 | 4,0 % | 3,0 % | — | — |
| PIQA | 300 | 57,3 % | 52,3 % | 57,73 % | 68,4 % |
| HellaSwag | 300 | 33,0 % | 32,3 % | 33,76 % | 42,1 % |

Notas del autor: algunos benchmarks (ARC-E, ARC-C, MMLU-Pro, TriviaQA, GPQA-Diam y SciQ-Open) usan la tienda RAG lean de 222,7K documentos; SciQ usa el soporte dorado en formato chat; MATH-500 greedy es 3,6 % y pass@8 es 10,8 %.

## Requisitos de hardware

- VRAM estimada: 0 MB en GPU; la model card indica ejecución CPU-only. En Q8_0 los pesos ocupan 20,79 MB; el RSS máximo declarado es inferior a 1,5 GB con la tienda RAG opcional cargada.
- GPU recomendadas: no aplica; el runtime es específicamente CPU con AVX2+FMA.
- Cabe en cualquier CPU moderna basada en x86_64 con AVX2+FMA; también podría ejecutarse en otros entornos adaptando el runtime, aunque no se documenta.
- Con la tienda RAG de 158,01 MB en disco, el consumo de RAM dependerá de si se carga en memoria; la model card cita < 1,5 GB de RSS pico.
- Opciones de despliegue: runtime original en Rust (tiny-llm-v2) con inferencia Q8_0 AVX2+FMA. No se documentan vLLM, llama.cpp, Ollama ni TGI por incompatibilidad de formato.
- Latencia y throughput: no disponible más allá de la referencia a 6 núcleos de CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Tokens de entrenamiento | Licencia | Contexto | Rendimiento clave | Disponibilidad |
|---|---:|---:|---|---|---|---|
| TCA-20M | 19,3M | 600M | MIT | No disponible | BoolQ 66,3 %; SciQ 80,0 %; ARC-E 48,7 % | Hugging Face, runtime Rust CPU |
| TCA-9M (TCA v5.4) | 9,5M | No disponible | MIT (según repo padre) | No disponible | BoolQ 63,0 %; ARC-E 38,0 % | Hugging Face |
| SuperIntelligence-1 | 72,9M | 20B | No disponible | No disponible | BoolQ 59,48 %; SciQ 79,40 % | Terceros; no verificado |
| SmolLM2-135M | 135M | ~2T | Apache-2.0 | No disponible en esta ficha | ARC-E 58,54 %; PIQA 68,4 % | Hugging Face |

TCA-20M supera a TCA-9M en 12 de 13 benchmarks y empata o gana a SuperIntelligence-1 en 5 de 8 tareas de lectura/ciencia/sentido común (ARC-E, ARC-C, OBQA, BoolQ, SciQ y empate en PIQA). Frente a SmolLM2-135M, que tiene 7 veces más parámetros y unas 3.300 veces más tokens de entrenamiento, TCA-20M es competitivo en BoolQ, SciQ, WinoGrande, OBQA y ARC-Challenge, pero queda claramente por detrás en ARC-Easy, PIQA y HellaSwag.

## Limitaciones y advertencias

- Tamaño extremadamente pequeño (19,3M) y ventana de contexto no documentada: el rendimiento en tareas abiertas (MMLU-Pro 14,3 %, GSM8K 3,0 %, TriviaQA 7,8 % F1) es limitado.
- Solo inglés; no se documenta soporte multilingüe.
- Riesgo alto de alucinación en preguntas factuales sin RAG; la cifra de TriviaQA (7,8 % F1) sugiere baja cobertura de conocimiento cerrado.
- Los benchmarks propios usan arneses, splits y configuraciones distintas a las de los modelos externos, por lo que las comparativas son orientativas.
- El formato de pesos es propietario (`.bin` propio) y el tokenizador es personalizado; la integración con ecosistemas estándar (vLLM, llama.cpp, Transformers) no está documentada.
- El modelo depende del runtime Rust propio; la reproducibilidad de los benchmarks puede verse afectada por los scripts (`eval_v6_benchmarks.rs`, `scripts/spectral_soup_v6.py`) no verificados en esta ficha.
- El RAG opcional añade 158 MB de datos y heurísticas de gap gating con umbrales ajustados manualmente (gate_ret_gap = 0.011); su comportamiento fuera del dominio puede degradarse.
- Licencia MIT permite uso comercial, pero no hay garantía ni mantenimiento por parte del autor; el repositorio tiene 0 descargas y 0 likes en el momento de la ficha.
- No disponible: sesgos específicos documentados, robustez ante prompts adversarios, evaluación de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Anandjk08/TCA-20M
- Modelo predecesor TCA-9M: https://huggingface.co/Anandjk08/TCA-9M
- Otros enlaces (paper, blog, repositorio, demo): no disponibles en la información proporcionada.
