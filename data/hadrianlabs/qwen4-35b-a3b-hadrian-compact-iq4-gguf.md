# HadrianLabs/Qwen4-35B-A3B-Hadrian-Compact-IQ4-GGUF

## Resumen

Hadrian-Qwen4-35B-A3B-Hadrian-Compact-IQ4 es una cuantización GGUF en formato IQ4 del modelo Qwen4-35B-A3B de Qwen, publicada por Hadrian Labs. El modelo base es un transformer MoE (mixture of experts) con 55.518.065.792 parámetros totales, de los cuales 35B corresponden a la nomenclatura del modelo y 3B a parámetros activos por token, según indica el sufijo A3B del identificador. La cuantización ocupa un único archivo GGUF de 29,91 GiB (32,11 GB) y está pensada para ejecutarse en llama.cpp, ik_llama.cpp, Ollama y LM Studio sin dependencias propietarias.

La relevancia de esta ficha radica en que Hadrian Labs ha publicado métricas detalladas de fidelidad frente al modelo BF16 de referencia y frente a una línea base cuantizada en 4 bits (NVFP4), además de mantener la ventana de contexto nativa de 1.048.576 tokens y la plantilla de chat. La cuantización es solo de texto: el proyector de visión se ha omitido para reducir el tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), base Qwen4-35B-A3B |
| Parametros totales | 55.518.065.792 (incluye tabla de embeddings N-gram/Engram de 20B) |
| Parametros activos | 3B (según sufijo A3B del identificador del modelo) |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | IQ4 (GGUF, archivo único de 29,91 GiB / 32,11 GB) |
| Idiomas soportados | en, zh, fr, de, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, ik_llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer con mezcla de expertos (MoE). El identificador indica 35B parámetros nominales y 3B activos por token, mientras que los metadatos del Hub reportan 55.518.065.792 parámetros totales, cifra que incluye una tabla de embeddings N-gram/Engram de 20B según la model card. La cuantización IQ4 conserva esta tabla, la ventana de contexto nativa de 1.048.576 tokens y la plantilla de chat, pero omite el proyector de visión para minimizar el tamaño.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La model card de la cuantización tampoco detalla el método exacto de cuantización IQ4 más allá de describirlo como "compact, high-fidelity universal GGUF quantization". Se reportan métricas de fidelidad frente al modelo BF16: divergencia KL media de 0,04387 nats y 94,59% de acuerdo Top-1 en decodificación greedy sobre 8 dominios fuera de distribución (prosa, ciencia, Rust, Python, francés/alemán, chino/japonés, matemáticas y arquitectura de sistemas).

## Capacidades

- Generación de texto conversacional y razonamiento en cinco idiomas (en, zh, fr, de, ja).
- Razonamiento científico: 69,70% en GPQA Diamond con etiquetas think desactivadas.
- Generación de código: 91,46% pass@1 estricto en HumanEval con etiquetas think desactivadas.
- Razonamiento matemático: 80,80% en MATH-500 con equivalencia SymPy y etiquetas think desactivadas.
- Ventana de contexto de 1.048.576 tokens, apta para documentos extensos.
- Compatible con tool calling y function calling según los tags del modelo (conversational, endpoints_compatible).
- Capacidad de modo thinking (la model card reporta resultados con thinking=off, lo que implica que existe un modo con etiquetas think activado).
- No incluye capacidades de visión en esta cuantización (proyector omitido).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de 1.048.576 tokens, manteniendo el historial completo de la interacción sin truncar.
- Generación de código en producción: con 91,46% pass@1 en HumanEval y soporte de tool calling, puede integrarse en pipelines de CI/CD para autocompletado, revisión de código y generación de tests.
- Razonamiento científico y técnico: el 69,70% en GPQA Diamond lo hace adecuado para asistentes de investigación que responden preguntas de nivel doctorado en física, química y biología.
- Resolución de problemas matemáticos: el 80,80% en MATH-500 permite usarlo en tutores automáticos o sistemas de verificación simbólica de ejercicios.
- Despliegue en hardware de consumo: al ocupar 29,91 GiB en GGUF IQ4 y soportar offload de la tabla de embeddings a CPU, puede ejecutarse en una GPU de 16 GB (RTX 5060 Ti) con ~89 tok/s de decodificación.
- Procesamiento de documentos extensos: la ventana de 1M tokens permite resumir, extraer información y responder preguntas sobre libros completos o bases de código sin chunking.
- Asistentes multilingües: cubre inglés, chino, francés, alemán y japonés, útil para herramientas internas de empresas con equipos internacionales.
- Agentes multi-paso: el soporte de tool calling y el modo thinking permiten construir agentes que planifican y ejecutan tareas encadenadas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) evaluados en NVIDIA RTX 5060 Ti 16 GB, temperature=0, seed=42, thinking=off, sin caché de prompt:

| Benchmark | Hadrian Compact-IQ4 (29,91 GiB) | IC 95% Wilson | Baseline NVFP4 (32,02 GiB) | Delta | McNemar p |
|---|---|---|---|---|---|
| WikiText-2 PPL (ctx=512, 32.768 tok) | 7,5149 ± 0,1125 | — | 7,4991 ± 0,1118 | +0,0158 | — |
| GPQA Diamond (n=198) | 69,70% (138/198) | [63,0%, 75,7%] | 67,17% (133/198) | +2,53 pp | 0,522 |
| HumanEval (n=164, pass@1 estricto) | 91,46% (150/164) | [86,2%, 94,9%] | 90,85% (149/164) | +0,61 pp | 1,000 |
| MATH-500 (n=500, SymPy) | 80,80% (404/500) | [77,1%, 84,0%] | 81,20% (406/500) | -0,40 pp | 0,888 |
| Total combinado (n=862) | 80,28% (692/862) | [77,5%, 82,8%] | 79,81% (688/862) | +0,46 pp | 0,764 |

Desglose de MATH-500 por dificultad: L1 88,4% (38/43), L2 85,6% (77/90), L3 87,6% (92/105), L4 82,8% (106/128), L5 67,9% (91/134).

Fidelidad frente a BF16 en 8 dominios fuera de distribución (1.571 tokens):

| Métrica | Hadrian Compact-IQ4 | Baseline NVFP4 |
|---|---|---|
| KL divergencia media vs BF16 | 0,04387 nats (-4,8%) | 0,04608 nats |
| Acuerdo Top-1 greedy vs BF16 | 94,59% (+1,72 pp) | 92,87% |
| PPL cuantizada / PPL BF16 (3,3769) | 3,3229 (0,9840x) | 3,4280 (1,0151x) |

## Requisitos de hardware

- VRAM estimada: 14,6 GiB en el ejemplo de la model card con la tabla de embeddings N-gram/Engram (10,73 GiB) descargada a CPU mediante `-ot "per_layer_token_embd.*=CPU"`.
- GPU recomendadas: RTX 5060 Ti 16 GB (configuración de referencia), GPUs de 24 GB o superiores para mantener todo en VRAM; también compatible con AMD, Apple Silicon y CPU con offload.
- Cabe en GPU de consumo: sí, en 16 GB con offload parcial a RAM del sistema.
- Opciones de despliegue: llama.cpp (llama-server, requiere build reciente con soporte qwen4exp), ik_llama.cpp, Ollama, LM Studio.
- Throughput medido: 88,7–89,9 tok/s de decodificación sin decodificación especulativa con `-lm none --moe-cache-mib 11776` en RTX 5060 Ti 16 GB; 67,6–71,3 tok/s en ejecuciones conservadoras con caché de 6 GiB.
- Configuración de referencia: `-ngl 99 --cpu-moe --moe-cache-mib 11776 -ot "per_layer_token_embd.*=CPU" -lm none -fa on -ctk q8_0 -ctv q8_0 -c 32768 -np 1 -t 12 -tb 16`. Si la GPU también dibuja pantalla, usar `--moe-cache-mib 10240` (~87–88 tok/s, ~3 GiB de margen).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hadrian Compact-IQ4 (esta ficha) | 55.518.065.792 totales (3B activos) | 1.048.576 | GPQA 69,70%; HumanEval 91,46%; MATH-500 80,80% | Apache 2.0 | GGUF en HF |
| Baseline NVFP4 de Qwen4-35B-A3B | 55.518.065.792 totales (3B activos) | 1.048.576 | GPQA 67,17%; HumanEval 90,85%; MATH-500 81,20% | Apache 2.0 | Cuantización 4-bit (32,02 GiB) |
| Qwen4-35B-A3B BF16 (referencia) | 55.518.065.792 totales (3B activos) | 1.048.576 | PPL BF16 3,3769 (referencia de fidelidad) | Apache 2.0 | Pesos BF16 en HF |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo texto: el proyector de visión se ha omitido en esta cuantización, por lo que no procesa imágenes.
- Riesgo de alucinación: no se han publicado tasas de alucinación específicas; el modelo base es un LLM y presenta el riesgo habitual.
- Idiomas cubiertos limitados a en, zh, fr, de, ja; no se garantiza rendimiento en español ni en otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- Los benchmarks están declarados por el autor y marcados como no verificados (verified: false) en el model-index; las diferencias frente al baseline NVFP4 no son estadísticamente significativas según los valores p de McNemar (0,522–1,000).
- Requiere un build reciente de llama.cpp con soporte qwen4exp; versiones antiguas pueden no cargar el modelo.
- La tabla de embeddings N-gram/Engram de 10,73 GiB debe descargarse a CPU en configuraciones de 16 GB, lo que introduce dependencia de la RAM del sistema.
- El contexto nativo de 1.048.576 tokens no implica que el rendimiento se mantenga en toda la ventana; no se han publicado métricas de degradación por longitud.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HadrianLabs/Qwen4-35B-A3B-Hadrian-Compact-IQ4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de Hadrian Labs: https://github.com/hadrian-labs
