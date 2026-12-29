# ggufvault/LFM2.5-350M-GGUF

## Resumen

LFM2.5-350M-GGUF es la conversión a formato GGUF del modelo LFM2.5-350M desarrollado por LiquidAI, publicada por ggufvault. Se trata de un modelo de generación de texto de 354 millones de parámetros, pensado para despliegue en el borde (edge) y en entornos con recursos limitados, con una ventana de contexto de hasta 128.000 tokens. La familia LFM2.5 de LiquidAI se caracteriza por su orientación a dispositivos y a inferencia eficiente, y esta versión cuantizada facilita su ejecución local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo resuelve el problema de disponer de un asistente conversacional multilingüe y con soporte de llamadas a herramientas en hardware modesto. Incluye una plantilla de chat ChatML compatible con modo thinking y una plantilla de herramientas basada en etiquetas `tool_call`, lo que lo hace adecuado para integraciones agénticas ligeras. Su relevancia actual radica en que, con solo 354M de parámetros, compite en benchmarks de instrucción y de llamada a herramientas con modelos de hasta 800M de parámetros o de tamaño similar de otras familias (Granite 4.0, Qwen3.5-0.8B, Gemma 3 1B).

La arquitectura declarada es `Lfm2ForCausalLM`, con 354.483.968 parámetros según los metadatos del Hub, y licencia "other". Esta ficha describe la edición GGUF estática (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generada con llama.cpp; existe además una edición separada con cuantizaciones iMatrix (IQ4_NL, IQ4_XS, IQ3_M, etc.) publicada por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm2ForCausalLM |
| Parametros totales | 354.483.968 (354M) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 128.000 tokens (la insignia indica 125K; la ficha del modelo indica 128.000) |
| Tipos de cuantizacion | GGUF estáticas: Q8_0, Q6_K, Q5_K_M, Q4_K_M (la edición i1 incluye IQ4_NL, IQ4_XS, IQ3_M) |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es |
| Licencia | other |
| Formato de pesos | GGUF (con tokenizer.chat_template Jinja2 embebida) |

## Arquitectura y entrenamiento

El modelo base es LiquidAI/LFM2.5-350M, cuyos pesos se construyen sobre la clase `Lfm2ForCausalLM`. La información disponible no detalla la estructura interna exacta (tipo de mezcla de capas, número de capas, dimensión o mecanismo de atención), por lo que no se puede confirmar si incorpora atención lineal u otras innovaciones concretas. La ventana de contexto máxima es de 128.000 tokens, lo que permite mantener conversaciones o documentos largos en un modelo de tamaño muy reducido.

Este repositorio es una conversión cuantizada mediante llama.cpp con calibración estática K-Quant. El corpus de calibración empleado es "bartowski_v6", descrito como una mezcla híbrida de chat, herramientas, código y cadena de razonamiento, compuesta por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. La model card no describe los datos de entrenamiento originales del modelo, ni si hubo RLHF, DPO u otras etapas de ajuste. La plantilla de chat embebida es ChatML (estilo Qwen, "thinking-ready") y la model card menciona etiquetas think para modo de razonamiento.

## Capacidades

- Generación de texto conversacional multilingüe en ocho idiomas (inglés, árabe, chino, francés, alemán, japonés, coreano y español).
- Soporte de llamadas a herramientas y funciones mediante plantilla específica con etiquetas `tool_call`, incluyendo bloque `<tools>` en el mensaje de sistema.
- Instrucciones en modo de razonamiento ("thinking-ready") y un parámetro `preserve_thinking` en la plantilla Jinja2.
- Razonamiento matemático básico y de sentido común, evaluado con GPQA Diamond, MMLU-Pro y tareas de seguimiento de instrucciones.
- Evaluaciones de agentes y use tools reflejadas en benchmarks tipo BFCLv3, BFCLv4 y τ²-Bench (Telecom, Retail), lo que indica soporte para flujos de varias llamadas.
- Generación de código y respuestas de formato estructurado (JSON/tool call) según el corpus de calibración.
- No se declara visión, audio ni capacidades multimodales.

## Casos de uso

- Asistente conversacional local en dispositivos de borde: puede ejecutarse en CPU o en GPU de consumo con cuantizaciones Q4_K_M/Q5_K_M y mantener conversaciones multi-turno con hasta 128K tokens de contexto.
- Agente ligero con llamadas a herramientas: la plantilla `tool_call` permite integrar el modelo en pipelines donde debe invocar funciones externas (búsqueda, calculadora, API REST) sin un backend pesado.
- Clasificación y etiquetado de texto en ocho idiomas en entornos sin acceso a la nube, aprovechando su reducido tamaño y su soporte multilingüe.
- Generación de código asistida dentro de editores o terminales locales (por ejemplo vía Ollama o LM Studio), para autocompletar fragmentos o explicar errores sencillos.
- Análisis de documentos largos (hasta 128K tokens) en local para resumen y extracción de información, con la limitación de que un modelo de 354M puede perder precisión en contextos muy extensos.
- Sistemas de atención al cliente con preguntas frecuentes y enrutamiento, donde el modelo decide qué herramienta o base de conocimiento consultar mediante function calling.
- Prototipado e investigación: permite experimentar con técnicas de cuantización, plantillas de chat y evaluación de agentes en un modelo pequeño antes de escalar a modelos mayores.
- Inferencia en navegador o en aplicaciones de escritorio mediante llama.cpp/WebGPU o similares, para utilidades como resumen, reescritura y chatbots sin servidor.

## Benchmarks y rendimiento

Los valores siguientes son los del modelo base (antes de cuantizar), copiados por el autor de la model card desde LiquidAI/LFM2.5-350M.

| Modelo | GPQA Diamond | MMLU-Pro | IFEval | IFBench | Multi-IF |
|---|---|---|---|---|---|
| LFM2.5-350M | 30,64 | 20,01 | 76,96 | 40,69 | 44,92 |
| LFM2-350M | 27,58 | 19,29 | 64,96 | 18,20 | 32,92 |
| Granite 4.0-H-350M | 22,32 | 13,14 | 61,27 | 17,22 | 28,70 |
| Granite 4.0-350M | 25,91 | 12,84 | 53,48 | 15,98 | 24,21 |
| Qwen3.5-0.8B (Instruct) | 27,41 | 37,42 | 59,94 | 22,87 | 41,68 |
| Qwen3.5-0.8B (Thinking) | 19,29 | no disponible | 32,93 | 22,00 | 26,44 |
| Gemma 3 1B IT | 23,89 | 14,04 | 63,49 | 20,33 | 44,25 |

| Modelo | CaseReportBench | BFCLv3 | BFCLv4 | τ²-Bench Telecom | τ²-Bench Retail |
|---|---|---|---|---|---|
| LFM2.5-350M | 32,45 | 44,11 | 21,86 | 18,86 | 17,84 |
| LFM2-350M | 11,67 | 22,95 | 12,29 | 10,82 | 5,56 |
| Granite 4.0-H-350M | 12,44 | 43,07 | 13,28 | 13,74 | 6,14 |
| Granite 4.0-350M | 0,84 | 39,58 | 13,73 | 2,92 | 6,14 |
| Qwen3.5-0.8B (Instruct) | 13,83 | 35,08 | 18,70 | 12,57 | 6,14 |
| Qwen3.5-0.8B (Thinking) | 0,39 | 39,64 | 25,39 | 14,33 | 7,02 |
| Gemma 3 1B IT | 2,28 | 16,61 | 7,17 | 9,36 | 6,43 |

No se publican benchmarks específicos de las versiones cuantizadas; los valores anteriores corresponden al modelo base antes del proceso de cuantización.

## Requisitos de hardware

- VRAM estimada: en Q4_K_M aproximadamente 0,2-0,25 GB de pesos; Q5_K_M en torno a 0,25-0,3 GB; Q6_K alrededor de 0,3-0,35 GB; Q8_0 aproximadamente 0,4 GB. Debe sumarse el espacio de contexto (KV cache), que crece de forma lineal con la longitud de contexto elegida.
- Con 128K tokens de contexto, la memoria del KV cache puede superar ampliamente el tamaño de los pesos; en modelos de este tamaño conviene limitar el contexto a varios miles de tokens en hardware de consumo.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM puede ejecutar el modelo con contexto moderado; RTX 3060, RTX 4060 o superiores son suficientes. En servidores, A100/H100 son innecesarias salvo para servir muchas peticiones concurrentes.
- Cabe en GPU de consumo y también en CPU: puede ejecutarse en Raspberry Pi o portátiles sin GPU dedicada con Q4_K_M y contextos modestos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; la plantilla Jinja2 requiere `--jinja` en llama.cpp para usar la plantilla completa de herramientas.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera inferencia muy rápida en CPU (decenas de tokens por segundo en hardware moderno), pero el dato no está publicado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Fortaleza destacada según benchmarks |
|---|---|---|---|---|
| LFM2.5-350M | 354M | 128K | other | Mejor IFEval (76,96), BFCLv3 (44,11) y benchmarks agénticos entre los modelos de ~350M |
| LFM2-350M | 350M aprox. | no disponible | no disponible (LiquidAI) | Generación anterior, sensiblemente peor en herramientas y seguimiento de instrucciones |
| Granite 4.0-H-350M | ~350M | no disponible | no disponible | Comparable en BFCLv3 (43,07), inferior en IFEval y agénticos |
| Qwen3.5-0.8B (Instruct) | ~800M | no disponible | no disponible | Mejor MMLU-Pro (37,42), más parámetros y mayor huella de memoria |
| Gemma 3 1B IT | ~1B | no disponible | no disponible | Mayor tamaño, mejor Multi-IF (44,25), resultados de herramientas inferiores |

## Limitaciones y advertencias

- Licencia "other": debe revisarse el texto de la licencia de LiquidAI para confirmar las condiciones de uso comercial y redistribución antes de llevarlo a producción.
- Tamaño reducido (354M): MMLU-Pro de 20,01 y GPQA Diamond de 30,64 indican conocimiento general y razonamiento limitados; es esperable una tasa alta de alucinación en preguntas factuales.
- El contexto declarado de 128K no garantiza buena recuperación en ventanas muy extensas; con pocos parámetros, la atención sobre contextos largos tiende a degradarse.
- Soporte multilingüe declarado en ocho idiomas, pero no se aportan benchmarks por idioma; el rendimiento fuera del inglés (incluido el español) puede ser inferior.
- El rendimiento real en las cuantizaciones Q4_K_M y menores no está medido; puede haber pérdida de precisión frente al modelo base, especialmente en tareas de tool calling y formato estructurado.
- No apto para tareas de alta precisión (cálculo complejo, código avanzado, análisis legal o médico) sin verificación humana.
- Las etiquetas de razonamiento pueden no cerrarse correctamente en casos complejos; conviene validar el parseo de respuestas en producción.
- El repositorio pertenece a un tercero (ggufvault) no afiliado a LiquidAI; la trazabilidad de la cuantización depende de la información de la model card.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/LFM2.5-350M-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Modelo base upstream: https://huggingface.co/LiquidAI/LFM2.5-350M-Base
- Edición iMatrix: https://huggingface.co/ggufvault/LFM2.5-350M-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
