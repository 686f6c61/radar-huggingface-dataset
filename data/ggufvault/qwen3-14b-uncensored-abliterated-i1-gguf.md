# ggufvault/Qwen3-14B-uncensored-abliterated-i1-GGUF

## Resumen

Qwen3-14B-uncensored-abliterated-i1-GGUF es un repositorio de cuantizaciones GGUF en formato iMatrix (i1-GGUF) generadas por ggufvault a partir del modelo base yyyy614/Qwen3-14B-uncensored-abliterated, una variante "abliterated" y sin censura del Qwen3-14B de Alibaba. El modelo conserva la arquitectura Qwen3ForCausalLM con 14.768.307.200 parámetros (aproximadamente 14,77B) y una ventana de contexto máxima de 40.960 tokens.

El interés de este repositorio es práctico: ofrece pesos cuantizados en formatos IQ4_NL e IQ4_XS con protección de tensores de salida y embedding en Q8_0, calibrados con un corpus híbrido (chat, tool calling, código y chain-of-thought) denominado bartowski_v6. Está pensado para despliegue local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con plantilla ChatML lista para modo thinking y function calling mediante etiquetas XML tool_call.

La relevancia actual radica en que permite ejecutar un modelo de 14,77B con contexto de 40K en hardware de consumo, a costa de asumir las implicaciones éticas y legales de un modelo "abliterated" (con las capas de rechazo suprimidas) y una licencia genérica "other" que exige revisar los términos del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal decoder-only) |
| Parámetros totales | 14.768.307.200 (~14,77B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantización | IQ4_NL, IQ4_XS (edición i1-GGUF con iMatrix); Q8_0, Q6_K, Q5_K_M, Q4_K_M disponibles en el repo hermano ggufvault/Qwen3-14B-uncensored-abliterated-GGUF |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (llama.cpp); plantilla Jinja2 ChatML embebida en tokenizer.chat_template |
| Modelo base | yyyy614/Qwen3-14B-uncensored-abliterated |
| Tamaño del repositorio | 36,1 GB |
| Pipeline | text-generation |
| Parámetros de muestreo por defecto | temperature=0.6, top_p=0.95, top_k=20 |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |

## Arquitectura y entrenamiento

La arquitectura subyacente es Qwen3ForCausalLM, un transformer causal decoder-only de la familia Qwen3 con 14,77B de parámetros y ventana de contexto de 40.960 tokens. La plantilla de chat es ChatML compatible con modo thinking y function calling, con formato de herramientas en etiquetas XML `<tools>` y `<tool_call>`, y separación de contenido de razonamiento mediante etiquetas think.

El proceso de cuantización emplea el método iMatrix (i1-GGUF) de llama.cpp con perfil de protección de tensores `sota_protect` y protección Q8_0 para los tensores de salida y embedding. La calibración se realizó con el corpus bartowski_v6 Hybrid (Chat + Tool + Code + CoT), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con parámetros `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibración). No se dispone de información sobre el entrenamiento original del modelo base ni sobre el proceso de "abliteration" aplicado por yyyy614.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML.
- Modo thinking (razonamiento explícito) con etiquetas think diferenciadas del contenido final.
- Soporte de tool calling y function calling mediante formato XML `<tools>` / `<tool_call>` con argumentos en JSON.
- Razonamiento multi-paso con soporte de múltiples llamadas a herramientas encadenadas (la plantilla Jinja2 gestiona `multi_step_tool`).
- Generación de código, calibrada específicamente con instrucciones de Python.
- Razonamiento matemático (corpus de calibración incluye GSM8K).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión y audio: no disponibles.
- Compatible con endpoints y runtimes de inferencia local (llama.cpp, Ollama, LM Studio, Jan, Open WebUI).

## Casos de uso

- Asistente conversacional local sin filtros: el modelo puede gestionar diálogos multi-turno con hasta 40.960 tokens de contexto, útil para prototipado de aplicaciones donde se requiere explorar respuestas sin rechazos automáticos y el entorno es controlado.
- Agente con tool calling en pipelines internos: la plantilla ChatML con formato `<tool_call>` permite integrarlo en orquestadores de agentes que encadenen llamadas a funciones (APIs REST, consultas SQL, búsqueda) con soporte de multi-step tool use.
- Generación de código en entornos de desarrollo locales: calibrado con instrucciones de Python, puede emplearse en asistentes de autocompletado o revisión de código en IDE mediante llama.cpp u Ollama, sin enviar datos a la nube.
- Razonamiento matemático asistido: el modo thinking y la calibración con GSM8K lo hacen adecuado para resolver problemas paso a paso en cuadernos de análisis o scripts de evaluación internos.
- Evaluación de seguridad y red-teaming: al tratarse de una variante abliterated, es útil como sujeto de estudio en investigaciones sobre comportamiento de modelos sin capas de rechazo, siempre en entornos aislados.
- Despliegue en estaciones de trabajo con GPU de consumo: las cuantizaciones IQ4_NL e IQ4_XS reducen el peso a un rango manejable para GPUs de 12-24 GB, permitiendo inferencia local de un modelo de 14,77B con contexto de 40K en aplicaciones de escritorio.
- Experimentación con plantillas y formatos de herramientas: la plantilla Jinja2 embebida con soporte de reasoning_content y tool_response sirve como referencia para implementar parsers de tool calling en proyectos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente documenta el corpus de calibración y los parámetros de cuantización, sin métricas de MMLU, HumanEval, GSM8K ni comparativas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia (14,77B en GGUF): aproximadamente 9-10 GB en IQ4_XS/IQ4_NL, 11-12 GB en Q4_K_M, 12-13 GB en Q5_K_M, 14-15 GB en Q6_K y 16-17 GB en Q8_0, más overhead de contexto KV cache (crece con los 40.960 tokens de ventana).
- GPU recomendadas: A100 40GB, H100 80GB o L40S para producción con contexto completo; RTX 4090 (24 GB) y RTX 3090 (24 GB) para uso intensivo local con contexto largo.
- GPU de consumo: cabe en RTX 4090/3090 con IQ4_XS o Q4_K_M y contexto moderado; en GPUs de 12 GB (RTX 3060 12GB, RTX 4070) es viable con IQ4_XS y contexto reducido; en 8 GB no cabe con calidad aceptable.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo hermano con K-quants estándar facilita compatibilidad con herramientas que no soportan IQ*.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Qwen3-14B-uncensored-abliterated-i1-GGUF | 14,77B | 40.960 | IQ4_NL, IQ4_XS (iMatrix) | other | Hugging Face (1.763 descargas) |
| ggufvault/Qwen3-14B-uncensored-abliterated-GGUF | 14,77B | 40.960 (según base) | Q8_0, Q6_K, Q5_K_M, Q4_K_M | other | Hugging Face (repo hermano) |
| yyyy614/Qwen3-14B-uncensored-abliterated | 14,77B | 40.960 (según base) | pesos originales (safetensors presumiblemente) | other | Hugging Face (modelo base) |
| Qwen3-14B oficial (Alibaba) | ~14,8B | 40.960 (según familia Qwen3) | múltiples | licencia Qwen | Hugging Face |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo "abliterated": las capas de rechazo han sido suprimidas, por lo que puede generar contenido dañino, ilegal o éticamente problemático sin las salvaguardas habituales. No es apto para aplicaciones orientadas al público sin filtros adicionales.
- Licencia "other": no se especifican los términos exactos; es obligatorio revisar la licencia del modelo base (yyyy614/Qwen3-14B-uncensored-abliterated) y la del Qwen3 original antes de cualquier uso comercial.
- Riesgo de alucinación inherente a modelos de 14B, agravado por la ausencia de benchmarks publicados que permitan calibrar expectativas.
- Idiomas soportados no documentados: no se garantiza un rendimiento multilingüe más allá del inglés y el chino habituales en la familia Qwen.
- La cuantización IQ4_NL/IQ4_XS introduce pérdida de precisión frente a los pesos originales; para tareas sensibles a la exactitud conviene usar Q6_K o Q8_0 del repo hermano.
- El contexto de 40.960 tokens exige KV cache considerable; en GPUs de consumo con cuantización agresiva puede ser necesario reducir la ventana efectiva.
- El repositorio tiene 0 likes y fecha de creación/actualización en diciembre de 2026 según los metadatos, lo que sugiere un proyecto reciente con poca validación comunitaria.
- No se documenta el proceso de abliteration ni su impacto en capacidades (código, matemáticas, tool calling), por lo que el rendimiento real puede degradarse respecto al Qwen3-14B original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3-14B-uncensored-abliterated-i1-GGUF
- Modelo base: https://huggingface.co/yyyy614/Qwen3-14B-uncensored-abliterated
- Repo hermano con K-quants estándar: https://huggingface.co/ggufvault/Qwen3-14B-uncensored-abliterated-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
