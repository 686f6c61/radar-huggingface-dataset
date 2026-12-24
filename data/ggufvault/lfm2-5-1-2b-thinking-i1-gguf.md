# ggufvault/LFM2.5-1.2B-Thinking-i1-GGUF

## Resumen
LFM2.5-1.2B-Thinking-i1-GGUF es una reedición cuantizada del modelo LiquidAI/LFM2.5-1.2B-Thinking realizada por GGUFVault. Se trata de un modelo conversacional de 1,17B parámetros derivado de la familia LFM2.5 de LiquidAI, especializado en razonamiento (thinking) y distribuido en formato GGUF para ejecución local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

La relevancia de esta ficha radica en el enfoque en despliegue edge: un modelo pequeño (1,17B) con ventana de contexto de 128.000 tokens, cuantizaciones no lineales compactas (IQ4_NL, IQ4_XS, IQ3_M) y plantilla ChatML compatible con modos de razonamiento. El repositorio incluye cuantizaciones iMatrix con protección de tensores de salida/embedding en Q8_0, calibradas sobre una mezcla de chat, tool calling, código y chain-of-thought.

Esta versión GGUF mantiene los pesos cuantizados del modelo original y añade utilidades de despliegue local; no incorpora entrenamiento adicional propio, sino conversión de pesos. La licencia es "other" y la información pública sobre condiciones comerciales debe consultarse en el repositorio del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm2ForCausalLM (transformer causal; familia LFM2.5) |
| Parametros totales | 1.170.340.608 (1,17B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M; tensores de salida/embedding protegidos en Q8_0 |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es |
| Licencia | other |
| Formato de pesos | GGUF (también referenciado como library_name: transformers en metadatos Hub) |

## Arquitectura y entrenamiento
La arquitectura base es Lfm2ForCausalLM, un transformer causal de la familia LFM2.5 de LiquidAI, con 1,17B parámetros en total y ventana de contexto de 128.000 tokens. El modelo original está orientado a modo thinking, con plantilla de conversación ChatML (Qwen / thinking-ready) e invocación mediante etiquetas think en el prompt. La cuantización aquí presentada es una conversión iMatrix (i1-GGUF) realizada por GGUFVault, no un reentrenamiento.

La calibración de las cuantizaciones usa el corpus bartowski_v6, descrito como GGUFVault v6 Hybrid (Chat + Tool + Code + CoT), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. El perfil de cuantización aplica protección de tensores (sota_protect) con salida/embedding en Q8_0. No se han publicado en la información disponible datos sobre número de tokens de entrenamiento, composición exacta del dataset ni uso de RLHF/DPO en el modelo base.

## Capacidades
- Generación de texto y conversaciones multi-turno con plantilla ChatML.
- Modo thinking con razonamiento explícito (etiquetas think en el formato de prompt).
- Razonamiento matemático y chain-of-thought (calibración incluye gsm8k).
- Generación de código y asistencia sobre instrucciones de programación (calibración con python_code_instructions_18k_alpaca).
- Tool calling / function calling: el formato de prompt incluye soporte de herramientas; se referencia benchmark BFCLv3.
- Capacidades multilingües en 8 idiomas: inglés, árabe, chino, francés, alemán, japonés, coreano y español.
- Contexto largo de 128.000 tokens para documentos y diálogos extensos.
- Compatibilidad con runtimes de inferencia local: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso
- Atención al cliente en dispositivo: el modelo gestiona conversaciones multi-turno con hasta 128.000 tokens de contexto, adecuado para historiales extensos y FAQs; su tamaño de 1,17B permite ejecución en CPU o GPU modesta.
- Asistentes de razonamiento en edge: el modo thinking permite resolver tareas de lógica y matemáticas (calibrado con GSM8K) en portátiles, mini-PC o dispositivos embebidos sin conexión a la nube.
- Generación de código asistida en local: con calibración sobre instrucciones de código Python, puede integrarse en editores o scripts de revisión para autocompletado y explicación de código en entornos sin acceso externo.
- Automatización con tool calling: el formato ChatML incluye soporte de llamadas a funciones (BFCLv3), lo que permite construir agentes que consulten APIs o ejecuten herramientas en entornos controlados.
- Procesamiento de documentos largos: con 128.000 tokens de contexto puede resumir informes extensos, extraer cláusulas de contratos o responder preguntas sobre documentación técnica en una sola pasada.
- Chatbot multilingüe para soporte regional: soporte para español, francés, alemán, árabe, chino, japonés y coreano, útil en despliegues de asistencia multilingüe en local.
- Prototipado de agentes multi-paso: combinando modo thinking y tool calling, puede prototiparse razonamiento multi-paso en entornos de investigación con Ollama o LM Studio.
- Evaluación de cuantizaciones: los ficheros IQ4_NL, IQ4_XS e IQ3_M permiten probar el compromiso calidad/latencia en pipelines de inferencia local.

## Benchmarks y rendimiento
Resultados del modelo base (copiados de LiquidAI/LFM2.5-1.2B-Thinking, cifras previas a cuantización):

| Modelo | GPQA Diamond | MMLU-Pro | IFEval | IFBench | Multi-IF | GSM8K | MATH-500 | AIME25 | BFCLv3 |
|---|---|---|---|---|---|---|---|---|---|
| LFM2.5-1.2B-Thinking | 37,86 (±0,83) | 49,65 (±0,18) | 88,42 (±0,35) | 44,85 (±0,73) | 69,33 (±0,09) | 85,60 (±0,00) | 87,96 (±0,72) | 31,73 (±1,81) | 56,97 (±0,30) |
| Qwen3-1.7B (thinking mode) | 36,93 (±2,07) | 56,68 (±1,29) | 71,65 (±0,13) | 25,88 (±0,30) | 60,33 (±0,02) | 85,60 (±1,13) | 81,92 (±2,99) | 36,27 (±1,24) | 55,41 (±0,04) |
| LFM2.5-1.2B-Instruct | 38,89 | 44,35 | 86,23 | 47,33 | 60,98 | 64,52 | 63,20 | 14,00 | 49,12 |
| Qwen3-1.7B (instruct mode) | 34,85 | 42,91 | 73,68 | 21,33 | 56,48 | 33,66 | 70,40 | 9,33 | 46,30 |
| Granite-4.0-H-1B | 24,34 | 27,64 | 80,08 | 24,93 | 47,56 | 69,60 | 47,20 | 1 | 50,69 |
| Granite-4.0-1B | 24,24 | 33,53 | 79,61 | 21 | 43,65 | 73,42 | 44,80 | 3,33 | 52,43 |
| Gemma 3 1B IT | 24,24 | 14,04 | 63,25 | 20,47 | 44,31 | 42,15 | 45,20 | 1 | 16,64 |
| Llama 3.2 1B Instruct | 16,57 | 20,80 | 52,37 | 15,93 | 30,16 | 39,04 | 23,40 | 0,33 | 21,44 |

No se han publicado resultados de benchmarks específicos para esta versión cuantizada i1-GGUF. Las cifras anteriores corresponden al modelo base previo a cuantización.

## Requisitos de hardware
- VRAM estimada para inferencia: para 1,17B parámetros en IQ4_XS/IQ4_NL se puede estimar el rango de ~0,7-1,0 GB de pesos; en IQ3_M ligeramente por debajo; en Q8_0 alrededor de 1,3 GB. Son estimaciones que dependen de metadatos, KV cache y contexto. No se han publicado cifras exactas en la información disponible.
- GPU recomendadas: modelos consumer como RTX 3060 (12 GB), RTX 4060/4090, o GPU integradas modernas y Apple Silicon son suficientes para una carga holgada; en entornos servidor, A100/H100 no son necesarias y estarían sobre«provisionadas» para este tamaño.
- Cabe en GPU de consumo: sí, con gran margen; incluso en GPU de 4-6 GB y en CPU (modo GGUF con llama.cpp) mediante cuantizaciones IQ.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (indicados en la model card). Compatible con endpoints y plantilla `--jinja`.
- Latencia y throughput estimados: no se han publicado cifras concretas en la información disponible; la model card incluye una imagen de rendimiento de inferencia del modelo base sin números textuales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (GSM8K / IFEval) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Thinking (base) | 1,17B | 128K | 85,60 / 88,42 | other | Hugging Face |
| LFM2.5-1.2B-Thinking-i1-GGUF (esta versión) | 1,17B | 128K | Heredado del base; sin benchmark propio de la cuantización | other | Hugging Face (GGUF) |
| Qwen3-1.7B (thinking mode) | 1,7B (aprox.) | no disponible en la información | 85,60 / 71,65 | no disponible en la información | Hugging Face |
| Granite-4.0-1B | 1B (aprox.) | no disponible en la información | 73,42 / 79,61 | no disponible en la información | Hugging Face |
| Gemma 3 1B IT | 1B (aprox.) | no disponible en la información | 42,15 / 63,25 | no disponible en la información | Hugging Face |
| Llama 3.2 1B Instruct | 1B (aprox.) | no disponible en la información | 39,04 / 52,37 | no disponible en la información | Hugging Face |

La comparación de rendimiento se basa en las cifras publicadas en la model card del base (LFM2.5-1.2B-Thinking). Las cifras de contexto, licencia y disponibilidad de los alternativos no se han detallado en la información proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no se han documentado en la información disponible; el modelo base y la cuantización no describen auditorías de sesgo.
- Riesgo de alucinación: inherente a modelos de 1,17B; el modo thinking puede mitigar parcialmente, pero se recomienda validación en tareas críticas.
- Limitaciones de contexto e idioma: el contexto máximo es 128.000 tokens, pero la calidad multilingüe en idiomas no europeos (árabe, chino, japonés, coreano) no se ha cuantificado en la información proporcionada. La cuantización IQ3_M puede degradar más que IQ4_XS/IQ4_NL.
- Restricciones de licencia: la licencia es "other"; no quedan reflejadas en la información disponible las condiciones comerciales. Es necesario consultar los términos del repositorio LiquidAI/LFM2.5-1.2B-Thinking antes de uso en producción.
- Caveats para producción: la cuantización i1-GGUF no incluye benchmarks propios; las cifras publicadas corresponden al modelo base sin cuantizar. La plantilla ChatML/Qwen requiere manejo correcto de herramientas y etiquetas think; los runtimes deben soportar `--jinja`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la comunidad de validación aún no ha acumulado evidencia práctica.

## Enlaces
- Hugging Face (esta cuantización): https://huggingface.co/ggufvault/LFM2.5-1.2B-Thinking-i1-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking
- Modelo ascendente: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Base
- Cuantizaciones estáticas K-quants: https://huggingface.co/ggufvault/LFM2.5-1.2B-Thinking-GGUF
- Perfil GGUFVault: https://huggingface.co/ggufvault
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Recursos visuales del base: https://cdn-uploads.huggingface.co/production/uploads/61b8e2ba285851687028d395/KfNudLXnOZxAhlLp_1QVo.png y https://cdn-uploads.huggingface.co/production/uploads/61b8e2ba285851687028d395/4ODY8nGws22vICfcMTxNx.png
