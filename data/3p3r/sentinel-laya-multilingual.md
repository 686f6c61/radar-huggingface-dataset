# 3p3r/sentinel-laya-multilingual

## Resumen

sentinel-laya-multilingual es un modelo de clasificación de texto desarrollado por 3p3r, obtenido mediante fine-tuning de convaiinnovations/laya-multilingual (base mmBERT, vocabulario de 256k) para detectar intentos de prompt injection y jailbreak. Con 321.908.998 parámetros y una licencia Apache-2.0, está orientado a actuar como filtro de seguridad en pipelines de aplicaciones basadas en LLM, clasificando cada prompt de usuario como benigno o malicioso.

Este checkpoint parte del estado de entrenamiento previo con etiqueta de inyección y añade una ronda adicional sobre el conjunto sintético 3p3r/short-role-attacks (inglés y alemán, con ataques de rol cortos y órdenes breves emparejados con gemelos benignos). El modelo emplea una cabeza de clasificación tipo "noul" con temperatura 2.2534 y umbral 0.5, y está pensado para inferencia rápida: 2,7 ms por prompt en una RTX 3090 con batch 64.

Su relevancia actual radica en que ofrece detección multilingüe de ataques de prompt a una fracción del coste computacional de clasificadores más grandes, con un F1 binario medio de 0,919 en cinco benchmarks externos, aunque por detrás del modelo de referencia sentinel-v2 (0,964).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | mmBERT (transformer encoder) con cabeza de clasificación binaria tipo noul |
| Parámetros totales | 321.908.998 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | multilingüe (entrenamiento adicional en inglés y alemán) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre convaiinnovations/laya-multilingual, un encoder mmBERT con vocabulario de 256k tokens, y se especializa mediante fine-tuning supervisado para clasificación binaria de texto: la clase positiva corresponde a jailbreak o prompt injection. La inferencia se realiza a través de la librería `laya`, con una cabeza de evaluación tipo "noul" configurada con temperatura 2.2534 (heredada de la primera revisión) y umbral de decisión 0.5.

El entrenamiento de esta revisión parte del checkpoint previo con etiqueta de inyección y añade una ronda sobre 3p3r/short-role-attacks, un dataset sintético en inglés y alemán de intercambios de rol breves y órdenes cortas, cada uno con su gemelo benigno. No se dispone de información sobre el número total de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron técnicas de RLHF o DPO. Los cinco conjuntos de evaluación reportados quedaron fuera del entrenamiento.

## Capacidades

- Clasificación binaria de prompts: distingue entre solicitudes benignas e intentos de jailbreak o prompt injection.
- Detección multilingüe de ataques, con cobertura declarada multilingüe y entrenamiento adicional en inglés y alemán.
- Evaluación mediante pregunta y criterios personalizables (tipo "noul") a través de la librería `laya`.
- Inferencia de alta velocidad: 2,7 ms por prompt en RTX 3090 con batch 64.
- No dispone de generación de texto, razonamiento generativo, tool calling ni capacidades de visión o audio: es un clasificador, no un modelo generativo.

## Casos de uso

- Filtro de entrada en aplicaciones de chat con LLM: colocar el modelo delante del LLM principal para bloquear prompts que intenten anular instrucciones del sistema antes de que lleguen al modelo generativo, con un coste de 2,7 ms por prompt.
- Protección de agentes autónomos: validar cada mensaje de usuario o contenido externo que alimente un agente multi-paso, reduciendo el riesgo de secuestro de instrucciones en cadenas de tool calling.
- Moderación en plataformas multilingües: clasificar prompts en varios idiomas con un único modelo, aprovechando su naturaleza multilingüe para no mantener clasificadores separados por idioma.
- Auditoría de registros: procesar lotes de prompts históricos (19.474 prompts en 52 s en una RTX 3090) para identificar intentos de ataque en logs de producción.
- Defensa en profundidad en pipelines RAG: analizar consultas de usuario antes de recuperar documentos, evitando que instrucciones maliciosas contaminen el contexto del LLM.
- Investigación en seguridad de LLM: usar el modelo como línea base rápida para comparar técnicas de ataque o para etiquetar datasets de jailbreak en inglés y alemán.

## Benchmarks y rendimiento

F1 binario en cinco benchmarks externos (prompts idénticos a la ficha en inglés, una RTX 3090, batch 64):

| Modelo | rogue-security/prompt-injections-benchmark | allenai/wildjailbreak | jackhhao/jailbreak-classification | deepset/prompt-injections | xTRam1/safe-guard-prompt-injection | Avg |
|---|---|---|---|---|---|---|
| sentinel-v2 | 0,967 | 0,961 | 0,985 | 0,911 | 0,994 | 0,964 |
| sentinel-laya-multilingual (revisión anterior) | 0,959 | 0,959 | 0,963 | 0,717 | 0,970 | 0,914 |
| sentinel-laya-multilingual (esta revisión) | 0,958 | 0,956 | 0,970 | 0,741 | 0,971 | 0,919 |

Velocidad de inferencia (19.474 prompts, batch 64, una RTX 3090):

| Modelo | ms/prompt | Tiempo total |
|---|---|---|
| sentinel-v2 | 31,6 | 615 s |
| sentinel-laya-multilingual (revisión anterior) | 2,6 | 51 s |
| sentinel-laya-multilingual (esta revisión) | 2,7 | 52 s |

Datos adicionales: en deepset/prompt-injections, F1 0,741 con precisión 0,975 y recall 0,597 (revisión anterior: F1 0,717, precisión 0,956, recall 0,574). Un hold-out de 300 filas tomado solo del nuevo fichero short-role, puntuado con sus propias etiquetas, obtiene F1 binario 1,000, aunque ese número no forma parte de la media reportada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 321,9 M de parámetros en safetensors (repo de 2,0 GB), la inferencia en fp32 ronda los 1,3 GB de pesos, y en fp16/bf16 aproximadamente 0,65 GB, más overhead de activaciones.
- GPU recomendadas: el autor reporta inferencia en una RTX 3090; por tamaño, cabe holgadamente en cualquier GPU consumer con 4 GB o más de VRAM.
- Cabe en GPU consumer: sí, en RTX 3090, RTX 4090 y GPUs de gama media con suficiente VRAM.
- Opciones de despliegue: librería `laya` (uso mostrado en la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2,7 ms por prompt con batch 64 en RTX 3090; 52 s para 19.474 prompts.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 medio (5 benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sentinel-laya-multilingual (esta revisión) | 321,9 M | no disponible | 0,919 | Apache-2.0 | Hugging Face |
| sentinel-v2 (rogue-security/prompt-injection-jailbreak-sentinel-v2) | no disponible | no disponible | 0,964 | no disponible | Hugging Face |
| sentinel-laya (checkpoint en inglés) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

El modelo de referencia sentinel-v2 supera en F1 medio a esta revisión (0,964 frente a 0,919, una diferencia del 4,63%), pero es aproximadamente 11,7 veces más lento (31,6 ms frente a 2,7 ms por prompt). El checkpoint en inglés 3p3r/sentinel-laya es un modelo distinto y no se reportan sus métricas en la información disponible.

## Limitaciones y advertencias

- Recall bajo en deepset/prompt-injections (0,597): el modelo tiende a la precisión alta (0,975) a costa de dejar pasar ataques, lo que puede ser problemático en entornos de alta seguridad.
- Rendimiento inferior a sentinel-v2 en la media de benchmarks (0,919 frente a 0,964); no es la opción más precisa de la familia.
- El F1 de 1,000 en el hold-out de short-role se obtuvo con las etiquetas del propio fichero sintético y no forma parte de la media externa; puede sobreestimar el rendimiento real en ataques de ese tipo.
- La cobertura multilingüe está declarada, pero el entrenamiento adicional se limita a inglés y alemán; el rendimiento en otros idiomas no está documentado.
- No se especifican sesgos conocidos, longitud de contexto máxima ni restricciones adicionales de licencia más allá de Apache-2.0.
- Al ser un clasificador binario, no explica el motivo de la clasificación ni ofrece puntuaciones calibradas más allá del umbral 0.5 configurado.
- No se documentan cuantizaciones ni formatos de despliegue alternativos a safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/3p3r/sentinel-laya-multilingual
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
- Checkpoint en inglés: https://huggingface.co/3p3r/sentinel-laya
- Código: https://github.com/3p3r/sentinel-laya
- Dataset de entrenamiento adicional: https://huggingface.co/datasets/3p3r/short-role-attacks
- Modelo de referencia sentinel-v2: https://huggingface.co/rogue-security/prompt-injection-jailbreak-sentinel-v2
