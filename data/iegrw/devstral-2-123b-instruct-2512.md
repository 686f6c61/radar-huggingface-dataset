# iegrw/Devstral-2-123B-Instruct-2512

## Resumen

Devstral 2 123B Instruct 2512 es un modelo de lenguaje especializado en ingeniería de software y tareas de codificación agéntica, desarrollado por Mistral AI. Se trata de un modelo Instruct afinado para seguir instrucciones, distribuido en formato FP8, que forma parte de la familia Devstral orientada a agentes autónomos de software: exploración de repositorios, edición de múltiples archivos y ejecución de flujos de trabajo con herramientas.

El modelo emplea una arquitectura de transformer denso (etiquetada como ministral3 en los metadatos) con 125.025.988.608 parámetros totales según los pesos en safetensors (redondeados a 123B en la model card) y una ventana de contexto de 256.000 tokens, lo que lo sitúa en la gama alta para tareas de comprensión de codebases extensos. Su relevancia actual radica en que compite directamente con modelos mucho mayores (GLM 4.6 de 355B, Qwen 3 Coder Plus de 480B, Kimi K2 Thinking de 1T) en benchmarks de resolución de incidencias reales como SWE-bench Verified, donde alcanza un 72,2%.

La ficha corresponde a una réplica alojada por el usuario iegrw en Hugging Face (ID iegrw/Devstral-2-123B-Instruct-2512), con 0 descargas y 0 likes en el momento de la consulta, por lo que se trata de una copia no oficial del modelo original de Mistral AI. La licencia es "other" (no estándar), lo que obliga a revisar los términos de Mistral antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (tag ministral3), FP8 |
| Parametros totales | 125.025.988.608 (123B nominales) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256.000 tokens |
| Tipos de cuantizacion | FP8 nativo; GGUF disponible en repos de la comunidad (Unsloth, Bartowski) |
| Idiomas soportados | no disponible |
| Licencia | other (licencia no estándar de Mistral AI) |
| Formato de pesos | safetensors (FP8); GGUF en repos comunitarios |

## Arquitectura y entrenamiento

La model card identifica el modelo como un transformer denso de la familia Ministral 3 (tag `ministral3`), distribuido en precisión FP8 y con un tamaño de 123B parámetros. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o un proceso de post-entrenamiento concreto. La model card sí indica que se trata de un modelo Instruct afinado para seguir instrucciones y que se ha optimizado para tareas agénticas de ingeniería de software.

La innovación principal declarada es la ventana de contexto de 256k tokens, pensada para permitir que el agente explore y razone sobre codebases completos sin truncar información. El modelo está diseñado para integrarse con scaffolds de agentes (Mistral Vibe, Cline, Kilo Code, Claude Code, OpenHands, SWE Agent) y para usar herramientas de forma iterativa: lectura de archivos, edición multiarchivo y ejecución de comandos. No se detallan en la información proporcionada innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento orientado a tareas de ingeniería de software.
- Codificación agéntica: exploración de repositorios, edición de múltiples archivos y ejecución de comandos mediante herramientas.
- Soporte de tool calling / function calling para integración con scaffolds de agentes.
- Razonamiento multi-paso en entornos de desarrollo (lectura, planificación, edición, verificación).
- Comprensión de codebases extensos gracias a la ventana de 256k tokens.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking explícito, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de código en terminal: integrado mediante Mistral Vibe o scaffolds como Cline, el modelo puede recibir una incidencia, explorar el repositorio, localizar los archivos afectados y proponer un parche, aprovechando el contexto de 256k tokens para mantener visibles múltiples módulos del proyecto.
- Resolución automática de issues en CI/CD: conectado a un pipeline, el modelo puede leer el fallo de un test, navegar por el código relacionado y generar una corrección que se valide automáticamente antes de abrir un pull request.
- Refactorización multiarchivo: dado un cambio de API o de firma de función, el modelo puede rastrear todas las llamadas afectadas en el repositorio y editar cada archivo de forma coherente, una tarea que requiere el contexto largo que ofrece el modelo.
- Migración de dependencias o frameworks: el agente puede analizar el código legado, identificar patrones obsoletos y aplicar transformaciones sistemáticas en cientos de archivos, verificando cada cambio con las herramientas del scaffold.
- Revisión de código asistida: el modelo puede analizar un diff completo con su contexto circundante (hasta 256k tokens) y señalar problemas de corrección, seguridad o estilo, con capacidad de consultar archivos adicionales mediante tool calling.
- Agente de soporte a desarrolladores: desplegado sobre una base de código interna, puede responder preguntas sobre la arquitectura, localizar la implementación de una funcionalidad y sugerir puntos de extensión, reduciendo el tiempo de incorporación de nuevos ingenieros.
- Automatización de tareas de mantenimiento: actualización de tests, generación de documentación a partir del código o limpieza de código muerto, ejecutadas de forma autónoma con verificación mediante herramientas.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes de resolución):

| Modelo | Parametros (B) | SWE-bench Verified | SWE-bench Multilingual | Terminal Bench 2 |
|---|---|---|---|---|
| Devstral 2 | 123 | 72,2% | 61,3% | 32,6% |
| Devstral Small 2 | 24 | 68,0% | 55,7% | 22,5% |
| GLM 4.6 | 355 | 68,0% | -- | 24,6% |
| Qwen 3 Coder Plus | 480 | 69,6% | 54,7% | 25,4% |
| MiniMax M2 | 230 | 69,4% | 56,5% | 30,0% |
| Kimi K2 Thinking | 1000 | 71,3% | 61,1% | 35,7% |
| DeepSeek v3.2 | 671 | 73,1% | 70,2% | 46,4% |
| GPT 5.1 Codex High | -- | 73,7% | -- | 52,8% |
| GPT 5.1 Codex Max | -- | 77,9% | -- | 60,4% |
| Gemini 3 Pro | -- | 76,2% | -- | 54,2% |
| Claude Sonnet 4.5 | -- | 77,2% | 68,0% | 42,8% |

Los resultados de los competidores son valores reportados públicamente según la model card. No se han publicado en la información disponible resultados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: aproximadamente 125 GB solo para pesos, más overhead de KV cache; con 256k de contexto el consumo de KV cache puede ser muy elevado, por lo que se recomienda planificar con margen amplio (varias GPU).
- GPU recomendadas: H100 80GB (2x como mínimo para FP8 con contexto moderado), H200 141GB, A100 80GB (2-4 unidades según contexto). No cabe en una única GPU consumer.
- GPU consumer: no es viable en RTX 4090 (24 GB) ni en configuraciones de una sola tarjeta; solo mediante cuantizaciones GGUF agresivas en repos comunitarios (Unsloth, Bartowski) y con contexto muy reducido, lo que degrada las capacidades agénticas.
- Opciones de despliegue: vLLM (recomendado por el autor), SGLang, transformers, llama.cpp, LM Studio y Ollama (según la model card).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros (B) | Contexto | SWE-bench Verified | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Devstral 2 123B | 123 | 256k | 72,2% | other (Mistral) | Pesos en HF; API de Mistral |
| Devstral Small 2 | 24 | no disponible | 68,0% | other (Mistral) | Pesos en HF; API de Mistral |
| Qwen 3 Coder Plus | 480 | no disponible | 69,6% | no disponible | API (servicio) |
| GLM 4.6 | 355 | no disponible | 68,0% | no disponible | Pesos y API |
| DeepSeek v3.2 | 671 | no disponible | 73,1% | no disponible | Pesos y API |

Devstral 2 ofrece el mejor rendimiento por parámetro de la comparativa en SWE-bench Verified entre los modelos de pesos abiertos listados, con un contexto de 256k superior al de la mayoría de alternativas. Frente a modelos propietarios como Claude Sonnet 4.5 (77,2%) o GPT 5.1 Codex Max (77,9%) queda por debajo en resolución de issues, pero compite con un tamaño mucho menor y con posibilidad de despliegue local.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo de código, puede reproducir sesgos presentes en los repositorios de entrenamiento.
- Riesgo de alucinación: como todo LLM, puede inventar APIs, funciones o rutas de archivo inexistentes; en tareas agénticas esto puede traducirse en parches incorrectos, por lo que se recomienda verificación automática (tests, linters) antes de aplicar cambios.
- Limitaciones de idioma: no se especifican los idiomas soportados; la model card está orientada a tareas de código y no garantiza calidad en conversación multilingüe.
- Licencia: "other", no estándar de Mistral AI; es imprescindible revisar los términos antes de uso comercial. La réplica alojada por iegrw no es oficial y no aporta garantías adicionales.
- Contexto: aunque la ventana es de 256k tokens, el rendimiento puede degradarse en contextos muy largos y el coste de KV cache es elevado en despliegue local.
- Distribución: el repositorio consultado tiene 0 descargas y 0 likes, es una copia no oficial; para producción conviene usar el repositorio oficial de Mistral AI o su API.
- Formato FP8: requiere hardware con soporte FP8 (H100/H200 o posterior) para un rendimiento óptimo; en GPUs sin FP8 nativo la inferencia será más lenta o requerirá conversión.

## Enlaces

- Repositorio consultado: https://huggingface.co/iegrw/Devstral-2-123B-Instruct-2512
- Mistral Vibe (CLI): https://github.com/mistralai/mistral-vibe
- Cline: https://github.com/cline/cline
- Kilo Code: https://github.com/Kilo-Org/kilocode
- Claude Code: https://github.com/anthropics/claude-code
- OpenHands: https://github.com/All-Hands-AI/OpenHands/tree/main
- SWE Agent: https://github.com/SWE-agent/SWE-agent
- vLLM: https://github.com/vllm-project/vllm
- SGLang: https://github.com/sgl-project/sglang
- transformers: https://github.com/huggingface/transformers
- llama.cpp: https://github.com/ggml-org/llama.cpp
- GGUF Unsloth: https://huggingface.co/unsloth/Devstral-2-123B-Instruct-2512-GGUF
- GGUF Bartowski: https://huggingface.co/bartowski/mistralai_Devstral-2-123B-Instruct-2512-GGUF
- Politica de privacidad de Mistral: https://mistral.ai/terms/
- Contacto empresarial de Mistral: https://mistral.ai/contact
