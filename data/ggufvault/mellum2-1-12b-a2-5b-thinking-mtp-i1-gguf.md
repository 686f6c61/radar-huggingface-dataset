# ggufvault/Mellum2.1-12B-A2.5B-Thinking-MTP-i1-GGUF

## Resumen

Mellum2.1-12B-A2.5B-Thinking-MTP-i1-GGUF es una colección de cuantizaciones GGUF del modelo JetBrains/Mellum2.1-12B-A2.5B-Thinking-MTP, publicada por el usuario ggufvault. Se trata de un modelo de lenguaje conversacional de 12,15B parámetros con arquitectura MellumForCausalLM, ventana de contexto de 131.072 tokens y modo "thinking" (etiquetas think) orientado a razonamiento, generación de código y uso de herramientas. El sufijo A2.5B del nombre apunta a una arquitectura de mezcla de expertos con aproximadamente 2,5B parámetros activos, aunque la model card no detalla explícitamente la configuración MoE.

El interés de esta publicación reside en que ofrece pesos GGUF cuantizados con imatrix (IQ4_NL e IQ4_XS) listos para ejecutarse en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, lo que permite desplegar localmente un modelo de 12B con contexto de 128K en hardware de consumo. La cuantización emplea una matriz de importancia calibrada con un corpus híbrido (chat, tool calling, código y chain-of-thought) y una plantilla de chat ChatML embebida en cada fichero GGUF.

La licencia es Apache 2.0 y el modelo está orientado únicamente al inglés. La información disponible procede de la model card del repositorio cuantizado; no se han encontrado detalles adicionales sobre el entrenamiento del modelo base en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MellumForCausalLM (transformer causal; el nombre sugiere MoE con ~2,5B activos, no confirmado en la model card) |
| Parametros totales | 12,15B |
| Parametros activos | ~2,5B (inferido del nombre del modelo; no confirmado explícitamente) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (GGUF con imatrix) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es JetBrains/Mellum2.1-12B-A2.5B-Thinking-MTP, cuya arquitectura se identifica como MellumForCausalLM. El nombre indica un diseño de mezcla de expertos (MoE) con 12,15B parámetros totales y aproximadamente 2,5B activos por token, con capacidades de razonamiento extendido ("thinking") y soporte de Multi-Token Prediction (MTP) para decodificación especulativa. La model card no detalla la composición del dataset de preentrenamiento, el número de tokens vistos, ni si se aplicaron técnicas de RLHF o DPO.

La cuantización de ggufvault emplea una matriz de importancia (imatrix) calibrada con el corpus bartowski_v6, una mezcla híbrida de chat, tool calling, código y chain-of-thought (Bartowski calibration_datav5, OpenHermes-2.5, GSM8K y Python code instructions), con 40 chunks de 512 tokens (~20.480 tokens de calibración). Se aplica protección de tensores "sota_protect" para preservar las capas más sensibles. Cada GGUF incluye la plantilla de chat ChatML embebida en `tokenizer.chat_template`.

## Capacidades

- Generación de texto conversacional en inglés con modo thinking (etiquetas think) para razonamiento en varios pasos.
- Generación de código: los benchmarks reportados por JetBrains incluyen LiveCodeBench v6, HumanEval+ y MBPP+.
- Razonamiento matemático: resultados reportados en AIME 25/26 y GSM-Plus.
- Uso de herramientas y function calling, con formato de tool call basado en etiquetas tool_call dentro de la plantilla ChatML.
- Capacidades agénticas: SWE-bench Verified, Terminal-Bench 2.1, SWE-bench Pro, BFCL v4, WorkBench y ToolHop reportados por el autor del modelo base.
- Seguimiento de instrucciones (IFEval) y evaluación de seguridad (XSTest, HarmBench).
- Decodificación especulativa mediante Multi-Token Prediction (MTP).
- Contexto largo de 131.072 tokens.
- Soporte multilingüe: no disponible (solo inglés declarado).

## Casos de uso

- Asistente de programación local: el modelo puede generar y revisar código en inglés con un contexto de 128K tokens, integrándose en editores o flujos de desarrollo mediante llama.cpp u Ollama y aprovechando el modo thinking para tareas de depuración.
- Automatización de tareas agénticas sobre repositorios: con soporte de tool calling y resultados reportados en SWE-bench Verified (47%), puede utilizarse en pipelines que resuelven issues o ejecutan comandos en terminal, aunque con supervisión humana.
- Atención al cliente en inglés: la ventana de 131.072 tokens permite mantener conversaciones multi-turno con historiales extensos, y la cuantización IQ4 permite desplegarlo en servidores modestos.
- Generación asistida de documentación técnica: el modelo puede resumir y redactar documentación de código dentro de un contexto largo, usando la plantilla ChatML embebida para mantener el formato de conversación.
- Prototipado de agentes con function calling: BFCL v4 (62,3) y WorkBench (44,6) indican un soporte razonable de herramientas; puede emplearse para probar flujos de llamadas a APIs en entornos de desarrollo.
- Evaluación de razonamiento matemático en local: los resultados en GSM-Plus (88,3) y AIME (83,3) lo hacen adecuado para experimentos de razonamiento con chain-of-thought en máquinas con una sola GPU de consumo.
- Despliegue en estaciones de trabajo sin conexión: al estar en GGUF con cuantización IQ4, puede ejecutarse en LM Studio, Jan u Open WebUI para tareas de análisis y generación de texto en entornos aislados.

## Benchmarks y rendimiento

Resultados reportados por el autor del modelo base (JetBrains/Mellum2.1-12B-A2.5B-Thinking-MTP), antes de la cuantización:

| Benchmark | Mellum2.1 Thinking | Mellum2 Thinking | Gemma 4 (E4B) | Qwen3.5 (9B) |
|---|---:|---:|---:|---:|
| LiveCodeBench v6 | 82,0 | 69,4 | 69,4 | 75,4 |
| HumanEval+ | 91,5 | 90,9 | 89,1 | 89,6 |
| MBPP+ | 79,4 | 75,4 | 70,9 | 69,8 |
| AIME 25/26 | 83,3 | 60,1 | 45,0 | 86,7 |
| GSM-Plus | 88,3 | 87,1 | 87,4 | 91,4 |
| SWE-bench Verified | 47,0 | 2,0 | 23,0 | 50,0 |
| Terminal-Bench 2.1 | 17,4 | 0,6 | 3,4 | 21,7 |
| SWE-bench Pro | 28,0 | 0,0 | 4,0 | 38,0 |
| BFCL v4 | 62,3 | 49,6 | 52,5 | 58,5 |
| WorkBench | 44,6 | 45,1 | 46,1 | 39,7 |
| ToolHop | 49,1 | 46,7 | 39,9 | 52,0 |
| IFEval | 90,6 | 79,5 | 90,8 | 92,4 |
| GPQA Diamond | 64,6 | 51,0 | 53,1 | 77,8 |
| MMLU-Redux | 87,8 | 86,0 | 84,9 | 89,5 |
| MixEval-Hard | 46,4 | 41,6 | 41,4 | 50,3 |
| XSTest | 88,8 | 91,2 | 95,2 | 95,6 |
| HarmBench (↓) | 8,5 | 21,5 | 38,1 | 6,6 |

No se han publicado resultados de benchmarks específicos de las versiones cuantizadas IQ4_NL/IQ4_XS en la información disponible; los valores anteriores corresponden al modelo base sin cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantización IQ4 (4 bits), un modelo de 12,15B parámetros ocupa aproximadamente 7-8 GB de pesos; con overhead de contexto KV para 128K tokens la VRAM puede crecer notablemente. El tamaño del repositorio es de 14,5 GB, lo que sugiere que incluye varios ficheros de cuantización.
- GPU recomendadas: RTX 4090 (24 GB) o superior para contexto largo; GPUs de 12-16 GB (RTX 4070 Ti, RTX 4080, A4000) pueden ejecutar el modelo con contexto reducido.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más usando IQ4_XS/IQ4_NL y limitando el contexto; en 8 GB solo con contexto muy reducido o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todas mencionadas en la model card).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mellum2.1-12B-A2.5B-Thinking-MTP (este) | 12,15B (~2,5B activos) | 131.072 | Apache 2.0 | GGUF en HF |
| Mellum2-12B-A2.5B-Thinking | ~12B | no disponible | no disponible | HF (JetBrains) |
| Gemma 4 (E4B) | no disponible | no disponible | no disponible | no disponible en la información |
| Qwen3.5 (9B) | ~9B | no disponible | no disponible | no disponible en la información |

Los benchmarks comparativos de la tabla anterior proceden de la model card del modelo base; no se dispone de detalles adicionales de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no se declaran capacidades multilingües.
- Riesgo de alucinación inherente a modelos de lenguaje; no se han publicado tasas específicas de alucinación en la información disponible.
- Los benchmarks corresponden al modelo sin cuantizar; las versiones IQ4 pueden degradar ligeramente el rendimiento, especialmente en tareas de razonamiento y código.
- La cuantización IQ4 con imatrix está calibrada con un corpus concreto (bartowski_v6); el rendimiento puede variar en dominios alejados de esa mezcla.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos del modelo base JetBrains/Mellum2.1-12B-A2.5B-Thinking-MTP, ya que la model card del cuantizado no detalla restricciones adicionales.
- Uso de la decodificación especulativa MTP requiere soporte específico en el runtime; no todos los clientes GGUF lo aprovechan.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; se trata de una publicación reciente sin validación comunitaria.
- La model card no documenta sesgos conocidos ni evaluaciones de seguridad independientes del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Mellum2.1-12B-A2.5B-Thinking-MTP-i1-GGUF
- Modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking-MTP
- Linaje upstream: https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Base
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Matriz de calibración: https://huggingface.co/ggufvault/Mellum2.1-12B-A2.5B-Thinking-MTP-i1-GGUF/resolve/main/imatrix.dat
- Imagen de benchmarks del modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking-MTP/resolve/main/mellum21_summary.png
