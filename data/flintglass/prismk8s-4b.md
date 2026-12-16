# flintglass/PrismK8s-4B

## Resumen

PrismK8s-4B es un adaptador PEFT LoRA entrenado por el usuario flintglass sobre el modelo base Qwen/Qwen3.5-4B. Su propósito es especializar un modelo de 4.000 millones de parámetros en la generación de manifiestos YAML de Kubernetes de calidad de producción, cubriendo múltiples documentos, selectores de etiquetas, puertos, recursos y endurecimiento de seguridad de pods.

El adaptador se ha entrenado exclusivamente con el corpus sintético PrismK8s-Hard-Corpus, compuesto por bundles de YAML multi-documento verificados de forma determinista en 14 dominios de microservicios. La relevancia principal reside en que, según la model card, el adaptador eleva la tasa All-Pass@1 del 13,20 % del modelo base al 99,60 % en el conjunto de evaluación hard_test (n = 500), superando en esa métrica a modelos frontera mucho más grandes como DeepSeek-V3.2, Gemma-4-31B-IT o GPT-OSS-120B evaluados zero-shot.

El repositorio aloja únicamente el adaptador LoRA (adapter_model.safetensors, 0,4 GB), no los pesos completos. Para inferencia local autónoma con Ollama o llama.cpp existe un repositorio GGUF separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3.5-4B) con adaptador PEFT LoRA |
| Parametros totales | 4.000 millones (modelo base Qwen/Qwen3.5-4B); el adaptador LoRA es de tamano reducido (repo de 0,4 GB) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF disponible en flintglass/PrismK8s-4B-GGUF (niveles concretos no disponibles) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | adapter_model.safetensors (PEFT LoRA); GGUF en el repositorio separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B, un transformer decoder-only denso de 4.000 millones de parámetros. El entrenamiento es un SFT (supervised fine-tuning) mediante LoRA, realizado exclusivamente sobre flintglass/PrismK8s-Hard-Corpus, un dataset 100 % sintético de bundles YAML multi-documento de Kubernetes generados por un pipeline oráculo de verificación dual con google/gemma-4-26b-a4b-it y openai/gpt-oss-120b. Los splits de entrenamiento, validación y test usan dominios de microservicios disjuntos.

La model card indica que el checkpoint de la época 1 se seleccionó estrictamente sobre validation.jsonl (300 tareas, mejor All-Pass@1 del 99,33 %). No se mencionan detalles de hiperparámetros LoRA (rango, alpha), número de tokens de entrenamiento ni uso de RLHF o DPO. La evaluación se realizó con temperature=0.0 y max_tokens=1536 sobre cuatro suites deterministas de invariantes de producción: validez de YAML multi-documento y versiones de API, coincidencia de selectores de etiquetas y puertos entre recursos, requests <= limits de CPU/memoria y sondas, y endurecimiento Restricted Pod Security.

## Capacidades

- Generación de manifiestos YAML multi-documento de Kubernetes válidos y con versiones de API correctas.
- Coherencia entre recursos: coincidencia de label selectors y puertos entre Deployments, Services y otros objetos.
- Configuración de recursos: CPU y memoria con requests <= limits, y definición de probes (liveness/readiness).
- Endurecimiento de seguridad: cumplimiento de Restricted Pod Security (securityContext, capabilities, etc.).
- Generación de texto y conversación en inglés (pipeline text-generation, conversational).
- Dominio DevOps y cloud-native: etiquetas kubernetes, k8s, devops, yaml y security.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Generación de manifiestos de producción: el modelo produce bundles YAML multi-documento (Deployment, Service, ConfigMap, etc.) con selectores y puertos coherentes, adecuado para equipos que necesitan plantillas base verificables antes de pasar por CI.
- Revisión y corrección de YAML existente: dado un manifiesto con errores de coherencia (selector que no coincide con las etiquetas del pod, puerto mal referenciado), el modelo puede regenerar la versión corregida; su entrenamiento en invariantes de selectores y puertos lo hace especialmente fiable en esa tarea.
- Endurecimiento de seguridad de pods: generación de securityContext y políticas compatibles con Restricted Pod Security, útil en pipelines de cumplimiento previo al despliegue.
- Asistente de configuración de recursos: propuesta de requests y limits coherentes con probes para microservicios, reduciendo errores de configuración que provocan evictions o fallos de arranque.
- Integración en pipelines de CI/CD: al ser un adaptador LoRA sobre un modelo de 4B, puede desplegarse en infraestructura modesta para validar o autogenerar manifiestos en cada pull request.
- Formación interna y documentación: generación de ejemplos de YAML comentados para onboarding de desarrolladores en plataformas Kubernetes, en inglés.
- Prototipado rápido de stacks de microservicios: creación de bundles completos para dominios de microservicios como punto de partida que luego se ajusta manualmente.

## Benchmarks y rendimiento

Evaluación sobre PrismK8s-Hard (hard_test, n = 500 bundles de producción, 4 dominios no vistos), temperature=0.0, max_tokens=1536:

| Modelo | All-Pass@1 | Selectors/Ports | Resources/Probes | Pod Security | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| flintglass/PrismK8s-4B (entrenado, Ep 1) | 99,60 % | 99,60 % | 99,60 % | 99,60 % | 686,0 |
| Qwen/Qwen3.5-4B (base sin ajustar) | 13,20 % | 96,80 % | 96,80 % | 13,20 % | 735,8 |
| DeepSeek-V3.2 | 98,80 % | 99,00 % | 98,80 % | 99,00 % | 621,0 |
| Gemma-4-31B-IT | 98,00 % | 98,00 % | 98,20 % | 98,20 % | 697,0 |
| Qwen3.6-35B-A3B | 94,40 % | 96,80 % | 96,60 % | 95,00 % | 674,8 |
| Qwen3.8-27B | 91,20 % | 96,80 % | 96,80 % | 91,20 % | 768,3 |
| GPT-OSS-120B | 71,20 % | 98,80 % | 98,80 % | 71,40 % | 783,5 |

Nota de la model card: los baselines frontera se evaluaron zero-shot sin fine-tuning sobre este corpus, y el modelo entrenado se seleccionó sobre validación, no sobre el test. El salto principal frente al base se concentra en Pod Security (13,20 % a 99,60 %), donde el modelo base falla sistemáticamente.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA es de 0,4 GB, pero requiere cargar el modelo base Qwen/Qwen3.5-4B. En fp16 el base ocupa aproximadamente 8 GB de pesos; en cuantización 4-bit (GGUF vía PrismK8s-4B-GGUF) el consumo se reduce a unos 2,5-3 GB.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para el base en fp16 (RTX 3060 Ti/4060 Ti en adelante); con GGUF 4-bit cabe en GPUs de 4-6 GB. Para despliegue en servidor, A100, H100 o L40S son válidas aunque sobredimensionadas para un 4B.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y equivalentes con cuantización 4-bit o 8-bit.
- Opciones de despliegue: PEFT + transformers para el adaptador; llama.cpp, Ollama y servidores compatibles con GGUF usando el repositorio PrismK8s-4B-GGUF. vLLM y TGI no se mencionan en la model card.
- Latencia y throughput: no disponibles. La model card solo reporta un promedio de 686,0 tokens generados por bundle en la evaluación, un 6,8 % menos que el base (735,8).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 (PrismK8s-Hard) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/PrismK8s-4B | 4B (base) + LoRA | No disponible | 99,60 % | Apache-2.0 | Adaptador LoRA + GGUF |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | 13,20 % | Apache-2.0 | Pesos completos |
| DeepSeek-V3.2 | No disponible | No disponible | 98,80 % | No disponible | API (OpenRouter) |
| Gemma-4-31B-IT | 31B | No disponible | 98,00 % | No disponible | Pesos / API |
| Qwen3.6-35B-A3B | 35B totales (MoE) | No disponible | 94,40 % | No disponible | Pesos / API |
| GPT-OSS-120B | 120B | No disponible | 71,20 % | No disponible | Pesos / API |

La comparativa debe interpretarse con cautela: los modelos frontera se evaluaron zero-shot sin ajuste en el corpus, mientras que PrismK8s-4B está fine-tuneado específicamente para la tarea. En cambio, PrismK8s-4B no tiene datos publicados fuera de este benchmark sintético.

## Limitaciones y advertencias

- Entrenado exclusivamente en inglés: no hay evidencia de rendimiento en castellano u otros idiomas.
- Corpus 100 % sintético generado por un pipeline oráculo; el rendimiento en YAML de producción real (no sintético) no está verificado y puede degradarse.
- Evaluación limitada a un único benchmark propio (PrismK8s-Hard) con 4 dominios no vistos; no hay resultados en benchmarks generales como MMLU, HumanEval o GSM8K.
- Riesgo de alucinación fuera del dominio Kubernetes: al ser un LoRA SFT sobre un base de 4B, las capacidades generales de conversación, código y razonamiento pueden haberse degradado respecto al base.
- La comparación con modelos frontera es favorable pero no homogénea (baselines zero-shot frente a modelo ajustado).
- Licencia Apache-2.0 en el adaptador; la licencia del modelo base Qwen/Qwen3.5-4B debe verificarse por separado antes de uso comercial.
- El repositorio contiene solo el adaptador LoRA; para uso autónomo hay que usar el repositorio GGUF o fusionar el adaptador con el base.
- Sin descargas ni likes registrados en el momento de la consulta; no hay evidencia de uso en producción por terceros.
- No se documentan longitudes de contexto, hiperparámetros de entrenamiento ni composición detallada del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismK8s-4B
- GGUF: https://huggingface.co/flintglass/PrismK8s-4B-GGUF
- Dataset: https://huggingface.co/datasets/flintglass/PrismK8s-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
