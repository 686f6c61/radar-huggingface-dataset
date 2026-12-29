# ggufvault/Qwen3-4B-Thinking-2507-heretic-i1-GGUF

## Resumen
`ggufvault/Qwen3-4B-Thinking-2507-heretic-i1-GGUF` es el repositorio de cuantizaciones GGUF en formato IQ4_XS del modelo `heretic-org/Qwen3-4B-Thinking-2507-heretic`, una variante «abliterated» (sin censura) del Qwen3-4B-Thinking-2507 de Qwen. El modelo base tiene 4.022.468.096 parámetros (4,02 B), arquitectura Qwen3ForCausalLM y una ventana de contexto declarada de 262.144 tokens.

La relevancia práctica de este repositorio es que permite ejecutar el modelo en local con llama.cpp, Ollama, LM Studio o Jan: la cuantización IQ4_XS con protección de tensores de salida y embeddings en Q8_0 reduce el tamaño a un total de 2,4 GB, apto para GPU de consumo y CPU. La calibración se hizo con un corpus híbrido (chat, uso de herramientas, código y razonamiento), orientado a preservar la calidad en el rango de cuantización 4 bits.

La licencia declarada es Apache 2.0. El autor del repositorio es ggufvault, que actúa como cuantizador, no como creador del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer denso) |
| Parametros totales | 4,02 B (4.022.468.096) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (256 K) |
| Tipos de cuantizacion | IQ4_XS (edición i1-GGUF con iMatrix); Q8_0, Q6_K, Q5_K_M y Q4_K_M en el repositorio gemelo |
| Idiomas soportados | No disponible (la model card no detalla la lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (también disponible el modelo base en safetensors/transformers) |

## Arquitectura y entrenamiento
Arquitectura transformer causal densa (`Qwen3ForCausalLM`) de 4,02 B de parámetros, con plantilla de chat ChatML compatible con modo pensamiento (etiquetas think) y soporte para bloques de llamada a herramientas `<tool_call>`. No es un modelo MoE: todos los parámetros participan en cada decodificación.

El propio autor del repositorio no entrenó el modelo, sino que cuantizó el modelo base. La cuantización se realizó con llama.cpp usando imatrix (perfil `kaggle_27b_q8`, corpus de referencia `bartowski_v6`) y un corpus de calibración híbrido compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`: combina chat multiturno, function/tool calling, razonamiento matemático y fragmentos de código. Se protegen los tensores de salida y de embedding en Q8_0. Los detalles de entrenamiento original del Qwen3-4B-Thinking-2507 (tokens, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades
- Generación de texto conversacional con plantilla ChatML y modo pensamiento (etiquetas think).
- Razonamiento matemático de cadena de pensamiento, con métricas publicadas en AIME25 (81,3) y HMMT25 (55,5) para el modelo base sin cuantizar.
- Programación: resolución de problemas de código (LiveCodeBench v6: 55,2 en el modelo base).
- Tool calling / function calling con el esquema `<tools>` y `<tool_call>` definido en la plantilla Jinja2.
- Uso en agentes y razonamiento multi-paso (se observa el campo `multi_step_tool` en la plantilla Jinja).
- Conversación multiturno con memoria de ventana hasta 262.144 tokens.
- Capacidad de salida con menos rechazos por contenido sensible, al ser una variante abliterated.
- Modo de contexto largo (context window de 256 K tokens), aunque no hay datos sobre degradación de calidad efectiva en esa longitud.

## Casos de uso
- Asistente local sin conexión: ejecutado con Ollama o llama.cpp sobre una GPU de consumo, el modelo puede gestionar conversaciones multiturno con contexto largo (hasta 256 K tokens) sin servidor externo, útil en entornos con privacidad de datos.
- Generación de código en pipelines internos: el modelo funciona como generador de parches o autocompletado dentro de un IDE local (Continue, LM Studio) gracias a la cuantización de 2,4 GB y al soporte de chat templates de código.
- Agentes de automatización con tool calling: su plantilla ChatML incluye `# Tools` y `<tool_call>`, lo que permite integrarlo en frameworks de agentes locales que ejecutan funciones (leer archivos, consultar APIs) con formato JSON.
- Aplicaciones de escritorio con LM Studio o Jan: usuarios finales pueden cargar el GGUF IQ4_XS sin configurar Python ni dependencias, reduciendo la fricción de despliegue.
- Razonamiento matemático offline: para búsqueda de soluciones o resúmenes de problemas en escenarios sensibles (educación, investigación), el modelo base obtiene 81,3 en AIME25, y la cuantización i1 busca conservar esa capacidad en un tamaño reducido.
- Base para aplicaciones de escritura creativa: el benchmark Creative Writing v3 del modelo base (75,6) y el contexto largo permiten generar capítulos o documentos extensos manteniendo coherencia.
- Despliegue en dispositivos con GPU de 6-8 GB o CPU: permite que equipos sin acceso a un clúster puedan ejecutar un modelo de 4 B con cuantización de 4 bits para prototipado e investigación.

## Benchmarks y rendimiento
Los datos publicados en la model card corresponden al modelo base sin cuantizar (`Qwen/Qwen3-4B-Thinking-2507`). No se han publicado resultados de benchmarks del GGUF cuantizado en la información disponible. Tabla de referencia del modelo base:

| Benchmark | Qwen3-30B-A3B Thinking | Qwen3-4B Thinking | Qwen3-4B-Thinking-2507 |
|---|---|---|---|
| MMLU-Pro (Knowledge) | 78,5 | 70,4 | 74,0 |
| MMLU-Redux | 89,5 | 83,7 | 86,1 |
| GPQA | 65,8 | 55,9 | 65,8 |
| SuperGPQA | 51,8 | 42,7 | 47,8 |
| AIME25 (Reasoning) | 70,9 | 65,6 | 81,3 |
| HMMT25 | 49,8 | 42,1 | 55,5 |
| LiveBench 20241125 | 74,3 | 63,6 | 71,8 |
| LiveCodeBench v6 (25.02-25.05, Coding) | 57,4 | 48,4 | 55,2 |
| CFEval | 1940 | 1671 | 1852 |
| OJBench | 20,7 | 16,1 | 17,9 |
| IFEval (Alignment) | 86,5 | 81,9 | 87,4 |
| Arena-Hard v2 | 36,3 | 13,7 | 34,9 |
| Creative Writing v3 | 79,1 | 61,1 | 75,6 |
| WritingBench | 77,0 | 73,5 | 83,3 |
| BFCL-v3 (Agent) | 69,1 | 65,9 | 71,2 |
| TAU1-Retail | 61,7 | 33,9 | 66,1 |
| TAU1-Airline | 32,0 | 32,0 | 48,0 |
| TAU2-Retail | 34,2 | 38,6 | 53,5 |
| TAU2-Airline | 36,0 | 28,0 | 58,0 |

## Requisitos de hardware
- VRAM estimada: alrededor de 2,4-3 GB para el archivo IQ4_XS de 2,4 GB (más los KV cache correspondientes al contexto usado; con 256 K tokens el KV cache puede crecer varios GB).
- GPU recomendadas: RTX 3060 6 GB, RTX 4060 8 GB, RTX 4090 24 GB, A100, H100; también funciona en Apple Silicon (Metal) y en CPU.
- Cabe en GPU de consumo: sí, en la mayoría de GPU con 6 GB o más de VRAM. En GPU de 4 GB podría no caber si se usa contexto muy largo.
- Despliegues compatibles: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio indica `--jinja` para la plantilla. No aparece mención explícita a vLLM o TGI en el repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este repositorio (GGUF IQ4_XS de Qwen3-4B-Thinking-2507-heretic) | 4,02 B | 262.144 tokens | Apache 2.0 | GGUF en Hugging Face; carga en llama.cpp, Ollama y LM Studio |
| Qwen/Qwen3-4B-Thinking-2507 | 4,02 B | 262.144 tokens (según el modelo base) | Apache 2.0 | Safetensors en HF; modelo sin variante abliterated |
| `ggufvault/Qwen3-4B-Thinking-2507-heretic-GGUF` (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | 4,02 B | 262.144 tokens | Apache 2.0 | GGUF; mayor tamaño que IQ4_XS (2,4 GB) |
| Qwen3-30B-A3B Thinking | 30 B (MoE) | No disponible | Apache 2.0 (según el modelo base) | Reference solo para comparativa de benchmarks; requiere hardware considerablemente mayor |

## Limitaciones y advertencias
- El modelo es una variante «abliterated» / «uncensored»: su alineación de seguridad está debilitada y puede generar contenido sensible o inapropiado. No es recomendable para producción orientada a usuarios finales sin filtros adicionales.
- Riesgo de alucinación propio de modelos de 4 B, mayor que en modelos más grandes; los benchmarks de razonamiento son del modelo base y la cuantización puede reducir aún más la precisión.
- La cuantización IQ4_XS es no lineal y de 4 bits: introduce pérdidas de calidad respecto al modelo original en tareas de precisión (matemáticas, código); no hay datos publicados sobre esas pérdidas.
- La longitud de contexto declarada (256 K) no está validada en benchmarks de esta cuantización; con ventanas grandes el consumo de memoria y la latencia pueden crecer de forma significativa.
- La model card no lista los idiomas soportados; no se debe asumir cobertura multilingüe sin prueba previa.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo base tiene la marca «heretic»; verificar política de uso y términos de Qwen antes de desplegar.
- La plantilla Jinja requiere `--jinja` en llama.cpp para tool calling correcto; sin ello, el formato de llamadas a herramientas puede no funcionar.
- El repositorio tiene 0 «likes» y 1.184 descargas: los datos de la comunidad son escasos y no hay auditoría pública de la cuantización.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3-4B-Thinking-2507-heretic-i1-GGUF
- Modelo base (variante heretic): https://huggingface.co/heretic-org/Qwen3-4B-Thinking-2507-heretic
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Repositorio GGUF cuantizado K-quants: https://huggingface.co/ggufvault/Qwen3-4B-Thinking-2507-heretic-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del cuantizador: https://huggingface.co/ggufvault
