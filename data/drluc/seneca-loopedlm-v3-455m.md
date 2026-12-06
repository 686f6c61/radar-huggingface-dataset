# DrLuc/seneca-loopedlm-v3-455m

## Resumen

SENECA LoopedLM v3 455M es un modelo de lenguaje causal de 452,3 millones de parámetros desarrollado por DrLuc, publicado bajo licencia Apache 2.0. Se trata de un transformer recursivo ("looped transformer") entrenado desde cero sobre 5.010 millones de tokens de datos abiertos de tipo educativo, web, matemáticas y Python, y posteriormente alineado mediante SFT con replay anti-olvido, SimPO y GRPO verificable. Su relevancia radica en que sirve como prueba de concepto arquitectónica de SENECA (`seneca-lm`), una plataforma abierta de entrenamiento descentralizado tolerante a fallos bizantinos.

La innovación principal es su profundidad efectiva: el modelo tiene 22 capas físicas (4 de entrada, 14 de núcleo compartido aplicadas dos veces, 4 de salida), lo que resulta en 36 capas efectivas con solo 452,3M de parámetros únicos. Emplea atención GQA con 20 cabezas Q y 4 cabezas KV, QK-Norm, RoPE con base 50.000 y FFN SwiGLU con `d_ff=3584`.

Su ventana de contexto es de 2.048 tokens y está orientado principalmente al inglés. Es un modelo compacto de investigación, no un asistente de producción: el propio autor reconoce recuerdo factual limitado y capacidad de programación básica, con un objetivo declarado de escalar a LoopedLM v4 (25B+ tokens) y SENECA-1B+ en el futuro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal recursivo (looped transformer), 22 capas físicas con núcleo compartido aplicado 2 veces (36 capas efectivas); GQA, QK-Norm, RoPE (base 50.000), SwiGLU |
| Parametros totales | 452.265.220 (452,3M, denso) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 905 MB), con `custom_code` y `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso con una arquitectura de bucle ("looped"): 4 capas de entrada, un núcleo compartido de 14 capas que se aplica dos veces y 4 capas de salida, dando 36 capas efectivas con solo 22 físicas. La atención usa GQA con 20 cabezas de consulta y 4 de clave/valor, normalización QK, RoPE con base 50.000 y FFN SwiGLU con dimensión intermedia 3584. Incluye caché KV integrada a través de las 36 capas efectivas.

El preentrenamiento cubrió 5.010 millones de tokens con un schedule WSD (warmup-stable-decay) y decaimiento coseno de 2.500 pasos, alcanzando una perplejidad de validación de 10,05 en el backbone puro. El post-entrenamiento consistió en tres fases: SFT de 1.500 pasos con un 15% de replay de preentrenamiento (anti-olvido) e inclusión de herramientas/JSON/etiquetas think; SimPO de 350 pasos; y GRPO verificable de 300 pasos. El modelo se entrenó desde cero, sin destilación de modelos mayores.

## Capacidades

- Generación de texto causal en inglés con respuestas fluidas y compactas.
- Formateo de llamadas a herramientas en JSON (tool calling básico), introducido en la fase de SFT.
- Modo de razonamiento opcional mediante etiquetas think, activable o desactivable desde el mensaje de sistema ("Reasoning: off").
- Conversación multi-turno mediante plantilla de chat (`apply_chat_template`).
- Razonamiento matemático y de sentido común básico (resultados en PIQA, ARC-Easy, WinoGrande).
- Programación básica en Python (entrenado con aproximadamente 0,8B tokens de Python).
- Capacidades multilingües: limitadas al inglés según la model card.
- No dispone de visión, audio ni otras modalidades.

## Casos de uso

- Investigación en arquitecturas recursivas: permite estudiar el efecto del bucle de capas compartidas sobre la profundidad efectiva y la perplejidad con un presupuesto de parámetros reducido, comparándolo con transformers estándar del mismo tamaño.
- Prueba de concepto de entrenamiento descentralizado: sirve como modelo de referencia para validar el pipeline de SENECA (`seneca-lm`) en entornos comunitarios tolerantes a fallos bizantinos.
- Experimentación con alineación en modelos pequeños: su pipeline SFT + SimPO + GRPO verificable es replicable para estudiar cómo afectan estas fases a benchmarks de zero-shot en modelos de menos de 500M.
- Generación de JSON estructurado para prototipos: su SFT incluye formateo de tool calls, útil para validar esquemas de function calling en entornos de desarrollo sin coste de API.
- Chat de terminal interactivo: el repositorio incluye `chat.py` para ejecución local en CPU, GPU CUDA, ROCm o Apple MPS, adecuado para demos educativas.
- Docencia y divulgación: modelo ligero (905 MB en BF16) que cabe en portátiles y permite explicar de extremo a extremo el ciclo preentrenamiento → SFT → preferencias → RL verificable.
- Evaluación de técnicas anti-olvido: el replay del 15% durante SFT permite estudiar la degradación de capacidades de preentrenamiento tras la alineación.

## Benchmarks y rendimiento

Resultados zero-shot publicados por el autor (6 suites, 200 ítems por suite):

| Etapa | MMLU | HellaSwag | PIQA | ARC-Easy | WinoGrande | LAMBADA (word_ppl) | Media |
|---|---|---|---|---|---|---|---|
| Base puro (5,01B) | 30,5% | 40,5% | 69,0% | 47,0% | 55,5% | 34,5% (44,2) | 46,17% |
| SFT (+15% replay) | 28,5% | 39,5% | 68,0% | 45,5% | 55,5% | 35,5% (46,2) | 45,42% |
| SimPO | 28,0% | 39,5% | 68,0% | 45,5% | 55,5% | 36,0% (46,2) | 45,42% |
| GRPO (checkpoint publicado) | 28,0% | 39,5% | 68,0% | 46,5% | 55,5% | 35,5% (46,1) | 45,50% |

No se han publicado resultados de HumanEval, GSM8K ni otros benchmarks de código o matemáticas en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,9 GB en BF16 para los pesos; en la práctica, 2-3 GB contando caché KV y activaciones para secuencias de hasta 2.048 tokens.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM. Funciona en RTX 3060, RTX 4060, RTX 4090, A100 y H100 sin problema; también en Apple Silicon vía MPS y en CPU.
- Cabe holgadamente en GPU de consumo: sí, en cualquier GPU moderna con 4 GB o más.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (soporte oficial), con `torch_dtype=torch.bfloat16` en CUDA y `float32` en CPU/MPS. El autor no documenta integración con vLLM, llama.cpp, Ollama ni TGI; al usar `custom_code`, la compatibilidad con esos motores no está garantizada.
- Latencia y throughput: no disponibles en la información proporcionada. Por su tamaño, se espera generación interactiva en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SENECA LoopedLM v3 455M | 452,3M | 2.048 | Apache 2.0 | Transformer recursivo, 36 capas efectivas, entrenado desde cero con 5B tokens |
| SmolLM2-360M (HuggingFace) | 362M | 8.192 | Apache 2.0 | Transformer estándar, más contexto y corpus mayor; referencia habitual en este rango |
| Qwen2.5-0.5B (Alibaba) | 494M | 32.768 | Apache 2.0 | Transformer estándar multilingüe, contexto muy superior |
| TinyLlama-1.1B (TinyLlama) | 1,1B | 2.048 | Apache 2.0 | Mayor número de parámetros y de tokens de entrenamiento (3T) |

Los datos de benchmarks de los modelos comparados no se incluyen en la información proporcionada, por lo que no se ofrece comparación numérica de rendimiento. La comparativa se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Recuerdo factual limitado: el autor lo reconoce explícitamente; entrenado con solo 5B tokens, no es fiable para consultas de conocimiento del mundo.
- Capacidad de programación básica: aproximadamente 0,8B tokens de Python; no apto para generación de código en producción.
- Contexto corto: 2.048 tokens, muy inferior a los estándares actuales (8K-128K); limita conversaciones largas y documentos extensos.
- Solo inglés: no soporta castellano ni otros idiomas de forma fiable.
- Riesgo de alucinación elevado por su tamaño y volumen de entrenamiento; requiere verificación en cualquier uso factual.
- Sesgos: no se documentan evaluaciones de sesgo; al entrenarse con datos web abiertos, es probable que herede sesgos de esas fuentes.
- Licencia Apache 2.0 permite uso comercial, pero el modelo usa `custom_code` con `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar el código antes de desplegarlo.
- No hay cuantizaciones oficiales (GGUF, AWQ, GPTQ) ni integración documentada con motores de inferencia de alto rendimiento; el despliegue en producción requeriría trabajo adicional.
- Modelo de investigación con 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de uso en producción ni validación independiente.
- La fecha de creación indicada (2026-12-05) es futura respecto a la información habitual; conviene verificar la vigencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/DrLuc/seneca-loopedlm-v3-455m
- Repositorio SENECA: https://github.com/seneca-lm
- Script de chat interactivo: `chat.py` dentro del repositorio de Hugging Face
- No se han encontrado otros enlaces (papers, blogs, demos) en la información proporcionada.
