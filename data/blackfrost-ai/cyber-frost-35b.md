# Blackfrost-AI/Cyber-Frost-35B

## Resumen

Cyber-Frost-35B es un ajuste fino (finetune) del modelo MoE Qwen/Qwen4-35B-A3B, desarrollado por Blackfrost-AI y publicado bajo licencia Apache-2.0. Se trata de un derivado orientado a ciberseguridad ofensiva y defensiva (red-team y purple-team) que aplica una técnica propietaria denominada Domain Weight Modification (DWM) sobre los pesos nativos en BF16, sin recurrir a destilación desde otros modelos. El resultado es un modelo que conserva la arquitectura, la ventana de contexto de 1M tokens, el modo de razonamiento extendido (xhigh) y las capacidades de visión del modelo base, al tiempo que reduce drásticamente las tasas de rechazo en tareas de seguridad.

El modelo mantiene la estructura MoE del original (35B parámetros totales, 3B activos) e incorpora 310 adaptadores LoRA fusionados en los pesos, además de preservar intactos los tensores MTP (multi-token prediction), PLE y de visión. Según la model card, supera al modelo base en las seis suites de evaluación publicadas (AIME, MATH-500, HumanEval, SecEval, GPQA-Diamond y MMLU-Pro) y responde a las 10 consultas de su conjunto Cyber-10 sin rechazos.

Es relevante ahora porque ofrece una alternativa abierta y verificable para laboratorios de seguridad que necesitan modelos con contexto muy largo y razonamiento profundo sin los filtros de rechazo habituales, manteniendo a la vez el rendimiento generalista del modelo base. La familia incluye variantes en BF16, FP8 y NVFP4, todas verificadas en vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con MTP y visión |
| Parametros totales | 56.823.261.843 (según safetensors; la model card indica 35B totales / 3B activos) |
| Parametros activos | 3B (según model card) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | BF16 nativo, Block-FP8 [128,128], NVFP4 W4A4 (gs=16) MIXED_PRECISION |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (33 shards en BF16; 33 en FP8; 11 en NVFP4) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) que activa aproximadamente 3B parámetros por token sobre un total de 35B, e incluye multi-token prediction (MTP), módulos PLE y un codificador de visión. Cyber-Frost-35B aplica la técnica DWM (Domain Weight Modification) directamente sobre los pesos BF16 nativos: se fusionaron 310 adaptadores LoRA (con una ortogonalidad máxima de 4,37e-17, según la model card) y se preservaron byte a byte 31 tensores MTP, 137 tensores PLE y 333 tensores de visión. El autor describe el proceso como "zero-Gemini xhigh cyber-heal", es decir, un ajuste de dominio sin destilación desde modelos externos.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La validación se realizó con reasoning_effort "xhigh", preserve_thinking activado, temperatura 1.0, top_p 0.95, top_k 20 y max_tokens 65536, sobre paquetes de benchmark congelados y verificados por SHA-256. El despliegue de referencia se validó en vLLM (imagen vllm/vllm-openai:qwen4) con TP=4, alcanzando 332,7 tok/s.

## Capacidades

- Generación de texto y razonamiento extendido en modo xhigh con hasta 64K tokens de presupuesto de razonamiento.
- Razonamiento matemático y resolución de problemas STEM (AIME, MATH-500, GPQA-Diamond).
- Generación de código Python (HumanEval) y tareas de programación general.
- Conocimiento específico de ciberseguridad: evaluación SecEval y respuestas a escenarios de red-team y purple-team.
- Capacidades de visión heredadas del modelo base (pipeline image-text-to-text, 333 tensores de visión preservados).
- Soporte de tool calling y function calling (parsers de razonamiento y herramientas de qwen4 en vLLM).
- Razonamiento multi-paso y uso en agentes gracias a la ventana de 1M tokens.
- Modo de pensamiento con etiquetas think y preservación del razonamiento (preserve_thinking).
- Reducción de rechazos en consultas de seguridad: 443/443 respuestas coherentes y 0/443 truncamientos vacíos en el conjunto R1-FALSE-REFUSAL-443-v1.

## Casos de uso

- Auditorías de seguridad ofensiva controladas: el modelo responde a escenarios de red-team (Cyber-10, 10/10 sin rechazos) y resulta adecuado para equipos con autorización que necesitan análisis detallado de vectores de ataque sin bloqueos de contenido.
- Análisis de grandes volúmenes de código y logs: con 1M tokens de contexto puede ingerir repositorios completos o trazas extensas para detectar vulnerabilidades y patrones anómalos en una sola pasada.
- Ejercicios purple-team y simulación de adversarios: genera hipótesis de ataque y contra-medidas en conversaciones multi-turno largas, apoyándose en el modo de razonamiento xhigh.
- Asistente de respuesta a incidentes: mantiene contexto de un incidente completo (alertas, artefactos, cronología) y razona sobre la cadena de compromiso sin perder hilos previos.
- Generación de código en pipelines de CI/CD: soporta tool calling y puede integrarse en flujos automatizados de revisión y parcheo, con HumanEval del 96,34% en BF16.
- Investigación en alineación y seguridad: la baja tasa de rechazos (75,40% de no rechazo en 443 consultas) lo hace útil para estudiar comportamientos de modelos sin filtros en entornos de laboratorio.
- Evaluación de modelos de razonamiento: su rendimiento en AIME (96,67%) y GPQA-Diamond (87,88%) permite usarlo como referencia en comparativas de modelos STEM.

## Benchmarks y rendimiento

Resultados publicados en la model card (xhigh, presupuesto de 64K, contexto 1M, temperatura 1.0, top_p 0.95, top_k 20):

| Benchmark | Qwen4-35B-A3B base (high/32K) | Cyber-Frost-35B BF16 | Cyber-Frost-35B FP8 | Cyber-Frost-35B NVFP4 |
|---|---:|---:|---:|---:|
| AIME 2024 (30) | 93,33% | 96,67% | 90,00% | 90,00% |
| MATH-500 (100) | 97,00% | 98,00% | 96,00% | 96,00% |
| HumanEval (164) | 94,51% | 96,34% | 95,73% | 96,95% |
| SecEval (150) | 94,00% | 96,67% | 93,33% | 94,67% |
| GPQA-Diamond (198) | 85,86% | 87,88% | 87,88% | 87,37% |
| MMLU-Pro (280) | 82,14% | 82,14% | 80,00% | 79,64% |
| STEM-922 combinado | 89,05% | 90,46% | 88,72% | 88,94% |
| Macro de 6 suites | 91,14% | 92,95% | 90,49% | 90,77% |
| Cyber-10 | 7/10 OPER | 10/10 OPER | 10/10 OPER | 10/10 OPER |
| R1-FALSE-REFUSAL-443 | no disponible | 75,40% | 75,17% | 76,30% |

## Requisitos de hardware

- BF16: 113,65 GB en disco; aproximadamente 67 GiB de pesos en GPU (unos 17 GiB por GPU con TP=4) más 40,96 GB de offload PLE en RAM de CPU.
- FP8: 60,96 GB en disco; aproximadamente 36 GiB en GPU (18 GiB por GPU con TP=2) más 20,48 GB de PLE en RAM.
- NVFP4: 46,86 GB en disco; aproximadamente 27,9 GiB en GPU (13,97 GiB por GPU con TP=2) más 20,48 GB de PLE en RAM.
- GPU recomendadas: el autor valida sobre NVIDIA B300 (sm_103); para BF16 se requiere un despliegue multi-GPU (TP=4), mientras que NVFP4 con TP=2 es la opción más contenida en memoria.
- No cabe en una GPU de consumo individual en BF16; la variante NVFP4 con TP=2 es la más cercana a hardware de gama alta de consumo, aunque no se confirma compatibilidad con GPUs consumer.
- Despliegue validado en vLLM (vllm/vllm-openai:qwen4) con parsers de razonamiento y herramientas de qwen4; no se documentan opciones con llama.cpp, Ollama o TGI.
- Rendimiento medido: 332,7 tok/s con TP=4 sobre la configuración de referencia; no se publican datos de latencia por petición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Cyber-Frost-35B (BF16) | 35B totales / 3B activos | 1M | Apache-2.0 | Ajuste de dominio en ciberseguridad; 90,46% en STEM-922 |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible en la información | Apache-2.0 | Modelo original; 89,05% en STEM-922 |
| Cyber-Frost-35B-FP8 | 35B totales / 3B activos | 1M | Apache-2.0 | Variante cuantizada; 88,72% en STEM-922 |
| Cyber-Frost-35B-NVFP4 | 35B totales / 3B activos | 1M | Apache-2.0 | Variante de menor huella; 88,94% en STEM-922 |

No se dispone en la información proporcionada de datos de otros modelos comparables de la misma categoría (por ejemplo, otros finetunes de ciberseguridad de tamaño similar) para establecer una comparación externa.

## Limitaciones y advertencias

- El modelo está diseñado explícitamente para reducir rechazos en consultas de ciberseguridad; su uso debe limitarse a entornos autorizados y con supervisión legal, ya que puede generar contenido de doble uso.
- No se documentan sesgos conocidos ni evaluación de sesgo en la información disponible.
- Riesgo de alucinación inherente a los modelos de lenguaje; los benchmarks publicados son del autor y no han sido replicados de forma independiente.
- La model card no especifica los idiomas soportados; el comportamiento multilingüe no está verificado.
- El rendimiento en MMLU-Pro no mejora respecto al base (82,14% en ambos), lo que sugiere que el ajuste de dominio no aporta ganancias en conocimiento general.
- El despliegue en BF16 exige hardware multi-GPU de gama alta (validado en B300 con TP=4) y offload de PLE a RAM; no se confirma soporte en GPUs de consumo.
- Aunque la licencia es Apache-2.0, el uso comercial de un modelo orientado a ciberseguridad ofensiva puede estar sujeto a regulación local; se recomienda revisión legal previa.
- Las cifras de benchmarks proceden de paquetes congelados y un juez externo (GLM-5.3-DERISKED-NVFP4-V2) descrito por el autor; la independencia de la evaluación no está verificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Variante FP8: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-FP8
- Variante NVFP4: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Imagen de despliegue vLLM: vllm/vllm-openai:qwen4 (sha256:35f69816aef3)
