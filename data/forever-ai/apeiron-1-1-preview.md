# forever-ai/apeiron-1.1-preview

## Resumen

Apeiron 1.1 Preview es un modelo de lenguaje causal fine-tuneado por Forever AI (anteriormente Klox AI) a partir de Qwen3.5-9B, como primera entrega pública de la familia Apeiron. No se construye una arquitectura nueva, sino que se adapta el modelo base para incorporar identidad propia, comportamiento conversacional, adaptación lingüística ruso-inglés y patrones de uso de herramientas orientados a agentes. Se publica bajo licencia MIT y con pesos en safetensors y GGUF.

El modelo se distribuye junto con un dataset de entrenamiento propio (`forever-ai/apeiron-1.1-preview-set`), un `Modelfile` para Ollama y archivos GGUF listos para llama.cpp, Ollama y LM Studio. Su relevancia actual radica en que demuestra un flujo completo de fine-tuning sobre un modelo base de 9B con soporte nativo de tool calling en un formato propietario (`<tool_call>` / `<tool_response>`), etiquetas think y razonamiento multi-paso encadenado (búsqueda web, lectura de páginas, calculadora).

Al tratarse de una versión Preview, el conocimiento factual es en gran medida heredado de Qwen3.5-9B y el entrenamiento adicional se centra en comportamiento e identidad más que en ampliar conocimiento. El rendimiento en benchmarks de agentes y terminal es inferior al de modelos de 27B-33B comparados en la propia model card, lo que sitúa al modelo en la categoría de 9B con foco en identidad y tool use.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Heredada de Qwen3.5-9B (transformer causal decoder-only) |
| Parametros totales | No disponible (el modelo base se denomina Qwen3.5-9B; el recuento de parámetros del repo no está verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (5.24 GiB), Q8_0 (8.87 GiB), safetensors en fp16 |
| Idiomas soportados | Ruso (ru), inglés (en); la model card menciona adaptación a otros idiomas |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3.5-9B, un transformer causal decoder-only, sin modificaciones estructurales. El entrenamiento realizado por Forever AI es un fine-tuning adicional sobre el modelo base, orientado a cuatro ejes: identidad y personalidad del modelo (reconocerse como Apeiron 1.1, recordar a Apeiron 1.0 y la familia Ape's de Forever AI), adaptación lingüística ruso-inglés con correspondencia automática al idioma del usuario, seguimiento de instrucciones y comportamiento conversacional, y patrones de uso de herramientas y agentes.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card sí indica que el fine-tuning corrige un artefacto temprano por el que el modelo añadía "Reply in Russian" a las respuestas, y que el chat template va embebido en los GGUF. El soporte de tool calling se entrena en un formato propietario con etiquetas `tool_call` y `tool_response`, probado en vivo con búsqueda web (Bing), descarga de páginas HTTP, calculadora, lectura de archivos y hora.

## Capacidades

- Generación de texto conversacional en ruso e inglés, con correspondencia automática al idioma del usuario.
- Identidad anclada: se reconoce como Apeiron 1.1 de Forever AI y menciona a su predecesor Apeiron 1.0.
- Tool calling nativo en formato propietario (`tool_call` / `tool_response`), con pruebas en vivo de búsqueda web, lectura de páginas, calculadora, lectura de archivos y consulta de hora.
- Razonamiento multi-paso encadenado: encadena acciones como búsqueda, lectura de página y respuesta final.
- Tono profesional y conciso, orientado a negocio.
- Compatibilidad con endpoints y despliegue en llama.cpp, Ollama y LM Studio.
- No se documentan capacidades de visión, audio, matemáticas avanzadas ni modo thinking explícito en la información disponible.

## Casos de uso

- Asistente conversacional en ruso e inglés: el modelo mantiene el idioma del usuario de forma consistente y adopta un tono profesional, adecuado para atención al cliente o soporte interno en organizaciones bilingües.
- Agente de búsqueda web con encadenamiento: combinando el tool calling nativo con un wrapper Python externo (`apeiron_agent.py`), el modelo puede buscar en Bing, leer la página resultante y sintetizar una respuesta, útil para asistentes de investigación documental.
- Automatización de tareas con herramientas locales: lectura de archivos, calculadora y consulta de hora permiten construir agentes de escritorio o CLI que resuelven tareas administrativas sencillas sin salir del entorno local.
- Despliegue en portátil o estación de trabajo sin GPU de gran VRAM: los GGUF Q4_K_M (5.24 GiB) y Q8_0 (8.87 GiB) permiten ejecutar el modelo en llama.cpp u Ollama con hardware de consumo.
- Integración en pipelines de CI/CD para tareas de agente: su soporte de tool calling y razonamiento multi-paso encaja en scripts que consultan servicios HTTP y generan informes automáticos.
- Base para fine-tuning adicional: al publicarse bajo MIT junto con el dataset de entrenamiento, sirve como punto de partida para adaptaciones de dominio en ruso o inglés sin restricciones comerciales.
- Evaluación de identidad y personalidad en asistentes: el anclaje de identidad lo hace útil en productos donde el asistente debe mantener una persona coherente y reconocible.

## Benchmarks y rendimiento

La model card publica resultados comparativos frente a modelos de mayor tamaño (Gemma4-31B, Muse-Glimmer-30B, Qwen3.8-27B y Nanbeige4.3-33B):

| Benchmark | Gemma4-31B | Muse-Glimmer-30B | Qwen3.8-27B | Nanbeige4.3-33B | Apeiron 1.1 Preview |
|---|---:|---:|---:|---:|---:|
| Terminal-Bench 2.1 | 47.2 | 61.8 | 73.0 | 80.9 | 36.4 |
| Terminal-Bench 4.0 | 0.0 | 1.6 | 6.3 | 23.8 | 15.6 |
| DeepSWE | 2.7 | 4.4 | 42.5 | 65.5 | 35.8 |
| SWE-Atlas-QnA | 3.3 | 17.7 | 41.9 | 50.8 | 33.6 |
| NL2Repo | 33.7 | 27.4 | 48.3 | 53.0 | 40.3 |
| Automation | 9.7 | 15.2 | 38.3 | 54.2 | 31.5 |
| JobBench | 9.0 | 18.3 | 34.5 | 44.8 | 29.7 |
| Toolathlon-Verified | 27.8 | 47.2 | 68.5 | 70.4 | 41.3 |

Apeiron 1.1 Preview supera a Gemma4-31B y Muse-Glimmer-30B en varios benchmarks de agentes (DeepSWE, SWE-Atlas-QnA, NL2Repo, Automation, JobBench y Toolathlon-Verified), pero queda por detrás de Qwen3.8-27B y Nanbeige4.3-33B en todos los casos. No se publican resultados de benchmarks clásicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GiB con Q4_K_M (5.24 GiB de pesos) y 9-10 GiB con Q8_0 (8.87 GiB de pesos), sumando overhead de contexto y KV cache.
- GPU recomendadas: cualquier GPU con al menos 8 GiB de VRAM para Q4_K_M (RTX 3060 8GB, RTX 4060, RTX 4070); 12 GiB o más para Q8_0 (RTX 3060 12GB, RTX 4070 Ti, RTX 4080). Para fp16 en safetensors se requiere aproximadamente 18-20 GiB, adecuado para A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, en RTX 3060 8GB o superior con Q4_K_M, y en RTX 3060 12GB o superior con Q8_0.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama (mediante `Modelfile` incluido), LM Studio (chat template embebido), y Transformers en Python con `AutoModelForCausalLM`.
- Latencia y throughput: no disponible; no se publican mediciones en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Apeiron 1.1 Preview | Base 9B (no verificado) | No disponible | MIT | Fine-tune de Qwen3.5-9B con identidad y tool calling | HF + GGUF |
| Qwen3.5-9B (base) | 9B | No disponible | No disponible en la información | Modelo base generalista | HF |
| Gemma4-31B | 31B | No disponible | No disponible en la información | Generalista de mayor tamaño | No disponible |
| Qwen3.8-27B | 27B | No disponible | No disponible en la información | Generalista/agente de mayor tamaño | No disponible |

Frente a su modelo base, Apeiron 1.1 Preview añade identidad propia, adaptación ruso-inglés y tool calling en formato propietario, pero hereda el conocimiento de Qwen3.5-9B. Frente a los modelos de 27B-33B de la comparativa, ofrece un tamaño menor (más fácil de desplegar en hardware de consumo) a costa de un rendimiento inferior en benchmarks de agentes y terminal.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al heredar el conocimiento de Qwen3.5-9B, arrastra los sesgos del modelo base.
- Riesgo de alucinación: el conocimiento factual no se amplía en este fine-tuning, por lo que el riesgo de alucinación es equivalente al de Qwen3.5-9B en dominios no cubiertos.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada y el rendimiento en contexto largo sigue en evaluación según la propia model card. El foco lingüístico es ruso e inglés; otros idiomas se mencionan como probados pero sin garantías.
- Restricciones de licencia: licencia MIT, permite uso comercial sin restricciones adicionales conocidas; conviene revisar la licencia del modelo base Qwen3.5-9B.
- Tool calling en GGUF: las herramientas no se ejecutan de forma nativa dentro de los archivos GGUF; requieren el wrapper Python externo `apeiron_agent.py`.
- Alineación de seguridad: la model card indica que la alineación de seguridad no se ha probado por completo.
- Estado Preview: es una versión temprana; la arquitectura y el conocimiento son heredados y el entrenamiento adicional se centra en comportamiento e identidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/forever-ai/apeiron-1.1-preview
- Dataset de entrenamiento: https://huggingface.co/datasets/forever-ai/apeiron-1.1-preview-set
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Web del desarrollador: https://axia-ai.xyz
- Imagen de benchmarks: https://i.postimg.cc/jjNZtnCs/Apeiron-1-1-benchmarks.png
- Logo del modelo: https://i.postimg.cc/q7d2cbBj/Apeiron-Pos2.png
