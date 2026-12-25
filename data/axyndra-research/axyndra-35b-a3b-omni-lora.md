# Axyndra-Research/Axyndra-35B-A3B-Omni-LoRA

## Resumen

Axyndra-35B-A3B-Omni-LoRA es un adaptador LoRA (PEFT) desarrollado por Axyndra Research sobre el modelo base multimodal Qwen/Qwen4-35B-A3B-FP8. Su particularidad es que combina, mediante composición ortogonal exacta, dos adaptadores entrenados de forma independiente: uno orientado a razonamiento matemático y generación de código (PB-E010-L050) y otro orientado a grounding de interfaz gráfica de escritorio (PC-E003-L075). El resultado es un único adaptador de rango 32 y 89 MB que permite a un mismo modelo resolver tareas de computer-use sobre pantalla y tareas de razonamiento/código sin sacrificar apenas precisión respecto a los adaptadores originales.

El modelo es relevante porque demuestra de forma empírica que dos especializaciones aparentemente disjuntas pueden superponerse de manera ortonormal (coseno medio de +0.002118 entre matrices de pesos, ~89.88°) sin interferencia medible: el error máximo de reconstrucción es de 1.16e-10 en absoluto y 4.38e-8 en relativo. La consequence práctica es que, sobre un backbone MoE de 35B parámetros totales y 3B activos, se obtiene un adaptador ligero (~89 MB) que reúne grounding visual y razonamiento matemático/código con un coste de entrenamiento declarado de 0.00 USD adicionales en GPUs locales.

La ficha cubre las especificaciones, resultados declarados por el autor (no verificados) y limitaciones del adaptador. La evaluación se ha realizado sobre Qwen4-35B-A3B-FP8 en una Spark GB10 (según la model card).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre backbone MoE multimodal Qwen4-35B-A3B-FP8 |
| Parámetros totales | 89 MB de adaptador (no se declara número exacto de parámetros); backbone: 35B (Qwen4-35B-A3B) |
| Parámetros activos | 3B (backbone MoE Qwen4-35B-A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el backbone base se distribuye en FP8) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA), r=32, lora_alpha=64.0, 102 capas objetivo (100 de lenguaje + 2 de fusión visual) |
| Librería | peft |
| Pipeline | image-text-to-text |
| Repositorio | 0.1 GB |

## Arquitectura y entrenamiento

El adaptador se construye mediante "zero-approximation orthogonal composition" (composición ortogonal sin aproximación) de dos adaptadores Dual-LoRA Catalyzed entrenados por separado, ambos de rango 16: PB-E010-L050 (Math/Code Reasoning) y PC-E003-L075 (Desktop GUI Grounding). La composición apila las matrices A y B como A = [A_B; A_C] y B = [B_B, B_C], dando un LoRA de rango 32 con α = 64.0 que satisface ΔW = ΔW_B + ΔW_C de forma exacta. Los dos adaptadores comparten 100 capas de lenguaje (atención + Gated DeltaNet) y PC-E003 añade 2 capas de fusión visual (`visual.merger.linear_fc1`, `linear_fc2`).

La model card documenta varios datos geométricos de la composición: coseno medio entre ΔW_B y ΔW_C de +0.002118 (89.88°, ortogonal), error absoluto máximo de reconstrucción de 1.16e-10 y error relativo máximo de 4.38e-8. El adaptador safetensors tiene SHA-256 `c13aad2b4842ca86c37698818aaac3be1f68d512ff565ffadb904dbea95a7334`. El modelo base es Qwen4-35B-A3B-FP8, una arquitectura MoE multimodal de 35B parámetros totales y 3B activos. No se especifican en la model card los datos de entrenamiento del backbone ni detalles de RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento en inglés.
- Razonamiento matemático: 50/50 en GSM8K (100%) en modo think_2048 según el autor.
- Generación de código: 34/35 en HumanEval (97.14%) y 23/25 en MBPP (92%) en modo think_2048.
- Grounding visual de interfaces gráficas de escritorio: 96.71% de acierto en ScreenSpot-v2 Desktop (n=334) con error L2 medio de centro de 0.02995.
- Grounding en pantallas de alta densidad: 38.00% en ScreenSpot-Pro dev300.
- Salida de coordenadas de clic / elementos de UI a partir de una captura e instrucción.
- Capacidades multimodales de entrada (imagen + texto) heredadas del backbone Qwen4-35B-A3B.
- Compatibilidad con PEFT: carga con `PeftModel.from_pretrained` sobre el backbone.
- No se documenta explícitamente soporte de tool calling ni multi-step agentic loop más allá del grounding de UI.

## Casos de uso

- Automatización de escritorio (computer-use): el adaptador permite a un agente identificar elementos de UI por coordenadas a partir de capturas, lo que habilita scripts que rellenan formularios, pulsan botones o navegan aplicaciones de escritorio sin selectores DOM.
- Asistentes de accesibilidad para usuarios con movilidad reducida: el grounding de UI a 96.71% en ScreenSpot-v2 Desktop permite traducir instrucciones en lenguaje natural a acciones de ratón concretas sobre la pantalla.
- Control de calidad de interfaces: comparar capturas con instrucciones para verificar que botones o campos existen y se localizan en la posición esperada.
- Resolución de problemas matemáticos en pipelines de datos: con GSM8K 50/50 en modo think_2048, se puede usar para filtrar y enriquecer datasets numéricos o responder preguntas de razonamiento corto.
- Generación asistida de código con validación: con HumanEval 97.14% y MBPP 92%, adecuado para autocompletado y generación de funciones en un asistente de programación o pipelines de CI.
- Prototipado de agentes multimodales con recursos limitados: el adaptador pesa 89 MB, lo que permite mantener una sola instancia del backbone (35B MoE con 3B activos) y cambiar entre grounding y razonamiento con un único LoRA de 0.1 GB.
- Evaluación de ideas de composición LoRA: la geometría ortogonal reproducible (cos +0.002118, error 1e-10) sirve como referencia metodológica en investigación sobre técnicas de composición de adaptadores.

## Benchmarks y rendimiento

Los resultados siguientes son los declarados por el autor en el model-index; la mayoría no están verificados por un tercero (campo `verified: false`).

| Benchmark | Base Qwen4-35B | Path B (PB-E010-L050) | Path C (PC-E003-L075) | Axyndra-35B-Omni | Notas |
|---|---:|---:|---:|---:|---|
| ScreenSpot-v2 Desktop (n=334) | 94.31% | — | 96.11% | 96.71% | Acierto (%) |
| ScreenSpot-v2 Mean Center L2 Error (↓) | 0.04560 | — | — | 0.02995 | −34.3% |
| ScreenSpot-Pro dev300 (max_pixels=921600) | 35.33% | — | 38.33% | 38.00% | Acierto (%) |
| WikiText-2 4K Perplexity (↓) | 12.2054 | 12.1927 | 12.0700 | 12.0050 | Menor mejor |
| Held-out Chat NLL (↓) | 1.54862 | 1.38189 | 1.48432 | 1.31873 | KL=0.0665 |
| nothink_512 Overall (n=210) | 55.7% | 59.5% | 49.0% | 56.7% | 117 base → 119 omni |
| think_2048 GSM8K | 49/50 | 49/50 | 49/50 | 50/50 | 100% |
| think_2048 HumanEval | 34/35 | 35/35 | 34/35 | 34/35 | 97.14% |
| think_2048 MBPP | — | 25/25 | 22/25 | 23/25 | 92% |
| think_2048 Overall (n=210) | 83.3% | 80.5% | 78.1% | 78.1% | 175/210 base vs 164/210 omni |

El autor declara además una pérdida de 5.2 puntos porcentuales en matemáticas olympiad en modo think_2048 respecto al base: AIME24 9/30, AMC23 26/40, MATH-500 L3-5 22/30. El conjunto `screenspot_pro_confirm_sealed.jsonl` (n=1.281) se mantuvo sellado para una confirmación de un solo intento del Path C.

## Requisitos de hardware

- VRAM estimada para el backbone Qwen4-35B-A3B: el modelo base se distribuye en FP8 y tiene 35B parámetros totales con 3B activos; no se detallan cifras exactas de VRAM en la model card.
- Adaptador LoRA: 89 MB adicionales, despreciable frente al backbone.
- Evaluación realizada en Spark GB10 (según la model card), un dispositivo de escritorio con GPU integrada de gama alta de consumo.
- Al ser un MoE de 3B activos, es apto para GPUs de consumo con cuantización adecuada; no se confirma compatibilidad con RTX 4090, A100 o H100 en la información proporcionada.
- Opciones de despliegue: PEFT + transformers (`PeftModel.from_pretrained` sobre `AutoModelForImageTextToText`). No se documentan opciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Grounding UI | Licencia | Notas |
|---|---|---|---|---|---|
| Axyndra-35B-A3B-Omni-LoRA | LoRA 89 MB sobre 35B/3B MoE | No disponible | 96.71% SSv2 Desktop / 38.00% SS-Pro | Apache 2.0 | Adaptador compuesto ortogonal para grounding + math/code |
| Qwen/Qwen4-35B-A3B-FP8 | 35B / 3B MoE | No disponible | 94.31% SSv2 / 35.33% SS-Pro | No disponible en la info | Backbone base; mejor en math olympiad (83.3% overall) |
| Axyndra-35B-A3B-CUA-LoRA | LoRA (rango no especificado en la info) | No disponible | 96.11% SSv2 / 38.33% SS-Pro | Apache 2.0 (según info) | Adapter CUA; referencia para confirmación sellada |
| PB-E010-L050 (Path B) | LoRA r=16 sobre 35B/3B | No disponible | No disponible | Apache 2.0 | Mejor en math/code (89.5/100/100 en think_2048) |

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos, pero el modelo base es un LLM multimodal y hereda los suyos; la model card no los enumera.
- Alucinación: se trata de un adaptador de grounding y razonamiento; en tareas fuera de distribución de GUI o matemáticas de nivel olimpiada el rendimiento cae respecto al base (AIME24 9/30, −5.2 pp en think_2048).
- El entrenamiento y la evaluación se hicieron únicamente en inglés; no hay evidencia de capacidades multilingües.
- Los resultados declarados están marcados como no verificados (`verified: false`) en el model-index; conviene validar en el dominio objetivo antes de usarlos en producción.
- El contexto máximo no se documenta en la información disponible; cualquier decisión de producción debe medirlo empíricamente.
- Requiere cargar el backbone Qwen4-35B-A3B-FP8 completo (~35B parámetros) junto al adaptador; no es un modelo autónomo de 89 MB.
- Licencia Apache 2.0, pero debe cumplirse también la licencia del backbone Qwen4-35B-A3B-FP8 (no se detalla en la información; verificar antes de uso comercial).
- La composición ortogonal asume que los adaptadores padres comparten las mismas 100 capas de lenguaje; no se garantiza que esta técnica generalice a otros pares de adaptadores.
- No se documenta soporte explícito de tool calling, function calling ni despliegue en servidores de inferencia estándar (vLLM, TGI, llama.cpp).

## Enlaces

- Hugging Face: https://huggingface.co/Axyndra-Research/Axyndra-35B-A3B-Omni-LoRA
- Backbone Qwen4-35B-A3B-FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Adaptador CUA de referencia: https://huggingface.co/Axyndra-Research/Axyndra-35B-A3B-CUA-LoRA
