# ggufvault/SmolSwarm-9B-i1-GGUF

## Resumen

SmolSwarm-9B-i1-GGUF es una versión cuantizada en formato GGUF del modelo SmolSwarm-9B, un modelo de lenguaje de 9.410 millones de parámetros desarrollado por HuggingFaceSwarms y entrenado sobre la base de Qwen/Qwen3.5-9B. La cuantización la realiza el usuario ggufvault mediante llama.cpp con cuantizaciones no lineales IQ4_XS y protección de tensores de salida y embedding en Q8_0, orientada a despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo está especializado en razonamiento matemático mediante una arquitectura de enjambre de agentes (agent-swarm): el mismo modelo actúa como múltiples agentes que colaboran mediante un tablero compartido y menciones, mejorando los resultados de un único agente en tareas de matemáticas. Su relevancia actual radica en que demuestra que un modelo de 9B con entrenamiento específico de colaboración multi-agente puede superar a su base en benchmarks matemáticos, manteniéndose ejecutable en hardware de consumo gracias a la cuantización.

El repositorio contiene los pesos en GGUF con el template de chat ChatML de Qwen (compatible con modo thinking) y está distribuido bajo licencia Apache 2.0, lo que facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3_5ForConditionalGeneration |
| Parámetros totales | 9.410 millones (8.953.803.264 según metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ4_XS (edición i1-GGUF con iMatrix); otros K-Quants (Q8_0, Q6_K, Q5_K_M, Q4_K_M) en repo separado |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura base es un transformer de la familia Qwen3.5 (Qwen3_5ForConditionalGeneration), con capacidad de procesamiento de texto e imagen-texto según los tags del repositorio. El modelo deriva de HuggingFaceSwarms/SmolSwarm-9B, que a su vez parte de Qwen/Qwen3.5-9B. El ajuste se realizó mediante SFT sobre el dataset HuggingFaceSwarms/FineSwarms-Math, orientado a razonamiento matemático y comportamiento de agentes en enjambre.

La cuantización i1-GGUF emplea el método de cuantización no lineal IQ4_XS con protección de tensores de salida y embedding a Q8_0, calibrado con el corpus bartowski_v6 (mezcla de Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca). Esta calibración estratificada combina conversación multi-turno, tool calling, cadena de pensamiento matemática y fragmentos de código, lo que preserva mejor las capacidades de razonamiento y llamada a herramientas tras la compresión. El chat template es ChatML de Qwen, con etiquetas think en el formato de resaltado, y soporta `--jinja` en llama.cpp.

## Capacidades

- Generación de texto conversacional y razonamiento matemático (cadena de pensamiento).
- Razonamiento colaborativo multi-agente: el modelo puede actuar como varios agentes que trabajan sobre un tablero compartido con menciones `@`, mejorando la precisión en tareas matemáticas mediante deduplicación y comunicación.
- Soporte de tool calling / function calling en formato `<tool_call>` con argumentos JSON, integrable en el prompt vía bloque `<tools>`.
- Modo de razonamiento con etiquetas think (thinking-ready según el template ChatML).
- Capacidad image-text-to-text según los tags y el template (soporte de visión en el template Jinja2 del modelo base), aunque el repositorio está orientado a pipeline text-generation.
- Multilingüe limitado: declarado oficialmente solo inglés.
- Conversación multi-turno y configuración de muestreo por defecto: temperature 1.0, top_p 1.0, top_k 40.

## Casos de uso

- Razonamiento matemático local: ejecutar el modelo en Ollama o llama.cpp para resolver problemas de matemáticas paso a paso con cadena de pensamiento; su SFT en FineSwarms-Math y su modo thinking lo hacen adecuado para asistencia de estudio y verificación de cálculos.
- Simulación de equipos de agentes: orquestar varias instancias del mismo modelo con un tablero compartido para problemas complejos; los benchmarks de Team@4 muestran mejoras sustanciales frente a un agente único (76.0 frente a 67.7 en AoPS-400), por lo que es adecuado para prototipos de agent-swarm y evaluación de técnicas de consenso.
- Asistencia en edición científica o técnica: dado su rendimiento reforzado en SmallMath-600 (73.8 solo, 85.2 en Team@4), puede apoyar la resolución de problemas y la verificación de derivaciones en entornos offline.
- Integración con herramientas y automatización: su soporte de tool calling en ChatML lo permite usar como agente que invoca funciones (calculadoras, APIs, recuperación de información) dentro de pipelines locales con llama.cpp o Open WebUI.
- Despliegue en estaciones de trabajo sin GPU dedicada: al ser GGUF IQ4_XS de 9B, cabe en RAM de 6-8 GB y se ejecuta con llama.cpp/Ollama/Jan en portátiles o equipos con CPU o GPU modesta, útil para entornos con requisitos de privacidad.
- Desarrollo y evaluación de prompts de multi-agent reasoning: el modelo expone un comportamiento de comunicación de agentes (posts en tablero, @mentions) que puede analizarse para investigar dinámicas de enjambre, con métricas como posts por problema (9.1 en AoPS-400).
- Generación de código de apoyo en tareas matemáticas: la calibración incluye código Python y el modelo soporta tool calling, permitiendo generar y ejecutar scripts de verificación numérica en un flujo local.

## Benchmarks y rendimiento

Los datos disponibles son los del modelo base HuggingFaceSwarms/SmolSwarm-9B (antes de cuantizar), comparados con Qwen3.5-9B:

| Benchmark | Método | Qwen3.5-9B | SmolSwarm-9B |
|---|---|---:|---:|
| AoPS-400 | Solo | 50.5 | **58.0** |
| AoPS-400 | Serial solo (token-matched) | **65.5** | 65.0 |
| AoPS-400 | Team@4 | 67.7 | **76.0** |
| SmallMath-600 (unseen) | Solo | 69.9 | **73.8** |
| SmallMath-600 (unseen) | Serial solo (token-matched) | 78.8 | **80.3** |
| SmallMath-600 (unseen) | Team@4 | 80.5 | **85.2** |

Comportamiento del tablero en Team@4:

| Métrica | AoPS-400 (Base → SmolSwarm) | SmallMath-600 (Base → SmolSwarm) |
|---|---:|---:|
| Agentes que publican al menos una vez | 62.2% → 88.1% | 33.8% → 82.0% |
| Respuesta final publicada en el tablero | 38.8% → 62.1% | 28.3% → 72.6% |
| @mentions respondidas | 55.2% → 62.8% | 51.7% → 59.1% |
| Posts por problema | 6.1 → 9.1 | 2.5 → 7.1 |

No se han publicado resultados de benchmarks para la versión cuantizada IQ4_XS en la información disponible; los datos anteriores corresponden al modelo base pre-cuantización.

## Requisitos de hardware

- VRAM estimada: para pesos IQ4_XS de un 9B se estiman aproximadamente 5.5-6.5 GB de VRAM o RAM más el margen de contexto; el repositorio ocupa 6.1 GB en disco.
- GPU recomendadas: RTX 4090, RTX 3090, RTX 4070 Ti o superior para ejecución completa en GPU; A100/H100 no son necesarias para esta tarea.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con holgura y en tarjetas de 8-12 GB con contexto moderado; también en equipos solo CPU con RAM suficiente.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; compatible con `--jinja` para el chat template; los K-Quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) están en el repo ggufvault/SmolSwarm-9B-GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (AoPS-400 solo / Team@4) | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| HuggingFaceSwarms/SmolSwarm-9B | 9.41B | no disponible | 58.0 / 76.0 | Apache 2.0 | Hugging Face (GGUF IQ4_XS y K-Quants) |
| Qwen/Qwen3.5-9B | 9B | no disponible | 50.5 / 67.7 | no disponible en la información | Hugging Face |
| ggufvault/SmolSwarm-9B-GGUF | 9.41B | no disponible | no disponible (K-Quants estándar) | Apache 2.0 | Hugging Face |

No se dispone de datos de contexto ni de otras alternativas cuantizadas comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; el modelo está entrenado principalmente en inglés y en datos matemáticos, lo que puede sesgar su comportamiento fuera de ese dominio.
- Riesgo de alucinación: como modelo de razonamiento matemático con cadena de pensamiento, puede producir pasos plausibles pero incorrectos; los benchmarks muestran precisión de 58-85%, no garantía de corrección.
- Limitación de idioma: declarado solo inglés (en); el rendimiento en otros idiomas no está documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe revisarse la licencia del modelo base Qwen/Qwen3.5-9B y el cumplimiento de atribuciones.
- Caveat de cuantización: IQ4_XS es una cuantización de 4 bits no lineal; puede degradar ligeramente el razonamiento y el seguimiento de instrucciones respecto al modelo base, y no hay benchmarks publicados de la versión cuantizada.
- El comportamiento de enjambre (Team@4) requiere múltiples instancias y coordinación externa; no es una capacidad inherente de una sola llamada al modelo.
- La plantilla ChatML usa etiquetas think: algunos runtimes pueden no interpretarlas correctamente sin `--jinja`.
- Metadatos inconsistentes: los tags declaran image-text-to-text y qwen3_5 mientras el pipeline y la licencia se orientan a text-generation.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/SmolSwarm-9B-i1-GGUF
- Modelo base: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B
- Lineaje upstream: https://huggingface.co/Qwen/Qwen3.5-9B
- Repo de K-Quants estándar: https://huggingface.co/ggufvault/SmolSwarm-9B-GGUF
- Dataset de SFT: https://huggingface.co/datasets/HuggingFaceSwarms/FineSwarms-Math
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
