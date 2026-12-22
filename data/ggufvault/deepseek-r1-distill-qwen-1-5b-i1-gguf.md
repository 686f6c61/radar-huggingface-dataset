# ggufvault/DeepSeek-R1-Distill-Qwen-1.5B-i1-GGUF

## Resumen

`ggufvault/DeepSeek-R1-Distill-Qwen-1.5B-i1-GGUF` es una colección de pesos cuantizados en formato GGUF del modelo `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B`, generada por el usuario ggufvault con llama.cpp. El modelo base es un destilado de DeepSeek-R1 sobre la arquitectura Qwen2 (Qwen2ForCausalLM) con 1.777.088.000 parámetros (aproximadamente 1,78 B), orientado a generación de texto conversacional con razonamiento de tipo cadena de pensamiento mediante etiquetas think.

La relevancia de esta versión radica en que aplica cuantizaciones no lineales IQ (`IQ4_NL`, `IQ4_XS`, `IQ3_M`) calibradas con un corpus híbrido de chat, tool calling, código y CoT (`bartowski_v6`), protegiendo tensores de salida y embeddings en `Q8_0`. Esto permite ejecutar un modelo de razonamiento de 1,78 B en hardware de consumo con llama.cpp, Ollama, LM Studio, Jan u Open WebUI, manteniendo una ventana de contexto declarada de 131.072 tokens.

Se distribuye bajo licencia MIT y el repositorio ocupa 3,5 GB. Está pensado para desarrolladores que necesitan un modelo pequeño de razonamiento local, no para cargas de trabajo de frontera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 1.777.088.000 (aproximadamente 1,78 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (con proteccion de tensores de salida/embeddings en Q8_0) |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); el modelo base esta en safetensors |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), 2.090 caracteres, compatible con `--jinja` |
| Defaults de muestreo | temperature=0.6, top_p=0.95 |
| Corpus de calibracion | bartowski_v6 (Bartowski calibration_datav5.txt + teknium/OpenHermes-2.5 + openai/gsm8k + iamtarun/python_code_instructions_18k_alpaca) |
| Tamano del repositorio | 3,5 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Qwen2 (`Qwen2ForCausalLM`) con 1,78 B de parámetros. Se trata de un destilado de DeepSeek-R1: el conocimiento de razonamiento del modelo grande se transfiere a un modelo pequeño de Qwen2, que emite cadenas de pensamiento mediante etiquetas think antes de la respuesta final. La model card de esta versión cuantizada no detalla el número de tokens de entrenamiento, la composición del dataset original ni si hubo RLHF o DPO en el destilado; esa información corresponde a la model card del modelo base y no está incluida en la información disponible.

La innovación de esta publicación concreta es el proceso de cuantización: cuantizaciones IQ no lineales generadas con llama.cpp e iMatrix, calibradas con un corpus estratificado de cuatro dominios (chat multiturno, function/tool calling, matemáticas con CoT y código Python). Se aplica un perfil de protección de tensores (`sota_protect`) que mantiene en `Q8_0` los tensores de salida y de embedding, lo que reduce la degradación típica de las cuantizaciones agresivas de 3 y 4 bits. El repositorio también enlaza una variante separada con K-quants estáticos (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`).

## Capacidades

- Generación de texto conversacional multiturno con plantilla ChatML.
- Razonamiento explícito mediante cadena de pensamiento con etiquetas think, heredado del destilado de DeepSeek-R1.
- Resolución de problemas matemáticos y de lógica, con énfasis en el estilo CoT usado durante la calibración.
- Generación y edición de código, incluyendo fragmentos de Python (dominio presente en el corpus de calibración).
- Soporte de tool calling / function calling a nivel de plantilla y de datos de calibración; la model card no documenta una API de herramientas específica más allá de la plantilla ChatML.
- Uso en flujos agénticos de varios pasos, limitado por el tamaño del modelo y su tendencia a la alucinación.
- Capacidades multilingües: no disponible; la model card no declara idiomas soportados.
- No se declaran capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Asistente local de razonamiento en portátil: con cuantización IQ4_XS o IQ3_M el modelo cabe en 1-2 GB de VRAM/RAM y puede ejecutarse con Ollama o llama.cpp para resolver problemas matemáticos y de lógica paso a paso sin conexión a la nube.
- Prototipado de agentes con tool calling: la plantilla ChatML y los datos de calibración con function calling permiten probar pipelines de herramientas en local antes de migrar a un modelo mayor; útil para validar prompts y esquemas de herramientas.
- Generación de código en entornos con recursos limitados: puede integrarse en editores o scripts CLI (por ejemplo, mediante llama.cpp o LM Studio) para autocompletar o explicar fragmentos de Python, aunque no se recomienda como generador principal en producción.
- Educación y tutoría: el modo de razonamiento con etiquetas think hace visible el proceso de resolución, lo que resulta útil para explicar pasos intermedios en ejercicios de matemáticas o programación.
- Clasificación y extracción con contexto largo: la ventana declarada de 131.072 tokens permite procesar documentos extensos en tareas de resumen o extracción, siempre que se acepte la degradación de calidad propia de un modelo de 1,78 B.
- Evaluación de cuantizaciones: este repositorio sirve como banco de pruebas para comparar IQ3_M, IQ4_XS e IQ4_NL frente a los K-quants estáticos en tareas de CoT y código, midiendo la pérdida de fidelidad del razonamiento.
- Chat embebido en aplicaciones de escritorio: al ser GGUF y compatible con llama.cpp, Ollama y Open WebUI, se puede incrustar en aplicaciones locales sin dependencias de API externas.

## Benchmarks y rendimiento

La model card de esta versión cuantizada no publica resultados de benchmarks propios. Incluye, copiadas del modelo base, dos tablas de referencia: una comparativa de DeepSeek-R1 (671 B, MoE) frente a Claude-3.5-Sonnet, GPT-4o, DeepSeek V3 y OpenAI o1, y una segunda tabla de la que solo aparece el encabezado en la información disponible (columnas AIME 2024 pass@1, AIME 2024 cons@64, MATH-500 pass@1, GPQA Diamond pass@1, LiveCodeBench pass@1 y CodeForces rating), sin filas de datos.

Ninguna de esas cifras corresponde al modelo de 1,78 B ni a sus cuantizaciones; son referencias del modelo grande. Por tanto:

No se han publicado resultados de benchmarks del modelo destilado de 1,5 B ni de esta cuantización en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1,0-1,2 GB con IQ3_M, 1,2-1,5 GB con IQ4_XS e IQ4_NL, más overhead de contexto KV (crece con la longitud de contexto; con 128K tokens el KV cache puede superar con holgura el tamaño de los pesos).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM es suficiente para contexto moderado; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sin problema, aunque las GPU de datacenter están sobredimensionadas para 1,78 B.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más (GTX 1650 4 GB, RTX 3050, RTX 4060, etc.) y también en CPU con 2-4 GB de RAM libre.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; también es posible cargar el modelo base en transformers, pero esta publicación es específicamente GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-1.5B (i1-GGUF, esta ficha) | 1,78 B | 131.072 | MIT | GGUF (IQ3_M, IQ4_XS, IQ4_NL) | Cuantizacion iMatrix con proteccion Q8_0 |
| DeepSeek-R1-Distill-Qwen-1.5B (base) | 1,78 B | 131.072 | MIT | safetensors | Modelo de referencia sin cuantizar |
| DeepSeek-R1-Distill-Qwen-1.5B-GGUF (K-quants estáticos) | 1,78 B | 131.072 | MIT | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Publicado por el mismo autor, sin iMatrix |
| DeepSeek-R1-Distill-Qwen-7B | 7 B | 131.072 | MIT | safetensors / GGUF | Misma familia, mayor calidad con más recursos |

No se dispone de datos de rendimiento comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un destilado de un modelo entrenado principalmente con datos en inglés y chino, es esperable un sesgo hacia esos idiomas.
- Riesgo de alucinación: alto en un modelo de 1,78 B, especialmente en preguntas factuales y en cadenas de razonamiento largas; el modo think no garantiza corrección.
- Limitaciones de contexto e idioma: la ventana declarada es de 131.072 tokens, pero la calidad efectiva en contextos muy largos no está documentada para un modelo de este tamaño. No se declara lista de idiomas soportados; el rendimiento en castellano no está verificado.
- Restricciones de licencia: MIT, permite uso comercial con atribución y sin garantías; debe conservarse el aviso de copyright.
- Caveats para producción: las cuantizaciones IQ3_M e IQ4_XS introducen pérdida de precisión frente al modelo base, especialmente en tareas de razonamiento y código; la model card no aporta métricas de degradación. El modelo no está pensado para tareas críticas ni para sustituir a modelos de mayor tamaño.
- La fecha de creación del repositorio (2026-12-21) y el número de descargas (1.979) son metadatos del Hub; el autor no es el equipo de DeepSeek, sino un tercero que cuantiza, por lo que la trazabilidad del proceso de cuantización depende de la documentación del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/DeepSeek-R1-Distill-Qwen-1.5B-i1-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Variante con K-quants estáticos: https://huggingface.co/ggufvault/DeepSeek-R1-Distill-Qwen-1.5B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Imagen de benchmarks del modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B/resolve/main/figures/benchmark.jpg
