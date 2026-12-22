# ggufvault/Qwen3-4B-Thinking-2507-i1-GGUF

## Resumen

`ggufvault/Qwen3-4B-Thinking-2507-i1-GGUF` es un repositorio de cuantizaciones GGUF del modelo Qwen3-4B-Thinking-2507, publicado por el usuario ggufvault. No es un modelo entrenado desde cero, sino una redistribución optimizada para inferencia local del modelo original de Qwen (Alibaba). El repositorio ofrece variantes cuantizadas de tipo `IQ4_NL`, `IQ4_XS` e `IQ3_M` generadas con llama.cpp mediante calibración con iMatrix.

El modelo base, Qwen3-4B-Thinking-2507, es un transformer causal de 4.022 millones de parámetros (4,02B) con una ventana de contexto de 262.144 tokens, orientado a razonamiento explícito mediante etiquetas think. Su relevancia radica en que permite ejecutar un modelo de razonamiento de 4B en hardware de consumo (GPU con 6-8 GB de VRAM o incluso CPU) manteniendo un rendimiento competitivo frente a modelos más grandes en tareas de matemáticas, código y agentes, según los benchmarks publicados por Qwen.

La licencia Apache 2.0 del modelo base facilita su uso comercial, y el formato GGUF lo hace directamente compatible con Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal decoder-only) |
| Parametros totales | 4.022.468.096 (4,02B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix); Q8_0/Q6_K/Q5_K_M/Q4_K_M en repo separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tambien transformers en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal decoder-only de la familia Qwen3, con 4,02B de parámetros y una ventana de contexto de 262.144 tokens. Incluye un modo de razonamiento explícito (etiquetas think) que el modelo activa en la generación, y una plantilla de chat ChatML compatible con tool calling y function calling. El repositorio cuantizado conserva la plantilla Jinja2 embebida en el tokenizer (4.049 caracteres) y los parámetros de muestreo por defecto del modelo original: `temperature=0.6`, `top_p=0.95`, `top_k=20`.

Las cuantizaciones se generaron con llama.cpp usando cuantización no lineal `IQ*` con protección de tensores de salida y embeddings en `Q8_0` (perfil `sota_protect`). La calibración se realizó con el corpus `bartowski_v6` (GGUFVault v6 Hybrid: chat, tool, código y chain-of-thought), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. No se dispone de información sobre el proceso de entrenamiento del modelo base (número de tokens, RLHF/DPO, etc.) en la información proporcionada.

## Capacidades

- Generación de texto con razonamiento explícito mediante etiquetas think.
- Razonamiento matemático y resolución de problemas de competición (AIME25, HMMT25).
- Generación y depuración de código (LiveCodeBench, CFEval, OJBench).
- Tool calling y function calling con formato XML `<tool_call>` y plantilla ChatML.
- Soporte de agentes y razonamiento multi-paso (BFCL-v3, TAU1/TAU2).
- Conversación multi-turno con ventana de contexto de 262.144 tokens.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: sí, el modelo base está específicamente ajustado para razonamiento con etiquetas think.

## Casos de uso

- **Atención al cliente automatizada**: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 262.144 tokens de ventana, manteniendo el historial completo de la conversación sin truncar. Su rendimiento en TAU1-Retail (66,1) y TAU2-Retail (53,5) lo hace adecuado para tareas de atención con herramientas de consulta de pedidos o devoluciones.
- **Generación de código en producción**: soporta tool calling con formato XML y puede integrarse en pipelines de CI/CD para revisión de código, generación de tests o corrección de errores. Su rendimiento en LiveCodeBench v6 (55,2) y CFEval (1852) es competitivo para su tamaño.
- **Asistentes de razonamiento matemático**: con AIME25 en 81,3 y HMMT25 en 55,5, el modelo es adecuado para tutores de matemáticas o resolución de problemas paso a paso con etiquetas think que exponen el razonamiento.
- **Agentes autónomos con herramientas**: BFCL-v3 de 71,2 y TAU1-Airline de 48,0 permiten construir agentes que llaman a APIs externas, reservan vuelos o consultan bases de datos en flujos multi-paso.
- **Despliegue local en portátil o estación de trabajo**: las cuantizaciones IQ4_NL e IQ3_M permiten ejecutar el modelo en GPU de consumo (6-8 GB de VRAM) o en CPU con llama.cpp/Ollama, ideal para prototipado y desarrollo sin depender de la nube.
- **Generación de contenido creativo y redacción**: con Creative Writing v3 de 75,6 y WritingBench de 83,3, el modelo puede usarse para redacción asistida, resúmenes y generación de textos largos con contexto extenso.
- **Evaluación de modelos y benchmarking local**: el repositorio incluye resultados de evaluación y una calibración multi-dominio, lo que facilita reproducir comparativas entre cuantizaciones en un mismo entorno.

## Benchmarks y rendimiento

Los siguientes datos corresponden al modelo base Qwen3-4B-Thinking-2507 (pre-cuantización), copiados de la model card del repositorio. No hay benchmarks específicos de las cuantizaciones GGUF publicados en la información disponible.

| Benchmark | Qwen3-30B-A3B Thinking | Qwen3-4B Thinking | Qwen3-4B-Thinking-2507 |
|---|---|---|---|
| MMLU-Pro | 78,5 | 70,4 | 74,0 |
| MMLU-Redux | 89,5 | 83,7 | 86,1 |
| GPQA | 65,8 | 55,9 | 65,8 |
| SuperGPQA | 51,8 | 42,7 | 47,8 |
| AIME25 | 70,9 | 65,6 | 81,3 |
| HMMT25 | 49,8 | 42,1 | 55,5 |
| LiveBench 20241125 | 74,3 | 63,6 | 71,8 |
| LiveCodeBench v6 | 57,4 | 48,4 | 55,2 |
| CFEval | 1940 | 1671 | 1852 |
| OJBench | 20,7 | 16,1 | 17,9 |
| IFEval | 86,5 | 81,9 | 87,4 |
| Arena-Hard v2 | 36,3 | 13,7 | 34,9 |
| Creative Writing v3 | 79,1 | 61,1 | 75,6 |
| WritingBench | 77,0 | 73,5 | 83,3 |
| BFCL-v3 | 69,1 | 65,9 | 71,2 |
| TAU1-Retail | 61,7 | 33,9 | 66,1 |
| TAU1-Airline | 32,0 | 32,0 | 48,0 |
| TAU2-Retail | 34,2 | 38,6 | 53,5 |
| TAU2-Airline | 36,0 | 28,0 | 58,0 |

## Requisitos de hardware

- **VRAM estimada**: con IQ4_NL o IQ4_XS, aproximadamente 2,5-3,0 GB de pesos; con IQ3_M, alrededor de 2,0-2,5 GB. Añadir 1-2 GB para la caché KV con contextos largos (la ventana completa de 256K requiere mucha más memoria; para contextos de 8K-32K basta con 1-2 GB adicionales).
- **GPU recomendadas**: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090, A100, H100. Cualquier GPU con 6 GB o más de VRAM puede ejecutar las cuantizaciones IQ3_M e IQ4_XS con contextos moderados.
- **Consumer GPU**: sí, cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 y similares con 6-8 GB de VRAM usando IQ4_XS o IQ3_M.
- **Opciones de despliegue**: llama.cpp, Ollama, LM Studio, Jan, Open WebUI. El repositorio incluye plantilla Jinja2 lista para `--jinja`.
- **Latencia y throughput**: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-4B-Thinking-2507 (este, cuantizado) | 4,02B | 262.144 | Apache 2.0 | Razonamiento con etiquetas think, tool calling, GGUF local |
| Qwen3-4B Thinking (versión previa) | 4B | no disponible | Apache 2.0 | Mismo tamaño; rendimiento inferior en AIME25 (65,6 vs 81,3) y Arena-Hard (13,7 vs 34,9) |
| Qwen3-30B-A3B Thinking | 30B (MoE) | no disponible | Apache 2.0 | Mayor rendimiento en conocimiento (MMLU-Pro 78,5) pero requiere mucho más hardware |
| DeepSeek-R1-Distill-Qwen-7B | 7B | no disponible | MIT (modelo base) | Alternativa de razonamiento de 7B; no hay datos comparativos en la información disponible |

## Limitaciones y advertencias

- **Sesgos conocidos**: no se documentan sesgos específicos en la información proporcionada; el modelo base puede heredar sesgos de sus datos de entrenamiento.
- **Riesgo de alucinación**: como todo modelo de lenguaje, puede generar información incorrecta, especialmente en dominios fuera de su conocimiento. El modo thinking no elimina este riesgo.
- **Limitaciones de contexto e idioma**: la ventana de 262.144 tokens es amplia, pero el rendimiento en contextos muy largos puede degradarse. Los idiomas soportados no están documentados en la información disponible.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, modificación y redistribución con atribución. No hay restricciones adicionales documentadas.
- **Caveats para producción**: las cuantizaciones IQ3_M e IQ4_XS introducen pérdida de precisión respecto al modelo en fp16/bf16; para tareas sensibles se recomienda IQ4_NL o cuantizaciones superiores (Q5_K_M, Q6_K, Q8_0 del repo separado). El modelo requiere etiquetas think para el modo razonamiento y la plantilla ChatML correcta; un formato incorrecto degrada el rendimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3-4B-Thinking-2507-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Repositorio de cuantizaciones estándar: https://huggingface.co/ggufvault/Qwen3-4B-Thinking-2507-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
