# ggufvault/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic-i1-GGUF

## Resumen

Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic-i1-GGUF es la cuantización GGUF de tipo IQ4_XS del modelo de fusión xtools-at/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic, publicada por el usuario ggufvault el 20 de diciembre de 2026. El modelo base es una fusión triple (3xMerge) de la familia Qwen3.5 de 9.41B parámetros, a la que se ha aplicado una técnica de "ablación de rechazo" denominada heretic, que reduce drásticamente las negativas del modelo (de 99/100 a 1/100 en la evaluación del autor) con una divergencia KL de 0.0205 respecto al modelo original.

El paquete está pensado para inferencia local en llama.cpp, Ollama, LM Studio y Jan, con un tamaño de repositorio de 6.2 GB y cuantización orientada a consumidores de GPU domésticas. La cuantización emplea elmétodo de imatrix (calibración matricial) con protección de tensores de salida y embeddings en Q8_0.

Es relevante ahora porque ofrece una alternativa sin filtros de rechazo de un modelo de ~9B con soporte declarado para razonamiento, código y agentes, sin requisitos de hardware de nivel datacenter.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3_5ForConditionalGeneration (fusión de modelos) |
| Parámetros totales | 9.197.093.888 (~9.41B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el tag `long-context` aparece pero no se especifica longitud) |
| Tipos de cuantización | IQ4_XS (imatrix user-defined); el repo hermano ofrece Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no incluido en este repo) |

## Arquitectura y entrenamiento

El modelo base es una fusión de tres modelos derivados de Qwen3.5-9B (fusión "3xMerge"), según indica el nombre y su linaje declarado. Sobre esa fusión se aplicó la técnica "heretic" de ablación/steering de comportamiento, con los parámetros reportados por el autor: start_layer_index 16, end_layer_index 23, preserve_good_behavior_weight 0.6496, steer_bad_behavior_weight 0.0006, overcorrect_relative_weight 0.9719 y neighbor_count 14. El resultado es una reducción de respuestas de rechazo con una divergencia KL de 0.0205 respecto al modelo sin modificar.

Los datasets que aparecen en las etiquetas de procedencia son cuatro conjuntos de trazas de Claude (claude-fable-5-claude-code, hermes-agent-reasoning-traces, Claude-opus-4.7-TraceInversion-5000x y Claude-opus-4.6-TraceInversion-9000x), lo que sugiere que el modelo base se ajustó con trazas de razonamiento y código de modelos Claude. No se informa del número de tokens totales, de la composición exacta del dataset ni de si hubo RLHF, DPO o PPO. La cuantización IQ4_XS se realizó con llama.cpp usando el corpus de calibración bartowski_v6, compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca.

## Capacidades

- Generación de texto conversacional multilingüe (idiomas concretos no especificados).
- Razonamiento de cadena de pensamiento (etiquetas think, según la plantilla de chat "Thinking-Ready").
- Generación de código y completado en contextos de programación.
- Soporte de tool calling y function calling con formato específico (el prompt incluye el bloque `<tools>` y la respuesta en `<tool_call>`).
- Razón para agentes y tareas multi-paso, según los tags `agentic` y `reasoning`.
- Modo "uncensored": reducción drástica de rechazos (1/100 frente a 99/100 del original) que permite respuestas no filtradas dentro de los límites legales aplicables.
- Manejo de contexto largo: el tag `long-context` está presente, pero sin cifra explícita.

## Casos de uso

- Atención al cliente con conversaciones multi-turno: el modelo puede gestionar diálogos largos y tool calling integrado, aunque la longitud máxima de contexto no está documentada.
- Generación y revisión de código en pipelines de CI/CD: con el formato de function calling y la calibración sobre código, puede integrarse en revisiones automáticas, aunque no se publican métricas de HumanEval.
- Agentes de automatización de navegador o herramientas: la arquitectura de tool calling permitida y los tags de agente sugieren uso en cadenas de herramientas externas.
- Análisis de datos con tool calling: el modelo puede delegar ejecuciones a herramientas y encadenar pasos de razonamiento (cadena de pensamiento) antes de responder.
- Asistencia técnica interna sin filtros: el ajuste "uncensored" lo hace adecuado para entornos cerrados donde se requieren respuestas directas sin rechazos.
- Prototipado local en estaciones de trabajo: al caber en GPU de consumidor con IQ4_XS, sirve para desarrollo de aplicaciones de IA sin coste de API.
- Investigación de técnicas de ablación y steering: el modelo es útil como caso de estudio para mediciones de KL y reducción de rechazos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni similares) en la información disponible. La model card solo proporciona dos elementos cuantitativos:

| Métrica | Este modelo | Original (xtools-at/Qwen3.5-9B-Claude-3xMerge) |
|---|---|---|
| Rechazos | 1/100 | 99/100 |
| Divergencia KL | 0.0205 | 0 (por definición) |

| Parámetro de steering | Valor |
|---|---|
| start_layer_index | 16 |
| end_layer_index | 23 |
| preserve_good_behavior_weight | 0.6496 |
| steer_bad_behavior_weight | 0.0006 |
| overcorrect_relative_weight | 0.9719 |
| neighbor_count | 14 |

## Requisitos de hardware

- VRAM estimada para inferencia: con IQ4_XS (~4.5-5 GB de pesos para 9.4B parámetros), el modelo debería caber en GPUs con 6-8 GB de VRAM, aunque la cifra exacta no está publicada.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para mayor velocidad; A100/H100 solo si se busca alta concurrencia. No se ofrecen recomendaciones explícitas.
- Cabe en GPU de consumidor: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, y en GPUs de 8 GB con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (según la model card). Compatible con el campo `endpoints_compatible`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se proporcionan datos de modelos comparables en la información disponible. Como referencia de categoría, la familia Qwen3.5-9B original (sin fusión ni cuantización) sería el competidor natural, pero no se aportan sus cifras de benchmark.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic-i1-GGUF | ~9.41B | no disponible | Apache 2.0 | GGUF en el repo | rechazos 1/100, KL 0.0205 |
| xtools-at/Qwen3.5-9B-Claude-3xMerge | no disponible | no disponible | no disponible | Hugging Face | rechazos 99/100 |
| xtools-at/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic | ~9.41B | no disponible | Apache 2.0 | safetensors/GGUF en el repo base | mismo modelo sin cuantizar |

## Limitaciones y advertencias

- El ajuste "uncensored"/heretic elimina la mayoría de los rechazos, lo que puede aumentar el riesgo de contenido inapropiado, erróneo o potencialmente dañino; requiere supervisión humana en producción.
- La divergencia KL de 0.0205 indica cambio de distribución, por lo que el modelo no es idéntico al original y puede degradar capacidades no medidas.
- No se han publicado benchmarks estándar; no hay evidencia pública sobre codificación, matemáticas o razonamiento cuantitativo.
- La longitud de contexto real no está documentada, pese a la etiqueta `long-context`.
- Los idiomas soportados no están documentados.
- La cuantización IQ4_XS introduce pérdida adicional de precisión frente a Q8_0 o safetensors; para tareas sensibles conviene usar el repo de Q_K_M o el modelo base.
- La model card no detalla la composición exacta de los datasets de ajuste ni el número de tokens, lo que dificulta auditar sesgos y procedencia.
- La identidad declarada en la plantilla Jinja ("Qwythos, a model created by Empero AI") no coincide con el nombre comercial del repo; conviene revisar la plantilla antes de desplegar.
- Uso comercial: Apache 2.0 permite uso comercial, pero el contenido generado sin filtros recae bajo la responsabilidad del usuario.
- No se garantiza compatibilidad con todos los clientes de API; el formato ChatML y el tool calling requieren plantillas específicas.

## Enlaces

- Repo del modelo: https://huggingface.co/ggufvault/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic-i1-GGUF
- Modelo base: https://huggingface.co/xtools-at/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic
- Linaje base: https://huggingface.co/xtools-at/Qwen3.5-9B-Claude-3xMerge
- Repo hermano con cuantizaciones estáticas: https://huggingface.co/ggufvault/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset armand0e/claude-fable-5-claude-code: https://huggingface.co/datasets/armand0e/claude-fable-5-claude-code
- Dataset lambda/hermes-agent-reasoning-traces: https://huggingface.co/datasets/lambda/hermes-agent-reasoning-traces
- Dataset Jackrong/Claude-opus-4.7-TraceInversion-5000x: https://huggingface.co/datasets/Jackrong/Claude-opus-4.7-TraceInversion-5000x
- Dataset Jackrong/Claude-opus-4.6-TraceInversion-9000x: https://huggingface.co/datasets/Jackrong/Claude-opus-4.6-TraceInversion-9000x
- Calibración bartowski_v6: https://huggingface.co/datasets/bartowski/calibration_datav5
- Dataset teknium/OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset openai/gsm8k: https://huggingface.co/datasets/openai/gsm8k
- Dataset iamtarun/python_code_instructions_18k_alpaca: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
