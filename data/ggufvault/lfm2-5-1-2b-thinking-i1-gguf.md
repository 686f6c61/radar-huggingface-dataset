# ggufvault/LFM2.5-1.2B-Thinking-i1-GGUF

## Resumen

LFM2.5-1.2B-Thinking-i1-GGUF es la cuantización en formato GGUF del modelo LiquidAI/LFM2.5-1.2B-Thinking, publicada por el usuario ggufvault. El modelo original es un modelo de lenguaje conversacional de 1.170 millones de parámetros desarrollado por LiquidAI, diseñado para despliegue en dispositivos de borde ("edge") con una ventana de contexto de hasta 128.000 tokens. Esta variante de ggufvault emplea cuantizaciones no lineales IQ4_NL, IQ4_XS e IQ3_M generadas con llama.cpp y una matriz de importancia (imatrix) calibrada con un corpus híbrido de chat, uso de herramientas, código y razonamiento en cadena.

La relevancia de este lanzamiento reside en que permite ejecutar un modelo de 1,2B con modo "thinking" y contexto largo en hardware de consumo, mediante Ollama, llama.cpp, LM Studio o Jan. El modelo base se entrenó con datos de entrenamiento conversacional y técnicas de razonamiento extendido, y su variante Thinking obtiene resultados competitivos en razonamiento matemático y seguimiento de instrucciones para su tamaño, superando a modelos de 1 a 1,7B como Qwen3-1.7B, Granite-4.0-1B o Llama 3.2 1B en varios benchmarks.

La ficha describe la versión cuantizada: los pesos no están incluidos en formato original, sino en GGUF, por lo que la precisión numérica está limitada por el nivel de cuantización elegido (IQ3_M, IQ4_XS, IQ4_NL).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Lfm2ForCausalLM (Transformer) |
| Parámetros totales | 1.170.340.608 (~1,17B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (125K) |
| Tipos de cuantización | IQ4_NL, IQ4_XS, IQ3_M (imatrix); Q8_0, Q6_K, Q5_K_M, Q4_K_M disponibles en el repo hermano ggufvault/LFM2.5-1.2B-Thinking-GGUF |
| Idiomas soportados | Inglés, árabe, chino, francés, alemán, japonés, coreano y español |
| Licencia | other |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base LiquidAI/LFM2.5-1.2B-Thinking pertenece a la familia LFM2 de LiquidAI y está implementado en Transformers como Lfm2ForCausalLM. Se trata de un transformer causal de 1,17B parámetros con una ventana de contexto máxima de 128.000 tokens y una plantilla de chat ChatML compatible con tokens de pensamiento (etiquetas think), que el modelo puede emitir antes de la respuesta final en modo razonamiento. La variante Thinking añade entrenamiento orientado a cadenas de razonamiento largas.

Esta versión cuantizada por ggufvault no es un nuevo entrenamiento, sino una compresión del modelo base. Las cuantizaciones IQ3_M, IQ4_XS e IQ4_NL se generaron con llama.cpp y una matriz de importancia (imatrix) calibrada con el corpus "bartowski_v6" (GGUFVault v6 Hybrid: chat + herramientas + código + razonamiento en cadena), que mezcla calibration_datav5.txt de Bartowski, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. La cuantización protege los tensores de salida y de embeddings en Q8_0. No hay innovaciones de arquitectura específicas en esta cuantización; las innovaciones (arquitectura LFM2, modo thinking) provienen del modelo original de LiquidAI. No se dispone de detalles sobre el número de tokens de entrenamiento ni sobre técnicas de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento en cadena ("thinking mode") mediante etiquetas think antes de la respuesta.
- Resolución de problemas matemáticos y de razonamiento formal (destaca en GSM8K, MATH-500 y AIME25).
- Seguimiento de instrucciones complejas (IFEval, IFBench, Multi-IF).
- Llamada a funciones y herramientas (BFCLv3, modo thinking con tool calling).
- Capacidades multilingües en inglés, árabe, chino, francés, alemán, japonés, coreano y español.
- Ejecución local en entornos de borde mediante GGUF y llama.cpp.
- Compatible con flujos de agentes y razonamiento de varios pasos, aunque el tamaño del modelo limita la profundidad.

## Casos de uso

- Asistente personal local en dispositivos con poca memoria: al tratarse de un modelo de 1,17B en GGUF con cuantizaciones IQ3_M/IQ4_XS de tamaño reducido (el repositorio completo ocupa 2,0 GB), puede ejecutarse en portátiles sin GPU dedicada mediante llama.cpp u Ollama, ofreciendo un asistente conversacional offline.
- Automatización de atención al cliente en entornos con recursos limitados: el modelo soporta conversaciones multi-turno y una ventana de contexto de 128.000 tokens, adecuada para hilos de soporte con historial largo, aunque el tamaño del modelo implica menor profundidad de razonamiento en comparación con modelos mayores.
- Generación y revisión de código en entornos de desarrollo locales: el corpus de calibración incluye instrucciones de código Python (python_code_instructions_18k_alpaca), de modo que el modelo mantiene capacidad básica de generación de código; es apto para tareas sencillas y autocompletado en ficheros pequeños, no para proyectos grandes.
- Resolución de problemas matemáticos paso a paso: el modo thinking y el entrenamiento con GSM8K y MATH-500 lo hacen adecuado para calcular y explicar soluciones en aplicaciones educativas o de verificación de cálculos.
- Agentes de llamada a herramientas en el borde: el modelo soporta ChatML con bloques de herramientas y function calling, permitiendo integrarlo en flujos que consulten APIs locales o realicen acciones simples en aplicaciones de escritorio.
- Traducción y asistencia multilingüe: al cubrir ocho idiomas, incluido el español, puede usarse como traductor de conversaciones o respuestas en aplicaciones multilingües con requisitos de privacidad (procesamiento 100% local).
- Prototipado rápido de aplicaciones LLM: la disponibilidad de cuantizaciones IQ4_XS e IQ3_M permite validar prompts, plantillas ChatML y pipelines con llama.cpp o LM Studio antes de pasar a un modelo mayor.

## Benchmarks y rendimiento

Datos copiados de la model card del modelo base (LiquidAI/LFM2.5-1.2B-Thinking), antes de la cuantización:

| Modelo | GPQA Diamond | MMLU-Pro | IFEval | IFBench | Multi-IF | GSM8K | MATH-500 | AIME25 | BFCLv3 |
|---|---|---|---|---|---|---|---|---|---|
| LFM2.5-1.2B-Thinking | 37,86 (± 0,83) | 49,65 (± 0,18) | 88,42 (± 0,35) | 44,85 (± 0,73) | 69,33 (± 0,09) | 85,60 (± 0,00) | 87,96 (± 0,72) | 31,73 (± 1,81) | 56,97 (± 0,30) |
| Qwen3-1.7B (thinking) | 36,93 (± 2,07) | 56,68 (± 1,29) | 71,65 (± 0,13) | 25,88 (± 0,30) | 60,33 (± 0,02) | 85,60 (± 1,13) | 81,92 (± 2,99) | 36,27 (± 1,24) | 55,41 (± 0,04) |
| LFM2.5-1.2B-Instruct | 38,89 | 44,35 | 86,23 | 47,33 | 60,98 | 64,52 | 63,20 | 14,00 | 49,12 |
| Qwen3-1.7B (instruct) | 34,85 | 42,91 | 73,68 | 21,33 | 56,48 | 33,66 | 70,40 | 9,33 | 46,30 |
| Granite-4.0-H-1B | 24,34 | 27,64 | 80,08 | 24,93 | 47,56 | 69,60 | 47,20 | 1 | 50,69 |
| Granite-4.0-1B | 24,24 | 33,53 | 79,61 | 21 | 43,65 | 73,42 | 44,80 | 3,33 | 52,43 |
| Gemma 3 1B IT | 24,24 | 14,04 | 63,25 | 20,47 | 44,31 | 42,15 | 45,20 | 1 | 16,64 |
| Llama 3.2 1B Instruct | 16,57 | 20,80 | 52,37 | 15,93 | 30,16 | 39,04 | 23,40 | 0,33 | 21,44 |

No se han publicado resultados de benchmarks específicos para la versión cuantizada IQ3_M/IQ4_XS/IQ4_NL en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 1,17B parámetros, la inferencia en IQ4_NL o IQ4_XS ocupa aproximadamente entre 0,7 y 0,9 GB de pesos; con IQ3_M, alrededor de 0,6 GB. Añadiendo caché KV para contextos largos, el consumo total puede superar los 2-3 GB en función de la longitud del contexto.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM es suficiente; modelos como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas modernas (Apple Silicon, Intel Arc) pueden ejecutarlo con holgura. Para GPU de datacenter (A100, H100) sería un uso desaprovechado dado el tamaño.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo con 2 GB o más de VRAM; también es viable en CPU sin GPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, según la model card. El repositorio incluye plantilla de chat ChatML compatible con `--jinja` en llama.cpp. El tamaño total del repositorio es de 2,0 GB.
- Latencia y throughput estimados: no se proporcionan cifras concretas en la información disponible; la model card menciona una figura "LFM2.5-1.2B - Inference Performance" del modelo base, pero sin valores numéricos extraídos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato disponible | Resultados clave (según tabla anterior) |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Thinking (base de esta cuantización) | 1,17B | 128.000 | other | safetensors, GGUF (esta versión) | GSM8K 85,60; MMLU-Pro 49,65; IFEval 88,42 |
| Qwen3-1.7B (thinking) | 1,7B | no disponible en la información | no disponible en la información | no disponible en la información | GSM8K 85,60; MMLU-Pro 56,68; MATH-500 81,92 |
| Granite-4.0-1B | 1B aprox. | no disponible en la información | no disponible en la información | no disponible en la información | GSM8K 73,42; MMLU-Pro 33,53 |
| Gemma 3 1B IT | 1B aprox. | no disponible en la información | no disponible en la información | no disponible en la información | GSM8K 42,15; MMLU-Pro 14,04 |
| Llama 3.2 1B Instruct | 1B aprox. | no disponible en la información | no disponible en la información | no disponible en la información | GSM8K 39,04; MMLU-Pro 20,80 |

Comparación orientativa: LFM2.5-1.2B-Thinking destaca en seguimiento de instrucciones (IFEval 88,42 frente a 71,65 de Qwen3-1.7B y 80,08 de Granite-4.0-H-1B) y en MATH-500 (87,96), mientras que Qwen3-1.7B obtiene mejor MMLU-Pro y AIME25, y Granite y Gemma quedan por detrás en razonamiento matemático. La licencia "other" sin detalle de términos en la información disponible debe consultarse en la página del modelo base antes de uso comercial.

## Limitaciones y advertencias

- La cuantización IQ3_M introduce pérdida de precisión apreciable respecto al modelo original; para tareas de razonamiento fino se recomienda IQ4_XS, IQ4_NL o las cuantizaciones estándar del repositorio hermano.
- La licencia es "other" y no se detallan los términos en la información proporcionada; es imprescindible revisar la licencia de LiquidAI/LFM2.5-1.2B-Thinking antes de uso comercial.
- El tamaño de 1,17B limita seriamente el razonamiento complejo, la fiabilidad en tareas de larga duración y la resistencia a alucinaciones; el modelo puede inventar datos en preguntas factuales o contextos extensos.
- Aunque declara ocho idiomas, la calidad en idiomas distintos del inglés no está cuantificada en la información disponible; el rendimiento en español o coreano puede ser inferior.
- Aunque la ventana de contexto es de 128.000 tokens, la atención efectiva sobre contextos muy largos en modelos de este tamaño suele degradarse; no hay datos de pruebas de aguja en el pajar en la información disponible.
- El modo thinking consume tokens adicionales y aumenta la latencia; en aplicaciones sensibles al tiempo puede requerir desactivar las etiquetas think.
- Los resultados de benchmarks son del modelo base sin cuantizar; el rendimiento real de esta versión GGUF puede variar según la cuantización, la GPU y el backend.
- No se han publicado datos de sesgos específicos ni de evaluación de seguridad en la información disponible.
- La fecha de creación del repositorio es reciente (diciembre de 2026); conviene verificar actualizaciones y la estabilidad de la cuantización antes de desplegar en producción.

## Enlaces

- Repositorio GGUF cuantizado: https://huggingface.co/ggufvault/LFM2.5-1.2B-Thinking-i1-GGUF
- Repositorio hermano con cuantizaciones estándar: https://huggingface.co/ggufvault/LFM2.5-1.2B-Thinking-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking
- Modelo base upstream: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Base
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Recursos gráficos de la model card (benchmarks e inferencia): https://cdn-uploads.huggingface.co/production/uploads/61b8e2ba285851687028d395/KfNudLXnOZxAhlLp_1QVo.png y https://cdn-uploads.huggingface.co/production/uploads/61b8e2ba285851687028d395/4ODY8nGws22vICfcMTxNx.png
