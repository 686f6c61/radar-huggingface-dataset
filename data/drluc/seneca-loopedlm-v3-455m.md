# DrLuc/seneca-loopedlm-v3-455m

## Resumen

SENECA LoopedLM v3 — 455M es un modelo de lenguaje causal de 452,3 millones de parámetros desarrollado por DrLuc, publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un transformer recursivo ("looped transformer") entrenado desde cero sobre 5.010 millones de tokens de datos abiertos de tipo educativo, web, matemáticas y Python. Su interés principal no es competir en rendimiento con modelos de su tamaño, sino servir como prueba de concepto arquitectónica: demuestra que un backbone con capas compartidas y aplicadas de forma iterativa puede alcanzar 36 capas efectivas con solo 22 capas físicas y 452M de parámetros únicos.

El modelo emplea una estructura de entrada (4 capas), un núcleo compartido de 14 capas que se ejecuta dos veces y una salida (4 capas), con atención GQA (20 cabezas de consulta, 4 de clave/valor), QK-Norm, RoPE con base 50.000 y FFN SwiGLU de dimensión 3.584. La ventana de contexto es de 2.048 tokens y los pesos se distribuyen en safetensors en BF16 (905 MB).

Tras el preentrenamiento, el autor aplicó un pipeline de post-entrenamiento en tres fases: SFT con un 15 % de replay del corpus de preentrenamiento para mitigar el olvido catastrófico, alineamiento suave con SimPO y GRPO verificable. El resultado es un modelo de inglés fluido, con formato de tool calling en JSON razonable y respuestas compactas, pero con recall factual limitado y capacidad de programación básica, tal como reconoce el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal recursivo (looped transformer) con capas compartidas |
| Parametros totales | 452.265.220 (452,3M) densos |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 905 MB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal con atención de grupo (GQA: 20 cabezas Q, 4 cabezas KV), QK-Norm, embeddings posicionales rotatorios RoPE con base 50.000 y FFN SwiGLU con dimensión intermedia 3.584. La innovación central es la recursión: 22 capas físicas se organizan en 4 capas de entrada, 14 capas de núcleo compartido que se aplican en dos bucles y 4 capas de salida, dando 36 capas efectivas. El modelo incluye KV-cache integrado a través de las 36 capas efectivas, lo que permite generación autoregresiva eficiente pese a la estructura recursiva.

El preentrenamiento se realizó desde cero sobre 5.010 millones de tokens (aproximadamente 0,8B de tokens de Python) con un schedule WSD y un decaimiento coseno final de 2.500 pasos, alcanzando una perplejidad de validación de 10,05 en el backbone puro. El post-entrenamiento consta de tres etapas: SFT de 1.500 pasos con un 15 % de replay del corpus de preentrenamiento (anti-forgetting) y datos de herramientas, JSON y etiquetas think; SimPO de 350 pasos para alineamiento suave; y GRPO verificable de 300 pasos. El modelo requiere `trust_remote_code=True` por usar código de arquitectura personalizado (`loopedlm_v3`).

## Capacidades

- Generación de texto causal en inglés con respuestas compactas y fluidez conversacional.
- Razonamiento básico de sentido común y respuesta a preguntas simples.
- Formato de tool calling y salida estructurada en JSON, reforzado durante la fase de SFT.
- Modo de razonamiento opcional mediante etiquetas think, activable o desactivable desde el mensaje de sistema ("Reasoning: off").
- Capacidad básica de generación de código Python, limitada por el volumen de datos de entrenamiento.
- Ejecución en CPU, CUDA, ROCm y Apple Silicon MPS con KV-cache integrado.
- No dispone de capacidades multimodales (visión, audio) ni de contexto largo más allá de 2.048 tokens.

## Casos de uso

- Investigación sobre arquitecturas recursivas: el modelo sirve como banco de pruebas reproducible para estudiar el efecto del número de bucles, el sharing de capas y el coste computacional frente a profundidad física equivalente, con pesos abiertos y licencia permisiva.
- Experimentos académicos de alineamiento: su pipeline SFT + SimPO + GRPO documentado permite replicar y comparar técnicas de post-entrenamiento en un modelo pequeño y asequible en una sola GPU.
- Generación de JSON y tool calling en prototipos: el SFT específico en formato de herramientas permite usarlo como generador de llamadas estructuradas en demos y validaciones de pipelines de agentes antes de escalar a modelos mayores.
- Asistente conversacional ligero en inglés: con 2.048 tokens de contexto y respuestas concisas, encaja en interfaces de chat simples desplegadas en CPU o en GPUs de consumo.
- Enseñanza y divulgación: su tamaño (menos de 1 GB en BF16) y su compatibilidad con `transformers` estándar lo hacen idóneo para talleres, tutoriales y cursos sobre entrenamiento de LLM desde cero.
- Generación de código Python elemental en entornos educativos: puede producir fragmentos cortos y scripts simples, útil como ejemplo de modelo entrenado con datos de código a pequeña escala.
- Despliegue en hardware modesto: al caber en CPU y en GPUs de consumo, permite prototipar aplicaciones de generación de texto sin infraestructura dedicada.

## Benchmarks y rendimiento

Resultados zero-shot publicados por el autor (6 suites, 200 ítems por suite):

| Etapa | MMLU | HellaSwag | PIQA | ARC-Easy | WinoGrande | LAMBADA (word_ppl) | Media |
|---|---|---|---|---|---|---|---|
| Base puro (5,01B tokens) | 30,5 % | 40,5 % | 69,0 % | 47,0 % | 55,5 % | 34,5 % (44,2) | 46,17 % |
| SFT (+15 % replay) | 28,5 % | 39,5 % | 68,0 % | 45,5 % | 55,5 % | 35,5 % (46,2) | 45,42 % |
| SimPO | 28,0 % | 39,5 % | 68,0 % | 45,5 % | 55,5 % | 36,0 % (46,2) | 45,42 % |
| GRPO (checkpoint publicado) | 28,0 % | 39,5 % | 68,0 % | 46,5 % | 55,5 % | 35,5 % (46,1) | 45,50 % |

No se han publicado resultados de HumanEval, GSM8K ni otros benchmarks de código o matemáticas en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1 GB en BF16 (905 MB de pesos) más overhead de activaciones y KV-cache; en FP32 en CPU, unos 1,8 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100 y GPUs AMD con ROCm.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna de consumo con 2 GB o más de VRAM.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (soporte oficial documentado); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y la ausencia de pesos GGUF dificulta el despliegue en llama.cpp/Ollama sin conversión manual.
- Latencia y throughput: no disponibles en la información proporcionada. El autor indica soporte de KV-cache en las 36 capas efectivas, lo que reduce el coste de generación frente a recalcular la recursión completa en cada token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SENECA LoopedLM v3 455M | 452,3M | 2.048 | Apache 2.0 | Transformer recursivo, 36 capas efectivas, inglés, datos de 5B tokens |
| SmolLM2-360M (HuggingFaceTB) | 362M | 8.192 | Apache 2.0 | Transformer estándar, multilingüe, mayor volumen de entrenamiento |
| Qwen2.5-0.5B | 494M | 32.768 | Apache 2.0 | Transformer estándar, multilingüe, contexto largo, tool calling |
| TinyLlama-1.1B | 1,1B | 2.048 | Apache 2.0 | Transformer estándar, inglés, 3B tokens de entrenamiento |

La comparación con estos modelos es orientativa: SENECA LoopedLM v3 es un prototipo de investigación con 5B tokens de entrenamiento, frente a los volúmenes mucho mayores (billones de tokens) de las alternativas, por lo que su rendimiento en benchmarks es inferior. Su valor diferencial es arquitectónico (recursión con capas compartidas) y no de rendimiento absoluto.

## Limitaciones y advertencias

- Recall factual limitado: entrenado con solo 5B tokens, el modelo alucina hechos con facilidad y no debe usarse como fuente de conocimiento.
- Capacidad de código básica: aproximadamente 0,8B tokens de Python, insuficiente para tareas de programación reales más allá de fragmentos simples.
- Solo inglés: no soporta castellano ni otros idiomas de forma fiable.
- Contexto corto: 2.048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Requiere `trust_remote_code=True`: la arquitectura personalizada (`loopedlm_v3`) implica ejecutar código del repositorio, con el riesgo de seguridad asociado.
- Sin cuantizaciones publicadas: no hay GGUF, AWQ ni GPTQ oficiales, lo que limita el despliegue en herramientas como llama.cpp u Ollama.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; es un modelo de investigación.
- Riesgo de sesgos: los datos de preentrenamiento son web y educativos abiertos, sin documentación de filtrado de sesgos ni evaluación de toxicidad.
- El propio autor lo describe como prueba de concepto y recomienda esperar a LoopedLM v4 y SENECA-1B+ para usos de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DrLuc/seneca-loopedlm-v3-455m
- Script de chat interactivo: https://huggingface.co/DrLuc/seneca-loopedlm-v3-455m/blob/main/chat.py
