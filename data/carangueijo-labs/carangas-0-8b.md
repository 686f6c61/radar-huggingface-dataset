# Carangueijo-Labs/Carangas-0.8B

## Resumen

Carangas-0.8B es un modelo de lenguaje compacto de 752 millones de parámetros desarrollado por Carangueijo Labs, un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-0.8B orientado al portugués de Brasil y al inglés. Su propuesta principal es ofrecer un modelo ultraligero, de pesos completamente abiertos bajo licencia Apache-2.0, pensado para dispositivos móviles, entornos edge y máquinas con recursos limitados, donde ocupa unos 535 MB en cuantización Q4_K_M.

El modelo se ha entrenado mediante destilación de logits (Per-Bucket Top-64 KD) a partir de un profesor denso de 27B, Qwen/Qwen3.8-27B, sobre un corpus curado de 44.531 ejemplos con fuerte peso en portugués brasileño, código, razonamiento matemático y tool calling. El autor declara cero destilación de modelos cerrados y una política explícita anti-sobrerrechazo.

Su relevancia radica en que mejora de forma medible al modelo base en las tareas evaluadas (por ejemplo, +11,59 puntos porcentuales en ENEM y +4,27 pp en HumanEval) manteniendo un tamaño inferior a 1B de parámetros, lo que lo sitúa como candidato para inferencia local y despliegue en dispositivos sin GPU dedicada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia qwen3_5_text, derivado de Qwen/Qwen3.5-0.8B) |
| Parámetros totales | 752.393.024 (~0,75B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K_M (535 MB, según la model card); el repo contiene pesos en safetensors |
| Idiomas soportados | Portugués (pt, pt-BR) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Carangas-0.8B es un transformer denso de 752M de parámetros construido sobre la arquitectura qwen3_5_text de Qwen/Qwen3.5-0.8B. El entrenamiento parte de un proceso de destilación de logits por buckets (Per-Bucket Top-64 Logit Distillation) desde el profesor denso Qwen/Qwen3.8-27B, con valores declarados de 0,70 de divergencia KL en código y razonamiento y 0,65 de entropía cruzada en portugués brasileño.

El dataset de ajuste, denominado Super-Corpus v3, contiene 44.531 ejemplos curados con la siguiente composición declarada: 41,5% portugués brasileño y cultura brasileña, 34,1% código, 16,1% razonamiento y matemáticas y 8,2% tool calling. El autor indica que no se empleó destilación de modelos cerrados y que el ajuste incluye una calibración anti-sobrerrechazo, sin detallar si se aplicaron etapas adicionales de RLHF o DPO en esta variante de 0,8B (la model card menciona On-Policy RPO con DPO + 0,15 NLL para la variante de 4B, no para la de 0,8B).

## Capacidades

- Generación de texto en portugués brasileño e inglés.
- Razonamiento y matemáticas de nivel escolar y preuniversitario (evaluado en ENEM, BLUEX y MMLU-Pro).
- Generación de código, evaluada con HumanEval pass@1.
- Soporte de tool calling y function calling, con un 8,2% del corpus de entrenamiento dedicado a esta tarea.
- Capacidad de seguir instrucciones en modo instruct (los benchmarks se reportan con mode=instruct).
- Comportamiento anti-sobrerrechazo declarado por el autor: responde a solicitudes legítimas sin sermonear.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido (thinking) en la información disponible.

## Casos de uso

- Asistentes locales en portugués brasileño para móviles y dispositivos edge: con 535 MB en Q4_K_M, el modelo cabe en memoria de un smartphone moderno y puede ejecutarse sin conexión para tareas de chat, resúmenes y reescritura de texto en pt-BR.
- Generación y autocompletado de código en entornos con recursos limitados: su HumanEval pass@1 del 37,20% (61/164) lo hace utilizable para sugerencias de código en IDE o scripts de automatización donde no hay acceso a modelos mayores.
- Soporte educativo en portugués: los resultados en ENEM (52,30%) y BLUEX (45,07%) indican utilidad para resolución guiada de preguntas de examen y explicaciones de conceptos de bachillerato.
- Integración como componente de tool calling en pipelines ligeros: el 8,2% del corpus dedicado a function calling permite usarlo como router o extractor de parámetros en flujos de agentes sencillos.
- Clasificación y etiquetado de texto en portugués: tareas de moderación, categorización de tickets o extracción de entidades en entornos donde el coste por inferencia debe ser mínimo.
- Prototipado rápido y experimentación académica: al ser Apache-2.0 y con pesos safetensors, es adecuado para fine-tuning posterior y para investigación reproducible sobre destilación en modelos sub-1B.
- Despliegue en contenedores sin GPU: al no requerir acelerador dedicado en cuantización Q4, puede servir como backend de bajo coste para demos y entornos de desarrollo.

## Benchmarks y rendimiento

Los resultados publicados en la model card (modo instruct, splits completos) son los siguientes:

| Modelo | Params | ENEM (1.432) | BLUEX (812) | MMLU-Pro (500) | HumanEval pass@1 (164) | Avg |
|---|---:|---:|---:|---:|---:|---:|
| Carangas-0.8B | 0,75B dense | 52,30% | 45,07% | 25,00% | 37,20% (61/164) | 39,89% |
| Qwen/Qwen3.5-0.8B (base) | 0,75B dense | 40,71% | 36,33% | 26,60% | 32,93% (54/164) | 34,14% |
| Tucano3-0.5B-Instruct | 0,5B dense | 52,34% | 40,91% | 15,80% | 14,02% (23/164) | 30,77% |
| Carangas-4B (referencia de familia) | 4,2B dense | 76,68% | 67,00% | 48,60% | 76,83% (126/164) | 67,28% |
| Carangas-26B (referencia de familia) | 26,4B Looped MoE (5,4B act) | 67,18% | 65,64% | 55,00% | 78,05% (128/164) | 66,47% |
| S5-nano (ref 4B) | 4,2B dense | 79,50% | 69,50% | 45,80% | 65,80% (108/164) | 65,15% |
| Tucano3-4B-Instruct | 4B dense | 74,49% | 65,39% | 29,60% | 49,39% (81/164) | 54,72% |

Las cifras proceden exclusivamente de la model card del autor; no se han contrastado de forma independiente en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 535 MB en Q4_K_M; en fp16 los pesos de 752M parámetros ocupan alrededor de 1,5 GB, por lo que la inferencia en fp16 requiere del orden de 2 GB de VRAM incluyendo caché KV.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090 o superiores, así como en GPUs de datacenter (A100, H100) aunque estas estén sobredimensionadas para el modelo.
- Cabe en consumer GPU: sí, en prácticamente cualquier GPU con 2 GB o más de VRAM, y también en CPU o dispositivos edge (la model card lo orienta explícitamente a móvil y edge).
- Opciones de despliegue: llama.cpp y Ollama para el formato Q4_K_M; vLLM, TGI o transformers para los pesos safetensors. La model card no detalla configuraciones específicas de servidor.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ENEM | HumanEval pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Carangas-0.8B | 0,75B dense | No disponible | 52,30% | 37,20% | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B | 0,75B dense | No disponible | 40,71% | 32,93% | No disponible en la información | Hugging Face |
| Tucano3-0.5B-Instruct | 0,5B dense | No disponible | 52,34% | 14,02% | No disponible en la información | Hugging Face |

Frente al base Qwen3.5-0.8B, Carangas-0.8B mejora en ENEM (+11,59 pp), BLUEX (+8,74 pp), HumanEval (+4,27 pp) y media global (+5,75 pp), con una ligera caída en MMLU-Pro (25,00% frente a 26,60%). Frente a Tucano3-0.5B-Instruct, empata en ENEM pero supera claramente en BLUEX (+4,16 pp), MMLU-Pro (+9,2 pp) y HumanEval (+23,18 pp), a costa de un tamaño algo mayor (0,75B frente a 0,5B).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; el entrenamiento está fuertemente orientado a portugués brasileño, lo que puede introducir sesgo cultural y de dominio.
- Riesgo de alucinación: propio de un modelo de 752M parámetros; su MMLU-Pro del 25,00% sugiere conocimiento factual limitado, por lo que no es fiable como fuente de datos sin verificación.
- Limitaciones de contexto e idioma: la longitud de contexto no está publicada; el soporte multilingüe se limita a pt y en, sin garantías para otras lenguas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución; no se declaran restricciones adicionales.
- Caveats para producción: los benchmarks son autoinformados por el autor y no se han verificado de forma independiente; el modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria; el pipeline no está especificado en el Hub.
- El modelo base declarado en los metadatos (Qwen/Qwen3.5-0.8B) y el profesor de destilación mencionado en la model card (Qwen/Qwen3.8-27B) son referencias distintas; conviene revisar la model card original para aclarar la relación exacta.

## Enlaces

- Hugging Face: https://huggingface.co/Carangueijo-Labs/Carangas-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Profesor de destilación citado en la model card: https://huggingface.co/Qwen/Qwen3.8-27B
- Referencia comparativa Tucano3-0.5B-Instruct: https://huggingface.co/Polygl0t/Tucano3-0.5B-Instruct
- Referencia comparativa S5-nano: https://huggingface.co/maritaca-ai/S5-nano
- Repositorio de la familia Carangas: no disponible en la información proporcionada
- Paper o blog técnico: no disponible en la información proporcionada
