# DRUPEs/CherryPit-1.2-2B-GGUF

## Resumen

CherryPit-1.2-2B es un modelo de lenguaje causal de aproximadamente 2.000 millones de parámetros desarrollado por DRUPEs (Dense Representation & Unified Parameter Encoding Systems). Se trata de la tercera iteración de la familia CherryPit y está construido sobre MiniCPM5-2B de OpenBMB, fusionado mediante promedio de pesos con Caldalis/MiniCPM5-2B-Math, un ajuste fino matemático del mismo modelo base. La versión 1.2 se distribuye principalmente en formato GGUF para su uso con llama.cpp, Ollama y LM Studio, con un enfoque claro hacia la inferencia en dispositivo (on-device).

El modelo aborda el problema de obtener capacidades de razonamiento matemático y generación de código de calidad en un tamaño reducido que quepa en hardware de consumo. Respecto a su predecesor, mejora notablemente en matemáticas (AIME 2025+2026 pasa de 67,5 a 79,2 con modo thinking; MATH-500 de 87,2 a 91,8) y en generación de aplicaciones web multi-componente, manteniendo el mismo tamaño, arquitectura y velocidad. Emplea una arquitectura transformer estándar tipo Llama con una longitud de contexto de 128K tokens.

Su relevancia actual radica en que demuestra que mediante fusión de pesos y ajuste fino sobre datos verificados se puede elevar el rendimiento de un modelo de 2B sin aumentar parámetros, y en que incluye una cuantización Q4_K_M con redondeo consciente del Hessiano (estilo GPTQ) que la acerca prácticamente a la precisión completa, algo poco habitual en modelos de este tamaño.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal estándar tipo Llama |
| Parámetros totales | 2.516.756.480 (~2B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 128K tokens (131.072) |
| Tipos de cuantización | GGUF: Q2 (desaconsejado), Q4_K_S, Q4_K_M (recomendado), Q4_K_L, IQ4_XS, Q6_K, Q8_0 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo); bf16 safetensors en DRUPEs/CherryPit-1.2-2B |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de arquitectura estándar Llama, con aproximadamente 2B parámetros y sin cambios estructurales respecto a CherryPit 1.0 y 1.1. La versión 1.2 se construye en dos fases: primero, un promedio de pesos entre CherryPit-1.0 y Caldalis/MiniCPM5-2B-Math (ambos derivados de MiniCPM5-2B); después, un ajuste fino del merge sobre datos propios verificados (aplicaciones web, Python, seguimiento de instrucciones y respuestas de código que superaron sus tests), seguido de una mezcla 75/25 con un modelo de la línea 1.1. No se añadieron parámetros.

El modelo soporta un modo de razonamiento (thinking) activable mediante el chat template, orientado a matemáticas y código complejos, con presupuestos de generación de hasta 32K tokens nuevos para problemas tipo AIME y 8K para LiveCodeBench. La cuantización Q4_K_M emplea redondeo consciente del Hessiano (GPTQ-style) dentro del formato estándar, logrando una divergencia KL media de 0,026 frente a 0,058 del redondeo estándar (unas 2,2 veces más cercana a precisión completa). No se especifican en la información disponible el número de tokens de entrenamiento ni la composición detallada del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento matemático avanzado, con modo thinking para problemas de competición (AIME, MATH-500).
- Generación de código (Python, React) y desarrollo web (componentes con múltiples funcionalidades).
- Tool calling / function calling mediante la plantilla de chat integrada.
- Seguimiento de instrucciones estricto (evaluado con IFEval).
- Modo de razonamiento (thinking) activable o desactivable según la tarea.
- Inferencia en dispositivo (on-device) por su tamaño reducido.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Asistente de matemáticas en local: resolución de problemas de competición con modo thinking activado y presupuesto de hasta 32K tokens, adecuado por su rendimiento en AIME y MATH-500 sin necesidad de GPU de datacenter.
- Generación de componentes React: creación de componentes con varias funcionalidades combinadas (evaluado en WebApp1K Duo/Trio/Quartet), útil para prototipado rápido de interfaces en el editor.
- Autocompletado y generación de código en el IDE: con 84,1 en HumanEval+ y 68,8 en MBPP+ sin thinking, encaja en asistentes locales tipo plugin con latencia baja.
- Agente con tool calling: integrable en flujos que requieran llamadas a funciones mediante la plantilla de chat, ejecutándose en local por privacidad.
- Inferencia on-device en portátiles: el archivo Q4_K_M ocupa 1,56 GB y funciona en Ollama, LM Studio y llama.cpp, lo que permite desplegarlo en equipos sin GPU dedicada.
- Servidor compatible con OpenAI en local: mediante `llama-server` se expone un endpoint `/v1/chat/completions` para integrarlo en aplicaciones existentes que ya consuman la API de OpenAI.
- Filtrado y clasificación de instrucciones: su buen resultado en IFEval (87,2 estricto) lo hace apto para tareas de seguimiento de formato y validación de prompts en pipelines.

## Benchmarks y rendimiento

Resultados publicados por el autor, comparando CherryPit-1.1 y 1.2 sobre el mismo harness (bf16 en vLLM):

| Benchmark | Configuración | CherryPit-1.1 | CherryPit-1.2 | Δ |
|---|---|---:|---:|---:|
| AIME 2025 + 2026 | thinking, 32K, 2 muestras | 67,5 | 79,2 | +11,7 |
| MATH-500 | no thinking, greedy | 87,2 | 91,8 | +4,6 |
| WebApp1K-React (1 feature) | no thinking, 1.000 tareas | 83,2 | 84,6 | +1,4 |
| WebApp1K Duo (2 features) | no thinking, 1.000 tareas | 48,3 | 52,7 | +4,4 |
| WebApp1K Trio (3 features) | no thinking, 1.000 tareas | 45,7 | 49,7 | +4,0 |
| WebApp1K Quartet (4 features) | no thinking, 1.000 tareas | 29,5 | 35,0 | +5,5 |
| LiveCodeBench v6 | thinking, 8K, media de 2 | 47,7 | 45,7 | −2,0 (no significativo) |
| LiveCodeBench v6 | no thinking, media de 4 | 38,4 | 36,0 | −2,4 (no significativo) |
| HumanEval+ | no thinking, greedy | 84,8 | 84,1 | −0,7 (no significativo) |
| MBPP+ | no thinking, greedy | 68,3 | 68,8 | +0,5 |
| IFEval | strict, prompt level | 86,1 | 87,2 | +1,1 |

El autor indica que ninguno de estos benchmarks se usó para entrenamiento y que las diferencias negativas no resultaron significativas en tests por ítem.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,56 GB para Q4_K_M; entre 2 y 3 GB para Q6_K y Q8_0; los archivos Q2 ocupan menos pero el autor los desaconseja.
- Cabe en GPU de consumo: cualquier GPU con 4 GB o más de VRAM puede ejecutar Q4_K_M; con 8 GB se puede usar Q8_0.
- GPU recomendadas: no se especifican modelos concretos; por tamaño, tarjetas tipo RTX 3060/4060 y superiores son suficientes. Para contexto de 128K completo se necesita memoria adicional para la caché KV.
- Despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (`ollama run hf.co/DRUPEs/CherryPit-1.2-2B-GGUF:Q4_K_M`), LM Studio (búsqueda en Discover). El autor reporta mediciones en bf16 con vLLM, pero no publica latencia ni throughput numéricos.
- Muestreo recomendado: temperatura 1,0 y top_p 0,95.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| CherryPit-1.2-2B | ~2B | 128K | Apache 2.0 | Merge + ajuste fino; foco en matemáticas y web; GGUF con Q4_K_M casi sin pérdida |
| CherryPit-1.1-2B | ~2B | 128K | Apache 2.0 | Versión previa; peor en matemáticas (AIME 67,5) y web multi-feature |
| MiniCPM5-2B (OpenBMB) | ~2B | no disponible | no disponible | Modelo base del que derivan los CherryPit |
| Caldalis/MiniCPM5-2B-Math | ~2B | no disponible | Apache 2.0 | Ajuste fino matemático del mismo base; padre del merge |

No se dispone en la información proporcionada de comparaciones con modelos de otros autores (por ejemplo, Qwen o Llama de tamaño similar), por lo que la comparativa se limita a la familia CherryPit y sus modelos base.

## Limitaciones y advertencias

- Solo soporta inglés; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Riesgo de alucinación inherente a un modelo de 2B, especialmente en dominios fuera de matemáticas y código.
- El modo thinking consume muchos tokens (hasta 32K en problemas de matemáticas), lo que incrementa la latencia y el uso de memoria de caché KV.
- Los archivos Q2 están desaconsejados explícitamente por el autor por pérdida de calidad.
- El rendimiento en LiveCodeBench v6 y HumanEval+ es ligeramente inferior al de 1.1, aunque el autor lo califica de no significativo.
- Si se renderiza manualmente la plantilla de chat hacia `/completion`, hay que eliminar el `<s>` inicial para evitar duplicación del token de inicio.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los modelos base (MiniCPM5-2B y Caldalis/MiniCPM5-2B-Math) por si imponen requisitos adicionales.
- No se publican datos sobre sesgos, composición del dataset de entrenamiento ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face (GGUF): https://huggingface.co/DRUPEs/CherryPit-1.2-2B-GGUF
- Pesos en precisión completa (bf16 safetensors): https://huggingface.co/DRUPEs/CherryPit-1.2-2B
- Versión anterior: https://huggingface.co/DRUPEs/CherryPit-1.1-2B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Ajuste fino matemático usado en el merge: https://huggingface.co/Caldalis/MiniCPM5-2B-Math
