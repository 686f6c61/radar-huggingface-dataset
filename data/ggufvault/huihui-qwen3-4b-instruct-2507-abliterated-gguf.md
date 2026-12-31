# ggufvault/Huihui-Qwen3-4B-Instruct-2507-abliterated-GGUF

## Resumen

Huihui-Qwen3-4B-Instruct-2507-abliterated-GGUF es un paquete de cuantizaciones GGUF estáticas (Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp por el usuario ggufvault a partir del modelo huihui-ai/Huihui-Qwen3-4B-Instruct-2507-abliterated, una versión "abliterated" del Qwen3-4B-Instruct-2507 de Alibaba. El modelo original emplea la arquitectura Qwen3ForCausalLM con 4.022.468.096 parámetros y una ventana de contexto declarada de 262.144 tokens. La variante abliterated elimina las direcciones de rechazo del modelo original, reduciendo las negativas a peticiones que el modelo base filtraría.

El interés de este repositorio reside en que ofrece pesos listos para ejecución local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, sin necesidad de descargar el checkpoint en safetensors (el repo GGUF ocupa 9,0 GB frente al tamaño completo del modelo base). Las cuantizaciones se calibraron con una mezcla estratificada de chat, tool calling, código y razonamiento, denominada bartowski_v6. Con licencia Apache-2.0 y 2.081 descargas en el momento de redactar la ficha, el modelo es relevante para desarrolladores que necesiten un asistente conversacional ligero, sin censura y ejecutable en hardware de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parámetros totales | 4.022.468.096 (4,02B) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estáticas); iQuants (IQ4_NL, IQ4_XS, IQ3_M) en repo separado i1-GGUF |
| Idiomas soportados | no disponible (la model card no declara la lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), 4.125 caracteres, compatible con `--jinja` |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Parámetros de muestreo por defecto | temperature=0.7, top_p=0.8, top_k=20 |
| Corpus de calibración | bartowski_v6 (Bartowski calibration_datav5 + OpenHermes-2.5 + gsm8k + python_code_instructions_18k_alpaca) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso (Qwen3ForCausalLM) de 4,02B parámetros, derivado de Qwen3-4B-Instruct-2507. Sobre ese base, huihui-ai aplica una técnica de "abliteration" que elimina la dirección de activación asociada al rechazo, de modo que el modelo responde a peticiones que el Qwen3 original rechazaría. La model card del repositorio GGUF no detalla el proceso de ablación ni los datos de entrenamiento originales (número de tokens, composición del dataset, RLHF/DPO); solo reproduce la tabla de benchmarks del Qwen3-4B-Instruct-2507 pre-cuantización.

En esta ficha, el valor añadido de ggufvault es la cuantización: conversión estática K-Quant mediante llama.cpp con calibración multi-dominio (chat multi-turno, function calling, razonamiento matemático de tipo cadena de pensamiento y fragmentos de código). El repositorio incluye la plantilla Jinja2 embebida en `tokenizer.chat_template`, con soporte completo para tool calling mediante etiquetas XML `<tools>` y `<tool_call>`. Llama.cpp admite decodificación especulativa y offload parcial, aunque la model card no documenta configuraciones concretas.

## Capacidades

- Generación de texto, razonamiento de varios pasos y matemáticas (la tabla de benchmarks del base incluye AIME25, HMMT25 y ZebraLogic).
- Programación en múltiples lenguajes (LiveCodeBench v6, MultiPL-E, Aider-Polyglot).
- Tool calling / function calling mediante la plantilla ChatML con `<tools>` y `<tool_call>`.
- Uso en agentes y razonamiento multi-turno (benchmarks BFCL-v3, TAU1-Retail, TAU1-Airline, TAU2-Retail del base).
- Plantilla de chat "Thinking-Ready" heredada de Qwen3, con etiquetas think soportadas por el template.
- Capacidades multilingües: no disponibles (no se declara lista de idiomas).
- Modo "abliterated": responde a peticiones que el modelo original rechazaría.

## Casos de uso

- Asistente conversacional local en estación de trabajo: con Q4_K_M (~2,5 GB) se ejecuta en GPU de consumo y ofrece una ventana grande para conversaciones documentadas y multi-turno sin salir del equipo.
- Atención al cliente sobre corpus propios: la ventana de 262.144 tokens permite ingestar manuales y políticas extensas junto con el historial de la conversación, sin trocear en exceso.
- Generación de código en local: la plantilla admite bloques de código y el modelo base puntúa 35,1 en LiveCodeBench v6 y 76,8 en MultiPL-E, lo que es suficiente para autocompletar funciones y explicar código.
- Agentes con herramientas: la plantilla ChatML incluye soporte explícito de `<tools>` y `<tool_call>`, y el base obtiene 61,9 en BFCL-v3 y 40,4 en TAU2-Retail, útil para asistentes con funciones externas.
- Investigación en interpretabilidad y seguridad: la variante abliterated permite comparar respuestas frente al Qwen3-4B-Instruct-2507 canónico para estudiar direcciones de rechazo.
- Prototipado en entornos sin red: despliegue con Ollama o LM Studio, sin dependencia de API externa, adecuado para equipos que no pueden enviar datos a terceros.
- Evaluación de cuantizaciones: el repo incluye Q8_0, Q6_K, Q5_K_M y Q4_K_M, más iQuants en otro repositorio, útil para medir la degradación de calidad frente al tamaño de archivo.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son los del modelo base Qwen3-4B-Instruct-2507 (pre-cuantización). No hay mediciones propias del modelo cuantizado ni de la variante abliterated.

| Benchmark | GPT-4.1-nano-2025-04-14 | Qwen3-30B-A3B Non-Thinking | Qwen3-4B Non-Thinking | Qwen3-4B-Instruct-2507 |
|---|---|---|---|---|
| MMLU-Pro | 62,8 | 69,1 | 58,0 | 69,6 |
| MMLU-Redux | 80,2 | 84,1 | 77,3 | 84,2 |
| GPQA | 50,3 | 54,8 | 41,7 | 62,0 |
| SuperGPQA | 32,2 | 42,2 | 32,0 | 42,8 |
| AIME25 | 22,7 | 21,6 | 19,1 | 47,4 |
| HMMT25 | 9,7 | 12,0 | 12,1 | 31,0 |
| ZebraLogic | 14,8 | 33,2 | 35,2 | 80,2 |
| LiveBench 20241125 | 41,5 | 59,4 | 48,4 | 63,0 |
| LiveCodeBench v6 (25.02-25.05) | 31,5 | 29,0 | 26,4 | 35,1 |
| MultiPL-E | 76,3 | 74,6 | 66,6 | 76,8 |
| Aider-Polyglot | 9,8 | 24,4 | 13,8 | 12,9 |
| IFEval | 74,5 | 83,7 | 81,2 | 83,4 |
| Arena-Hard v2* | 15,9 | 24,8 | 9,5 | 43,4 |
| Creative Writing v3 | 72,7 | 68,1 | 53,6 | 83,5 |
| WritingBench | 66,9 | 72,2 | 68,5 | 83,4 |
| BFCL-v3 | 53,0 | 58,6 | 57,6 | 61,9 |
| TAU1-Retail | 23,5 | 38,3 | 24,3 | 48,7 |
| TAU1-Airline | 14,0 | 18,0 | 16,0 | 32,0 |
| TAU2-Retail | - | 31,6 | 28,1 | 40,4 |

Nota: los valores corresponden al checkpoint de Qwen. No se han publicado mediciones específicas para la variante abliterated ni para cada cuantización GGUF.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): Q8_0 ~4,3 GB; Q6_K ~3,3 GB; Q5_K_M ~2,9 GB; Q4_K_M ~2,5 GB. Añadir entre 1 y 2 GB para KV cache según la longitud de contexto; con contextos máximos de 262.144 tokens, el KV cache crece proporcionalmente y puede dominar el consumo.
- GPUs recomendadas: RTX 4090 (24 GB) o RTX 3090 para Q8_0 con contexto largo; RTX 4070/4080 o A10G/A40 para Q6_K y Q5_K_M; H100/A100 no son necesarias para un modelo de 4B, pero permiten contexto máximo sin cuantizar.
- GPU de consumo: cabe en RTX 3060 12 GB, RTX 4060 8 GB, RTX 4060 Ti 16 GB y Apple Silicon M1/M2/M3 con 8-16 GB de memoria unificada en Q4_K_M, incluso con contexto moderado.
- Opciones de despliegue: llama.cpp (cliente directo), Ollama, LM Studio, Jan, Open WebUI; conversión a vLLM y TGI posible a partir del checkpoint original en safetensors (huihui-ai/Huihui-Qwen3-4B-Instruct-2507-abliterated), no del GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.
- Repo completo: 9,0 GB, por lo que no es necesario descargar todos los cuantizados para usar uno solo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento base de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Huihui-Qwen3-4B-Instruct-2507-abliterated-GGUF | 4,02B | 262.144 | Benchmarks del Qwen3-4B-Instruct-2507 (tabla superior) | Apache-2.0 | GGUF en HF |
| huihui-ai/Huihui-Qwen3-4B-Instruct-2507-abliterated | 4,02B | 262.144 | no publicados | Apache-2.0 | Safetensors en HF |
| Qwen/Qwen3-4B-Instruct-2507 | 4,02B | 262.144 | MMLU-Pro 69,6; GPQA 62,0; LiveCodeBench v6 35,1 | Apache-2.0 | Safetensors en HF |
| Qwen3-30B-A3B (MoE, referencia) | 30B totales / 3B activos | 262.144 | MMLU-Pro 69,1; GPQA 54,8; BFCL-v3 58,6 | Apache-2.0 | Safetensors en HF |
| GPT-4.1-nano-2025-04-14 (propietario, referencia) | no disponible | no disponible | MMLU-Pro 62,8; GPQA 50,3; IFEval 74,5 | propietaria | API |

La comparativa se limita a los modelos referenciados en la tabla de la model card; no se dispone de una comparativa de cuantizaciones entre repositorios similares.

## Limitaciones y advertencias

- La variante abliterated elimina los mecanismos de rechazo del Qwen3 original; el modelo puede generar contenido que el base filtraría, lo que implica revisión humana obligatoria en producción y posible incumplimiento de políticas de uso en determinados contextos.
- Riesgo de alucinación: la model card no publica tasas de alucinación del modelo base ni de la variante abliterated; los benchmarks de razonamiento del base (AIME25 47,4; HMMT25 31,0) indican que sigue lejos de modelos de mayor tamaño en tareas complejas.
- Idiomas no declarados: no se especifica el conjunto de idiomas soportados; no hay garantía de calidad fuera del inglés y el chino, que son los habituales en la familia Qwen3.
- La ventana de 262.144 tokens requiere memoria proporcional al contexto; en GPU de consumo no es viable sin reducción de contexto, cuantización del KV cache o técnicas de offload.
- Los benchmarks publicados corresponden al modelo pre-cuantización y no miden la degradación introducida por Q4_K_M, Q5_K_M ni Q6_K; conviene validar en la propia tarea.
- No hay mediciones publicadas del efecto de la ablación sobre las métricas de desempeño ni sobre la calidad conversacional.
- Licencia Apache-2.0: permite uso comercial y redistribución; no obstante, la variante abliterated puede chocar con políticas de uso de los proveedores de servicios donde se despliegue.
- Los datos de descargas y likes son los del momento de la consulta y pueden variar; no se ha publicado una guía de versionado de cuantizaciones.

## Enlaces

- Repo GGUF: https://huggingface.co/ggufvault/Huihui-Qwen3-4B-Instruct-2507-abliterated-GGUF
- Variante iQuants: https://huggingface.co/ggufvault/Huihui-Qwen3-4B-Instruct-2507-abliterated-i1-GGUF
- Modelo base (abliterated): https://huggingface.co/huihui-ai/Huihui-Qwen3-4B-Instruct-2507-abliterated
- Modelo upstream original: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Proyecto llama.cpp: https://github.com/ggml-org/llama.cpp
