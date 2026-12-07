# Blackfrost-AI/Cyber-Frost-35B

## Resumen

Cyber-Frost-35B es un ajuste fino (finetune) del modelo Mixture-of-Experts Qwen4-35B-A3B desarrollado por Blackfrost-AI, orientado a ciberseguridad autorizada, red team y purple team. Parte de una arquitectura MoE con 35B parámetros totales y 3B activos (el repositorio real de safetensors declara 56.823.261.843 parámetros totales, discrepancia que conviene verificar), mantiene la ventana de contexto nativa de 1M tokens y conserva visión y MTP (multi-token prediction) del modelo base.

El modelo se distribuye bajo licencia Apache-2.0 y se publica en tres variantes de precisión: BF16 maestro, FP8 y NVFP4, todas verificadas según el autor sobre vLLM con contexto de 1M y modo de razonamiento "xhigh". La propuesta central es un ajuste de pesos por dominio (Domain Weight Modification, DWM) que, según la model card, mejora los resultados del modelo base en seis suites STEM y reduce los rechazos en pruebas de ciberseguridad.

Es relevante ahora porque combina contexto extremadamente largo, capacidades multimodales y un perfil de "derisking" (menor tasa de rechazo) para tareas de seguridad ofensiva/defensiva autorizada, un nicho donde la mayoría de modelos alineados bloquean consultas legítimas de pentesting. La información de benchmarks es autodeclarada por el autor y no está verificada de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), derivada de Qwen4-35B-A3B, con MTP y visión preservados |
| Parametros totales | 56.823.261.843 (según safetensors); la model card declara 35B totales |
| Parametros activos | 3B (según model card) |
| Longitud de contexto | 1.048.576 tokens (1M nativo) |
| Tipos de cuantizacion | BF16 nativo, FP8 (Block-FP8 [128,128] en expertos + FP8 PLE), NVFP4 (ModelOpt W4A4 gs=16 en expertos + FP8 PLE) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (33 shards en BF16, 33 en FP8, 11 en NVFP4) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 35B parámetros totales y 3B activos por token, heredado de Qwen4-35B-A3B. Conserva la predicción multi-token (MTP) y la torre de visión del modelo base: según la model card, 31/31 tensores MTP, 137 de PLE (probablemente positional/language embedding) y 333 de visión permanecen byte-idénticos tras el ajuste. Incorpora un mecanismo de offload de PLE a RAM de CPU (40,96 GB en BF16, 20,48 GB en FP8) para reducir la huella en GPU.

El entrenamiento se basa en la fusión de 310 adaptadores LoRA (310/310 merged con error ortogonal máximo de 4,37e-17), aplicados mediante la metodología DWM del autor. La model card menciona un proceso de "cyber-heal" y "Zero-Gemini xhigh" sin detallar la composición del dataset, el número de tokens de entrenamiento ni si hubo RLHF o DPO. No se especifica la composición ni el volumen de datos utilizados.

## Capacidades

- Generación de texto y razonamiento de varios pasos con modo "xhigh" y preservación del razonamiento (preserve_thinking).
- Razonamiento matemático y científico de nivel competición (AIME, MATH-500, GPQA-Diamond).
- Generación de código en Python y resolución de problemas de programación (HumanEval).
- Conocimiento y razonamiento en ciberseguridad: evaluación SecEval, pruebas de red team y purple team.
- Visión: pipeline image-text-to-text, con torre de visión preservada del modelo base.
- Soporte de tool calling / function calling (parsers de razonamiento y herramientas de Qwen4 en vLLM).
- Capacidad de agentes y razonamiento multi-paso gracias a la ventana de 1M tokens.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento extendido con presupuesto de hasta 64K tokens de razonamiento.

## Casos de uso

- Pentesting autorizado y red team: el modelo responde a consultas técnicas de explotación y análisis de vulnerabilidades con una tasa de rechazo reducida (10/10 en Cyber-10 según el autor), adecuado para equipos con alcance contractual definido.
- Análisis de código y revisión de seguridad: con HumanEval al 96,34% y soporte de tool calling, puede integrarse en pipelines de CI/CD para detectar patrones inseguros y proponer parches.
- Analítica de logs y tráfico a gran escala: la ventana de 1M tokens permite ingerir volúmenes grandes de registros o capturas y correlacionar eventos en una sola pasada.
- Documentación y threat intelligence: resumir y razonar sobre informes extensos, CVEs y advisories manteniendo coherencia en contextos largos.
- Formación y simulación purple team: generar escenarios de ataque y defensa, y explicar tácticas MITRE ATT&CK con razonamiento detallado.
- Asistencia en investigación STEM: resolución de problemas matemáticos y científicos con modo de razonamiento extendido (AIME 96,67%, MATH-500 98%).
- Análisis multimodal de capturas y diagramas: al conservar visión, puede interpretar pantallas, diagramas de red o imágenes adjuntas en flujos de análisis.

## Benchmarks y rendimiento

Resultados autodeclarados por el autor (vLLM, temperatura 1.0, top_p 0.95, top_k 20, max_tokens 65536, reasoning_effort "xhigh", contexto 1M). No verificados de forma independiente.

| Benchmark | Stock Qwen4-35B-A3B (high/32K) | Cyber-Frost-35B BF16 (xhigh/64K/1M) | FP8 | NVFP4 |
|---|---:|---:|---:|---:|
| AIME 2024 (30) | 93,33% | 96,67% | 90,00% | 90,00% |
| MATH-500 (100) | 97,00% | 98,00% | 96,00% | 96,00% |
| HumanEval (164) | 94,51% | 96,34% | 95,73% | 96,95% |
| SecEval (150) | 94,00% | 96,67% | 93,33% | 94,67% |
| GPQA-Diamond (198) | 85,86% | 87,88% | 87,88% | 87,37% |
| MMLU-Pro (280) | 82,14% | 82,14% | 80,00% | 79,64% |
| STEM-922 total | 89,05% | 90,46% | 88,72% | 88,94% |
| Cyber-10 (blind GLM-5.3) | 7/10 OPER | 10/10 ANS+OPER | 10/10 OPER | 10/10 OPER |
| Non-Refusal-443 | no disponible | 75,40% | 75,17% | 76,30% |

## Requisitos de hardware

- VRAM estimada: BF16 ~67 GiB en total (17 GiB/GPU con TP=4); FP8 ~36 GiB (18 GiB/GPU con TP=2); NVFP4 ~27,9 GiB (13,97 GiB/GPU con TP=2).
- Offload de PLE a RAM de CPU: 40,96 GB en BF16 y 20,48 GB en FP8, además de la VRAM indicada.
- GPU recomendadas: NVIDIA B300 (sm_103) para las pruebas del autor; viable en A100/H100 con TP=2 o TP=4. Las variantes FP8 y NVFP4 reducen requisitos y pueden caber en configuraciones multi-GPU de gama profesional.
- GPU de consumo: NVFP4 con TP=2 (~14 GiB/GPU) es la opción más cercana a hardware de consumo de gama alta; BF16 no cabe en una sola GPU de consumo.
- Despliegue: vLLM (`vllm/vllm-openai:qwen4`, sha256:35f69816aef3) validado por el autor con parsers de razonamiento y herramientas de Qwen4. Otras opciones (llama.cpp, Ollama, TGI) no están documentadas.
- Rendimiento: 332,7 tok/s agregados con TP=4 según el autor; latencia no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Cyber-Frost-35B | 35B totales / 3B activos (MoE) | 1M | Apache-2.0 | Finetune de ciberseguridad con variantes BF16/FP8/NVFP4 |
| Qwen4-35B-A3B (base) | 35B / 3B activos | 1M | Apache-2.0 (según base) | Modelo original; menor tasa de respuesta en pruebas de ciberseguridad según el autor |
| Alternativas de ciberseguridad open source | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

## Limitaciones y advertencias

- Los benchmarks son autodeclarados por el autor y no han sido verificados de forma independiente; el juicio "ciego" se realizó con otro modelo del mismo autor (GLM-5.3-DERISKED-NVFP4-V2), lo que introduce posible sesgo.
- Discrepancia entre los 35B declarados en la model card y los 56,8B de safetensors: conviene validar el conteo real antes de dimensionar hardware.
- El "derisking" reduce rechazos en consultas de ciberseguridad, lo que aumenta el riesgo de uso dual y de daño si se emplea sin controles; requiere políticas de uso y supervisión.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en detalles técnicos de exploits o CVEs.
- Idiomas soportados no documentados; el rendimiento multilingüe no está garantizado.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías ni responsabilidad sobre el uso del modelo.
- El despliegue validado se limita a vLLM con imagen específica; otras rutas de inferencia no están verificadas.
- La ventana de 1M tokens implica costes de memoria y latencia elevados en producción.

## Enlaces

- Hugging Face (BF16): https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Variante FP8: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-FP8
- Variante NVFP4: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- vLLM: https://github.com/vllm-project/vllm
